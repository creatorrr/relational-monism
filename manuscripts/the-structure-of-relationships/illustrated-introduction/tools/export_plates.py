"""Create lightweight publication JPEGs from the full-resolution chapter paintings."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sources = ROOT / 'plates' / 'originals'
target = ROOT / 'plates' / 'print'

if __name__ == '__main__':
    target.mkdir(exist_ok=True)
    for name in ('foreword', 'chapter1', 'chapter2', 'chapter3', 'chapter4', 'chapter5'):
        with Image.open(sources / (name + '.png')) as image:
            image.convert('RGB').save(target / (name + '.jpg'), quality=88, optimize=True, subsampling=0)
