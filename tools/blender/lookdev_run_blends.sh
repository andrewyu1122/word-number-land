#!/bin/bash
# lookdev_run_blends.sh <plan.txt> <outdir> [preview]   plan lines: "<name>[@tag] <path.blend> <states> <kind> <family>"  (see render_blend_anim.py)
# Re-render saved models (objects, toddler, medals, garden, single-digit numbers) with the toy look-dev, 4 at a time. All PNGs land flat in <outdir>.
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.2/blender.exe}"; D="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"
plan=$1; out=$2; pv=$3; mkdir -p "$out/_logs"; out="$(cd "$out" && (pwd -W 2>/dev/null || pwd))"; export BL D out pv
one() { tag=$1; n=${1%%@*}; log="$out/_logs/${tag/@/_}.log"; grep -q "^DONE" "$log" 2>/dev/null && return 0
  "$BL" -b "$2" --python "$D/render_blend_anim.py" -- $n "$out" $3 $4 $5 $pv > "$log" 2>&1; grep -q "^DONE" "$log" || echo "FAIL $tag: $(grep -E 'Error|error' "$log" | tail -1 | cut -c1-150)"; }
export -f one
grep -v '^#' "$plan" | xargs -P 4 -L 1 bash -c 'one "$@"' _
echo "done: $(grep -l '^DONE' "$out"/_logs/*.log 2>/dev/null | wc -l) / $(grep -vc '^#' "$plan")"
