# The Structure of Relationships

| Edition | Scope | Editable source |
| --- | --- | --- |
| Research Edition | The full 34-chapter manuscript with explainers, technical notes, and bibliography | [Quarto manuscript](research-edition/manuscript.qmd), [editorial guide](research-edition/editorial_updates/Editorial_Guide.md) |
| Illustrated Introduction | The five-chapter introduction with paintings, diagrams, and worked examples | [Quarto manuscript](illustrated-introduction/manuscript.qmd), [asset and build guide](illustrated-introduction/README.md) |

Edit the chapter files included by each edition’s `manuscript.qmd`. The accepted pre-migration sources and tools are in [commit `dd61278`](https://github.com/creatorrr/relational-monism/tree/dd61278/manuscripts/the-structure-of-relationships). Both editions have an `exports/imported/` folder with the original PDF and EPUB, copied byte for byte under the new filenames. New builds write to `exports/`. The imported copies retain their original edition titles internally.

The [v1.3.1 revision record](research-edition/editorial_updates/Revision_v1.3.1.md) follows a card from the printer to the glazier, gives the visitor a stronger replacement test and collects the mathematical checks for both drafts.

The [v1.3.0 revision record](research-edition/editorial_updates/Revision_v1.3.0.md) follows one question through both editions. What can a comparison tell us about the two things compared?

The [v1.2.1 revision record](research-edition/editorial_updates/Revision_v1.2.1.md) covers the wager, the two versions of the replacement test and the production corrections. The [v1.2.0 revision record](research-edition/editorial_updates/Revision_v1.2.0.md) summarizes changes to both editions. See the [agreed scope](research-edition/editorial_updates/Scope_v1.2.0.md) and the [numerical source record](research-edition/research_sources/README.md) for the claims and their evidence.

## Import provenance

These were the latest source and rendered exports for each variant by modification time in iCloud Drive Downloads. Times are Pacific.

| Edition | Source ZIP | PDF and EPUB |
| --- | --- | --- |
| Research Edition | `The_Structure_of_Relationships_Reading_Editable_Frozen.zip` (December 11, 2026, 12:29:35) | `The_Structure_of_Relationships_Reading_Frozen.pdf` and `.epub` (12:29:51 and 12:29:44) |
| Illustrated Introduction | `The_Structure_of_Relationships_Art_Editable_Review_Revised.zip` (December 10, 2026, 16:23:27) | `The_Structure_of_Relationships_Art_Edition_Revised.pdf` and `.epub` (16:22:46 and 16:22:59) |

The imported EPUBs match the bundled copies. The Illustrated Introduction uses the standalone revised PDF export from Downloads. The editable Word snapshot is available in the pre-migration commit.

## Local renders and versioned releases

Install Liberation Serif, Liberation Sans and `rsvg-convert`. On macOS they are available via Homebrew (`brew install --cask font-liberation` and `brew install librsvg`), and on Ubuntu via `fonts-liberation` and `librsvg2-bin`. On Nix, use `liberation_ttf` and `librsvg` in your environment. Then run from the repository root:

```sh
mise install
mise exec -- quarto install tinytex
mise run manuscript:render
```

Local runs write four preview files to `exports/` in this manuscript directory. The task accepts `MANUSCRIPT_VERSION` and `MANUSCRIPT_OUTPUT_DIR` to set the filename suffix and output directory.

The render task runs `tools/prepare_epub.py` through `uv` with a pinned version of `lxml`. It splits the Research Edition’s technical notes into individual reading units, updates navigation in both books and checks internal links. If `oxipng` is installed, the task also compresses the PNGs losslessly. Rendering an EPUB in Quarto alone skips this step.

The [Manuscript release workflow](../../.github/workflows/manuscript-release.yml) uses the same mise task to render a PDF and EPUB for the Research Edition and Illustrated Introduction. Run it manually from GitHub Actions to get a preview artifact named `manuscript-renders`.

To publish a reviewed version, tag its source commit and push the tag. For example, for version 1.0.0, replace `COMMIT_SHA` with the reviewed commit:

```sh
git tag -a manuscript-the-structure-of-relationships-v1.0.0 COMMIT_SHA -m "The Structure of Relationships v1.0.0"
git push origin refs/tags/manuscript-the-structure-of-relationships-v1.0.0
```

A successful tag build publishes one GitHub Release with all four versioned files and generated release notes. Each changed edition needs a new version tag so readers can still find the files they cited. Add editorial changes, rights information, and known limitations to the release notes. Quarto typesets the PDFs directly from the same chapter files used for the EPUBs. The original page dimensions are preserved, and pagination may differ.
