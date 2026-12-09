#!/usr/bin/env bash
# Build the Catala engine and vendor the generated Python into src/sewp_compliance/_engine/.
#
# Layout observed with Catala 1.2 nightly (research R3):
#   - `clerk build sewp_engine` writes only the five target modules and catala_runtime.py to
#     _target/sewp_engine/python/.
#   - The Catala stdlib modules they import (Stdlib_en, Date_en, ...) and dates.py, which
#     catala_runtime.py imports at top level, are under _build/libcatala/python/.
# The script copies the target, then pulls in every imported module transitively.
#
# Override the clerk command with CLERK, e.g. CLERK=clerk when Catala is already on PATH.
set -euo pipefail

cd "$(dirname "$0")/.."
read -r -a clerk <<<"${CLERK:-opam exec -- clerk}"

"${clerk[@]}" build sewp_engine

target=_target/sewp_engine/python
engine=src/sewp_compliance/_engine

[[ -d "$target" ]] || { echo "error: $target not found after clerk build" >&2; exit 1; }

libcatala=_build/libcatala/python
rm -rf "$engine"
mkdir -p "$engine"
cp "$target"/*.py "$engine"/
touch "$engine/__init__.py"

imports() {
  grep -ho -e '^from \. import [A-Za-z_0-9]*' -e '^import dates$' "$engine"/*.py |
    awk '{print $NF}' | sort -u
}

# Copy imported modules from libcatala until the import closure is complete.
while :; do
  added=0
  while read -r mod; do
    [[ -f "$engine/$mod.py" ]] && continue
    [[ -f "$libcatala/$mod.py" ]] || { echo "error: $mod.py not found in $libcatala" >&2; exit 1; }
    cp "$libcatala/$mod.py" "$engine/"
    added=1
  done < <(imports)
  [[ $added -eq 1 ]] || break
done

echo "Engine vendored into $engine ($(ls "$engine" | wc -l) files)"
