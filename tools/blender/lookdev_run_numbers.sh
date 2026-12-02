#!/bin/bash
# bash tools/blender/lookdev_run_numbers.sh <outdir> [preview]
# All number characters with the toy look-dev: n0..n10, nq and n100 from their saved files (render_blend_anim.py),
# n11..n99 composed by render_number.py.  Then: python tools/align_num.py <outdir> --out assets/num
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.2/blender.exe}"
SRC="${NUMSRC:-C:/Users/andrewy/game-assets/num}"
D="$(cd "$(dirname "$0")" && pwd -W)"; mkdir -p "$1"; O="$(cd "$1" && pwd -W)"; P="$2"
for r in 11-32 33-54 55-76 77-99; do
  "$BL" -b --python "$D/render_number.py" -- "$O" $r $P > "$O/_log_$r.txt" 2>&1 &
done
( for n in n0 n1 n2 n3 n4 n5 n6 n7 n8 n9 n10 nq; do
    "$BL" -b "$SRC/$n.blend" --python "$D/render_blend_anim.py" -- $n "$O" idle,jump:24 gloss number $P > "$O/_log_$n.txt" 2>&1
  done
  "$BL" -b "$SRC/n100_src.blend" --python "$D/render_blend_anim.py" -- n100 "$O" idle gloss number $P > "$O/_log_n100.txt" 2>&1 ) &
wait
echo "idle: $(ls "$O"/n*_idle.png | wc -l) / 102   jump frames: $(ls "$O"/n*_jump_*.png 2>/dev/null | wc -l) / 528   sleep: $(ls "$O"/n*_sleep.png 2>/dev/null | wc -l) / 10"
grep -l "Traceback" "$O"/_log_*.txt
