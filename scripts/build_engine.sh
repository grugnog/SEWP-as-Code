#!/usr/bin/env bash
# Build the Catala engine and vendor the generated Python into src/sewp_compliance/_engine/.
#
# Output layout differs by Catala version (research R3):
#   - 1.3.2: target modules in _target/python/sewp_engine/; Catala stdlib modules and
#     catala_runtime.py in _target/python/libcatala/.
#   - 1.2 nightly: target modules and catala_runtime.py in _target/sewp_engine/python/.
#   - Both: stdlib modules, catala_runtime.py, and dates.py (imported at top level by
#     catala_runtime.py) under _build/libcatala/python/.
# The script copies the target modules, then pulls in every imported module transitively.
#
# Override the clerk command with CLERK, e.g. CLERK=clerk when Catala is already on PATH.
set -euo pipefail

cd "$(dirname "$0")/.."
read -r -a clerk <<<"${CLERK:-opam exec -- clerk}"

"${clerk[@]}" build sewp_engine

engine=src/sewp_compliance/_engine
target=
for dir in _target/python/sewp_engine _target/sewp_engine/python; do
  [[ -d "$dir" ]] && { target=$dir; break; }
done
[[ -n "$target" ]] || { echo "error: no Python target directory found after clerk build" >&2; exit 1; }

search=(_target/python/libcatala _build/libcatala/python)
rm -rf "$engine"
mkdir -p "$engine"
cp "$target"/*.py "$engine"/
# Replace clerk's generated __init__.py (it lists __all__); load_engine imports modules directly.
: >"$engine/__init__.py"

imports() {
  grep -ho -e '^from \. import [A-Za-z_0-9]*' -e '^from catala_runtime import' \
    -e '^import dates$' "$engine"/*.py | sed 's/ import$//' |
    awk '{print $NF}' | sort -u
}

# Copy imported modules from the runtime directories until the import closure is complete.
while :; do
  added=0
  while read -r mod; do
    [[ -f "$engine/$mod.py" ]] && continue
    src=
    for dir in "${search[@]}"; do
      [[ -f "$dir/$mod.py" ]] && { src=$dir/$mod.py; break; }
    done
    [[ -n "$src" ]] || { echo "error: $mod.py not found in ${search[*]}" >&2; exit 1; }
    cp "$src" "$engine/"
    added=1
  done < <(imports)
  [[ $added -eq 1 ]] || break
done

echo "Engine vendored into $engine ($(ls "$engine" | wc -l) files)"
