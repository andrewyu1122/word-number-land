#!/usr/bin/env python3
"""Plan the look-dev re-render of every word picture.

  python tools/blender/lookdev_plan.py [overrides.json] > plan.txt

One line per word that has art:   <name> builder <builders file> <action> <kind>     (model built from code)
                              or  <name> blend   <path.blend>    <action> <kind>     (model only saved as a .blend: imports, a few early ones)
A word uses its .blend when no builder defines it, or when its newest .blend is a textured import (the builder is then an older stand-in).
Otherwise the newest builder file that defines it wins; overrides.json ({"source": {"frog": "builders_meta.py", "rose": "<path>.blend"}, "keep_current_art": [...]}) fixes the cases where the
shipped picture came from an older file (found by comparing silhouettes, see lookdev_check.py).
"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
GA = os.environ.get("GAME_ASSETS", "C:/Users/andrewy/game-assets") + "/words"; INC = ROOT.replace("\\", "/") + "/incoming/words"
ORDER = ["builders_words5.py", "builders_words4.py", "builders_words3.py", "builders_words2.py", "builders_misc.py", "builders_subsurf.py", "builders_meta.py", "builders_words.py"]
# hard, shiny things (vehicles, plastic toys, crockery, screens, shapes); everything else is matte. Gold / silver materials turn metal by name.
GLOSS = set("""airplane ambulance ball balloon baseball basketball bell bike boat bus camera canoe car circle clock computer crayon cup diamond dish
drum gem glasses guitar helicopter houseboat jar jet key lamp lock lollipop marker mug pan pen pencil phone piano pin plate pot racecar
rectangle ring robot rocket sail sailboat ship soccer square star sunglasses taxi telephone television tennis tire toy tractor train
triangle trophy truck trumpet tub umbrella van wagon wheel zipper bucket horn penny nickel dime quarter coin crown saw axe scissors""".split())
def main():
    cfg = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}; over = cfg.get("source", {}); keep = set(cfg.get("keep_current_art", []))
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    art = json.loads(re.search(r"const ART=(\{.*?\});", html).group(1).replace("'", '"'))
    defs = {f: set(re.findall(r"^def b_([a-z0-9_]+)\(", open(os.path.join(HERE, f), encoding="utf-8").read(), re.M)) for f in ORDER}
    scan = json.load(open(os.environ["SCAN"])) if os.environ.get("SCAN") else {}
    for w in sorted(art):
        blends = [p for p in (f"{INC}/{w}/{w}.blend", f"{GA}/{w}/{w}.blend") if os.path.exists(p)]
        blend = max(blends, key=os.path.getmtime) if blends else None
        files = [f for f in ORDER if w in defs[f]]; kind = "gloss" if w in GLOSS else "matte"
        src = over.get(w)
        if src is None:
            if blend and (not files or scan.get(w) in ("textured", "emission")): src = "blend"
            elif files: src = files[0]
            else: print("#", w, "has neither a builder nor a .blend", file=sys.stderr); continue
        if w in keep: print("#", w, "keeps its current art (no matching model source)"); continue
        if src.endswith(".blend"): print(w, "blend", src, art[w], kind); continue
        if src == "blend": print(w, "blend", blend, art[w], kind)
        else: print(w, "builder", src, art[w], kind)
if __name__ == "__main__": main()
