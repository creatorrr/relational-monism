# The Structure of Relationships — Illustrated Introduction

Diwank Tomer

## Read or edit the book

Open the original EPUB or PDF in `exports/imported/` to read this edition. `Review_Diff.patch` records the exact prose changes against the preceding edition, and `Revision_Notes.md` records the review decisions and verification. For comments, tracked changes, or editing an equation in Word, open `The_Structure_of_Relationships.docx`. The eight displays in the Word file are native Office equations.

The publication source is `manuscript.md`. It holds all five chapters, the foreword, art placements, worked boxes, figure captions and descriptions, the four-case table, nine scientific diagrams, and source notes. The build reads this file. Bring editorial changes made in Word back into the Markdown before rebuilding.

| To change | Edit |
| --- | --- |
| Prose, captions, table entries, source links | `manuscript.md` |
| Equations and their spoken descriptions | Edit the TeX between the double-dollar delimiters in `manuscript.md`. Match that TeX in `equations.json` and update the corresponding description. Entries follow reading order. |
| Scientific diagrams | Open the corresponding SVG in `book_art/` in a vector editor. Text, axes, bars, lines and shapes are editable. The neighboring PNGs are the reading copies. |
| Cover | Open `book_art/cover.svg` in a vector editor to edit the title, byline or placement of the painting. The SVG links to `plates/originals/cover.png`. |
| Interior paintings | Edit the full-resolution PNGs in `plates/originals/` in a raster editor. The reading copies are in `plates/print/`. The six captions and image descriptions live in `manuscript.md`. |
| Book typography and layout | `styles/reader.css` controls the EPUB. The Word styles are set in `tools/build_word.py`. |

The `equation_art/` directory holds SVG and high-resolution PNG exports of all eight formulas. Edit the TeX to change a formula. The ebook uses embedded equation images with a spoken alternative for each display, so the formulas work offline.

The revised Chapter 5 diagrams have editable SVG and publication PNG copies in `book_art/`. The companion `Readership_Lab.html` is a self-contained offline interactive exploration of four exact toy models. It is separate from the EPUB so readers that disable scripting can still read the entire book. See `Revision_Notes.md` for the editorial changes.

The seven original paintings share a palette of vermilion, cobalt, yellow, black and ivory. The brushwork is part of each raster image. The seven image prompts are in `plates/generation_prompts.json`.

| Placement | Painting |
| --- | --- |
| Cover | Untitled cover composition |
| Foreword | *Before the look* |
| Chapter 1, at the spring joint | *Under tension* |
| Chapter 2, after the gauge returns to zero | *After the pointer falls* |
| Chapter 3, before “Which way the band leans” | *From the other chair* |
| Chapter 4, before “An apple on the inside” | *A hair’s breadth* |
| Chapter 5, before “From your side of the table” | *The fleck* |

## Build from these files

Use the [shared mise task](../README.md#local-renders-and-versioned-releases) for PDF and EPUB. To run the individual tools, make Pandoc 3.x available as `pandoc` and enter this directory. `uv run --locked` uses the project environment from the repository root:

```sh
uv run --locked python tools/build_epub.py
uv run --locked python tools/build_word.py
```

Both build scripts write their output to `exports/`. Each accepts `--output` to write another filename. The EPUB build renders the equations and checks the reading order, links, figures and math against the source. To refresh the separately supplied equation artwork, run:

```sh
uv run --locked python tools/render_equations.py
```

If you change a diagram, obtain and install the fonts listed in `book_art/fonts/` (font licenses and names are retained; font binaries are not redistributed here) and use Inkscape 1.x to update its publication image. The font licenses are alongside the font files. To render just the comparison of the two spring assemblies, run:

```sh
uv run --locked python tools/render_art.py ch1_series_parallel
```

Use `uv run --locked python tools/render_art.py cover` to refresh the cover after editing its type or painting. Use `uv run --locked python tools/export_plates.py` after editing an interior painting. Omit the diagram name from `render_art.py` to refresh all diagrams and the cover. The existing publication images are sufficient for normal manuscript builds. To check the rebuilt EPUB in a phone and a tablet layout, run:

```sh
uv run --locked python tools/proof_epub.py
```

The check writes contact sheets and reflow reports to `exports/proofs/`. It checks the cover, interior paintings, equations and diagrams where they appear in the book, keeps each full caption with its illustration, and checks the final table at both widths.

For the paginated PDF export, install Chromium with `uv run --locked playwright install chromium`, build the EPUB, then run `uv run --locked python ../tools/build_pdf.py --edition illustrated-introduction`. The script accepts `--source`, `--output`, and `--chromium`.
