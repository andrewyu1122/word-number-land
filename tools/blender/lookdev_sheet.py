# python tools/blender/lookdev_sheet.py <dir with {name}_old.png / {name}_new.png> name1,name2,...
# -> tools/review/lookdev_compare.jpg (top row: current settings, bottom row: new look-dev, same camera) and the same sheet at 80 px per picture,
#    plus per-picture numbers (mean saturation / value of the opaque pixels, share of near-black pixels) printed as a Markdown table.
import sys, os, colorsys
import numpy as np
from PIL import Image, ImageDraw
src, names = sys.argv[1], sys.argv[2].split(',')
ROWS = sys.argv[3].split(',') if len(sys.argv) > 3 else ['old', 'new']        # e.g. old,v1,new  (extra rows = earlier trials kept as {name}_v1.png)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT = os.path.join(ROOT, 'tools', 'review'); os.makedirs(OUT, exist_ok=True)
BG = (215, 236, 255)
def sheet(T, path, labels):
    im = Image.new('RGB', (T * len(names), T * len(ROWS) + (18 if labels else 0)), BG); d = ImageDraw.Draw(im)
    for i, n in enumerate(names):
        for j, k in enumerate(ROWS):
            t = Image.open(f'{src}/{n}_{k}.png').convert('RGBA'); bb = t.getbbox(); s = max(bb[2] - bb[0], bb[3] - bb[1]) + 16
            cx, cy = (bb[0] + bb[2]) // 2, (bb[1] + bb[3]) // 2; t = t.crop((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2)).resize((T, T), Image.LANCZOS)
            im.paste(t, (i * T, j * T), t)
        if labels: d.text((i * T + 4, T * len(ROWS) + 3), n, fill=(60, 60, 110))
    if labels:
        for j, k in enumerate(ROWS): d.text((4, j * T + 4), {'old': 'old', 'new': 'new look-dev', 'v1': 'look-dev trial 1'}.get(k, k), fill=(60, 60, 110))
    im.save(path, quality=90); print(path, im.size)
def stats(p):
    a = np.array(Image.open(p).convert('RGBA')).reshape(-1, 4).astype(float) / 255; a = a[a[:, 3] > 0.98][:, :3]
    mx = a.max(1); mn = a.min(1); sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return sat.mean(), mx.mean(), (mx < 0.06).mean() * 100, (mx > 0.985).mean() * 100
# both rows use ONE crop per subject so the framing is identical
sheet(256, os.path.join(OUT, 'lookdev_compare.jpg'), True); sheet(80, os.path.join(OUT, 'lookdev_compare_80.jpg'), False)
print('| picture | saturation old -> new | value old -> new | near-black % old -> new | blown-out % old -> new |\n|---|---|---|---|---|')
for n in names:
    o = stats(f'{src}/{n}_old.png'); w = stats(f'{src}/{n}_new.png')
    print(f'| {n} | {o[0]:.2f} -> {w[0]:.2f} | {o[1]:.2f} -> {w[1]:.2f} | {o[2]:.1f} -> {w[2]:.1f} | {o[3]:.1f} -> {w[3]:.1f} |')
