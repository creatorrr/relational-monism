# The Structure of Relationships

| Edition | Scope | Editable source |
| --- | --- | --- |
| Research Edition | The full 34-chapter manuscript with explainers, technical notes, and bibliography | [XHTML and build guide](research-edition/current_edition_source/README.md), [editorial guide](research-edition/editorial_updates/Editorial_Guide.md) |
| Illustrated Introduction | The five-chapter introduction with paintings, diagrams, and worked examples | [Markdown manuscript](illustrated-introduction/manuscript.md), [asset and build guide](illustrated-introduction/README.md) |

Each edition uses the source format from its latest export. The earlier Markdown draft in the Research Edition archive is superseded by the current XHTML. Both editions have an `exports/imported/` folder with the original PDF and EPUB, copied byte for byte under the new filenames. New builds write to `exports/`. The imported copies retain their original edition titles internally.

## Import provenance

These were the latest source and rendered exports for each variant by modification time in iCloud Drive Downloads. Times are Pacific.

| Edition | Source ZIP | PDF and EPUB |
| --- | --- | --- |
| Research Edition | `The_Structure_of_Relationships_Reading_Editable_Frozen.zip` (December 11, 2026, 12:29:35) | `The_Structure_of_Relationships_Reading_Frozen.pdf` and `.epub` (12:29:51 and 12:29:44) |
| Illustrated Introduction | `The_Structure_of_Relationships_Art_Editable_Review_Revised.zip` (December 10, 2026, 16:23:27) | `The_Structure_of_Relationships_Art_Edition_Revised.pdf` and `.epub` (16:22:46 and 16:22:59) |

The imported EPUBs match the bundled copies. The Illustrated Introduction uses the standalone revised PDF export from Downloads. The editable Word file in its source ZIP is retained for reviewing and editing.

## Local renders and versioned releases

From the repository root, install the pinned Quarto, Python, and uv versions with mise. uv uses the repository lockfile for the Python dependencies, and Playwright installs the matching Chromium build.

```sh
mise install
mise exec -- uv run --locked playwright install chromium
mise run manuscript:render
```

Local runs write four preview files to `exports/` in this manuscript directory. The task accepts `MANUSCRIPT_VERSION` and `MANUSCRIPT_OUTPUT_DIR` to set the filename suffix and output directory. On Ubuntu, add `--with-deps` to the Chromium installation command to install its system libraries. To use a host-provided Chromium, such as one installed by Nix, set `MANUSCRIPT_CHROMIUM` to its executable path.

The [Manuscript release workflow](../../.github/workflows/manuscript-release.yml) uses the same mise task to render a PDF and EPUB for the Research Edition and Illustrated Introduction. Run it manually from GitHub Actions to get a preview artifact named `manuscript-renders`.

To publish a reviewed version, tag its source commit and push the tag. For example, for version 1.0.0, replace `COMMIT_SHA` with the reviewed commit:

```sh
git tag -a manuscript-the-structure-of-relationships-v1.0.0 COMMIT_SHA -m "The Structure of Relationships v1.0.0"
git push origin refs/tags/manuscript-the-structure-of-relationships-v1.0.0
```

A successful tag build publishes one GitHub Release with all four versioned files and generated release notes. Each changed edition needs a new version tag so readers can still find the files they cited. Add editorial changes, rights information, and known limitations to the release notes. The PDFs are freshly typeset from the generated EPUBs, so pagination can differ from the imported PDFs.
