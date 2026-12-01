#!/usr/bin/env python3
"""Blind naming test — build UNLABELLED, SHUFFLED contact sheets of word pictures.

  python tools/blind_sheets.py            # every word that has art
  python tools/blind_sheets.py cat dog …  # only these words (e.g. the ones you just made)

Writes tools/review/blind_1.jpg … (48 numbered pictures each, no names) and tools/review/blind_key.json
(the answer key — do NOT open it until the guesses are written down).
Then:  python tools/blind_sheets.py --score guesses.json   (guesses.json = ["cat","dog",…] in number order)
"""
import os, re, sys, json, random
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'tools', 'review'); os.makedirs(OUT, exist_ok=True)

def score(path):
    key = json.load(open(os.path.join(OUT, 'blind_key.json'))); guess = json.load(open(path))
    assert len(key) == len(guess), f'{len(guess)} guesses for {len(key)} pictures'
    miss = [(i+1, k, g) for i, (k, g) in enumerate(zip(key, guess)) if k != g.lower().strip()]
    print(f'named correctly: {len(key)-len(miss)} / {len(key)}')
    for m in miss: print(f'  #{m[0]:>3}  is "{m[1]}"  — guessed "{m[2]}"')
    json.dump(miss, open(os.path.join(OUT, 'blind_miss.json'), 'w'), indent=1)

def main():
    if '--score' in sys.argv: return score(sys.argv[sys.argv.index('--score')+1])
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    art = json.loads(re.search(r"const ART=(\{.*?\});", html).group(1).replace("'", '"'))
    words = [w for w in (sys.argv[1:] or sorted(art)) if os.path.exists(f'{ROOT}/assets/words/{w}_idle.webp')]
    random.shuffle(words)
    json.dump(words, open(os.path.join(OUT, 'blind_key.json'), 'w'))
    W, cols, per = 150, 8, 48
    try: font = ImageFont.truetype('DejaVuSans-Bold.ttf', 16)
    except Exception: font = None
    for n, k in enumerate(range(0, len(words), per)):
        chunk = words[k:k+per]; rows = (len(chunk)+cols-1)//cols
        sheet = Image.new('RGB', (W*cols, W*rows), (215, 236, 255)); d = ImageDraw.Draw(sheet)
        for i, w in enumerate(chunk):
            im = Image.open(f'{ROOT}/assets/words/{w}_idle.webp').convert('RGBA'); im.thumbnail((W-14, W-22))
            x, y = (i % cols)*W, (i//cols)*W
            sheet.paste(im, (x+(W-im.width)//2, y+W-4-im.height), im); d.text((x+4, y+2), str(k+i+1), fill=(60, 60, 110), font=font)
        sheet.save(os.path.join(OUT, f'blind_{n+1}.jpg'), quality=82)
    print(len(words), 'pictures →', os.path.relpath(OUT, ROOT), '(blind_*.jpg + blind_key.json)')

if __name__ == '__main__': main()
