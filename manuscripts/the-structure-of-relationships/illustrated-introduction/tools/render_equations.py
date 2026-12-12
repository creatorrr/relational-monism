"""Render the manuscript's editable display math. No external TeX installation is needed."""
import argparse
from dataclasses import dataclass
import json
from math import ceil
from pathlib import Path
import re

import matplotlib
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import MathTextParser

ROOT = Path(__file__).resolve().parents[1]
FONT_SIZE = 20
DPI = 288
DISPLAY = re.compile(
    r"^(?P<prefix>(?:>[ ]?)*)\$\$[ \t]*\n"
    r"(?P=prefix)(?P<tex>[^\n]+)\n"
    r"(?P=prefix)\$\$[ \t]*$",
    re.MULTILINE,
)


@dataclass(frozen=True)
class Equation:
    tex: str
    alt: str
    png: Path
    width_em: float


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_equations(source, manuscript):
    rows = json.loads(source.read_text(encoding="utf-8"))
    require(isinstance(rows, list) and rows, "equations.json must contain a nonempty ordered list.")
    matches = list(DISPLAY.finditer(manuscript))
    require(manuscript.count("$$") == 2 * len(matches), "Use one TeX line between separate $$ delimiter lines for each display.")
    require(len(rows) == len(matches), "The number of display equations differs between manuscript.md and equations.json.")
    for index, (row, match) in enumerate(zip(rows, matches), 1):
        require(isinstance(row, dict) and isinstance(row.get("alt"), str) and row["alt"].strip(), f"Equation {index} needs a spoken alternative.")
        require(match["tex"].strip() == row.get("tex"), f"Equation {index} differs between the manuscript and equations.json.")
    return rows


def render_equations(source, manuscript, destination, vector=True):
    rows = read_equations(source, manuscript)
    destination.mkdir(parents=True, exist_ok=True)
    parser = MathTextParser("path")
    font = FontProperties(family="STIXGeneral", size=FONT_SIZE, math_fontfamily="stix")
    results = []
    settings = {"mathtext.fontset": "stix", "svg.fonttype": "path", "svg.hashsalt": "structure-of-relationships"}
    with matplotlib.rc_context(settings):
        for number, row in enumerate(rows, 1):
            math = "$" + row["tex"] + "$"
            metrics = parser.parse(math, dpi=72, prop=font)
            pad = 3
            width, height = ceil(metrics.width + 2 * pad), ceil(metrics.height + 2 * pad)
            figure = Figure(figsize=(width / 72, height / 72), dpi=DPI, facecolor="white")
            FigureCanvasAgg(figure)
            figure.text(pad / width, (pad + metrics.depth) / height, math, fontproperties=font,
                        va="baseline", color="#172b32")
            stem = f"equation-{number:02d}"
            png = destination / (stem + ".png")
            figure.savefig(png, dpi=DPI, facecolor="white", metadata={"Description": row["tex"]})
            if vector:
                figure.savefig(destination / (stem + ".svg"), facecolor="white", metadata={
                    "Title": row["alt"], "Description": row["tex"], "Date": None,
                })
            # Typeset equations at about 1.12 times the reader's chosen body text size.
            results.append(Equation(row["tex"], row["alt"], png, 1.12 * width / FONT_SIZE))
            figure.clear()
    return results


def substitute(manuscript, equations):
    index = iter(enumerate(equations, 1))
    def replace(match):
        number, equation = next(index)
        return f"{match['prefix']}![Displayed equation {number}](equation_art/{equation.png.name})"
    return DISPLAY.sub(replace, manuscript)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "equation_art")
    options = parser.parse_args()
    manuscript = (ROOT / "manuscript.md").read_text(encoding="utf-8")
    equations = render_equations(ROOT / "equations.json", manuscript, options.output)
    print(f"Rendered {len(equations)} equations as SVG and PNG in {options.output}")
