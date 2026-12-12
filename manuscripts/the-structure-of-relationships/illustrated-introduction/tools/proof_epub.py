"""Check actual EPUB pixels, locations, navigation and reflow in two MuPDF layouts."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import argparse
from io import BytesIO
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit
import zipfile

from lxml import etree as ET
import pymupdf as fitz
from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
X = '{http://www.w3.org/1999/xhtml}'
BOOK = 'the-structure-of-relationships-illustrated-introduction.epub'
LAYOUTS = [(360, 740), (720, 980)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def normalized(text):
    return ' '.join(text.replace('\u00ad', '').split())


def prose(node):
    return normalized(''.join(node.itertext()))


def relative(base, ref):
    src = urlsplit(ref)
    require(not src.scheme and not src.netloc, 'Remote reading asset: ' + ref)
    return posixpath.normpath(posixpath.join(posixpath.dirname(base), unquote(src.path))) if src.path else base


@dataclass
class Asset:
    kind: str
    number: int
    chapter: int
    pixels: bytes
    alt: str
    caption: str
    width: int
    height: int


def inventory(book, source):
    order = []
    box_names = []
    tables = []
    groups = Counter()
    md = (source / 'manuscript.md').read_text()
    eq_data = json.loads((source / 'equations.json').read_text())
    unquoted = re.sub(r'^(?:>[ ]?)+', '', md, flags=re.M)
    equations = re.findall(r'^\$\$[ \t]*\n([^\n]+)\n\$\$[ \t]*$', unquoted, re.M)
    require(len(equations) == len(eq_data) > 0, 'Manuscript and equation descriptions disagree')
    fig_sources = re.findall(r'!\[[^\]]*\]\(([^\s)]+)\)', md)
    figures = [p for p in fig_sources if p.startswith('book_art/')]
    require(len(figures) >= 6, 'Expected the additional spring illustration')
    plate_entries = re.findall(r'^!\[([^\]]+)\]\((plates/print/[^)]+)\)\{\.artwork\}\s*\n\*([^*]+)\*$', md, re.M)
    require(len(plate_entries) == 6, 'Expected artwork in the foreword and all five chapters')
    expected_figures = [fitz.Pixmap((source / p).read_bytes()).digest for p in figures]
    with zipfile.ZipFile(book) as z:
        require(z.testzip() is None and z.read('mimetype') == b'application/epub+zip', 'Broken EPUB ZIP or signature')
        container = ET.fromstring(z.read('META-INF/container.xml'))
        package_name = container.xpath('//*[local-name()="rootfile"]/@full-path')[0]
        package = ET.fromstring(z.read(package_name))
        paths = {item.get('id'): relative(package_name, item.get('href')) for item in package.xpath('//*[local-name()="manifest"]/*[local-name()="item"]')}
        spine = [paths[x] for x in package.xpath('//*[local-name()="spine"]/*/@idref')]
        for path in paths.values():
            require(path in z.namelist(), 'Missing EPUB resource: ' + path)
        for path in spine:
            doc = ET.fromstring(z.read(path))
            title = doc.find('.//' + X + 'h1')
            if path == spine[0]:
                image = doc.find('.//' + X + 'img')
                require(image is not None and bool(image.get('alt')), 'Missing accessible front cover')
                blob = z.read(relative(path, image.get('src')))
                require(blob == (source/'book_art'/'cover.jpg').read_bytes(), 'Cover bytes differ from publication artwork')
                pix = fitz.Pixmap(blob)
                order.append(Asset('cover', 1, -1, pix.digest, image.get('alt'), '', pix.width, pix.height))
                continue
            if title is not None and prose(title) == 'Foreword':
                chapter = 0
            elif title is not None and (number := re.match(r'Chapter (\d+)\b', prose(title))):
                chapter = int(number[1])
            else:
                continue
            for image in doc.iter(X+'img'):
                parents = list(image.iterancestors())
                figure = next((p for p in parents if p.tag == X+'figure'), None)
                equation = next((p for p in parents if 'equation' in p.get('class', '').split()), None)
                require((figure is not None) != (equation is not None), f'Unrecognized or ambiguous picture in Chapter {chapter}')
                kind = 'figure' if figure is not None else 'equation'
                if figure is not None and 'art-plate' in figure.get('class', '').split():
                    kind = 'plate'
                groups[kind] += 1
                i = groups[kind]
                idesc = f'Chapter {chapter} {kind} {i}'
                alt = normalized(image.get('alt') or '')
                require(bool(alt), 'Empty alt text: ' + idesc)
                blob = z.read(relative(path, image.get('src')))
                pix = fitz.Pixmap(blob)
                caption = ''
                if kind == 'plate':
                    expected_alt, name, expected_cap = plate_entries[i-1]
                    require(chapter == i-1 and blob == (source/name).read_bytes(), 'Incorrect plate or location: '+idesc)
                    cap = figure.find(X+'figcaption')
                    require(cap is not None and prose(cap) == expected_cap and alt == expected_alt, 'Artwork caption or description differs: '+idesc)
                    caption = prose(cap)
                elif kind == 'figure':
                    require(i <= len(expected_figures) and pix.digest == expected_figures[i-1], 'Diagram differs from supplied illustration: ' + idesc)
                    cap = figure.find(X+'figcaption')
                    require(cap is not None, 'No caption for '+idesc)
                    caption = prose(cap)
                    require(re.match(rf'^Figure {i}\b', caption), 'Incorrect caption for '+idesc)
                else:
                    require(i <= len(eq_data), 'Unexpected extra equation')
                    require(alt == normalized(eq_data[i-1]['alt']), 'Equation alt mismatch: ' + idesc)
                    require(normalized(eq_data[i-1]['tex']) == normalized(equations[i-1]), 'Equation manifest order mismatch: '+idesc)
                    formula = image.get('data-tex') or equation.get('data-tex')
                    if formula:
                        require(normalized(formula) == normalized(equations[i-1]), 'In-EPUB TeX mismatch: ' + idesc)
                order.append(Asset(kind, i, chapter, pix.digest, alt, caption, pix.width, pix.height))
            for box in doc.iter(X+'aside'):
                head = box.find('.//' + X + 'p')
                if head is not None:
                    box_names.append(prose(head))
                for table in box.iter(X+'table'):
                    rows = table.findall('.//'+X+'tr')
                    require(chapter == 5 and len(rows) == 5, 'Expected final four-case table with header')
                    tables.append(' '.join(prose(cell) for row in rows for cell in row if cell.tag in {X+'th', X+'td'}))
    require(groups == Counter(figure=len(figures), equation=len(equations), plate=len(plate_entries)), 'Source and EPUB asset counts differ')
    require(len(box_names) == 4 and len(tables) == 1, 'Missing worked box or final table')
    return order, box_names, tables


def contact_sheet(pieces, target):
    col_width = max(pic.width+12 for _,pic in pieces)
    cols = min(3,len(pieces))
    col_height = max(pic.height for _,pic in pieces)+28
    rows = (len(pieces)+cols-1)//cols
    sheet = Image.new('RGB', (col_width*cols, col_height*rows), '#f8f8f6')
    draw = ImageDraw.Draw(sheet)
    for i,(label,pic) in enumerate(pieces):
        x,y = (i % cols)*col_width, (i//cols)*col_height
        draw.text((x+7,y+3),label,fill='#1f3841')
        sheet.paste(pic, (x+6, y+22))
    sheet.save(target)


def inspect_reflow(book, expected, boxes, tables, out, width, height):
    out.mkdir(parents=True, exist_ok=True)
    with fitz.open(book) as doc:
        doc.layout(rect=fitz.Rect(0,0,width,height), fontsize=16)
        heads = {int(m[1]): p-1 for level, title, p in doc.get_toc() if level==1 and (m:=re.match(r'^Chapter (\d+)\b',title))}
        require(list(heads) == list(range(1,6)), 'Chapter navigation incomplete')
        title = doc.get_toc()
        notes = next(p-1 for level,t,p in title if level==1 and t=='Source note')
        boundaries = {i:(start, heads.get(i+1,notes)) for i,start in heads.items()}
        foreword = next(p-1 for level,t,p in title if level==1 and t=='Foreword')
        boundaries[-1] = (0, foreword)
        boundaries[0] = (foreword, heads[1])
        text_pages = []
        found_boxes = set()
        proof_fragments = defaultdict(list)
        index = 0
        per_page = []
        for pg in doc:
            page_num = pg.number
            content = normalized(pg.get_text())
            text_pages.append(content)
            for name in boxes:
                if page_num >= heads[1] and name in content:
                    found_boxes.add(name)
            for x0,y0,x1,y1,string,*_ in pg.get_text('blocks'):
                require(x0>=-1 and x1<=width+1 and y0>=-1 and y1<=height+1,
                        f'Text overflow at {width}px, p.{page_num+1}: {string[:50]!r} {(x0,y0,x1,y1)}')
            for img in pg.get_image_info(hashes=True):
                require(index < len(expected), 'Extra rendered image')
                item = expected[index]
                index += 1
                label = f'{item.kind} {item.number}, ch. {item.chapter}'
                require(img['digest'] == item.pixels, f'Unexpected raster in {label} at width {width} p.{page_num+1} (sequence/jacket mismatch)')
                start,end = boundaries[item.chapter]
                require(start <= page_num < end, f'{label} in wrong chapter')
                bounds = fitz.Rect(img['bbox'])
                require(bounds.width > 0 and bounds.height > 0 and bounds.x0>=-1 and bounds.x1<=width+1 and bounds.y0>=-1 and bounds.y1<=height+1, f'{label} clipped at width {width}')
                ratio = bounds.width/bounds.height/(item.width/item.height)
                require(0.96 < ratio < 1.04, f'{label} distorted at width {width}: {ratio}')
                if item.caption:
                    require(item.caption in content, f'{label} and its full caption split at width {width} p.{page_num+1}')
                raster = pg.get_pixmap(clip=bounds)
                picture = Image.open(BytesIO(raster.tobytes('png'))).convert('RGB')
                # Read pixels rendered by the reader, including the regions that actually contain glyphs or linework.
                ink = ImageChops.invert(picture.convert('L')).point(lambda v: 255 if v>55 else 0)
                ink_box = ink.getbbox()
                require(ink_box is not None, f'{label} renders blank at {width}')
                ink_width = ink_box[2]-ink_box[0]
                ink_height = ink_box[3]-ink_box[1]
                require(ink_height >= 9 and ink_width>=12, f'{label} is illegibly small at {width} ({ink_width}×{ink_height} ink px)')
                proof_fragments[item.kind].append((f'{label} – p.{page_num+1} – {ink_height}px ink', picture))
                per_page.append([item.kind,item.number,item.chapter,page_num+1,round(bounds.width,1),round(bounds.height,1),ink_height])
        require(index == len(expected), f'Only {index} of {len(expected)} images rendered at {width}px')
        require(found_boxes == set(boxes), f'Missing box headings at {width}px')
        for table in tables:
            require(any(table in text for text in text_pages[heads[5]:notes]), f'Final table split at {width}px')
        for kind, pieces in proof_fragments.items():
            contact_sheet(pieces, out/f'{kind}-{width}.png')
        report = {'width':width,'height':height,'pages':len(text_pages),'images':per_page}
        (out/f'reflow-{width}.json').write_text(json.dumps(report,indent=2))
        print(f'{width} × {height}: {len(text_pages)} pages, all {index} rasters embedded and rendered in their chapters; captions, boxes and four-row table verified.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--book', type=Path, default=ROOT/'exports'/BOOK)
    parser.add_argument('--source', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, default=ROOT/'exports'/'proofs')
    args = parser.parse_args()
    items, boxes, tables = inventory(args.book,args.source)
    for width,height in LAYOUTS:
        inspect_reflow(args.book, items, boxes, tables, args.out, width, height)
