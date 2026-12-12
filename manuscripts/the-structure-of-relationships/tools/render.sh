#!/usr/bin/env bash
set -euo pipefail

book=manuscripts/the-structure-of-relationships
version="${MANUSCRIPT_VERSION:-preview}"
output="${MANUSCRIPT_OUTPUT_DIR:-$book/exports}"

editions=(research-edition illustrated-introduction)
for edition in "${editions[@]}"; do
    quarto render "$book/$edition"
done

mkdir -p "$output"
for edition in "${editions[@]}"; do
    for format in pdf epub; do
        source="$book/$edition/_output/manuscript.$format"
        test -s "$source"
        cp "$source" "$output/the-structure-of-relationships-$edition-$version.$format"
    done
done
