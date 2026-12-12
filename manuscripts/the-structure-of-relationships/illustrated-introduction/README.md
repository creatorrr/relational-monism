# The Structure of Relationships — Illustrated Introduction

Diwank Tomer

## Read or edit the book

Open the original EPUB or PDF in `exports/imported/` to read this edition. `Review_Diff.patch` records the exact prose changes against the preceding edition, and `Revision_Notes.md` records the review decisions and verification. The original Word copy is available from the pre-migration commit linked in the [book README](../README.md).

The publication source is the chapter files included by [`manuscript.qmd`](manuscript.qmd). It holds all five chapters, the foreword, art placements, worked boxes, figure captions and descriptions, the four-case table, nine scientific diagrams, and source notes. The build reads this file.

| To change | Edit |
| --- | --- |
| Prose, captions, table entries, source links | `chapters/` |
| Equations and their spoken descriptions | Edit the TeX between the double-dollar delimiters and its description in the enclosing equation block. |
| Scientific diagrams | Open the corresponding SVG in `book_art/` in a vector editor. Text, axes, bars, lines and shapes are editable. The neighboring PNGs are the reading copies. |
| Cover | Open `book_art/cover.svg` in a vector editor to edit the title, byline or placement of the painting. The SVG links to `plates/originals/cover.png`. |
| Interior paintings | Edit the full-resolution PNGs in `plates/originals/` in a raster editor. The reading copies are in `plates/print/`. The six captions and image descriptions live in `chapters/`. |
| Book typography and layout | `styles/reader.css` controls the EPUB. The PDF settings are in `_quarto.yml` and `../typesetting/`. |

Quarto renders the formulas from editable TeX and embeds MathML in the EPUB for offline reading.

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

## Build and maintain artwork

Use the [shared mise task](../README.md#local-renders-and-versioned-releases) to build the PDF and EPUB. Edit the TeX and equation descriptions in the chapter files.

From this directory, with Inkscape on your path, export editable diagrams and the cover. Omit the diagram name to export all SVGs. Use the plate exporter after editing the original paintings.

```sh
uv run --locked python tools/render_art.py ch1_series_parallel
uv run --locked python tools/export_plates.py
```
