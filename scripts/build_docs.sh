#!/usr/bin/env bash
# Weave the Catala modules into HTML audit documents in _target/doc/ (quoted policy text
# above each rule block). Clerk parses [[doc]] entries but does not build them yet, so this
# calls `catala html` directly. Requires pandoc and pygmentize.
#
# Override the catala command with CATALA, e.g. CATALA=catala when Catala is already on PATH.
set -euo pipefail

cd "$(dirname "$0")/.."
read -r -a catala <<<"${CATALA:-opam exec -- catala}"

mkdir -p _target/doc
for module in src/catala/*.catala_en.md; do
  name=$(basename "$module" .catala_en.md)
  # Line-length warnings are noise here; show the log only on failure.
  if ! log=$("${catala[@]}" html --wrap "$module" -o "_target/doc/$name.html" 2>&1); then
    echo "$log" >&2
    exit 1
  fi
done
echo "Audit documents written to _target/doc/"
