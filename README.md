# Relational Monism

Studying the structure of relationships between physical systems as a novel ontological framework.

## Writing

- [Manuscript catalog](docs/manuscripts/index.md) and [paper catalog](docs/papers/index.md)
- [Manuscript template](templates/manuscript.qmd), [paper template](templates/paper.qmd), and [overview template](templates/overview.md)

Copy a full-work template to `manuscripts/<slug>/manuscript.qmd` or `papers/<slug>/paper.qmd`. Keep its bibliography and figures beside the source and use relative paths. Copy the overview template to `docs/manuscripts/<slug>.md` or `docs/papers/<slug>.md`. Write a short summary and link to the source, an approved PDF, or the version of record as appropriate. Use a GitHub URL when linking from an overview to a file outside `docs/`, so the link works on the website too.

Install [Quarto 1.11.9](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.11.9). For LaTeX PDF export, install TinyTeX once with `quarto install tinytex`, or use an existing TeX installation.

```sh
quarto preview docs
quarto render docs
quarto render papers/<slug>/paper.qmd --to pdf
quarto render manuscripts/<slug>/manuscript.qmd --to pdf
```

Run these commands from the repository root, substituting the work's slug. PDFs are generated beside their sources. For agent-assisted editing, launch `codex` or `claude` from the repository root. Both tools use the guidance in [AGENTS.md](AGENTS.md).

## Publishing

Files pushed to GitHub, including drafts and files on branches, are public. The website includes overviews explicitly listed under `project.render` in [the Quarto configuration](docs/_quarto.yml). To publish an overview, add it there and link to it from the corresponding catalog. Keep the catalog link relative so it works on GitHub and the website.

Pull requests build the site for review. Updates to `main` deploy it once the repository's Pages source is set to **GitHub Actions** under **Settings → Pages**. The deployment workflow can also be run manually from `main`.

## License

Original manuscripts, companion overviews, and project documentation are licensed under [CC BY-SA 4.0](LICENSE) unless a more specific notice applies. This includes public drafts in those categories. Each paper and its PDF carry their own rights notice, and its overview reports that notice separately from the overview's license. The paper template reserves rights until the authors choose a license. The written-content license excludes repository automation and material credited under separate terms.

Before sharing a previously published paper, check the publishing agreement for the version, posting location, timing, and license it permits. Confirm coauthor permissions and mark third-party material with its own credit and terms. Use the version-of-record link when you cannot share a copy.
