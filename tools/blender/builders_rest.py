# The last pictures without a usable model, remade with the new flow (reference-and-critique + toy-lookdev), Dec 2026:
# treasures shell / acorn / pretzel (idle + jump), garden snail (idle + walk), hedgehog, peacock (idle), and the treasure chest
# (one model: frame 1 = closed, the "open" action swings the lid, frame 24 = open).
#   blender -b --python render_word.py -- shell jump full <out> builders_rest.py nosleep,lookdev=matte
#   blender -b --python render_word.py -- snail walk full <out> builders_rest.py nosleep,lookdev=matte
#   blender -b --python render_word.py -- chest open full <out> builders_rest.py nosleep,lookdev=gloss
# Objects and garden animals use 12 frames: keep every second frame of the 24 (tools/blender/lookdev_run_rest.sh does it).
# Each docstring is the feature card (written from general knowledge of the real thing; no image search was available).
exec(open(PIPE + "/builders_car.py", encoding="utf-8").read().split("# ------------------------------------------------------------------ the 16 vehicles")[0])
exec(open(PIPE + "/builders_words5.py", encoding="utf-8").read().rsplit(chr(10) + "BUILD = {k[2:]", 1)[0])
for _k in [k for k in list(globals()) if k.startswith("b_")]: del globals()[_k]

def chaikin(pts, n=2):
    for _ in range(n):
        q = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            q += [tuple(a[i] * 0.75 + b[i] * 0.25 for i in range(3)), tuple(a[i] * 0.25 + b[i] * 0.75 for i in range(3))]
        pts = q + [pts[-1]]
    return pts
def spike(p, d, r, L, c, parent=None):
    d = Vector(d).normalized(); Co(r, L, tuple(Vector(p) + d * (L / 2)), c, tuple(d.to_track_quat('Z', 'Y').to_euler()), parent, verts=10)

def b_shell():
    """Silhouette: an upright spiral sea-snail shell - fat round bottom whorl, smaller whorls stacked to a pointed tip. Unique: the spiral seam winding up; the flared pink opening at the bottom.
    Proportions: bottom whorl 1/2 of the height, 4 whorls, tip 1/10. Colours: #FFE6BF cream, #E89A5A seam, #FF9AA5 opening. Not a: scallop "seashell" (tall spiral, no fan ribs) / snail (no body) / ice-cream cone."""
    CR = (1.0, 0.9, 0.75); SM = (0.95, 0.5, 0.25); PK = (1.0, 0.6, 0.65)
    W = [(0.8, 0.62), (0.6, 1.2), (0.43, 1.62), (0.28, 1.93)]
    for i, (r, z) in enumerate(W):
        S(r, (0.06 * i, 0, z), (1, 1, 0.74), CR)
        if i: To(r * 1.1, 0.065, (0.06 * i, 0, z - r * 0.42), SM, (rad(7), rad(5), 0))
    Co(0.2, 0.42, (0.2, 0, 2.2), CR); S(0.06, (0.2, 0, 2.4), (1, 1, 1), SM)
    S(0.4, (0.42, -0.58, 0.45), (1, 0.5, 1.15), PK, None, (0, rad(-20), 0)); To(0.42, 0.07, (0.42, -0.55, 0.45), CR, (R90, rad(-20), 0), None, "o", (1, 1.15, 1))
    for k in range(5): S(0.05, (-0.62 + 0.2 * k, -0.62 + 0.03 * abs(k - 2), 0.32), (1, 0.5, 1), SM)
    eyes(0.86, -0.73, 0.2, 0.12, x=-0.2); smile(0.6, -0.78, 0.1, x=-0.2)
    for k in range(1, 4): a = TAU * k / 7; S(0.09, (0.78 * math.cos(a), 0.78 * math.sin(a), 0.7), (1, 1, 1.6), SM)
    return finish(2.3, turn=-28, roll=-16)

def b_acorn():
    """Silhouette: a smooth egg-shaped nut with a small point at the bottom, wearing a wide bumpy cap with a short stalk. Unique: the knobbly beret-like cap wider than the nut; the little bottom tip.
    Proportions: cap 1/3 of the height and 1.15 x the nut width, stalk 1/8. Colours: #D9A05B nut, #7A4A22 cap, #5A3418 stalk. Not a: hazelnut / chestnut (cap + stalk) / mushroom (cap smaller, nut pointed)."""
    NU = (0.85, 0.63, 0.36); CP = (0.48, 0.29, 0.13); ST = (0.35, 0.2, 0.09)
    S(0.72, (0, 0, 0.95), (1, 1, 1.18), NU); Co(0.22, 0.3, (0, 0, 0.12), NU, (rad(180), 0, 0)); S(0.3, (0.18, -0.5, 1.15), (1, 0.4, 1.4), (0.93, 0.75, 0.5))
    S(0.86, (0, 0, 1.5), (1, 1, 0.62), CP); To(0.8, 0.09, (0, 0, 1.42), CP)
    for ring, (rr, z, n) in enumerate([(0.74, 1.62, 14), (0.56, 1.84, 11), (0.33, 1.98, 7)]):
        for k in range(n): a = TAU * (k + 0.5 * ring) / n; S(0.1, (rr * math.cos(a), rr * math.sin(a), z), (1, 1, 0.7), (0.58, 0.37, 0.18))
    cap((0, 0, 2.0), (0.1, 0, 2.38), 0.085, ST, None, 10)
    for sx in (-1, 1): S(0.09, (sx * 0.4, -0.6, 0.78), (1.3, 0.4, 0.8), (1.0, 0.6, 0.6))
    face(0.98, -0.7, 0.22, 0.13, mouth_dz=0.27, mr=0.12)
    return finish(2.3, turn=-30)

def b_pretzel():
    """Silhouette: a fat knotted loop - two round holes on top, one below, the two ends crossing in the middle. Unique: the crossed arms; white salt crystals on the brown crust.
    Proportions: as wide as high, dough 1/6 of the width thick, three holes. Colours: #B86A24 crust, #E0A050 lighter belly, #FFFFFF salt. Not a: donut (three holes, crossing) / heart / rope."""
    BR = (0.72, 0.42, 0.14); R = 0.17
    loop = [(-0.58, 0.06, 0.3), (-0.3, 0.06, 0.7), (0.0, 0.0, 1.15), (0.3, -0.06, 1.6), (0.62, -0.02, 1.95), (0.98, 0, 1.88), (1.15, 0, 1.4), (1.05, 0, 0.75), (0.65, 0, 0.28), (0.0, 0, 0.14),
            (-0.65, 0, 0.28), (-1.05, 0, 0.75), (-1.15, 0, 1.4), (-0.98, 0, 1.88), (-0.62, 0.02, 1.95), (-0.3, 0.06, 1.6), (0.0, 0.1, 1.15), (0.3, 0.06, 0.7), (0.58, 0.06, 0.3)]
    pth(chaikin(loop, 2), R, BR)
    for (x, y, z) in [(-1.1, -0.15, 1.1), (-0.85, -0.15, 1.85), (-0.38, -0.2, 1.72), (0.4, -0.22, 1.72), (0.88, -0.15, 1.85), (1.1, -0.15, 1.05), (0.8, -0.15, 0.4), (0.25, -0.16, 0.17), (-0.3, -0.16, 0.17), (-0.82, -0.15, 0.42), (1.08, -0.14, 1.55), (-1.08, -0.14, 1.55), (-0.42, -0.1, 0.5), (0.44, -0.1, 0.5)]:
        B((x, y, z), (0.07, 0.05, 0.07), "white", None, (rad(20 * x), rad(40 * z), 0))
    eyes(1.22, -0.2, 0.14, 0.1); smile(1.0, -0.22, 0.09)
    return finish(2.3, maxw=2.6, turn=-32)

def b_snail():
    """Silhouette: a low slug body with a big round spiral shell on its back and two tall eye stalks. Unique: the spiral on the shell; eyes on top of long stalks.
    Proportions: shell as high as the body is long / 2, stalks 1/3 of the height, body flat. Colours: #9FE0C0 body, #F5B62E shell, #D9861A spiral. Not a: turtle (stalk eyes, spiral, no legs) / worm / the treasure shell (has a body)."""
    BD = (0.62, 0.88, 0.75); SH = (0.96, 0.71, 0.18); SP = (0.85, 0.5, 0.1); body = E((0, 0, 0))
    S(0.4, (0, 0.1, 0.3), (0.85, 2.7, 0.72), BD, body); S(0.22, (0, 1.12, 0.2), (0.8, 1.5, 0.6), BD, body)
    cap((0, -0.7, 0.4), (0, -1.0, 0.98), 0.27, BD, body); S(0.33, (0, -1.05, 1.02), (1, 1.05, 0.95), BD, body)
    st = []
    for sx in (-1, 1):
        p = E((sx * 0.14, -1.0, 1.2), body); cap((sx * 0.14, -1.0, 1.2), (sx * 0.2, -1.05, 1.72), 0.055, BD, p, 8); st.append(p)
        EYES.extend([S(0.17, (sx * 0.2, -1.07, 1.8), (1, 1, 1), "white", p, name="Eye"), S(0.095, (sx * 0.2, -1.2, 1.82), (1, 0.5, 1), "black", p, name="Pupil"), S(0.035, (sx * 0.2 - 0.04, -1.24, 1.88), (1, 1, 1), "white", p, name="Shine")])
    smile(0.92, -1.37, 0.1, body);
    for sx in (-1, 1): S(0.07, (sx * 0.24, -1.3, 0.98), (1, 0.5, 0.8), (1.0, 0.62, 0.65), body)
    S(0.85, (0, 0.28, 1.12), (0.52, 1, 1), SH, body)
    for sx in (-1, 1):
        pts = []
        for k in range(34): a = k * 0.42; r = 0.72 * (1 - k / 36.0); pts.append((sx * (0.45 - 0.08 * (r / 0.72) ** 2), 0.28 + r * math.cos(a), 1.12 + r * math.sin(a)))
        pth(pts, 0.045, SP, body)
    return finish(2.0, maxw=3.0, turn=-18, H={"body": body, "stalks": st})
def act_walk(h):
    for f in range(1, NFRAMES + 2):
        t = (f - 1) / NFRAMES; s = 1 + 0.09 * math.sin(TAU * 2 * t); ROOT.scale = (1, s, 1 / s); kf(ROOT, "scale", f)
        for i, p in enumerate(h.get("stalks", [])): p.rotation_euler = (rad(12) * math.sin(TAU * 2 * t + i * 0.8), rad(8) * math.sin(TAU * 2 * t + 1.2 + i), 0); kf(p, "rotation_euler", f)
ACTS["walk"] = act_walk

def b_hedgehog():
    """Silhouette: a round dome bristling with spikes, a small pointed face poking out at the front. Unique: the coat of cone spikes over the whole back; the long snout with a black button nose.
    Proportions: spikes 1/4 of the body height, face 1/3 of the length, tiny feet. Colours: #7A4E2A spikes, #F3D9B0 face and belly, #1A1A1A nose. Not a: porcupine (short cones, round) / mouse (spikes) / chestnut burr (face)."""
    SPK = (0.48, 0.3, 0.16); SPL = (0.62, 0.42, 0.24); CRM = (0.95, 0.85, 0.69)
    S(0.86, (0, 0.2, 0.82), (0.95, 1.25, 0.88), SPK); S(0.6, (0, -0.72, 0.62), (0.9, 1.0, 0.85), CRM); S(0.6, (0, 0.05, 0.42), (1.1, 1.6, 0.5), CRM)
    Co(0.3, 0.6, (0, -1.32, 0.56), CRM, (R90, 0, 0)); S(0.11, (0, -1.64, 0.58), (1, 1, 1), "black")
    for i in range(7):
        el = 0.12 + i * 0.2; n = max(4, int(13 * math.cos(el)))
        for k in range(n):
            az = TAU * (k + 0.5 * (i % 2)) / n
            d = Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)))
            p = Vector((0.82 * d.x, 0.2 + 1.07 * d.y, 0.82 + 0.76 * d.z))
            if p.y < -0.45 and p.z < 1.15: continue
            spike(p - d * 0.05, d + Vector((0, 0.45, 0.1)), 0.11, 0.42, SPL if (i + k) % 2 else SPK)
    for sx in (-1, 1):
        S(0.14, (sx * 0.36, -0.62, 1.12), (1, 0.5, 1), CRM); S(0.08, (sx * 0.36, -0.68, 1.12), (1, 0.4, 1), (1.0, 0.65, 0.65))
        for y in (-0.55, 0.6): S(0.16, (sx * 0.42, y, 0.1), (1, 1.3, 0.6), (0.85, 0.68, 0.5))
        S(0.08, (sx * 0.4, -1.05, 0.5), (1.2, 0.5, 0.8), (1.0, 0.62, 0.62))
    eyes(0.82, -1.17, 0.2, 0.105); smile(0.36, -1.22, 0.085)
    return finish(1.9, maxw=3.0, turn=-22)

def b_peacock():
    """Silhouette: a small upright bird in front of a huge open fan of tail feathers. Unique: the fan covered in round "eye" spots; the little crest of three pins on the head.
    Proportions: fan 2.5 x as wide as the body and 1.6 x as high, neck 1/3 of the bird. Colours: #1E5FD0 body, #17A884 fan, #F5C431 eye spots. Not a: turkey (blue, eye spots, crest) / parrot / fan."""
    BL = (0.12, 0.38, 0.85); GN = (0.09, 0.66, 0.52); GD = (0.05, 0.48, 0.4); GO = (0.96, 0.77, 0.19)
    pts = [(-0.3, 0.55), (0.3, 0.55)]
    N = 44
    for k in range(N + 1): a = rad(-12) + (rad(204)) * k / N; r = 1.5 + 0.09 * abs(math.sin(a * 11 / 2 * 1.0 * 2)); pts.append((r * math.cos(a), 0.85 + r * math.sin(a)))
    f = Fp(pts, (0, 0.38, 0), 0.1, GN, name="Fan"); bm = f.modifiers.new("Bevel", 'BEVEL'); bm.width = 0.04; bm.segments = 3; smooth(f)
    for k in range(9):
        a = rad(2) + rad(176) * k / 8; c, s_ = math.cos(a), math.sin(a)
        cap((0.25 * c, 0.3, 0.85 + 0.25 * s_), (1.38 * c, 0.3, 0.85 + 1.38 * s_), 0.022, GD, None, 6)
        S(0.17, (1.18 * c, 0.3, 0.85 + 1.18 * s_), (1, 0.3, 1.2), GO, None, (0, -(a - R90), 0)); S(0.1, (1.18 * c, 0.27, 0.85 + 1.18 * s_), (1, 0.3, 1.2), BL, None, (0, -(a - R90), 0))
        if k % 2 == 1: S(0.12, (0.72 * c, 0.3, 0.85 + 0.72 * s_), (1, 0.3, 1.2), GO); S(0.07, (0.72 * c, 0.27, 0.85 + 0.72 * s_), (1, 0.3, 1.2), BL)
    S(0.44, (0, 0, 0.78), (0.9, 0.85, 1.15), BL); S(0.3, (0, -0.25, 0.7), (0.9, 0.6, 1.0), (0.2, 0.55, 0.95))
    cap((0, -0.02, 1.05), (0, -0.08, 1.55), 0.17, BL); S(0.27, (0, -0.1, 1.66), (1, 1, 1), BL)
    for dx in (-0.14, 0, 0.14): cap((dx * 0.4, -0.08, 1.88), (dx, -0.08, 2.18), 0.02, GD, None, 6); S(0.06, (dx, -0.08, 2.2), (1, 1, 1), GO)
    Co(0.09, 0.22, (0, -0.42, 1.6), "orange", (R90, 0, 0))
    for sx in (-1, 1): cap((sx * 0.14, 0, 0.4), (sx * 0.14, 0, 0.06), 0.04, "orange", None, 8); S(0.1, (sx * 0.14, -0.08, 0.04), (1, 1.5, 0.45), "orange")
    eyes(1.72, -0.33, 0.115, 0.075)
    return finish(2.4, maxw=3.2, turn=-40)

def _chest(open_=False):
    WD = (0.62, 0.36, 0.16); WL = (0.74, 0.47, 0.22)
    B((0, 0, 0.52), (2.0, 1.25, 1.0), WD, bevel=0.1)
    for z in (0.3, 0.62): B((0, -0.63, z), (1.9, 0.02, 0.03), (0.45, 0.25, 0.1))
    S(0.8, (0, 0, 0.98), (1.08, 0.62, 0.34), "gold")
    for (x, y, z) in [(-0.5, -0.2, 1.2), (0.45, -0.1, 1.22), (0, 0.15, 1.27), (-0.1, -0.35, 1.2), (0.6, 0.25, 1.17)]: Cy(0.16, 0.05, (x, y, z), "gold", (rad(60 * x), rad(40 * y), 0), None, 16)
    lp = E((0, 0.62, 1.02), None, "LidPiv"); B((0, 0, 1.3), (2.06, 1.3, 0.56), WL, lp, bevel=0.2)
    for sx in (-1, 1):
        B((sx * 0.72, 0, 0.52), (0.24, 1.3, 1.04), "gold", bevel=0.04); B((sx * 0.72, 0, 1.3), (0.24, 1.35, 0.6), "gold", lp, bevel=0.2)
    B((0, -0.64, 1.12), (0.36, 0.1, 0.3), "gold", lp, bevel=0.03); B((0, -0.66, 0.88), (0.32, 0.1, 0.3), "gold", bevel=0.03); S(0.05, (0, -0.72, 0.88), (1, 0.5, 1.6), "ink")
    glow = S(0.45, (0, 0, 1.3), (1.4, 0.8, 0.7), "yellow", None, name="Glow"); glow.data.materials[0] = mat((1.0, 0.9, 0.4), 0.5, 0.5)
    stars = []
    for i, (x, z, r) in enumerate([(-0.75, 2.25, 0.2), (0.1, 2.6, 0.26), (0.85, 2.2, 0.18)]):
        e = E((x, -0.1, 1.2), None, "StarPiv"); o = Fp(starpts(r, r * 0.45), (x, -0.1, 1.2), 0.08, "yellow", e); stars.append((e, z))
    eyes(0.62, -0.64, 0.3, 0.13); smile(0.36, -0.65, 0.11)
    for sx in (-1, 1): S(0.09, (sx * 0.52, -0.63, 0.45), (1.3, 0.3, 0.8), (1.0, 0.6, 0.55))
    h = finish(2.0, maxw=2.6, turn=-32, H={"lid": lp, "glow": glow, "stars": stars})
    if open_:
        lp.rotation_euler = (rad(-100), 0, 0)
        for e, z in stars: e.location.z += z - 1.2
    else:
        glow.scale = (0.01, 0.01, 0.01)
        for e, z in stars: e.scale = (0.01, 0.01, 0.01)
    return h
def b_chest():
    """Silhouette: a chunky wooden trunk with a thick lid; open, the lid stands up at the back over a heap of gold with stars popping out. Unique: two gold bands and a gold lock; the glowing gold inside.
    Proportions: 1.6 x as wide as high, lid 1/3 of the height. Colours: #9E5C29 wood, #FFC01A gold, #FFE873 glow. Not a: box / suitcase (bands, lock, curved lid) / basket."""
    return _chest(False)
def b_chestopen(): return _chest(True)           # preview of the last frame only
def act_open(h):
    lp, glow, stars = h["lid"], h["glow"], h["stars"]
    keys(ROOT, "scale", [(1, (1, 1, 1)), (4, (1.08, 1.08, 0.86)), (7, (0.94, 0.94, 1.1)), (10, (1.04, 1.04, 0.97)), (13, (1, 1, 1)), (24, (1, 1, 1))])
    keys(lp, "rotation_euler", [(1, (0, 0, 0)), (6, (0, 0, 0)), (11, (rad(-112), 0, 0)), (15, (rad(-94), 0, 0)), (19, (rad(-100), 0, 0)), (24, (rad(-100), 0, 0))])
    g = tuple(glow.scale); keys(glow, "scale", [(1, (0.01, 0.01, 0.01)), (7, (0.01, 0.01, 0.01)), (12, tuple(v * 100 * 1.25 for v in g)), (17, tuple(v * 100 for v in g)), (24, tuple(v * 100 for v in g))])
    for i, (e, z) in enumerate(stars):
        z0 = e.location.z; f0 = 8 + i * 2
        keys(e, "scale", [(1, (0.01, 0.01, 0.01)), (f0, (0.01, 0.01, 0.01)), (f0 + 5, (1.3, 1.3, 1.3)), (f0 + 8, (1, 1, 1)), (24, (1, 1, 1))])
        keys(e, "location", [(1, tuple(e.location)), (f0, tuple(e.location)), (f0 + 6, (e.location.x, e.location.y, z0 + (z - 1.2) * 1.08)), (24, (e.location.x, e.location.y, z0 + (z - 1.2)))])
ACTS["open"] = act_open
BUILD = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_")}
