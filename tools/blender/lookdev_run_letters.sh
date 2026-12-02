#!/bin/bash
# lookdev_run_letters.sh <outroot> [game-assets dir]  - re-render the 26 lowercase (idle + jump + no) and 26 uppercase (idle + jump) letter
# characters from their saved .blend files with the toy look-dev. Output: <outroot>/letters/<l>/..., <outroot>/upper/...  (2 at a time)
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.2/blender.exe}"; D="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"
out=$1; GA="${2:-C:/Users/andrewy/game-assets}"; mkdir -p "$out/letters/_logs" "$out/upper/_logs"; out="$(cd "$out" && (pwd -W 2>/dev/null || pwd))"; export BL D out GA
low() { l=$1; log="$out/letters/_logs/$l.log"; grep -q "^DONE" "$log" 2>/dev/null || "$BL" -b "$GA/letters/$l/$l.blend" --python "$D/render_blend_letter.py" -- $l "$out/letters/$l" no > "$log" 2>&1; grep -q "^DONE" "$log" || echo "FAIL $l"; }
up() { L=$1; log="$out/upper/_logs/$L.log"; grep -q "^DONE" "$log" 2>/dev/null || "$BL" -b "$GA/letters_upper/$L.blend" --python "$D/render_blend_letter.py" -- $L "$out/upper" > "$log" 2>&1; grep -q "^DONE" "$log" || echo "FAIL $L"; }
export -f low up
printf "%s\n" a b c d e f g h i j k l m n o p q r s t u v w x y z | xargs -P 2 -I{} bash -c 'low {}'
printf "%s\n" A B C D E F G H I J K L M N O P Q R S T U V W X Y Z | xargs -P 2 -I{} bash -c 'up {}'
echo "letters: $(grep -l '^DONE' "$out"/letters/_logs/*.log 2>/dev/null | wc -l) lower, $(grep -l '^DONE' "$out"/upper/_logs/*.log 2>/dev/null | wc -l) upper"
