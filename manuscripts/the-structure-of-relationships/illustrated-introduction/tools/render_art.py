"""Export the editable diagram and cover SVGs with Inkscape."""
import argparse
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from PIL import Image

ART = Path(__file__).resolve().parents[1] / 'book_art'


def export(name):
    svg = ART / (name + '.svg')
    with TemporaryDirectory(dir=ART) as work:
        output = Path(work) / (name + '.png')
        width = 1200 if name == 'cover' else 1280
        run(['inkscape', str(svg), '--export-type=png', '--export-width='+str(width),
             '--export-filename='+str(output)], check=True)
        if name == 'cover':
            jpg = Path(work) / (name + '.jpg')
            with Image.open(output) as image:
                image.convert('RGB').save(jpg, quality=94, optimize=True, subsampling=0)
            jpg.replace(ART / jpg.name)
        else:
            output.replace(ART / output.name)


if __name__ == '__main__':
    names = sorted(file.stem for file in ART.glob('*.svg'))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('names', nargs='*', help='SVG basenames, for example ch1_series_parallel. Defaults to all illustrations and the cover.')
    args = parser.parse_args()
    for name in args.names or names:
        if name not in names:
            parser.error('No matching source SVG: ' + name)
        export(name)
