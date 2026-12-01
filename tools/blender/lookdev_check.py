#!/usr/bin/env python3
"""Did the re-render come from the same model as the picture that is in the game?

  python tools/blender/lookdev_check.py <outroot of lookdev_run.sh> [threshold=0.80]

For every <outroot>/<name>/<name>_idle.png: crop it and assets/words/<name>_idle.webp to their alpha boxes, scale both to 128 px and
compare the silhouettes (intersection over union) and the mean colour. Look-dev changes light, not shape, so a low IoU means the
plan picked the wrong builder file (or the model was remade since the .blend was saved). Prints the words below the threshold.
"""
import os, sys, json
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def norm(im, T=128):
    im = im.convert("RGBA"); bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    if not bb: return None
    im = im.crop(bb); s = T / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    c = Image.new("RGBA", (T, T), (0, 0, 0, 0)); c.paste(im, ((T - im.width) // 2, T - im.height)); return np.asarray(c).astype(float) / 255
def main():
    out = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.80; res = {}
    for n in sorted(os.listdir(out)):
        a = os.path.join(out, n, n + "_idle.png"); b = os.path.join(ROOT, "assets", "words", n + "_idle.webp")
        if not (os.path.exists(a) and os.path.exists(b)): continue
        x, y = norm(Image.open(a)), norm(Image.open(b))
        if x is None or y is None: res[n] = (0.0, 9.0); continue
        ma, mb = x[..., 3] > 0.5, y[..., 3] > 0.5; iou = (ma & mb).sum() / max(1, (ma | mb).sum())
        both = ma & mb; dc = float(np.abs(x[both][:, :3].mean(0) - y[both][:, :3].mean(0)).mean()) if both.any() else 9.0
        res[n] = (float(iou), dc)
    json.dump(res, open(os.path.join(out, "_check.json"), "w"), indent=0)
    low = sorted((v[0], k) for k, v in res.items() if v[0] < thr)
    print(f"{len(res)} compared; silhouette IoU median {np.median([v[0] for v in res.values()]):.3f}; below {thr}: {len(low)}")
    for iou, k in low: print(f"  {k:14s} IoU {iou:.2f}  colour diff {res[k][1]:.2f}")
if __name__ == "__main__": main()
