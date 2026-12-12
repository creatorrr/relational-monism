"""Build and verify a self-contained EPUB 3 from the editable manuscript, equations and artwork."""
import argparse
from collections import Counter
from pathlib import Path
import os
import posixpath
import re
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit
import zipfile
from lxml import etree as ET
from render_equations import render_equations, substitute

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STEM = 'the-structure-of-relationships-illustrated-introduction'
TITLE = 'The Structure of Relationships'
AUTHOR = 'Diwank Tomer'
EDITION = 'Illustrated Introduction'
REVISION = 'Revised December 10, 2026'
H = '{http://www.w3.org/1999/xhtml}'
OPS = '{http://www.idpf.org/2007/ops}'
OPF = '{http://www.idpf.org/2007/opf}'
DC = '{http://purl.org/dc/elements/1.1/}'
C = '{urn:oasis:names:tc:opendocument:xmlns:container}'
READER = 'markdown-smart-implicit_figures'


def require(condition, problem):
    if not condition:
        raise ValueError(problem)


def words(elem):
    return ' '.join(''.join(elem.itertext()).split())


def resolve(document, reference):
    return posixpath.normpath(posixpath.join(posixpath.dirname(document), unquote(reference)))


def serialize(elem):
    return ET.tostring(elem, encoding='UTF-8', xml_declaration=True, doctype='<!DOCTYPE html>')


def blocks(root):
    tags = {H + t for t in ('h1', 'h2', 'h3', 'p', 'li', 'th', 'td', 'figcaption')}
    return [words(el) for el in root.iter() if el.tag in tags and words(el)]


def add_nav(document, heading, nav_id, links, kind=None):
    body = document.find(H+'body')
    nav = ET.SubElement(body, H+'nav', id=nav_id)
    nav.set('aria-labelledby', nav_id+'-title')
    if kind:
        nav.set(OPS+'type', kind)
    ET.SubElement(nav, H+'h2', id=nav_id+'-title').text = heading
    ol = ET.SubElement(nav, H+'ol')
    for text, href in links:
        li = ET.SubElement(ol, H+'li')
        ET.SubElement(li, H+'a', href=href).text = text


def edit(resources, chapters, nav_name, equations):
    figures, boxes, plates = [], [], []
    equation_count = 0
    for filename in chapters:
        doc = ET.fromstring(resources[filename])
        heading = words(doc.find('.//'+H+'h1'))
        doc.find('.//'+H+'title').text = heading
        href = posixpath.relpath(filename, posixpath.dirname(nav_name))
        for p in list(doc.iter(H+'p')):
            children = list(p)
            if len(children) != 1 or children[0].tag != H+'img' or words(p):
                continue
            img = children[0]
            match = re.fullmatch(r'Displayed equation (\d+)', img.get('alt', ''))
            if match:
                equation_count += 1
                require(int(match[1]) == equation_count, 'Equation order differs from the manuscript')
                equation = equations[equation_count-1]
                p.set('id', f'equation-{equation_count}')
                p.set('class', 'equation')
                img.set('alt', equation.alt)
                img.set('data-tex', equation.tex)
                img.set('style', f'width: {equation.width_em:.3f}em; max-width: 100%; height: auto;')
                continue
            caption = p.getnext()
            require(caption is not None and caption.tag == H+'p' and words(caption), f'Missing image caption in {heading}')
            if 'artwork' in img.get('class', '').split():
                ident = 'plate-' + str(len(plates) + 1)
                p.tag = H + 'figure'
                p.set('id', ident)
                p.set('class', 'art-plate')
                p.append(caption)
                caption.tag = H + 'figcaption'
                caption.set('id', ident + '-caption')
                require(len(img.get('alt', '').split()) >= 4, 'Missing artwork description')
                plates.append((words(caption), href + '#' + ident))
                continue
            require(re.match(r'^(?:Figure|Diagram|Illustration)\s', words(caption), re.I), f'Caption missing figure label in {heading}: {words(caption)}')
            require(len(img.get('alt', '').split()) >= 4 and img.get('alt') != words(caption), f'Missing descriptive figure alternative in {heading}')
            ident = 'figure-'+str(len(figures)+1)
            p.tag = H+'figure'
            p.set('id', ident)
            p.append(caption)
            caption.tag = H+'figcaption'
            caption.set('id', ident+'-caption')
            nav_labels = ['Force and extension', 'Springs joined end to end or side by side', 'Two routes to spring stiffness', 'Four lamps and three catches', 'Color matches for two observers', 'A color match with added white light', 'Two ways to say “red”']
            i = len(figures)
            label = f'Figure {i+1}. {nav_labels[i]}' if i < len(nav_labels) else words(caption)
            require(re.match(rf'^(?:Figure|Illustration|Diagram) {i+1}\b', words(caption)), f'Wrong figure number in {heading}: {words(caption)[:42]}')
            figures.append((label, href+'#'+ident))
        for quote in list(doc.iter(H+'blockquote')):
            first = quote.find(H+'p')
            if first is None or len(first) != 1 or first[0].tag != H+'strong' or words(first) != words(first[0]):
                continue
            ident = 'box-'+str(len(boxes)+1)
            quote.tag = H+'aside'
            quote.set(OPS+'type', 'sidebar')
            quote.set('class', 'reading-box')
            quote.set('id', ident)
            quote.set('aria-labelledby', ident+'-title')
            first.set('id', ident+'-title')
            first.set('class', 'box-title')
            table = first.getnext()
            if table is not None and table.tag == H+'table':
                quote.set('class', 'reading-box table-box')
                group = ET.Element(H+'div', attrib={'class':'table-group'})
                quote.insert(0, group)
                group.extend([first,table])
                for label in table.iter(H+'th'):
                    label.set('scope','col')
            boxes.append((words(first), href+'#'+ident))
        resources[filename] = serialize(doc)
    nav = ET.fromstring(resources[nav_name])
    nav.find('.//'+H+'title').text = 'Contents'
    nav.find('.//'+H+'h1').text = 'Contents'
    add_nav(nav, 'Artwork', 'artwork-list', plates)
    add_nav(nav, 'Scientific diagrams', 'illustrations', figures, 'loi')
    add_nav(nav, 'Boxes', 'boxes', boxes)
    resources[nav_name] = serialize(nav)
    require(equation_count == len(equations), 'Missing display equation in the reading order')
    return figures, boxes, plates


def package_parts(resources):
    opf_name = ET.fromstring(resources['META-INF/container.xml']).find('.//'+C+'rootfile').get('full-path')
    opf = ET.fromstring(resources[opf_name])
    items = opf.findall(OPF+'manifest/'+OPF+'item')
    manifest = {i.get('id'): resolve(opf_name, i.get('href')) for i in items}
    require(len(items) == len(manifest) and set(manifest.values()) <= resources.keys(), 'Bad manifest')
    spine = [manifest[i.get('idref')] for i in opf.findall(OPF+'spine/'+OPF+'itemref')]
    nav = next(manifest[i.get('id')] for i in items if 'nav' in i.get('properties', '').split())
    chapters = [name for name in spine if re.search(r'/ch\d+\.xhtml$', name)]
    return opf, items, manifest, spine, nav, chapters


def verify(archive, sections, expected_blocks, figure_count, box_count, image_contents, equations):
    with zipfile.ZipFile(archive) as z:
        infos = z.infolist()
        require(infos[0].filename == 'mimetype' and infos[0].compress_type == zipfile.ZIP_STORED and z.read('mimetype') == b'application/epub+zip', 'Incorrect EPUB signature')
        require(z.testzip() is None and len(z.namelist()) == len(set(z.namelist())), 'Corrupt or duplicated archive entries')
        resources = {name:z.read(name) for name in z.namelist()}
    opf, items, manifest, spine, nav_name, chapters = package_parts(resources)
    require(opf.get('version') == '3.0', 'Expected EPUB3')
    for field, value in [('title', TITLE), ('creator', AUTHOR), ('language', 'en')]:
        require(opf.findtext(OPF+'metadata/'+DC+field) == value, 'Incorrect '+field)
    require(len(spine) == len(set(spine)) and len(chapters) == len(sections), 'Incorrect spine')
    xml = {k:ET.fromstring(v) for k,v in resources.items() if k.endswith(('.xhtml','.ncx','.xml','.opf'))}
    ids = {}
    for name, doc in xml.items():
        values = doc.xpath('//@id')
        require(len(set(values)) == len(values), 'Duplicate ID in '+name)
        ids[name] = set(values)
    checked_links = 0
    for name, doc in xml.items():
        if not name.endswith(('.xhtml', '.ncx')):
            continue
        for el in doc.iter():
            for key in ('href', 'src'):
                val = el.get(key)
                if not val:
                    continue
                ref = urlsplit(val)
                if ref.scheme or ref.netloc:
                    require(key != 'src', f'Remote resource embedded in {name}')
                    continue
                target = resolve(name, ref.path) if ref.path else name
                require(target in resources, f'Broken {key} in {name}: {val}')
                if ref.fragment and target in ids:
                    require(unquote(ref.fragment) in ids[target], f'Broken fragment in {name}: {val}')
                checked_links += 1
            for key in ('aria-labelledby','aria-describedby'):
                require(set(el.get(key, '').split()) <= ids[name], f'Unresolved accessibility label in {name}')
    titles = [words(xml[k].find('.//'+H+'h1')) for k in chapters]
    require(titles == sections, f'Chapter titles/order differ: {titles!r}')
    for ident, tag, prefix in [('illustrations', 'figure', 'figure-'), ('artwork-list', 'figure', 'plate-'), ('boxes', 'aside', 'box-')]:
        nav_group = next((el for el in xml[nav_name].iter(H+'nav') if el.get('id') == ident), None)
        require(nav_group is not None, 'Missing feature index '+ident)
        actual_targets = [a.get('href') for a in nav_group.iter(H+'a')]
        expected_targets = [posixpath.relpath(name, posixpath.dirname(nav_name))+'#'+el.get('id') for name in chapters for el in xml[name].iter(H+tag) if el.get('id','').startswith(prefix)]
        require(actual_targets == expected_targets, 'Incomplete feature index '+ident)
    nav_text = [words(a) for a in xml[nav_name].iter(H+'a')]
    require(all(t in nav_text for t in titles), 'Missing chapter navigation')
    actual = [block for name in chapters for block in blocks(xml[name])]
    if actual != expected_blocks:
        different = next((i for i, (a,b) in enumerate(zip(actual, expected_blocks)) if a != b), min(len(actual), len(expected_blocks)))
        raise ValueError(f'Text block {different} changed: {actual[different:different+1]!r} != {expected_blocks[different:different+1]!r}')
    reading_images = [resources[manifest[i.get('id')]] for i in items if i.get('media-type') in ('image/jpeg', 'image/png') and 'cover-image' not in i.get('properties', '').split()]
    require(Counter(reading_images) == Counter(image_contents), 'Archive images differ from manuscript illustration files')
    for name, title in zip(chapters, titles):
        count = len(xml[name].xpath('//*[local-name()="figure" and @class="art-plate"]'))
        require(count == int(title == 'Foreword' or title.startswith('Chapter ')), 'Incorrect artwork placement in ' + title)
    require([int(m.group(1)) for t in titles if (m := re.match(r'^Chapter (\d+)\b', t))] == list(range(1,6)), 'Expected five chapters in order')
    for num, count in enumerate((2, 1, 2, 1, 3), 1):
        indexes = [i for i,t in enumerate(titles) if re.match(rf'^Chapter {num}\b', t)]
        require(len(indexes) == 1, f'Missing Chapter {num}')
        doc = xml[chapters[indexes[0]]]
        require(sum(f.get('class') != 'art-plate' for f in doc.iter(H+'figure')) == count, f'Expected {count} illustration(s) in chapter {num}')
        sidebars = [a for a in doc.iter(H+'aside') if a.get(OPS+'type') == 'sidebar']
        require(len(sidebars) == (0 if num == 1 else 1), f'Incorrect box count in chapter {num}')
    require(figure_count == 9 and box_count == 4, 'Missing illustrated material')
    equation_images = [(name, img) for name in chapters for img in xml[name].xpath(
        '//*[local-name()="p" and @class="equation"]/*[local-name()="img"]')]
    require(len(equation_images) == len(equations), 'Equation count changed during publishing')
    for (name, img), equation in zip(equation_images, equations):
        require(img.get('alt') == equation.alt and img.get('data-tex') == equation.tex, 'Incorrect equation text alternatives')
        require(resources[resolve(name, img.get('src'))] == equation.png.read_bytes(), 'Wrong equation image')
    cover_item = next((i for i in items if 'cover-image' in i.get('properties','').split()), None)
    require(cover_item is not None and cover_item.get('media-type') == 'image/jpeg', 'No bookshelf cover')
    cover_name = manifest[cover_item.get('id')]
    require(len(resources[cover_name]) > 5000, 'Cover image missing')
    require(spine[0].endswith('/cover.xhtml'), 'The cover must open the book')
    cover_img = xml[spine[0]].find('.//' + H + 'img')
    require(cover_img is not None and resolve(spine[0], cover_img.get('src')) == cover_name and cover_img.get('alt'), 'Missing cover on first page')
    title_page = next((name for name in spine if name.endswith('/title_page.xhtml')), None)
    require(title_page is not None and blocks(xml[title_page]) == [TITLE, EDITION, AUTHOR, REVISION], 'Incorrect live title page')
    print(f'Verified {len(actual)} text blocks, {len(chapters)} sections, {figure_count} diagrams, six interior plates and cover, {len(equations)} rendered equations, {box_count} sidebars and {checked_links} local links, including navigation and accessibility labels.')


def build(source, output):
    raw = source.read_text(encoding='utf-8')
    sections = re.findall(r'^## (.+)$', raw, re.M)
    require(sections, 'No chapter headings')
    require(re.match(r'^# The Structure of Relationships\s+Diwank Tomer\s+## ',raw), 'Unexpected title/byline')
    start = re.search(r'^## ', raw, re.M).start()
    body = raw[start:]
    require(not re.search(r'\[FIGURE[_ ]?\d+\]', body, re.I), 'Unresolved manuscript diagram placeholder')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent, prefix='make_book_') as workdir:
        work = Path(workdir)
        equations = render_equations(source.parent/'equations.json', body, work/'equation_art', vector=False)
        input_file = work/'manuscript.md'
        input_file.write_text(substitute(body, equations), encoding='utf-8')
        cmd = ['pandoc', str(input_file), '--from='+READER, '--shift-heading-level-by=-1', '--resource-path='+os.pathsep.join([str(work), str(source.parent)])]
        manuscript_html = subprocess.check_output(cmd+['--to=html5', '--wrap=none'], text=True)
        original = ET.fromstring(('<main xmlns="'+H[1:-1]+'">'+manuscript_html+'</main>').encode())
        image_contents = []
        for img in original.iter(H+'img'):
            src = Path(img.get('src'))
            resource_dir = work if src.parts[0] == 'equation_art' else source.parent
            image_contents.append((resource_dir/src).read_bytes())
        temp_epub = work/'first.epub'
        subprocess.run(cmd+['--to=epub3', '--epub-cover-image='+str(source.parent/'book_art'/'cover.jpg'), '--split-level=1', '--toc', '--toc-depth=1', '-M', 'title='+TITLE, '-M', 'author='+AUTHOR, '-M', 'lang=en', '--css',str(ROOT/'styles'/'reader.css'), '--output',str(temp_epub)],check=True)
        checked = work/'checked.epub'
        with zipfile.ZipFile(temp_epub) as z:
            infos = z.infolist()
            files = {name:z.read(name) for name in z.namelist()}
        opf, items, manifest, spine, nav_name, chapters = package_parts(files)
        cover_page = spine[0]
        cover_doc = ET.fromstring(files[cover_page])
        cover_image = cover_doc.find('.//' + H + 'img')
        if cover_image is None:
            vector = cover_doc.find('.//{http://www.w3.org/2000/svg}svg')
            require(vector is not None, 'Pandoc cover page lacks an image')
            link = vector.find('{http://www.w3.org/2000/svg}image')
            require(link is not None, 'Pandoc cover SVG lacks a bitmap')
            cover_image = ET.Element(H + 'img', src=link.get('{http://www.w3.org/1999/xlink}href'))
            vector.getparent().replace(vector, cover_image)
            page_item = next(item for item in items if manifest[item.get('id')] == cover_page)
            other_properties = [v for v in page_item.get('properties', '').split() if v != 'svg']
            if other_properties:
                page_item.set('properties', ' '.join(other_properties))
            else:
                page_item.attrib.pop('properties', None)
            opf_name = ET.fromstring(files['META-INF/container.xml']).find('.//'+C+'rootfile').get('full-path')
            files[opf_name] = ET.tostring(opf, encoding='UTF-8', xml_declaration=True)
        cover_doc.find('.//' + H + 'title').text = TITLE + ' — Cover'
        cover_image.set('alt', 'The Structure of Relationships, by Diwank Tomer. A vermilion plane meets a black beam, a little cobalt and a narrow yellow joint.')
        files[cover_page] = serialize(cover_doc)
        title_page = next(name for name in spine if name.endswith('/title_page.xhtml'))
        title_doc = ET.fromstring(files[title_page])
        title_section = title_doc.find('.//' + H + 'section')
        edition_line = ET.Element(H + 'p', {'class': 'subtitle'})
        edition_line.text = EDITION
        title_section.insert(1, edition_line)
        ET.SubElement(title_section, H + 'p', {'class': 'date'}).text = REVISION
        files[title_page] = serialize(title_doc)
        metadata = opf.find(OPF+'metadata')
        ET.SubElement(metadata, DC+'description').text = EDITION + ' — ' + REVISION
        opf_name = ET.fromstring(files['META-INF/container.xml']).find('.//'+C+'rootfile').get('full-path')
        files[opf_name] = ET.tostring(opf, encoding='UTF-8', xml_declaration=True)
        figures, boxes, plates = edit(files, chapters, nav_name, equations)
        require(len(plates) == 6, 'Expected six interior artwork plates')
        with zipfile.ZipFile(checked, 'w') as archive:
            for info in infos:
                archive.writestr(info, files[info.filename])
        verify(checked, sections, blocks(original), len(figures), len(boxes), image_contents, equations)
        checked.replace(output)
    print(f'{output} ({output.stat().st_size:,} bytes)')


if __name__ == '__main__':
    args = argparse.ArgumentParser()
    args.add_argument('--source', type=Path, default=ROOT/'manuscript.md')
    args.add_argument('--output', type=Path, default=ROOT/'exports'/(STEM+'.epub'))
    options = args.parse_args()
    build(options.source.resolve(), options.output.resolve())
