# /// script
# requires-python = ">=3.10"
# dependencies = ["lxml==6.0.2"]
# ///
"""Prepare both Quarto EPUBs. Preserve anchor destinations when splitting Notes A–M."""
import argparse
from copy import deepcopy
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import tempfile
from urllib.parse import unquote, urldefrag, urlsplit
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED

from lxml import etree as ET

HTML = "{http://www.w3.org/1999/xhtml}"
MATH = "{http://www.w3.org/1998/Math/MathML}"
SVG = "{http://www.w3.org/2000/svg}"
OPF = "{http://www.idpf.org/2007/opf}"
NCX = "{http://www.daisy.org/z3986/2005/ncx/}"
PACKAGE = "EPUB/content.opf"
TOC = "EPUB/toc.ncx"


def resolve(name, href):
    path, anchor = urldefrag(unquote(href))
    target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path)) if path else name
    return target, anchor


def title_for(doc):
    for level in ("h1", "h2"):
        heading = doc.find(f".//{HTML}{level}")
        if heading is not None:
            return " ".join("".join(heading.itertext()).split())
    raise ValueError("Missing document heading")


def split_notes(docs):
    """Move whole sections into adjacent spine items, leaving the introduction in place."""
    opf = docs[PACKAGE]
    moved = {}
    for path, root in list(docs.items()):
        group = root.find(f".//{HTML}section[@id='part-notes']")
        if group is None:
            continue
        before = opf.find(f".//{OPF}item[@href='{path.removeprefix('EPUB/')}']")
        cursor = opf.find(f".//{OPF}itemref[@idref='{before.get('id')}']")
        for note in group.findall(f"{HTML}section"):
            key = note.get("id", "")
            if not re.fullmatch("note-[a-m]", key):
                continue
            new_path = f"EPUB/text/{key}.xhtml"
            for node in note.iter():
                if node.get("id"):
                    moved[path, node.get("id")] = new_path
            group.remove(note)
            item = deepcopy(before)
            item.set("id", key)
            item.set("href", new_path.removeprefix("EPUB/"))
            before.addnext(item)
            before = item
            ref = ET.Element(OPF + "itemref", idref=key)
            cursor.addnext(ref)
            cursor = ref
            docs[new_path] = page = ET.Element(HTML + "html", root.attrib, nsmap=root.nsmap)
            page.append(deepcopy(root.find(HTML + "head")))
            ET.SubElement(page, HTML + "body").append(note)
        if len(set(moved.values())) != 13:
            raise ValueError("Expected thirteen technical notes")
        for name, tree in docs.items():
            for link in tree.iter():
                attr = "src" if link.tag == NCX + "content" else "href"
                href = link.get(attr, "")
                if not href or urlsplit(href).scheme:
                    continue
                target, anchor = resolve(path if name in moved.values() else name, href)
                dest = moved.get((target, anchor), target)
                if dest != target or (name in moved.values() and href.startswith("#")):
                    rel = posixpath.relpath(dest, posixpath.dirname(name)) if dest != name else ""
                    link.set(attr, rel + "#" + anchor)
        return


def prepare_documents(docs, edition):
    opf, ncx = docs[PACKAGE], docs[TOC]
    cover = opf.find(f".//{OPF}item[@properties='cover-image']")
    title = opf.find(".//{http://purl.org/dc/elements/1.1/}title")
    if edition == "illustrated-introduction":
        title.text = "The Structure of Relationships — Illustrated Introduction"
    ncx.find(f"{NCX}docTitle/{NCX}text").text = title.text
    depth = max(len(list(p.iterancestors(NCX + "navPoint"))) + 1 for p in ncx.iter(NCX + "navPoint"))
    for meta in ncx.iter(NCX + "meta"):
        if meta.get("name") == "dtb:depth":
            meta.set("content", str(depth))
        if meta.get("name") == "cover":
            meta.set("content", cover.get("id"))

    for name, root in docs.items():
        if not name.endswith(".xhtml"):
            continue
        head = root.find(HTML + "head")
        if name.endswith("cover.xhtml"):
            svg = root.find(f".//{SVG}svg")
            svg.set("role", "img")
            svg.set("aria-label", title.text + " by Diwank Tomer")
            head.find(HTML + "title").text = "Cover · " + title.text
        elif name.endswith("title_page.xhtml"):
            head.find(HTML + "title").text = title.text
        else:
            head.find(HTML + "title").text = title_for(root)
        # Keep figure and display helpers. Neither book uses Quarto callouts.
        if not any("callout" in node.get("class", "").split() for node in root.iter()):
            for style in head.findall(HTML + "style"):
                css = (style.text or "").strip()
                if not css or css.startswith(".callout {"):
                    head.remove(style)
        for aside in root.iter(HTML + "aside"):
            key = aside.get("id", "")
            if not re.fullmatch("fn[0-9]+", key) or aside.find(f".//{HTML}a[@role='doc-backlink']") is not None:
                continue
            link = ET.SubElement(aside.findall(HTML + "p")[-1], HTML + "a",
                                 {"href": "#fnref" + key[2:], "class": "footnote-back", "role": "doc-backlink"})
            link.text = " Return to text"
        item = opf.find(f".//{OPF}item[@href='{name.removeprefix('EPUB/')}']")
        props = set(item.get("properties", "").split()) - {"mathml"}
        if root.find(f".//{MATH}math") is not None:
            props.add("mathml")
        if props:
            item.set("properties", " ".join(sorted(props)))
        else:
            item.attrib.pop("properties", None)


def check_links(docs, contents):
    ids = {}
    for name, doc in docs.items():
        local = [node.get("id") for node in doc.iter() if node.get("id")]
        if len(set(local)) != len(local):
            raise ValueError(f"Duplicate id in {name}")
        ids[name] = set(local)
    for name, doc in docs.items():
        for node in doc.iter():
            for attr in ("href", "src", "{http://www.w3.org/1999/xlink}href"):
                link = node.get(attr)
                if not link or urlsplit(link).scheme:
                    continue
                path, anchor = resolve(name, link)
                if path not in contents or (anchor and anchor not in ids.get(path, set())):
                    raise ValueError(f"{name} refers to missing {link}")


def prepare(source, edition):
    with ZipFile(source) as book:
        contents = {name: book.read(name) for name in book.namelist() if not name.endswith("/")}
    parser = ET.XMLParser(resolve_entities=False, no_network=True)
    docs = {key: ET.fromstring(data, parser) for key, data in contents.items()
            if key.endswith((".xhtml", ".ncx", ".opf"))}
    split_notes(docs)
    prepare_documents(docs, edition)
    for key, tree in docs.items():
        contents[key] = ET.tostring(tree, encoding="utf-8", xml_declaration=True,
                                    doctype="<!DOCTYPE html>" if key.endswith(".xhtml") else None)
    check_links(docs, contents)
    with tempfile.TemporaryDirectory(dir=source.parent) as temp:
        # Lossless encoding only. Readers get the same pixels without redundant alpha planes.
        if shutil.which("oxipng"):
            assets = {name: Path(temp) / posixpath.basename(name)
                      for name in contents if name.startswith("EPUB/media/") and name.endswith(".png")}
            for name, file in assets.items():
                file.write_bytes(contents[name])
            if assets:
                subprocess.run(["oxipng", "-q", "-o", "1", "--strip", "safe", *assets.values()], check=True)
                contents.update({name: file.read_bytes() for name, file in assets.items()})
        output = Path(temp) / "book.epub"
        with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=9) as book:
            book.writestr("mimetype", contents.pop("mimetype"), compress_type=ZIP_STORED)
            for name, data in contents.items():
                book.writestr(name, data)
        output.replace(source)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("book", type=Path)
    cli.add_argument("edition", choices=["research-edition", "illustrated-introduction"])
    args = cli.parse_args()
    prepare(args.book, args.edition)
