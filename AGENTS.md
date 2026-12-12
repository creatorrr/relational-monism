# Working on Relational Monism

- Edit full works in `manuscripts/` and `papers/`. Keep their short, independently readable overviews in `docs/`.
- Preserve the author's voice, terminology, and level of certainty. Distinguish definitions, conjectures, arguments, and established results. Flag a substantive change to a claim or proof for review.
- Verify new citations and bibliographic details against their sources. Flag missing evidence and citation details for review.
- Treat all pushed drafts as public. Add an overview to the website render list and catalog only when asked to publish it. Check version permissions and keep paper and figure rights notices intact when editing.
- Run `quarto render docs` after site changes. For full-work edits affecting formatting, citations, or figures, render the affected `.qmd` with `quarto render <file>.qmd --to pdf`. Leave generated output out of commits.
