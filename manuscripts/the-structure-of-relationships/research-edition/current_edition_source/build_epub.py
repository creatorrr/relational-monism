"""Rebuild this source edition using the Python standard library."""
from pathlib import Path
import sys
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED

root = Path(__file__).resolve().parent
content = root / "content"
target = (
    Path(sys.argv[1]).resolve()
    if len(sys.argv) > 1
    else root.parent / "exports" / "the-structure-of-relationships-research-edition.epub"
)
if not (content / "META-INF/container.xml").is_file():
    raise SystemExit("The content folder must be alongside this script.")
if content in target.parents:
    raise SystemExit("Write the EPUB outside the content folder.")
target.parent.mkdir(parents=True, exist_ok=True)
with ZipFile(target, "w", compression=ZIP_DEFLATED) as book:
    book.write(content / "mimetype", "mimetype", compress_type=ZIP_STORED)
    for file in sorted(content.rglob("*")):
        if file.is_file() and file != content / "mimetype":
            book.write(file, file.relative_to(content).as_posix())
print(target)
