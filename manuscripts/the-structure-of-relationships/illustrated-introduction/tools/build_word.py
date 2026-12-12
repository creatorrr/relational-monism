"""Export the complete Markdown manuscript with native, editable Word equations."""
import argparse
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'


def set_font(style, size):
    style.font.name = 'Times New Roman'
    style.font.size = Pt(size)
    style.font.color.rgb = RGBColor.from_string('171717')
    fonts = style._element.get_or_add_rPr().rFonts
    for att in ('asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme'):
        fonts.attrib.pop(qn('w:' + att), None)
    for att in ('ascii', 'hAnsi', 'eastAsia', 'cs'):
        fonts.set(qn('w:' + att), 'Times New Roman')


def format_document(path, artwork_titles):
    doc = Document(path)
    styles = {style.name: style for style in doc.styles}
    for sec in doc.sections:
        sec.page_width, sec.page_height = Inches(8.5), Inches(11)
        sec.left_margin = sec.right_margin = Inches(1)
        sec.top_margin = sec.bottom_margin = Inches(1)
    for name, size in [('Normal',12), ('Body Text',12), ('First Paragraph',12), ('Title',27),
                       ('Author',14), ('Heading 1',18), ('Heading 2',15), ('Block Text',11)]:
        if name in styles:
            set_font(styles[name], size)
    normal = styles['Normal'].paragraph_format
    normal.space_after = Pt(6)
    normal.line_spacing = 1.12
    for heading in ('Heading 1','Heading 2'):
        h = styles[heading].paragraph_format
        h.keep_with_next = True
        h.space_before = Pt(13)
        h.space_after = Pt(6)
    styles['Heading 1'].paragraph_format.page_break_before = True
    title = styles['Title']
    title.paragraph_format.space_before = Pt(104)
    title.paragraph_format.space_after = Pt(12)
    for node in title.element.xpath('./w:pPr/w:pBdr'):
        node.getparent().remove(node)
    if 'Book Figure Caption' not in doc.styles:
        cap = doc.styles.add_style('Book Figure Caption', WD_STYLE_TYPE.PARAGRAPH)
        set_font(cap, 10.5)
        cap.font.italic = True
        cap.paragraph_format.space_after = Pt(10)
        cap.paragraph_format.keep_together = True
    # The first page carries the finished jacket. Word also keeps the live title in document properties.
    title_page = next(p for p in doc.paragraphs if p.style.name == 'Title')
    title_page.clear()
    title_page.style = 'Normal'
    title_page.paragraph_format.space_before = Pt(0)
    title_page.paragraph_format.space_after = Pt(0)
    title_page.paragraph_format.line_spacing = 1.0
    cover = title_page.add_run().add_picture(str(ROOT / 'book_art' / 'cover.jpg'), width=Inches(5.50))
    cover._inline.docPr.set('descr', 'Cover of The Structure of Relationships by Diwank Tomer, with a vermilion plane and black beam on an ivory field.')
    author = next(p for p in doc.paragraphs if p.style.name == 'Author')
    author._p.getparent().remove(author._p)
    doc.core_properties.subject = 'Illustrated Introduction'
    doc.core_properties.comments = 'Revised December 10, 2026. Editable publication manuscript.'
    edition_line = doc.add_paragraph()
    title_page._p.addnext(edition_line._p)
    edition_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    edition_line.paragraph_format.space_before = Pt(2)
    edition_line.paragraph_format.space_after = Pt(0)
    edition_line.paragraph_format.line_spacing = 1.0
    run = edition_line.add_run('Illustrated Introduction · Revised December 10, 2026')
    run.font.size = Pt(9)
    doc.sections[0].different_first_page_header_footer = True
    for para in doc.paragraphs:
        if para._p.xpath('.//w:drawing'):
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.keep_with_next = para._p != title_page._p
            para.paragraph_format.space_after = Pt(3)
        elif para.text in artwork_titles:
            para.style = 'Book Figure Caption'
            para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            para.paragraph_format.right_indent = Inches(.25)
        elif re.match(r'^Figure \d+\.', para.text):
            para.style = 'Book Figure Caption'
        elif para.text.startswith(('At the bench ·', 'In the light ·', 'At the table ·')):
            para.paragraph_format.keep_with_next = True
    for table in doc.tables:
        widths = [2.6,1.8,1.8]
        for row_idx,row in enumerate(table.rows):
            for col,cell in enumerate(row.cells):
                if col < len(widths):
                    cell.width = Inches(widths[col])
                for para in cell.paragraphs:
                    para.paragraph_format.keep_with_next = row_idx < len(table.rows)-1
                    para.paragraph_format.space_after = Pt(3)
    footer = doc.sections[0].footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    number = OxmlElement('w:fldSimple')
    number.set(qn('w:instr'),'PAGE')
    footer._p.append(number)
    doc.save(path)


def build(output):
    source = (ROOT/'manuscript.md').read_text(encoding='utf-8')
    lead, body = source.split('## Foreword', 1)
    title, author = [p.strip().lstrip('# ') for p in lead.strip().split('\n\n')]
    body = '## Foreword' + body
    images = re.compile(r'^(!\[.*?\]\(book_art/[^)]+\))$',re.M)
    figure_count = len(images.findall(body))
    plates = re.compile(r'^(!\[.*?\]\(plates/print/[^)]+\.jpg\))\{\.artwork\}$', re.M)
    artwork_titles = set(re.findall(r'^!\[.*?\]\(plates/print/[^)]+\.jpg\)\{\.artwork\}\n\n\*(.+)\*$', body, re.M))
    plate_count = len(plates.findall(body))
    body = plates.sub(r'\1{width=6in}',body)
    math_count = len(re.findall(r'^(?:> )?\$\$$', body, re.M)) // 2
    body = images.sub(r'\1{width=4.6in}',body)
    with TemporaryDirectory() as tmp:
        source_file = Path(tmp)/'manuscript.md'
        result = Path(tmp)/'book.docx'
        source_file.write_text(body, encoding='utf-8')
        subprocess.run(['pandoc', str(source_file), '--from=markdown-implicit_figures',
                        '--to=docx','--shift-heading-level-by=-1','--resource-path='+str(ROOT),
                        '-M','title='+title,'-M','author='+author,'--output',str(result)],check=True)
        format_document(result, artwork_titles)
        with ZipFile(result) as z:
            doc = etree.fromstring(z.read('word/document.xml'))
            if len(doc.findall('.//{'+M+'}oMath')) != math_count:
                raise ValueError('A display equation was lost during Word export')
            if len(doc.findall('.//{'+W+'}drawing')) != figure_count + plate_count + 1:
                raise ValueError('An illustration was lost during Word export')
            if z.testzip() is not None:
                raise ValueError('Corrupt Word archive')
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(result.read_bytes())
    print(f'{output.name}: {math_count} editable equations and {figure_count} diagrams, {plate_count} interior artworks and cover')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'exports'/'the-structure-of-relationships-illustrated-introduction.docx')
    build(parser.parse_args().output.resolve())
