# Research Edition source

All 34 chapters, the part introductions, technical notes, glossary, and bibliography are editable as XHTML in `content/EPUB/text/`. The [table of contents](content/EPUB/nav.xhtml) links directly to them. Open a chapter in a browser to read it or a text editor to revise it. Its figures, math and cross-references are part of this source.

The styles are in `content/EPUB/styles/`. The package manifest and spine are in `content/EPUB/content.opf`.

To build a fresh EPUB, run the following command from this directory. The build uses Python’s standard library.

```sh
python3 build_epub.py
```

The script writes to `../exports/the-structure-of-relationships-research-edition.epub` by default. You can pass another output path. The imported PDF and EPUB are in `../exports/imported/`. Update the package metadata for subsequent editions.

Use the [shared mise task](../../README.md#local-renders-and-versioned-releases) for both formats. To print this edition alone after building its EPUB, run `mise exec -- uv run --locked python ../../tools/build_pdf.py --edition research-edition` from this directory after installing Chromium.

## Where to find the revised passages

| Question | In the manuscript |
|---|---|
| How do readers compose, and when do transforms follow? | [Chapter 28: two boxes](content/EPUB/text/ch036.xhtml#coupled-reading-chains), [transforms](content/EPUB/text/ch036.xhtml#transforms-of-readings), [Note H](content/EPUB/text/ch053.xhtml#composing-with-context) |
| What do nested extents share, and how does a reader read itself? | [Three outlines](content/EPUB/text/ch041.xhtml#three-outlines), [successive encounters](content/EPUB/text/ch042.xhtml#reading-ones-own-reading), [Note J](content/EPUB/text/ch055.xhtml#nested-readership) |
| Can a second flash tell us which light came first? | [The counter in Chapter 24](content/EPUB/text/ch031.xhtml#two-flashes-one-counter) and [the odds from the two molecules in Note J](content/EPUB/text/ch055.xhtml#flash-counts) |
| Could we predict which of two people can distinguish a tilted bar? | [Mary and her visitor in Chapter 31](content/EPUB/text/ch040.xhtml#bar-for-two-observers) and [the calibration in Note J](content/EPUB/text/ch055.xhtml#spectral-bar) |
| How far does a joint reading take us toward the depth someone sees? | [The two dot patterns in Chapter 32](content/EPUB/text/ch041.xhtml#two-eyes-and-depth) |
| Which comparisons could each person still make when the patches disappeared? | [The proposed trial in Chapter 33](content/EPUB/text/ch042.xhtml#question-after-the-patches) and [the exact predictions in Note J](content/EPUB/text/ch055.xhtml#patch-records) |
| What does the book define, and what does it propose? | [The definition of organization, physical identity and the three proposals](content/EPUB/text/ch003.xhtml#definition-and-three-proposals) |
| How far does a comparison of two jigs take us toward explaining the character of either one? | [Four marked tips and a fixture in Chapter 30](content/EPUB/text/ch039.xhtml#four-tip-jig) and [why six distances and handedness settle the fit in Note K](content/EPUB/text/ch056.xhtml#jig-fit-proof) |
| What changes when the technician reports fewer readings? | [Five fair coins at the gauge](content/EPUB/text/ch037.xhtml#spring-five-coins) |
| What can one reading warrant before we choose prior odds? | [The spring and the workshop door](content/EPUB/text/ch037.xhtml#door-warrant) and [the lower bound on the odds multiplier](content/EPUB/text/ch053.xhtml#prior-free-reading) |
| Why sign the entry at one bench and inspect at the other? | [The two work orders](content/EPUB/text/ch037.xhtml#signing-at-two-benches) and [the inspection threshold](content/EPUB/text/ch053.xhtml#inspection-threshold) |
| Which question can a second toss settle? | [Two tosses of the same coin](content/EPUB/text/ch053.xhtml#same-coin-twice) |
| When can a single reading settle a claim? | [The mark on the card](content/EPUB/text/ch035.xhtml#single-mark) and [the histories that could have left it](content/EPUB/text/ch058.xhtml#grounded-reading-histories) |
| How much does a second gauge add? | [Two displays on the spring housing](content/EPUB/text/ch037.xhtml#two-gauge-displays) and [the error calculation](content/EPUB/text/ch053.xhtml#graded-record-tests) |
| Which uncertainties about a gauge matter to a particular claim? | [The lamp that can miss a connection](content/EPUB/text/ch037.xhtml#one-sided-gauge) and [the alternatives that could defeat a conclusion](content/EPUB/text/ch058.xhtml#claim-defeating-histories) |
| How can we tell which wire supplied a reading? | [Reading the selector latch](content/EPUB/text/ch037.xhtml#spring-latch-odds) and [challenging the second sensor](content/EPUB/text/ch053.xhtml#challenging-the-wiring) |
| What can a whole cabinet of gauges miss? | [The common switch](content/EPUB/text/ch037.xhtml#shared-gauge-setting) and [the calculation from pairwise agreements](content/EPUB/text/ch053.xhtml#gauge-agreement-network) |
| What can a reader recover by the deadline? | [The parity reader and its processing budget](content/EPUB/text/ch057.xhtml#budgeted-decoders) |
| What decides which spin reads the other? | [Two spins under a reversible coupling](content/EPUB/text/ch055.xhtml#reciprocal-spin-reading) |
| Which end of a strip came through the recorder first? | [The two pens in Chapter 32](content/EPUB/text/ch041.xhtml#two-switch-traces), [the symmetry and the 81-to-1 calculation](content/EPUB/text/ch055.xhtml#switch-trace-odds), and [the finite reservoir](content/EPUB/text/ch055.xhtml#switch-trace-reservoir) |
| What can survive if a record is cleared? | [The gate that writes and unwrites a bit](content/EPUB/text/ch051.xhtml#reversible-register) |
| When do matching descriptions or pooled records establish sameness of form? | [What the spring description preserves](content/EPUB/text/ch056.xhtml#adequate-physical-forms), [matching extents](content/EPUB/text/ch056.xhtml#matching-extents) and [using two records together](content/EPUB/text/ch056.xhtml#recovering-two-records) |

The [earlier editorial passages in Markdown](../editorial_updates/Quality_and_History.md) document previous revisions. The XHTML contains the complete current text.
