# Writing and editing

## Start a work

- For a manuscript, copy the entire [manuscript template directory](../templates/manuscript/) to `manuscripts/<slug>/`. Write one `.qmd` file per chapter under `chapters/`, with an underscore at the start of each filename. Add a `{{< include chapters/_chapter-name.qmd >}}` line to `manuscript.qmd` for each chapter, in reading order.
- Keep the manuscript title, authors, rights notice, and bibliography settings in `manuscript.qmd`. Chapter files start with headings. Quarto resolves their relative figure and file paths from the directory containing `manuscript.qmd`. [Quarto includes](https://quarto.org/docs/authoring/includes.html).
- For a paper, copy the [paper template](../templates/paper.qmd) to `papers/<slug>/paper.qmd`. Keep each work's bibliography and figures in its own directory. To use a BibTeX file named `references.bib`, add `bibliography: references.bib` to the work's front matter and cite a key with `[@key]`.
- Copy the [overview template](../templates/overview.md) to `docs/manuscripts/<slug>.md` or `docs/papers/<slug>.md`. Summarize the work and say whether it is a draft, preprint, or published version. Use a GitHub URL for links to source files outside `docs/`. Link to an approved PDF or the version of record when available.

## Edit and verify

- Preserve the author's voice, terminology, and level of certainty. Distinguish definitions, conjectures, arguments, and established results. Flag substantive changes to claims or proofs for review.
- Verify new citations and bibliographic details against their sources. Flag missing evidence and citation details for review.
- Run `quarto render docs` after site changes. For edits to formatting, citations, figures, or chapter order, render the full work using the [README commands](../README.md#writing). Leave generated PDFs out of commits.
