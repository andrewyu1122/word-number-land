# Extra single words added after batch 4.  Run: BUILDERS=builders_words5.py tools/blender/runw.sh full ./incoming/words up:float
_SP = PIPE + "/"
for _f in ("builders_words.py", "builders_subsurf.py"):
    exec(open(_SP + _f, encoding="utf-8").read().split("BUILD = {k[2:]")[0])
for _k in [k for k in list(globals()) if k.startswith("b_")]: del globals()[_k]      # only this file's words

import random
from mathutils import Matrix, Euler
def finish(h=2.2, maxw=2.7, turn=0.0, tilt=0.0, roll=0.0, H=None):
    """turn (deg about Z; -45 = front faces the camera), scale to the standard height, fix the lids for the sleep still"""
    H = H if H is not None else {}
    tr = E((0, 0, 0), ROOT, "Turn")
    for ob in list(ROOT.children):
        if ob is not tr: par(ob, tr)
    eu = Euler((rad(tilt), rad(roll), rad(turn))); tr.rotation_euler = eu; bpy.context.view_layer.update()
    k = normalize_height(h, maxw); R = eu.to_matrix().to_4x4(); M = Matrix.Scale(k, 4) @ R
    for i, (p, parent, r) in enumerate(LIDS): LIDS[i] = (M @ Vector(p), parent, r*k)
    def _sl():
        bpy.context.view_layer.update(); Rw = ROOT.matrix_world.copy()
        for ob in bpy.data.objects:
            if ob.name.startswith("Lid"):
                mw = ob.matrix_world.copy(); ob.matrix_world = Rw @ Matrix.Translation(mw.translation) @ R @ Matrix.Diagonal(mw.to_scale()).to_4x4()
    H["sleep"] = _sl; return H
def b_up():
    """chubby bright-green arrow pointing straight up, with a face and speed lines underneath"""
    G = (0.25, 0.85, 0.2); GD = (0.14, 0.62, 0.12)
    pts = [(-0.34, 0.55), (0.34, 0.55), (0.34, 1.3), (0.86, 1.3), (0, 2.35), (-0.86, 1.3), (-0.34, 1.3)]
    a = Fp(pts, (0, 0, 0), 0.36, G, name="Arrow")
    bm = a.modifiers.new("Bevel", 'BEVEL'); bm.width = 0.13; bm.segments = 6; smooth(a)
    b = Fp([(x * 0.8, 1.42 + (z - 1.42) * 0.8) for x, z in pts], (0, -0.18, 0), 0.06, (0.45, 0.95, 0.35), name="Shine")       # lighter front panel
    bm = b.modifiers.new("Bevel", 'BEVEL'); bm.width = 0.03; bm.segments = 3; smooth(b)
    for x, z, h in [(-0.24, 0.24, 0.36), (0, 0.18, 0.5), (0.24, 0.24, 0.36)]:                                               # speed lines
        RB((x, 0, z), (0.11, 0.16, h), GD, lv=2)
    for sx in (-1, 1): S(0.09, (sx * 0.36, -0.23, 1.42), (1.3, 0.4, 0.8), (1.0, 0.6, 0.65))                                   # cheeks
    face(1.62, -0.22, 0.2, 0.13, mouth_dz=0.3, mr=0.13)
    return finish(2.25, turn=-36)
# ---------------------------------------------------------------- Dec 2026 remakes after the blind naming test (.claude/skills/blind-naming-test)
def cap(a, b, r, c, parent=None, verts=14):
    va, vb = Vector(a), Vector(b); d = vb - va
    Cy(r, max(d.length, 1e-4), tuple((va + vb) / 2), c, tuple(d.to_track_quat('Z', 'Y').to_euler()), parent, verts)
    for q in (va, vb): S(r, tuple(q), (1, 1, 1), c, parent, seg=14, ring=8)
def pth(pts, r, c, parent=None):
    for a, b in zip(pts, pts[1:]): cap(a, b, r, c, parent, 10)
def b_finger():
    """one hand in a fist seen from the back, the index finger pointing straight up, a sparkle at the tip"""
    SK = (1.0, 0.78, 0.62); SK2 = (0.92, 0.66, 0.5)
    RB((0, 0, 0.2), (1.0, 0.8, 0.34), (0.25, 0.55, 0.95), lv=2); RB((0, 0, 0.78), (1.1, 0.8, 0.9), SK, lv=2)
    for x in (-0.4, -0.12, 0.16): S(0.19, (x, -0.1, 1.24), (0.85, 1.2, 0.75), SK); B((x + 0.14, -0.33, 1.05), (0.02, 0.03, 0.3), SK2)
    cap((-0.62, -0.2, 0.7), (-0.3, -0.42, 1.0), 0.15, SK); S(0.09, (-0.3, -0.56, 1.03), (0.9, 0.3, 1.0), (1.0, 0.9, 0.86))
    cap((0.42, -0.02, 1.1), (0.42, -0.02, 2.75), 0.175, SK)
    for z in (1.72, 2.2): To(0.176, 0.02, (0.42, -0.02, z), SK2)
    S(0.13, (0.42, -0.17, 2.72), (0.9, 0.3, 1.25), (1.0, 0.9, 0.86))
    for (x, z, r) in [(0.42, 3.25, 0.2), (0.82, 3.0, 0.11), (0.05, 3.05, 0.09)]:
        o = Fp(starpts(r, r * 0.42, 4), (x, -0.02, z), 0.05, "gold"); o.data.materials[0] = mat((1.0, 0.85, 0.2), 0.3, 1.6)
    face(0.8, -0.44, 0.2, 0.11, mouth_dz=0.26, mr=0.1)
    return finish(2.5, turn=-22)
def b_camel():
    """two big humps, long neck, long thin legs, smooth sand colour"""
    C = (0.9, 0.7, 0.36); D = (0.7, 0.5, 0.24); body = E((0, 0, 0))
    S(0.55, (0, 0.15, 1.5), (0.78, 1.5, 0.72), C, body)
    for y in (-0.28, 0.58): S(0.37, (0, y, 1.95), (0.78, 0.82, 1.3), C, body); S(0.17, (0, y, 2.4), (1, 1, 0.6), D, body)
    pth([(0, -0.6, 1.5), (0, -1.0, 1.75), (0, -1.12, 2.3), (0, -1.1, 2.85)], 0.16, C, body)
    S(0.25, (0, -1.2, 3.0), (0.85, 1.3, 0.85), C, body); S(0.18, (0, -1.5, 2.92), (0.95, 1.0, 0.8), (0.96, 0.82, 0.55), body)
    for sx in (-1, 1): S(0.08, (sx * 0.17, -1.02, 3.2), (0.6, 0.6, 1.2), C, body); S(0.025, (sx * 0.06, -1.67, 2.96), (1, 1, 1), "ink", body)
    legs = []
    for (x, y) in [(-0.26, -0.35), (0.26, -0.35), (-0.26, 0.7), (0.26, 0.7)]:
        p = E((x, y, 1.25), body); Cy(0.08, 1.15, (x, y, 0.68), C, parent=p); S(0.11, (x, y, 0.7), (1, 1, 1), C, p); S(0.13, (x, y - 0.03, 0.1), (1, 1.25, 0.75), D, p); legs.append(p)
    cap((0, 0.95, 1.55), (0, 1.1, 1.05), 0.035, C, body); S(0.09, (0, 1.12, 0.95), (1, 1, 1.5), D, body)
    eyes(3.08, -1.36, 0.15, 0.075, parent=body); smile(2.86, -1.67, 0.07, parent=body, tongue=False)
    h = {"body": body, "legs": legs, "legamp": 24}
    return finish(2.55, maxw=3.2, turn=-8, H=h)
def b_monkey():
    """long curly tail, big ears, pale face and belly, arms longer than legs, a banana in one hand"""
    BR = (0.5, 0.3, 0.15); TAN = (0.97, 0.8, 0.6)
    S(0.46, (0, 0, 0.92), (0.9, 0.8, 1.12), BR); S(0.33, (0, -0.2, 0.88), (0.82, 0.62, 0.98), TAN)
    S(0.52, (0, -0.05, 1.85), (1.05, 0.95, 0.95), BR)
    for sx in (-1, 1):
        S(0.27, (sx * 0.6, 0.02, 1.88), (0.75, 0.4, 1), BR); S(0.17, (sx * 0.62, -0.07, 1.88), (0.75, 0.3, 1), TAN); S(0.21, (sx * 0.19, -0.4, 1.97), (1, 0.5, 1.15), TAN)
        cap((sx * 0.22, 0, 0.55), (sx * 0.34, -0.12, 0.14), 0.11, BR); S(0.15, (sx * 0.36, -0.22, 0.1), (1, 1.4, 0.65), TAN)
        S(0.02, (sx * 0.05, -0.75, 1.72), (1, 1, 1), "ink")
    S(0.32, (0, -0.4, 1.68), (1.15, 0.65, 0.78), TAN)
    cap((-0.42, 0, 1.25), (-0.72, -0.08, 0.72), 0.095, BR); cap((-0.72, -0.08, 0.72), (-0.8, -0.2, 0.2), 0.09, BR); S(0.14, (-0.82, -0.24, 0.14), (1, 1.2, 0.8), TAN)
    cap((0.42, 0, 1.25), (0.85, -0.1, 1.05), 0.095, BR); cap((0.85, -0.1, 1.05), (1.0, -0.3, 1.55), 0.09, BR); S(0.14, (1.02, -0.33, 1.62), (1, 1, 1), TAN)
    pth([(1.02, -0.36, 1.45), (1.1, -0.4, 1.75), (1.05, -0.42, 2.05), (0.88, -0.42, 2.28)], 0.085, "yellow"); S(0.06, (0.84, -0.42, 2.34), (1, 1, 1), (0.4, 0.25, 0.1)); S(0.06, (1.02, -0.36, 1.4), (1, 1, 1), (0.4, 0.25, 0.1))
    pth([(0, 0.35, 0.6), (0, 0.7, 0.5), (0, 1.05, 0.7), (0, 1.25, 1.1), (0, 1.25, 1.55), (0, 1.05, 1.9), (0, 0.75, 1.95), (0, 0.6, 1.72), (0, 0.72, 1.5), (0, 0.9, 1.55)], 0.07, BR)
    eyes(1.98, -0.5, 0.19, 0.095); smile(1.62, -0.6, 0.12)
    return finish(2.4, maxw=3.0, turn=-28)
def b_pepper():
    """tall green bell pepper: wide shoulders, narrow lobed bottom, ridges, thick stem"""
    G = (0.24, 0.66, 0.18); GD = (0.16, 0.48, 0.12)
    for k in range(4):
        a = k * TAU / 4 - R90; c, s_ = math.cos(a), math.sin(a)
        S(0.5, (0.3 * c, 0.3 * s_, 1.3), (0.9, 0.9, 1.45), G); S(0.34, (0.2 * c, 0.2 * s_, 0.5), (1, 1, 1.3), G)
    S(0.45, (0, 0, 1.35), (1, 1, 1.4), GD)
    pth([(0, 0, 1.95), (0.02, 0, 2.3), (0.14, 0, 2.52)], 0.11, GD); S(0.13, (0.16, 0, 2.56), (1, 1, 0.6), (0.3, 0.55, 0.2))
    for k in range(5): a = k * TAU / 5; S(0.16, (0.2 * math.cos(a), 0.2 * math.sin(a), 2.0), (1, 1, 0.45), GD)
    S(0.1, (-0.22, -0.66, 1.75), (1, 0.4, 1.8), (0.6, 0.9, 0.5), rot=(0, rad(15), 0))
    face(1.3, -0.74, 0.18, 0.105, mouth_dz=0.3, mr=0.1)
    return finish(2.4, turn=-30)
def b_dirt():
    """a pile of dirt with a little shovel stuck in it and a worm peeking out"""
    D = (0.4, 0.25, 0.13); D2 = (0.52, 0.34, 0.19); D3 = (0.3, 0.18, 0.09)
    Co(1.35, 1.0, (0, 0, 0.5), D, r2=0.35, verts=28); S(0.42, (0, 0, 0.98), (1, 1, 0.6), D)
    rr = random.Random(6)
    for k in range(11): a = k * TAU / 11; r = rr.uniform(0.18, 0.3); S(r, (1.25 * math.cos(a), 1.25 * math.sin(a), r * 0.6), (1.1, 1.1, 0.75), D2 if k % 2 else D3)
    for k in range(9): a = rr.uniform(0, TAU); d = rr.uniform(0.3, 0.95); S(rr.uniform(0.07, 0.13), (d * math.cos(a), d * math.sin(a), 1.05 - 0.75 * d + 0.05), (1, 1, 0.7), D2 if k % 2 else D3)
    cap((0.5, 0.2, 0.85), (1.0, 0.2, 1.95), 0.05, (0.75, 0.5, 0.25)); To(0.14, 0.045, (1.06, 0.2, 2.08), (0.9, 0.15, 0.12), (R90, 0, 0))
    B((0.46, 0.2, 0.78), (0.42, 0.05, 0.5), "silver", None, (0, rad(24), 0), bevel=0.02)
    pth([(-0.78, -0.5, 0.3), (-0.86, -0.55, 0.7), (-0.74, -0.6, 1.0), (-0.52, -0.62, 1.02)], 0.075, (1.0, 0.6, 0.65))
    for z in (0.5, 0.72): To(0.077, 0.012, (-0.84, -0.54, z), (0.9, 0.48, 0.55), (0, rad(10), 0))
    for sx in (-1, 1): S(0.025, (-0.47 + sx * 0.04, -0.69, 1.06), (1, 1, 1), "ink")
    face(0.42, -0.95, 0.2, 0.11, mouth_dz=0.24, mr=0.1)
    return finish(2.0, maxw=3.0, turn=-18)
def _mk(x0, y0, ang, c, cd, capped, L=2.1, r=0.17, z0=0.21):
    """one slim felt-tip marker lying on the paper: white barrel, coloured end plug + nib section (or its cap when `capped`)"""
    ca, sa = math.cos(ang), math.sin(ang); rot = (0, R90, ang)
    def P(u): return (x0 + u * ca, y0 + u * sa, z0)
    Cy(r, L * 0.62, P(0.12 * L), "white", rot, None, 24); Cy(r * 1.03, L * 0.18, P(0.12 * L), c, rot, None, 24); Cy(r * 1.04, L * 0.1, P(0.46 * L), c, rot, None, 24)
    if capped: Cy(r * 1.12, L * 0.3, P(-0.34 * L), c, rot, None, 24); S(r * 1.12, P(-0.49 * L), (0.4, 1, 1), cd, rot=(0, 0, ang))
    else:
        Co(r * 0.45, L * 0.13, P(-0.255 * L), c, rot, None, r, 24); Cy(r * 0.42, L * 0.07, P(-0.35 * L), cd, rot, None, 14); S(r * 0.42, P(-0.39 * L), (1.3, 1, 1), cd, rot=(0, 0, ang))
def b_marker():
    """felt-tip markers on a sheet of paper: the red one has its cap off and has just drawn a heart; a blue and a green one lie next to it
    (v3: v1 was read as a glue bottle, v2 as a tube of toothpaste in the blind test - slimmer, more of them, and a real drawing)"""
    R_ = (0.92, 0.14, 0.14); RD = (0.6, 0.05, 0.07)
    B((0, 0.1, 0.02), (3.0, 2.3, 0.04), "white", bevel=0.015)
    _mk(0.25, -0.62, 0.0, R_, RD, False)
    hx, hy, k = -0.55, 0.42, 0.42; pts = []
    for i in range(25):
        t = TAU * i / 24; pts.append((hx + k * 1.0 * math.sin(t) ** 3, hy + k * (0.8125 * math.cos(t) - 0.3125 * math.cos(2 * t) - 0.125 * math.cos(3 * t) - 0.0625 * math.cos(4 * t)), 0.07))
    for a, b in zip(pts, pts[1:]): cap(a, b, 0.055, R_, None, 8)
    for a, b in zip([(-0.57, -0.62, 0.07), (-0.62, -0.3, 0.07), pts[12]], [(-0.62, -0.3, 0.07), pts[12]]): cap(a, b, 0.055, R_, None, 8)
    _mk(0.75, 0.62, rad(28), (0.15, 0.42, 0.95), (0.08, 0.25, 0.7), True, 1.9); _mk(0.9, 0.05, rad(-14), (0.2, 0.7, 0.3), (0.1, 0.45, 0.18), True, 1.9)
    Cy(0.19, 0.6, (0.95, -1.05, 0.2), R_, (0, R90, rad(16)), None, 24); S(0.19, (1.24, -0.97, 0.2), (0.4, 1, 1), RD, rot=(0, 0, rad(16)))          # the red cap, off
    face(0.26, -0.62 - 0.165, 0.11, 0.075, x=0.5, mouth_dz=0.15, mr=0.06)
    return finish(2.0, maxw=3.3, turn=-12)
def b_ramp():
    """skate-park quarter pipe with a metal coping and a deck, a skateboard next to it"""
    W = (0.86, 0.64, 0.36); W2 = (0.7, 0.48, 0.24); R = 1.25; cx = -0.35
    prof = [(1.5, 0), (1.5, R), (cx + R, R)] + [(cx + R * math.cos(-rad(a)), R + R * math.sin(-rad(a))) for a in range(6, 91, 6)]
    Fp(prof, (0, 0, 0), 1.8, W)
    for k in range(1, 15):                                             # the curved riding surface in lighter boards
        a0 = -rad(6 * k); a1 = -rad(6 * (k + 1)); p0 = Vector((cx + R * math.cos(a0), 0, R + R * math.sin(a0))); p1 = Vector((cx + R * math.cos(a1), 0, R + R * math.sin(a1))); d = p1 - p0
        B(tuple((p0 + p1) / 2), (d.length + 0.01, 1.82, 0.03), (0.96, 0.82, 0.55) if k % 2 else (0.9, 0.74, 0.46), None, (0, -math.atan2(d.z, d.x), 0))
    B((1.2, 0, R + 0.015), (0.62, 1.82, 0.03), (0.96, 0.82, 0.55)); Cy(0.055, 1.86, (cx + R, 0, R + 0.02), "silver", (R90, 0, 0), None, 14)
    for y in (-0.88, 0.88): Cy(0.035, 0.55, (1.46, y, R + 0.28), "silver", verts=8)
    Cy(0.035, 1.8, (1.46, 0, R + 0.55), "silver", (R90, 0, 0), None, 8)
    B((-0.9, 0, 0.02), (1.2, 1.82, 0.04), W2)
    for x in (0.3, 0.9, 1.45): B((x, -0.905, 0.6 if x > 0.5 else 0.3), (0.07, 0.02, 1.2 if x > 0.5 else 0.6), W2)
    sb = (-0.95, -1.45)
    B((sb[0], sb[1], 0.2), (1.0, 0.3, 0.05), (0.92, 0.2, 0.2), None, (0, 0, rad(12)), bevel=0.02)
    for sx in (-1, 1):
        S(0.15, (sb[0] + sx * 0.52 * math.cos(rad(12)), sb[1] + sx * 0.52 * math.sin(rad(12)), 0.23), (1.1, 1, 0.22), (0.92, 0.2, 0.2), rot=(0, rad(-sx * 18), rad(12)))
        for sy in (-1, 1):
            x = sb[0] + sx * 0.3 * math.cos(rad(12)) - sy * 0.13 * math.sin(rad(12)); y = sb[1] + sx * 0.3 * math.sin(rad(12)) + sy * 0.13 * math.cos(rad(12))
            Cy(0.08, 0.07, (x, y, 0.08), "yellow", (R90, 0, rad(12)), None, 14)
    face(0.62, -0.93, 0.2, 0.11, x=0.95, mouth_dz=0.26, mr=0.1)
    return finish(2.0, maxw=3.3, turn=6)
def b_koala():
    """grey koala hugging a tree branch: huge fluffy round ears, big black oval nose, pale chest (v1 was read as a mouse)"""
    G = (0.62, 0.64, 0.68); W = (0.97, 0.97, 0.98); TR = (0.5, 0.33, 0.18)
    Cy(0.2, 2.6, (0.55, 0.15, 1.3), TR, verts=14); cap((0.55, 0.15, 2.0), (1.15, 0.15, 2.5), 0.09, TR)
    for (x, z, a) in [(1.2, 2.62, 30), (0.95, 2.72, -20), (1.38, 2.38, 70), (0.32, 2.72, -40), (0.75, 2.85, 10)]: S(0.2, (x, 0.15, z), (0.45, 0.25, 1.1), (0.4, 0.66, 0.42), rot=(0, rad(a), 0))
    S(0.52, (0, 0, 0.75), (0.95, 0.85, 1.1), G); S(0.36, (0, -0.2, 0.72), (0.85, 0.6, 0.95), W)
    S(0.55, (0, -0.05, 1.7), (1.08, 0.95, 0.92), G)
    for sx in (-1, 1):
        S(0.34, (sx * 0.62, 0.02, 2.05), (1, 0.45, 1), G); S(0.22, (sx * 0.62, -0.1, 2.05), (1, 0.35, 1), W)
        for k in range(5): a = rad(40 + 25 * k) if sx > 0 else rad(140 - 25 * k); S(0.09, (sx * 0.62 + 0.34 * math.cos(a), -0.04, 2.05 + 0.34 * math.sin(a) * 0.9), (1, 0.6, 1), W)
        cap((sx * 0.28, -0.05, 0.42), (sx * 0.42, -0.3, 0.16), 0.14, G); S(0.06, (sx * 0.42, -0.42, 0.14), (1.6, 0.8, 0.6), "ink")
    cap((0.4, -0.05, 1.12), (0.62, -0.1, 1.3), 0.13, G); S(0.06, (0.7, -0.08, 1.34), (1.4, 1, 0.6), "ink")
    cap((-0.42, -0.05, 1.1), (-0.62, -0.25, 0.75), 0.13, G)
    S(0.19, (0, -0.57, 1.62), (0.85, 0.55, 1.25), (0.05, 0.05, 0.06))
    for sx in (-1, 1): S(0.07, (sx * 0.36, -0.5, 1.5), (1.2, 0.4, 0.8), (1.0, 0.7, 0.75))
    eyes(1.84, -0.5, 0.27, 0.085); smile(1.38, -0.53, 0.09, tongue=False)
    return finish(2.45, maxw=3.0, turn=-26)
def b_square():
    """a plain thick blue square standing on one side, four equal sides and four sharp corners (v1, a red frame inside a frame, was read as a stamp)"""
    C = (0.2, 0.5, 0.98); L = 1.9
    B((0, 0, L / 2), (L, 0.34, L), C, bevel=0.03)
    for sx in (-1, 1):
        for sz in (-1, 1): B((sx * (L / 2 - 0.13), -0.18, L / 2 + sz * (L / 2 - 0.13)), (0.14, 0.03, 0.14), (0.55, 0.78, 1.0))          # a light dot in each corner
    face(L / 2 + 0.18, -0.19, 0.3, 0.16, mouth_dz=0.42, mr=0.16)
    return finish(2.0, maxw=2.6, turn=-40)
def b_circle():
    """a plain thick red disc standing on its edge, nothing on it but the face (v1 was read as a button)"""
    R_ = 0.98
    o = Cy(R_, 0.34, (0, 0, R_), (0.95, 0.2, 0.2), (R90, 0, 0), None, 64)
    for p_ in o.data.polygons:
        if len(p_.vertices) > 4: p_.use_smooth = False
    face(R_ + 0.18, -0.19, 0.3, 0.16, mouth_dz=0.42, mr=0.16)
    return finish(2.0, maxw=2.6, turn=-40)
BUILD = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_")}
