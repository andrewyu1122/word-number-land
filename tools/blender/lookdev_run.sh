#!/bin/bash
# lookdev_run.sh <plan.txt> <outroot> <preview|full>   - re-render every word in the plan with the toy look-dev, 4 Blender processes in parallel.
# Output: <outroot>/<name>/<name>_idle.png, _<action>_001..024.png, _sleep.png (preview: 256 px idle + sleep only). Skips words already DONE.
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.2/blender.exe}"; D="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"
plan=$1; out=$2; mode=$3; mkdir -p "$out/_logs"; out="$(cd "$out" && (pwd -W 2>/dev/null || pwd))"; export BL D out mode
one() {
  n=$1; src=$2; a=$3; act=$4; kind=$5; log="$out/_logs/$n.log"; o="$out/$n"
  grep -q "^DONE" "$log" 2>/dev/null && return 0
  if [ "$src" = blend ]; then
    "$BL" -b "$a" --python "$D/render_blend_word.py" -- $n $act $kind "$o" $([ $mode = preview ] && echo preview) > "$log" 2>&1
  else
    b=$a; case $a in builders_words.py|builders_misc.py|builders_meta.py|builders_subsurf.py) export OLD=$a; b=builders_old.py;; esac
    "$BL" -b --python "$D/render_word.py" -- $n $act $mode "$o" $b lookdev=$kind > "$log" 2>&1
  fi
  grep -q "^DONE" "$log" || echo "FAIL $n: $(grep -E 'Error|error' "$log" | tail -1 | cut -c1-160)"
}
export -f one
grep -v '^#' "$plan" | xargs -P 4 -L 1 bash -c 'one "$@"' _
echo "done: $(grep -l '^DONE' "$out"/_logs/*.log 2>/dev/null | wc -l) / $(grep -vc '^#' "$plan")"
