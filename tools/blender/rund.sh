#!/bin/bash
# rund.sh <outdir> [res] [name ...]   render shop decorations (default: all 40), 4 Blender processes in parallel
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.2/blender.exe}"; D="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"
out=$1; res=${2:-512}; shift 2 2>/dev/null; mkdir -p "$out/_logs"; out="$(cd "$out" && (pwd -W 2>/dev/null || pwd))"
[ $# -eq 0 ] && set -- $(grep -o "^def b_[a-z]*_[a-z]*" "$D/builders_decor.py" | cut -c7-)
printf "%s\n" "$@" | xargs -P 4 -I{} sh -c "\"$BL\" -b --python \"$D/render_decor.py\" -- {} \"$out\" $res > \"$out/_logs/{}.log\" 2>&1; grep -q '^DONE' \"$out/_logs/{}.log\" || (echo FAIL {}; grep -E 'Error|error' \"$out/_logs/{}.log\" | tail -2 | cut -c1-200)"
echo rendered $(ls "$out"/*_idle.png 2>/dev/null | wc -l)
