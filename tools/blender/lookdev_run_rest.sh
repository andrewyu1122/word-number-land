#!/bin/bash
# bash tools/blender/lookdev_run_rest.sh <outroot>
# The pictures remade in builders_rest.py -> <outroot>/objects (shell acorn pretzel chest) and <outroot>/garden (snail hedgehog peacock).
# 24 frames are rendered and every second one kept (objects and garden animals use 12); the chest gets its closed / open stills.
# Then: python tools/convert_assets.py objects <outroot>/objects ; python tools/convert_assets.py garden <outroot>/garden
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.2/blender.exe}"
D="$(cd "$(dirname "$0")" && pwd -W)"; mkdir -p "$1/objects" "$1/garden" "$1/_raw"; R="$(cd "$1/_raw" && pwd -W)"; O="$1/objects"; G="$1/garden"
for j in shell:jump:matte acorn:jump:matte pretzel:jump:matte snail:walk:matte hedgehog:hop:matte peacock:hop:matte chest:open:gloss; do
  IFS=: read n a k <<< "$j"
  "$BL" -b --python "$D/render_word.py" -- $n $a full "$R" builders_rest.py nosleep,lookdev=$k > "$R/_$n.txt" 2>&1 &
done; wait
thin() { i=1; for f in $(seq 1 2 23); do cp "$R/$1_$2_$(printf %03d $f).png" "$3/$1_$2_$(printf %03d $i).png"; i=$((i+1)); done; cp "$R/$1_idle.png" "$3/"; }
for n in shell acorn pretzel; do thin $n jump "$O"; done
thin snail walk "$G"; cp "$R/hedgehog_idle.png" "$R/peacock_idle.png" "$G/"
cp "$R/chest_idle.png" "$O/chest_closed.png"; cp "$R/chest_open_024.png" "$O/chest_open.png"; cp "$R"/chest_open_0*.png "$O/"
grep -h "^DONE" "$R"/_*.txt; grep -l "Traceback" "$R"/_*.txt
