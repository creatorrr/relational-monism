# Publishing

## Select an overview for the website

Add the overview to `project.render` in [the Quarto configuration](../docs/_quarto.yml) and link to it from the corresponding [manuscript catalog](../docs/manuscripts/index.md) or [paper catalog](../docs/papers/index.md). Keep the catalog link relative so it works on GitHub and the website. Run `quarto render docs` and check the catalog link and the overview.

Pull requests build the site for review. Updates to `main` deploy once the repository's Pages source is set to **GitHub Actions** under **Settings → Pages**. The workflow can also be run manually from `main`.

## Share an edition

For *The Structure of Relationships*, use the [automated release workflow](../manuscripts/the-structure-of-relationships/README.md#local-renders-and-versioned-releases) to build PDFs and EPUBs for both editions from one source tag.

1. Identify the reviewed source commit and render the PDF from that commit. Check the title, authors, chapter order, references, and rights notice.
2. Before sharing a previously published paper, check that the publishing agreement allows the version, posting location, timing, and license. Confirm coauthor permissions and keep paper and figure rights notices intact. Credit third-party material under its own terms. Link to the version of record if you cannot share the PDF.
3. Draft a release with a tag targeting the reviewed commit. Use `manuscript-<slug>-v1.0.0` or `paper-<slug>-v1.0.0` for a first edition. With the GitHub CLI, run `gh release create TAG --target COMMIT_SHA --draft --title "Work title, first edition"`. [GitHub CLI reference](https://cli.github.com/manual/gh_release_create).
4. Write release notes for readers. Identify the version and license, and summarize new or revised chapters, substantive corrections, and any known limitations. Attach the approved PDF to the draft and publish the release when ready.
5. Link the companion overview to the versioned release. For a revised edition, use a new tag so readers can still find the version they cited. [GitHub release documentation](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository).
