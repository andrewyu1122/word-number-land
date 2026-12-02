#!/bin/bash
# lookdev_run_sets.sh <outroot> [dino sea horse car train eggs bosses decor]   - re-render the collections, eggs, bosses and decorations
# with the toy look-dev (4 Blender processes in parallel). Output: <outroot>/<set>/...png, ready for convert_assets.py dino|bosses|decor.
# Creature names come from assets/dino (which files a name has decides its set). Skips anything whose log already says DONE.
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.2/blender.exe}"; D="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"; R="$(cd "$D/../.." && (pwd -W 2>/dev/null || pwd))"
out=$1; shift; [ $# -eq 0 ] && set -- dino sea horse car train eggs bosses decor
mkdir -p "$out"; out="$(cd "$out" && (pwd -W 2>/dev/null || pwd))"; export BL D out
names() { ls "$R/assets/dino" | sed -n "s/_$1\.webp\$//p"; }
run() { # run <set> <log name> <command...>
  s=$1; n=$2; shift 2; mkdir -p "$out/$s/_logs"; log="$out/$s/_logs/$n.log"
  grep -q "^DONE" "$log" 2>/dev/null && return 0
  "$@" > "$log" 2>&1; grep -q "^DONE" "$log" || echo "FAIL $s/$n: $(grep -E 'Error|error' "$log" | tail -1 | cut -c1-160)"
}
export -f run
for s in "$@"; do
  case $s in
    dino)  names roar | xargs -P 4 -I{} bash -c 'run dino {} "$BL" -b --python "$D/render_char.py" -- {} dino full "$out/dino" matte' ;;
    sea)   names swim | xargs -P 4 -I{} bash -c 'run sea {} "$BL" -b --python "$D/render_char.py" -- {} sea full "$out/sea" matte' ;;
    horse) names walk | grep -vxFf <(names roar) | xargs -P 4 -I{} bash -c 'run horse {} "$BL" -b --python "$D/render_char.py" -- {} horse full "$out/horse" matte' ;;
    car)   names honk | xargs -P 4 -I{} bash -c 'run car {} "$BL" -b --python "$D/render_char.py" -- {} car full "$out/car" gloss' ;;
    train) names toot | xargs -P 4 -I{} bash -c 'run train {} "$BL" -b --python "$D/render_char.py" -- {} train full "$out/train" gloss' ;;
    eggs)  printf "%s\n" "egg builders_dino.py" "seaegg builders_dino.py" "barn builders_horse.py" "garage builders_car.py" "tunnel builders_train.py" | xargs -P 4 -L 1 bash -c 'run eggs $0 "$BL" -b --python "$D/render_barn.py" -- "$out/eggs" $0 $1 matte' ;;
    bosses) printf "%s\n" meadow road sky sea room night space | xargs -P 4 -I{} bash -c 'run bosses {} "$BL" -b --python "$D/render_boss.py" -- {} full "$out/bosses" - matte' ;;
    decor) grep -o "^def b_[a-z]*_[a-z]*" "$D/builders_decor.py" | cut -c7- | xargs -P 4 -I{} bash -c 'run decor {} "$BL" -b --python "$D/render_decor.py" -- {} "$out/decor" 512 matte' ;;
  esac
  echo "$s: $(grep -l '^DONE' "$out/$s"/_logs/*.log 2>/dev/null | wc -l) done"
done
