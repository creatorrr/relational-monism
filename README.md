# Relational Monism

Studying the structure of relationships between physical systems as a novel ontological framework.

[The Structure of Relationships · v1.2.1](docs/manuscripts/the-structure-of-relationships.md) · [Download both editions](https://github.com/creatorrr/relational-monism/releases/tag/manuscript-the-structure-of-relationships-v1.2.1)

## Writing

- [Manuscript catalog](docs/manuscripts/index.md) and [paper catalog](docs/papers/index.md)
- [Manuscript template](templates/manuscript/), [paper template](templates/paper.qmd), and [overview template](templates/overview.md)
- [Research and editorial notes](notes/)
- [Experiment catalog](experiments/)
- [Proof and derivation catalog](proofs/)

See the [writing guide](guides/writing.md) to start a work, add a chapter, or write its companion overview.

Run `mise install` from the repository root to install the pinned tools, including [Quarto 1.11.9](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.11.9). The commands below assume mise is active in your shell. For LaTeX PDF export, install TinyTeX once with `quarto install tinytex`, or use an existing TeX installation.

```sh
quarto preview docs
quarto render docs
quarto render papers/<slug>/paper.qmd --to pdf
quarto render manuscripts/<slug>/manuscript.qmd --to pdf
```

Run these commands from the repository root, substituting the work's slug. PDFs are generated beside their sources. For agent-assisted editing, launch `codex` or `claude` from the repository root. Both tools use the guidance in [AGENTS.md](AGENTS.md).

The [project skills](.agents/README.md) are included in the checkout for both tools.

## Publishing

Files pushed to GitHub, including drafts and files on branches, are public. See the [publishing guide](guides/publishing.md) to select overviews for the website or share a PDF as a tagged edition.

## License

Original manuscripts, companion overviews, and project documentation are licensed under [CC BY-SA 4.0](LICENSE) unless a more specific notice applies. This includes public drafts in those categories. Each paper and its PDF carry their own rights notice, and its overview reports that notice separately from the overview's license. The paper template reserves rights until the authors choose a license. The written-content license excludes repository automation and material credited under separate terms.
