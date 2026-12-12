#!/usr/bin/env bash
set -euo pipefail

book=manuscripts/the-structure-of-relationships
version="${MANUSCRIPT_VERSION:-preview}"
output="${MANUSCRIPT_OUTPUT_DIR:-$book/exports}"

pandoc_bin="$(mktemp -d)"
trap 'rm -r -- "$pandoc_bin"' EXIT
printf '#!/usr/bin/env bash\nexec quarto pandoc "$@"\n' > "$pandoc_bin/pandoc"
chmod +x "$pandoc_bin/pandoc"
export PATH="$pandoc_bin:$PATH"

research="$output/the-structure-of-relationships-research-edition-$version"
illustrated="$output/the-structure-of-relationships-illustrated-introduction-$version"
python=(uv run --locked python)
"${python[@]}" "$book/research-edition/current_edition_source/build_epub.py" "$research.epub"
"${python[@]}" "$book/illustrated-introduction/tools/build_epub.py" --output "$illustrated.epub"
"${python[@]}" "$book/tools/build_pdf.py" --edition research-edition --source "$research.epub" --output "$research.pdf"
"${python[@]}" "$book/tools/build_pdf.py" --edition illustrated-introduction --source "$illustrated.epub" --output "$illustrated.pdf"
