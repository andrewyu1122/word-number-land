# Shop decorations (Coins, shop and decorating): 40 static props, 8 per world, no faces, no animation.
# Render: blender -b --python tools/blender/render_decor.py -- dino_palm "$PWD/incoming/decor"   (or `all` names via tools/blender/rund.sh)
import random
exec(open(PIPE + "/builders_car.py", encoding="utf-8").read().split("# ------------------------------------------------------------------ the 16 vehicles")[0])
RR = random.Random(12)
STONE = (0.62, 0.62, 0.67); STONE2 = (0.74, 0.74, 0.79); STONED = (0.47, 0.48, 0.54); GRASS = (0.36, 0.68, 0.3); GRASSD = (0.24, 0.55, 0.24); LEAF = (0.3, 0.7, 0.28)
WOODC = (0.62, 0.4, 0.2); WOODD = (0.42, 0.26, 0.13); SAND = (0.95, 0.86, 0.6); DIRT = (0.5, 0.33, 0.18); WATER = (0.35, 0.72, 1.0); DKC = (0.16, 0.17, 0.2); REDC = (0.9, 0.14, 0.12)
def flatcaps(o):
    for p in o.data.polygons:
        if len(p.vertices) > 4: p.use_smooth = False
    return o
def glowm(o, c, e, rough=0.35): o.data.materials[0] = mat(c, rough, e).copy(); return o
def tube(a, b, r, c, verts=10):
    va, vb = Vector(a), Vector(b); d = vb - va
    return Cy(r, d.length, tuple((va + vb) / 2), c, tuple(d.to_track_quat('Z', 'Y').to_euler()), None, verts)
def chain(pts, r, c, ball=True):
    for a, b in zip(pts, pts[1:]): tube(a, b, r, c)
    if ball:
        for p in pts: S(r, tuple(p), (1, 1, 1), c, seg=12, ring=8)
def arcpts(c, R, a0, a1, n=10, plane="xz", Rz=None):
    out = []
    for k in range(n + 1):
        a = rad(a0 + (a1 - a0) * k / n); u, v = R * math.cos(a), (Rz or R) * math.sin(a)
        out.append((c[0] + u, c[1], c[2] + v) if plane == "xz" else (c[0], c[1] + u, c[2] + v))
    return out
def mound(c, rx, ry, h, x=0.0, y=0.0): return S(1.0, (x, y, 0.0), (rx, ry, h), c)
def bush(x, y, s=0.3, c=LEAF):
    for dx, dz, r in ((0, 0, 1.0), (-0.8, -0.1, 0.7), (0.8, -0.15, 0.75)): S(s * r, (x + dx * s, y, s * (0.7 + dz)), (1, 0.9, 0.85), c)
def flower(x, y, c, s=1.0): Cy(0.02 * s, 0.26 * s, (x, y, 0.13 * s), GRASSD, verts=6); S(0.08 * s, (x, y, 0.29 * s), (1, 1, 0.6), c); S(0.04 * s, (x, y, 0.32 * s), (1, 1, 0.7), "yellow")
def tree(x, y, s=1.0, c=LEAF):
    Cy(0.13 * s, 1.0 * s, (x, y, 0.5 * s), WOODD, verts=12); S(0.62 * s, (x, y, 1.4 * s), (1, 1, 0.92), c); S(0.42 * s, (x - 0.42 * s, y, 1.12 * s), (1, 1, 1), c); S(0.42 * s, (x + 0.42 * s, y - 0.1 * s, 1.18 * s), (1, 1, 1), c)
def portal(F, y_depth=0.6, HW=0.55, SH=0.62, x=0.0):
    """stone tunnel mouth facing -Y at y=F"""
    arch = [(-HW, 0), (HW, 0)] + [(HW * math.cos(math.pi * k / 16), SH + HW * math.sin(math.pi * k / 16)) for k in range(17)]
    Fp(arch, (x, F - 0.005, 0.0), 0.04, (0.03, 0.03, 0.05))
    for k in range(9):
        a = math.pi * k / 8; B((x + (HW + 0.16) * math.cos(a), F - 0.03, SH + (HW + 0.16) * math.sin(a)), (0.28, 0.16, 0.28), STONE2 if k % 2 == 0 else STONED, None, (0, R90 - a, 0), bevel=0.05)
    for sx in (-1, 1):
        for k in range(2): B((x + sx * (HW + 0.16), F - 0.03, 0.16 + k * 0.32), (0.28, 0.16, 0.3), STONED if k % 2 == 0 else STONE2, None, bevel=0.05)
def track(y0, y1, x=0.0, g=0.28):
    n = max(2, int(abs(y1 - y0) / 0.3))
    for sx in (-1, 1): B((x + sx * g, (y0 + y1) / 2, 0.07), (0.06, abs(y1 - y0), 0.07), "silver", bevel=0.015)
    for k in range(n): B((x, y0 + (y1 - y0) * (k + 0.5) / n, 0.03), (g * 2 + 0.3, 0.13, 0.06), WOODD, bevel=0.015)

# ------------------------------------------------------------------ Dino Island
def b_dino_palm():
    pts = [Vector((0.25 * math.sin(k * 0.32), 0, 0.36 * k)) for k in range(7)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])): tube(a, b, 0.17 - 0.012 * i, (0.6, 0.4, 0.2) if i % 2 else (0.5, 0.32, 0.15), 14); S(0.18 - 0.012 * i, tuple(a), (1, 1, 0.5), (0.45, 0.28, 0.13))
    top = pts[-1]
    for k in range(8):
        a = k * TAU / 8 + 0.2; d = Vector((math.cos(a), math.sin(a), 0)); p = [top + d * (0.3 * j) + Vector((0, 0, 0.28 * math.sin(j * 0.75) - 0.02 * j * j)) for j in range(6)]
        for j, (u, v) in enumerate(zip(p, p[1:])):
            o = tube(u, v, 0.2 - 0.03 * j, LEAF if k % 2 else (0.22, 0.6, 0.25), 8); o.scale = (1, 0.28, 1.25)
    for k in range(3): a = k * 2.1; S(0.13, tuple(top + Vector((0.16 * math.cos(a), 0.16 * math.sin(a), -0.12))), (1, 1, 1), (0.4, 0.25, 0.12))
    mound(SAND, 0.6, 0.6, 0.12)
def b_dino_fern():
    for k in range(11):
        a = k * TAU / 11; t = 0.5 + 0.25 * (k % 3); d = Vector((math.cos(a), math.sin(a), 0)); p = [d * (0.2 * j * t * 1.6) + Vector((0, 0, 0.75 * math.sin(j * 0.6) * (1.2 - 0.3 * (k % 2)))) for j in range(6)]
        for j, (u, v) in enumerate(zip(p, p[1:])):
            o = tube(u, v, 0.11 - 0.017 * j, LEAF if k % 2 else GRASSD, 8); o.scale = (1, 0.3, 1.2)
    mound(DIRT, 0.4, 0.4, 0.1)
def b_dino_rock():
    for (x, y, z, r, s, c) in [(0, 0, 0.42, 0.55, (1.2, 1, 0.8), STONE), (-0.62, -0.1, 0.26, 0.36, (1.1, 1, 0.75), STONED), (0.6, -0.15, 0.22, 0.3, (1.2, 1, 0.75), STONE2), (0.15, -0.5, 0.16, 0.22, (1.2, 1, 0.75), STONED)]: S(r, (x, y, z), s, c)
    S(0.3, (-0.1, 0, 0.8), (1.2, 1, 0.3), GRASS); flower(0.42, -0.45, "hotpink", 0.9)
def b_dino_bones():
    BN = (0.97, 0.93, 0.8); mound(DIRT, 1.3, 0.9, 0.22); mound((0.6, 0.42, 0.24), 0.9, 0.6, 0.27)
    for k in range(6):
        x = -0.75 + k * 0.3; R = 0.5 - 0.035 * abs(k - 2.2); chain(arcpts((x, 0.05, 0.12), R * 0.85, 12, 168, 10, "yz", R * 1.25), 0.045, BN)
        S(0.085, (x, 0.05, 0.12 + R * 1.25), (1.2, 1, 0.9), BN)
    tube((-0.95, 0.05, 0.7), (0.9, 0.05, 0.62), 0.05, BN)
    S(0.24, (-1.15, 0.0, 0.5), (1.2, 0.9, 0.85), BN); S(0.16, (-1.38, -0.02, 0.4), (1.3, 0.8, 0.7), BN); S(0.06, (-1.2, -0.2, 0.56), (1, 0.5, 1), DKC)
    tube((0.5, -0.75, 0.12), (1.05, -0.6, 0.12), 0.05, BN)
    for p in ((0.5, -0.75, 0.12), (1.05, -0.6, 0.12)): S(0.09, p, (1, 1, 1), BN)
def b_dino_nest():
    for k, (R, z) in enumerate([(0.62, 0.14), (0.58, 0.3), (0.5, 0.42)]): To(R, 0.17, (0, 0, z), WOODC if k % 2 else WOODD)
    for k in range(14): a = k * 0.9; tube((0.6 * math.cos(a), 0.6 * math.sin(a), 0.2 + 0.12 * (k % 3)), (0.6 * math.cos(a + 0.7), 0.6 * math.sin(a + 0.7), 0.3 + 0.1 * (k % 2)), 0.035, (0.75, 0.55, 0.3), 6)
    S(0.45, (0, 0, 0.25), (1, 1, 0.3), (0.8, 0.62, 0.36))
    for i, (x, y, c) in enumerate([(-0.2, 0.08, (0.98, 0.94, 0.8)), (0.2, 0.08, (0.8, 0.93, 0.85)), (0, -0.16, (0.99, 0.86, 0.8))]):
        S(0.2, (x, y, 0.52), (1, 1, 1.3), c, rot=(rad(8 * (i - 1)), rad(10 * (i - 1)), 0))
        for k in range(5): a = k * 1.3 + i; S(0.035, (x + 0.15 * math.cos(a), y - 0.1 - 0.05 * math.sin(a) ** 2, 0.52 + 0.14 * math.sin(a * 1.7)), (1, 0.5, 1), (0.55, 0.4, 0.3))
def b_dino_cave():
    for (x, y, z, r, s, c) in [(0, 0.5, 0.75, 1.15, (1.25, 1.0, 1.0), STONE), (-1.1, 0.45, 0.45, 0.75, (1.1, 1, 0.9), STONED), (1.15, 0.5, 0.5, 0.8, (1.1, 1, 0.9), (0.56, 0.55, 0.6)), (0.3, 0.7, 1.55, 0.6, (1.2, 1, 0.8), STONE2)]: S(r, (x, y, z), s, c)
    S(0.62, (0, -0.42, 0.42), (1.0, 0.35, 1.1), (0.03, 0.03, 0.05))
    for k in range(7): a = math.pi * k / 6; S(0.2, (0.72 * math.cos(a), -0.55, 0.38 + 0.78 * math.sin(a)), (1, 0.8, 1), STONE2 if k % 2 else STONED)
    for x in (-0.3, 0.05, 0.32): Co(0.07, 0.3, (x, -0.6, 0.95 - 0.1 * abs(x)), STONE2, (math.pi, 0, 0), None, 0.0, 8)
    S(0.5, (-0.2, 0.4, 1.85), (1.5, 1.1, 0.3), GRASS); S(0.4, (-1.2, 0.3, 1.05), (1.3, 1, 0.3), GRASS); bush(-1.5, -0.35, 0.3); bush(1.45, -0.4, 0.26, GRASSD)
    for sx in (-1, 1): S(0.07, (sx * 0.16, -0.5, 0.5), (1, 0.5, 1), (1, 0.95, 0.5)).data.materials.__setitem__(0, mat((1.0, 0.95, 0.5), 0.3, 3.0))   # two eyes glint in the dark
    flower(0.95, -0.7, "hotpink"); flower(-0.85, -0.75, "white"); mound(GRASSD, 2.0, 1.2, 0.1, 0, 0.1)
def b_dino_fall():
    for (x, y, z, sc, c) in [(0, 0.6, 0.9, (1.7, 0.9, 1.8), STONE), (-0.95, 0.55, 0.6, (0.9, 0.9, 1.2), STONED), (0.95, 0.6, 0.7, (0.9, 0.9, 1.4), (0.56, 0.55, 0.6)), (0.1, 0.75, 1.95, (1.2, 0.7, 0.7), STONE2)]: RB((x, y, z), sc, c, lv=2)
    wm = mat((0.6, 0.86, 1.0), 0.2, 0.35)
    o = B((0, 0.1, 1.2), (0.7, 0.14, 1.9), WATER, bevel=0.06); o.data.materials[0] = wm; o = B((0, 0.45, 2.16), (0.7, 0.8, 0.12), WATER, bevel=0.05); o.data.materials[0] = wm
    for x in (-0.2, 0.05, 0.24): B((x, 0.02, 1.2), (0.07, 0.04, 1.7), "white", bevel=0.02)
    flatcaps(Cy(1.15, 0.12, (0, -0.55, 0.1), WATER, verts=32)).scale = (1.25, 0.8, 1); To(1.15, 0.13, (0, -0.55, 0.08), STONED, scale=(1.25, 0.8, 1))
    for k in range(6): S(0.16 + 0.05 * (k % 2), (-0.4 + k * 0.16, -0.05 - 0.06 * (k % 2), 0.2), (1, 1, 0.8), "white")
    for k in range(7): a = k * 0.95; S(0.2 + 0.06 * (k % 2), (1.5 * math.cos(a), -0.55 + 1.0 * math.sin(a), 0.14), (1.1, 1, 0.8), STONE2 if k % 2 else STONE)
    S(0.5, (-0.9, 0.55, 1.3), (1.3, 1, 0.35), GRASS); S(0.5, (0.95, 0.6, 1.5), (1.3, 1, 0.35), GRASS); bush(-1.35, 0.1, 0.3); bush(1.4, 0.0, 0.28, GRASSD)
    S(0.16, (0.5, -0.7, 0.17), (1.3, 1, 0.2), (0.3, 0.72, 0.3)); S(0.07, (0.5, -0.7, 0.22), (1, 1, 0.7), "hotpink"); flower(-1.2, -0.9, "yellow"); flower(1.25, -0.85, "white")
def b_dino_mini():
    Co(1.5, 1.9, (0, 0, 0.95), (0.5, 0.33, 0.22), (0, 0, 0), None, 0.42, 28); Co(1.65, 0.5, (0, 0, 0.25), (0.42, 0.3, 0.2), (0, 0, 0), None, 1.2, 28)
    lv = mat((1.0, 0.4, 0.05), 0.3, 2.6)
    o = S(0.44, (0, 0, 1.88), (1, 1, 0.35), "orange"); o.data.materials[0] = lv
    for k in range(6):
        a = k * TAU / 6 + 0.3; L = 0.55 + 0.4 * (k % 2); d = Vector((math.cos(a), math.sin(a), 0)); p0 = Vector((0, 0, 1.86)) + d * 0.38; p1 = p0 + d * (L * 0.57) + Vector((0, 0, -L))
        o = tube(p0, p1, 0.1, "orange", 10); o.data.materials[0] = lv; o = S(0.13, tuple(p1), (1, 1, 1), "orange"); o.data.materials[0] = lv
    for i, (x, z, r) in enumerate([(0.05, 2.25, 0.3), (-0.18, 2.72, 0.38), (0.15, 3.25, 0.46), (-0.05, 3.85, 0.36)]): S(r, (x, 0, z), (1, 1, 0.9), (0.9 - 0.04 * i,) * 3)
    for k in range(7): a = k * 0.93; S(0.2 + 0.08 * (k % 2), (1.7 * math.cos(a), 1.7 * math.sin(a), 0.14), (1.1, 1, 0.8), STONED if k % 2 else (0.36, 0.27, 0.22))
    bush(-1.3, -1.2, 0.26); bush(1.5, -0.9, 0.22, GRASSD)
    for k in range(4): a = k * 1.6 + 0.4; o = S(0.07, (0.5 * math.cos(a), 0.5 * math.sin(a), 2.3 + 0.25 * k), (1, 1, 1), "orange"); o.data.materials[0] = lv

# ------------------------------------------------------------------ Coral Reef
def b_sea_coral():
    C1 = (1.0, 0.5, 0.42); C2 = (1.0, 0.66, 0.5)
    def br(p, d, L, r, n):
        q = p + d * L; tube(p, q, r, C1 if n % 2 else C2, 10); S(r * 1.25, tuple(q), (1, 1, 1), C2 if n % 2 else C1)
        if n > 0:
            for k in range(2 if n < 3 else 3):
                a = RR.uniform(0, TAU); nd = (d + Vector((math.cos(a), math.sin(a), 0.3)) * 0.75).normalized(); br(q, nd, L * 0.72, r * 0.74, n - 1)
    br(Vector((0, 0, 0.05)), Vector((0, 0, 1)), 0.55, 0.15, 3); mound(SAND, 0.6, 0.6, 0.13)
def b_sea_shell():
    C = (1.0, 0.86, 0.72); P = (1.0, 0.6, 0.62)
    for k in range(9):
        t = k / 8.0; r = 0.46 * (1 - t) ** 1.2 + 0.04; S(r, (0.72 * t - 0.1, 0, 0.42 + 0.34 * t), (0.8, 1, 1), C if k % 2 else (0.98, 0.76, 0.6), rot=(0, rad(-25), 0))
    S(0.44, (-0.34, -0.08, 0.4), (1.1, 0.75, 0.95), C); S(0.3, (-0.42, -0.34, 0.38), (1.0, 0.4, 0.8), P)
    for k in range(5): a = rad(200 + k * 35); Co(0.06, 0.2, (-0.3 + 0.48 * math.cos(a), -0.05, 0.42 - 0.44 * math.sin(a) * -1), C, (0, R90 - a, 0), None, 0.0, 8)
    mound(SAND, 0.8, 0.6, 0.1)
def b_sea_weed():
    for k in range(7):
        x = -0.4 + k * 0.135; y = 0.1 * math.sin(k * 2.0); H = 5 + (k * 3) % 4; c = (0.2, 0.62 + 0.05 * (k % 3), 0.32)
        for j in range(H): S(0.15, (x + 0.1 * math.sin(j * 1.1 + k), y, 0.14 + j * 0.26), (0.75, 0.3, 1.25), c, rot=(0, rad(18 * math.cos(j * 1.1 + k)), 0))
    mound(SAND, 0.65, 0.5, 0.12); S(0.1, (0.45, -0.3, 0.1), (1.2, 1, 0.7), STONE2)
def b_sea_bubble():
    gm = mat((0.7, 0.9, 1.0), 0.1, 0.25)
    for i, (x, z, r) in enumerate([(0, 0.3, 0.14), (0.16, 0.62, 0.19), (-0.1, 1.0, 0.25), (0.14, 1.5, 0.31), (-0.14, 2.05, 0.27), (0.1, 2.52, 0.19), (0.34, 1.05, 0.11), (-0.36, 1.55, 0.1)]):
        o = S(r, (x, 0.1 * math.sin(i * 2), z), (1, 1, 1), "glass"); o.data.materials[0] = gm; S(r * 0.24, (x - r * 0.42, 0.1 * math.sin(i * 2) - r * 0.6, z + r * 0.42), (1, 1, 1), "white", seg=10, ring=6)
    mound(SAND, 0.42, 0.4, 0.1); S(0.14, (0, 0, 0.1), (1.2, 1, 0.8), STONE)
def b_sea_anchor():
    RU = (0.62, 0.34, 0.2); RU2 = (0.75, 0.45, 0.25); mound(SAND, 0.95, 0.7, 0.14)
    par_ = E((0, 0, 0.1), None, "Tilt"); base = len(bpy.data.objects)
    before = set(bpy.data.objects)
    tube((0, 0, 0.25), (0, 0, 1.75), 0.085, RU, 12); To(0.17, 0.055, (0, 0, 1.92), RU2, (R90, 0, 0)); tube((-0.45, 0, 1.6), (0.45, 0, 1.6), 0.06, RU2)
    for sx in (-1, 1): S(0.09, (sx * 0.45, 0, 1.6), (1, 1, 1), RU2)
    chain(arcpts((0, 0, 0.82), 0.72, 205, 335, 10), 0.085, RU)
    for sx in (-1, 1): Co(0.2, 0.36, (sx * 0.7, 0, 0.6), RU2, (0, rad(sx * 28), 0), None, 0.0, 4)
    for o in set(bpy.data.objects) - before:
        if o.parent is ROOT: par(o, par_)
    par_.rotation_euler = (0, rad(16), 0)
    for k in range(4): S(0.05, (-0.5 + 0.3 * k, -0.4, 0.12), (1.3, 1, 0.6), (1.0, 0.75, 0.75))
def b_sea_pearl():
    SH = (1.0, 0.8, 0.86); IN = (1.0, 0.93, 0.95)
    S(0.75, (0, 0, 0.22), (1.1, 0.95, 0.38), SH); S(0.66, (0, 0, 0.3), (1.08, 0.92, 0.22), IN)
    top = E((0, 0.62, 0.36), None, "Lid"); S(0.75, (0, 0, 0.42), (1.1, 0.95, 0.36), SH, top); S(0.66, (0, 0, 0.34), (1.08, 0.92, 0.2), IN, top)
    for k in range(7): a = rad(-60 + k * 20); tube((0, 0.55, 0.62), (0.78 * math.sin(a), 0.6 - 0.72 * math.cos(a), 0.6), 0.03, (0.95, 0.66, 0.76), 6).parent = None
    for o in list(bpy.data.objects):
        if o.parent is None and o.type == 'MESH': par(o, top)
    top.rotation_euler = (rad(-58), 0, 0)
    o = S(0.26, (0, -0.05, 0.56), (1, 1, 1), "white"); o.data.materials[0] = mat((1.0, 0.98, 1.0), 0.12, 0.5); S(0.06, (-0.1, -0.2, 0.68), (1, 1, 1), "white")
    mound(SAND, 1.0, 0.85, 0.1)
def b_sea_chest():
    BR = (0.55, 0.32, 0.14); GD = mat((1.0, 0.78, 0.12), 0.3, 1.2)
    mound(SAND, 1.5, 1.1, 0.14)
    B((0, 0, 0.5), (1.5, 0.95, 0.72), BR, bevel=0.06)
    for sx in (-1, 0, 1): B((sx * 0.62, 0, 0.5), (0.14, 0.99, 0.76), "gold", bevel=0.03)
    B((0, -0.49, 0.6), (0.24, 0.06, 0.26), "gold", bevel=0.03)
    lid = E((0, 0.47, 0.86), None, "Lid"); o = Cy(0.475, 1.5, (0, 0, 0.86), BR, (0, R90, 0), lid, 20)
    for sx in (-1, 0, 1): Cy(0.5, 0.14, (sx * 0.62, 0, 0.86), "gold", (0, R90, 0), lid, 20)
    lid.rotation_euler = (rad(-78), 0, 0)
    B((0, 0, 0.86), (1.44, 0.9, 0.06), (0.25, 0.13, 0.05))
    o = S(0.6, (0, 0, 0.82), (1.1, 0.66, 0.42), "gold"); o.data.materials[0] = GD
    for k in range(16):
        x = RR.uniform(-0.55, 0.55); y = RR.uniform(-0.3, 0.3); o = flatcaps(Cy(0.11, 0.035, (x, y, 1.0 + 0.1 * (1 - abs(x))), "gold", (RR.uniform(-0.5, 0.5), RR.uniform(-0.5, 0.5), 0), None, 14)); o.data.materials[0] = GD
    for (x, y, c) in [(-0.3, -0.1, (0.9, 0.15, 0.3)), (0.25, 0.0, (0.2, 0.8, 0.95)), (0.0, -0.2, (0.5, 0.9, 0.35))]:
        o = Co(0.13, 0.16, (x, y, 1.2), c, (0, 0, 0), None, 0.0, 6); o.data.materials[0] = mat(c, 0.15, 0.6)
    for k in range(7):
        a = rad(-66 + k * 22); o = Co(0.015, 0.6, (0.95 * math.sin(a), -0.2, 1.3 + 0.75 * math.cos(a)), "gold", (0, a, 0), None, 0.06, 8); o.data.materials[0] = mat((1.0, 0.88, 0.35), 0.4, 1.5)
    for (x, y) in [(-1.0, -0.6), (-0.8, -0.85), (0.95, -0.7), (1.15, -0.4), (0.3, -0.9)]: o = flatcaps(Cy(0.11, 0.035, (x, y, 0.13), "gold", (0.2, 0.1, 0), None, 14)); o.data.materials[0] = GD
    S(0.15, (1.2, 0.3, 0.16), (1, 1, 0.8), (1.0, 0.7, 0.75)); chain([(-1.15, 0.2, 0.1), (-1.25, 0.25, 0.5), (-1.12, 0.3, 0.9)], 0.07, (0.2, 0.62, 0.32))
def b_sea_wreck():
    HU = (0.52, 0.33, 0.17); HU2 = (0.42, 0.26, 0.13); mound(SAND, 2.0, 1.3, 0.2)
    piv = E((0, 0, 0.2), None, "Boat"); before = set(bpy.data.objects)
    S(1.0, (0, 0, 0.55), (1.75, 0.72, 0.62), HU); B((0, 0, 0.72), (2.9, 1.2, 0.1), (0.66, 0.46, 0.25), bevel=0.04)
    for k in range(5): B((-1.2 + k * 0.6, -0.71, 0.5), (0.5, 0.05, 0.12), HU2, bevel=0.02)
    for z in (0.3, 0.5): B((0, -0.66, z), (2.6, 0.05, 0.05), HU2)
    S(0.24, (0.6, -0.66, 0.42), (1.2, 0.3, 1), (0.03, 0.03, 0.05))
    Co(0.5, 0.9, (1.95, 0, 0.62), HU, (0, R90, 0), None, 0.0, 4)
    tube((-0.2, 0, 0.7), (-0.2, 0, 2.3), 0.07, HU2, 10); tube((-0.75, 0, 1.9), (0.35, 0, 1.9), 0.045, HU2)
    Fp([(-0.5, 0), (0.5, 0), (0.42, -0.5), (0.2, -0.36), (0.05, -0.75), (-0.2, -0.45), (-0.45, -0.7)], (-0.2, -0.03, 1.86), 0.03, (0.95, 0.92, 0.8))
    Fp([(0, 0), (0.42, 0.12), (0, 0.26)], (-0.2, 0, 2.02), 0.03, REDC)
    B((0.9, 0.15, 0.95), (0.6, 0.6, 0.4), (0.66, 0.46, 0.25), bevel=0.05)
    for o in set(bpy.data.objects) - before:
        if o.parent is ROOT: par(o, piv)
    piv.rotation_euler = (rad(14), rad(-13), 0)
    Cy(0.2, 0.4, (-1.5, -0.8, 0.26), WOODC, (0, rad(70), rad(20)), None, 14)
    for (x, y, h) in [(1.5, -0.7, 4), (1.65, -0.5, 3), (-1.75, 0.3, 4)]:
        for j in range(h): S(0.13, (x + 0.08 * math.sin(j * 1.2), y, 0.2 + j * 0.24), (0.75, 0.3, 1.25), (0.2, 0.64, 0.32))
    S(0.13, (-0.6, -0.95, 0.14), (1.3, 1.3, 0.4), (1.0, 0.55, 0.4)); S(0.16, (0.5, -1.0, 0.16), (1.2, 1, 0.8), STONE2)

# ------------------------------------------------------------------ Horse Ranch
def bale(x, y, z, rot=0.0):
    B((x, y, z), (0.9, 0.55, 0.5), "straw", None, (0, 0, rad(rot)), bevel=0.07)
    for sx in (-1, 1): B((x + sx * 0.24 * math.cos(rad(rot)), y + sx * 0.24 * math.sin(rad(rot)), z), (0.05, 0.57, 0.52), (0.8, 0.6, 0.28), None, (0, 0, rad(rot)), bevel=0.01)
def b_horse_hay():
    bale(-0.48, 0, 0.25, 6); bale(0.48, 0.03, 0.25, -5); bale(0, 0, 0.75, 14)
    for k in range(6): tube((RR.uniform(-0.8, 0.8), -0.35, 0.03), (RR.uniform(-0.9, 0.9), -0.55, 0.05), 0.02, "straw", 6)
def b_horse_carrot():
    B((0, 0, 0.1), (1.5, 1.1, 0.22), DIRT, bevel=0.1)
    for r_ in (-0.26, 0.26): S(0.3, (0, r_, 0.2), (2.3, 0.6, 0.32), (0.42, 0.27, 0.14))
    for i in range(3):
        for r_ in (-0.26, 0.26):
            x = -0.45 + i * 0.45; Co(0.1, 0.24, (x, r_, 0.3), (1.0, 0.5, 0.08), (math.pi, 0, 0), None, 0.07, 12); S(0.1, (x, r_, 0.42), (1, 1, 0.5), (1.0, 0.5, 0.08))
            for k in range(4): a = k * TAU / 4 + i; Co(0.045, 0.34, (x + 0.06 * math.cos(a), r_ + 0.06 * math.sin(a), 0.6), LEAF, (rad(14 * math.sin(a)), rad(-14 * math.cos(a)), 0), None, 0.0, 6)
def b_horse_flag():
    for sx in (-1, 1): Cy(0.045, 1.7, (sx * 1.0, 0, 0.85), "white", verts=10); S(0.09, (sx * 1.0, 0, 1.74), (1, 1, 1), REDC); Cy(0.14, 0.08, (sx * 1.0, 0, 0.04), STONE, verts=14)
    fc = [(0.95, 0.25, 0.3), (1, 0.8, 0.2), (0.3, 0.7, 0.95), (0.4, 0.8, 0.4), (0.95, 0.5, 0.8), (1, 0.55, 0.15), (0.6, 0.4, 0.9)]
    pts = [(-1.0 + 2.0 * k / 14, 0, 1.66 - 0.36 * math.sin(math.pi * k / 14)) for k in range(15)]; chain(pts, 0.012, DKC, False)
    for k in range(7): x, _, z = pts[2 * k + 1]; Fp([(-0.13, 0), (0.13, 0), (0, -0.3)], (x, 0, z), 0.02, fc[k])
def b_horse_jump():
    for sx in (-1, 1):
        B((sx * 0.9, 0, 0.6), (0.14, 0.14, 1.2), "white", bevel=0.03); S(0.13, (sx * 0.9, 0, 1.26), (1, 1, 1), REDC); B((sx * 0.9, 0, 0.04), (0.2, 0.7, 0.08), "white", bevel=0.02)
    for z in (0.34, 0.66, 0.98):
        for k in range(6): Cy(0.055, 0.28, (-0.7 + k * 0.28, 0, z), REDC if k % 2 == 0 else "white", (0, R90, 0), None, 12)
    flower(-0.4, -0.3, "yellow"); flower(0.3, -0.34, "hotpink")
def b_horse_trough():
    B((0, 0, 0.5), (1.6, 0.7, 0.5), WOODC, bevel=0.06); B((0, 0, 0.74), (1.44, 0.54, 0.04), WATER);
    for z in (0.38, 0.62): B((0, -0.36, z), (1.62, 0.03, 0.04), WOODD)
    for sx in (-1, 1):
        B((sx * 0.6, 0, 0.14), (0.16, 0.8, 0.28), WOODD, bevel=0.03); B((sx * 0.8, 0, 0.5), (0.05, 0.74, 0.54), (0.3, 0.3, 0.34), bevel=0.01)
    o = S(0.1, (0.3, -0.1, 0.77), (1.5, 1, 0.2), "white"); B((-0.95, 0.2, 0.55), (0.06, 0.06, 1.1), STONED); tube((-0.95, 0.2, 1.06), (-0.7, 0.1, 1.06), 0.035, STONED); tube((-0.7, 0.1, 1.06), (-0.7, 0.1, 0.9), 0.035, STONED)
def b_horse_apple():
    Cy(0.2, 1.3, (0, 0, 0.65), WOODD, verts=14); tube((0, 0, 0.9), (0.5, 0, 1.4), 0.09, WOODD); tube((0, 0, 1.0), (-0.45, 0.1, 1.45), 0.09, WOODD)
    for (x, y, z, r) in [(0, 0, 2.0, 0.85), (-0.7, 0.05, 1.7, 0.6), (0.72, -0.05, 1.75, 0.62), (0.2, 0.2, 2.6, 0.55), (-0.35, -0.2, 2.45, 0.5)]: S(r, (x, y, z), (1, 1, 0.92), LEAF if z < 2.3 else (0.36, 0.76, 0.32))
    for k in range(13):
        a = k * 2.4; x = 0.95 * math.cos(a) * (0.6 + 0.4 * ((k * 7) % 5) / 4); z = 1.55 + 1.2 * ((k * 5) % 7) / 6
        S(0.115, (x, -0.55 - 0.25 * math.cos(a * 0.5) ** 2 + 0.3 * abs(x), z), (1, 1, 0.95), (0.92, 0.12, 0.1))
    for (x, y) in [(-0.5, -0.5), (0.45, -0.6), (0.75, -0.2)]: S(0.115, (x, y, 0.11), (1, 1, 0.95), (0.92, 0.12, 0.1))
    mound(GRASS, 1.0, 0.9, 0.08)
def b_horse_cup():
    G = mat((1.0, 0.76, 0.1), 0.25, 0.35)
    for (x, w, h, c, n) in [(0, 0.9, 0.75, (0.25, 0.55, 0.95), "1"), (-0.85, 0.8, 0.5, (0.9, 0.9, 0.95), "2"), (0.85, 0.8, 0.34, (0.92, 0.5, 0.25), "3")]:
        B((x, 0, h / 2), (w, 0.8, h), c, bevel=0.05); txt(n, (x, -0.42, h / 2), 0.36, "white" if n == "1" else DKC)
    B((0, 0, 0.72), (1.0, 0.86, 0.08), "white", bevel=0.03)
    parts = [flatcaps(Cy(0.3, 0.1, (0, 0, 0.83), "gold", verts=20)), Cy(0.07, 0.36, (0, 0, 1.03), "gold", verts=12), S(0.11, (0, 0, 1.08), (1, 1, 1), "gold"),
             Co(0.14, 0.62, (0, 0, 1.5), "gold", (0, 0, 0), None, 0.42, 24), To(0.42, 0.045, (0, 0, 1.81), "gold")]
    for sx in (-1, 1): parts.append(To(0.19, 0.04, (sx * 0.44, 0, 1.52), "gold", (R90, 0, 0)))
    parts.append(Fp(starpts(0.17, 0.075), (0, -0.33, 1.52), 0.04, "white"))
    for o in parts[:-1]: o.data.materials[0] = G
    for sx, c in ((-1, (0.3, 0.6, 0.95)), (1, REDC)):
        Cy(0.13, 0.03, (sx * 0.85, -0.3, 0.75 if sx < 0 else 0.6), c, (R90, 0, 0), None, 16)
    for k in range(5): a = rad(-60 + 30 * k); o = Fp(starpts(0.09, 0.04), (0.8 * math.sin(a), 0, 1.75 + 0.6 * math.cos(a)), 0.03, "gold"); o.data.materials[0] = mat((1.0, 0.85, 0.2), 0.3, 1.5)
def b_horse_merry():
    Cy(1.5, 0.22, (0, 0, 0.11), (0.3, 0.55, 0.95), verts=32); Cy(1.42, 0.08, (0, 0, 0.25), (1, 0.93, 0.75), verts=32); Cy(0.2, 2.2, (0, 0, 1.3), "gold", verts=16)
    for z in (0.7, 1.2, 1.7): To(0.21, 0.04, (0, 0, z), REDC)
    cone = Co(1.62, 0.8, (0, 0, 2.75), "white", (0, 0, 0), None, 0.1, 16)
    cone.data.materials.append(mat(REDC))
    for i, p in enumerate(cone.data.polygons):
        p.use_smooth = False
        if len(p.vertices) == 4 and i % 2 == 0: p.material_index = 1
    Cy(1.62, 0.16, (0, 0, 2.3), (1.0, 0.8, 0.15), verts=32); S(0.16, (0, 0, 3.22), (1, 1, 1), "gold"); Fp([(0, 0), (0.34, 0.1), (0, 0.22)], (0, 0, 3.3), 0.02, REDC); Cy(0.02, 0.4, (0, 0, 3.4), "gold", verts=6)
    bm = mat((1.0, 0.95, 0.6), 0.3, 2.0)
    for k in range(16): a = k * TAU / 16; o = S(0.07, (1.62 * math.cos(a), 1.62 * math.sin(a), 2.2), (1, 1, 1), "cream"); o.data.materials[0] = bm
    HC = [(1.0, 0.6, 0.75), (0.6, 0.85, 1.0), (1.0, 0.85, 0.4), (0.7, 0.6, 1.0), (0.6, 0.9, 0.7), (1.0, 0.7, 0.5)]
    for k in range(6):
        a = k * TAU / 6 + 0.5; x, y = 1.05 * math.cos(a), 1.05 * math.sin(a); z = 0.95 + 0.22 * (k % 2); t = Vector((-math.sin(a), math.cos(a), 0)); c = HC[k]
        Cy(0.035, 2.0, (x, y, 1.3), "gold", verts=8)
        S(0.24, (x, y, z), (1, 1, 1), c).scale = (0.8, 0.8, 0.75); o = S(0.26, (x, y, z), (1.45, 0.75, 0.8), c, rot=(0, 0, a + R90))
        hp = Vector((x, y, z)) + t * 0.36; S(0.15, tuple(hp + Vector((0, 0, 0.26))), (1, 1, 1), c); S(0.1, tuple(hp + t * 0.14 + Vector((0, 0, 0.2))), (1, 1, 1), c)
        tube(Vector((x, y, z)) + t * 0.25, hp + Vector((0, 0, 0.22)), 0.09, c)
        for s in (-1, 1): tube(Vector((x, y, z - 0.1)) + t * (0.22 * s), Vector((x, y, z - 0.42)) + t * (0.3 * s), 0.05, c, 8)
        S(0.1, tuple(Vector((x, y, z + 0.08)) - t * 0.36), (1, 1, 1.3), "white"); B((x, y, z + 0.2), (0.22, 0.22, 0.06), REDC, None, (0, 0, a), bevel=0.02)

# ------------------------------------------------------------------ Car City
def cone(x, y, s=1.0):
    O = (1.0, 0.45, 0.08); Co(0.2 * s, 0.62 * s, (x, y, 0.35 * s), O, (0, 0, 0), None, 0.04 * s, 20); B((x, y, 0.03 * s), (0.52 * s, 0.52 * s, 0.06 * s), O, bevel=0.02)
    Co(0.153 * s, 0.14 * s, (x, y, 0.3 * s), "white", (0, 0, 0), None, 0.11 * s, 20)
def b_car_cone(): cone(-0.5, 0.1); cone(0.5, 0.15); cone(0.0, -0.35, 1.1)
def b_car_sign():
    Cy(0.05, 1.5, (0, 0, 0.75), "silver", verts=10); Cy(0.2, 0.08, (0, 0, 0.04), STONE, verts=16)
    flatcaps(Cy(0.56, 0.06, (0, -0.03, 1.75), "white", (R90, rad(22.5), 0), None, 8)); flatcaps(Cy(0.5, 0.07, (0, -0.045, 1.75), REDC, (R90, rad(22.5), 0), None, 8))
    txt("STOP", (0, -0.1, 1.75), 0.3, "white", None, (R90, 0, 0), 0.01)
def b_car_light():
    Cy(0.07, 1.5, (0, 0, 0.75), DKC, verts=12); Cy(0.24, 0.1, (0, 0, 0.05), STONE, verts=16); B((0, 0, 2.05), (0.5, 0.36, 1.2), DKC, bevel=0.08)
    for k, (c, e) in enumerate([((1, 0.15, 0.12), 0.5), ((1, 0.8, 0.1), 0.5), ((0.2, 0.95, 0.35), 2.5)]):
        o = S(0.15, (0, -0.17, 2.42 - k * 0.37), (1, 0.5, 1), c); o.data.materials[0] = mat(c, 0.3, e); B((0, -0.24, 2.56 - k * 0.37), (0.36, 0.16, 0.04), DKC, bevel=0.01)
def b_car_ramp():
    prof = [(0, 0), (2.4, 0), (2.4, 1.15), (2.1, 0.86), (1.7, 0.56), (1.2, 0.32), (0.6, 0.12)]
    o = Fp(prof, (-1.2, 0, 0), 1.3, (0.95, 0.3, 0.2)); top = [(0, 0.03), (0.6, 0.15), (1.2, 0.35), (1.7, 0.59), (2.1, 0.89), (2.4, 1.18)]
    for k, (a, b) in enumerate(zip(top, top[1:])):
        va = Vector((a[0] - 1.2, 0, a[1])); vb = Vector((b[0] - 1.2, 0, b[1])); d = vb - va
        B(tuple((va + vb) / 2), (d.length + 0.02, 1.36, 0.05), "yellow" if k % 2 == 0 else DKC, None, (0, -math.atan2(d.z, d.x), 0))
    for sy in (-1, 1):
        Fp([(0.1, 0.03), (1.5, 0.12), (1.0, 0.2), (1.9, 0.4), (1.2, 0.36), (2.2, 0.7), (1.0, 0.42), (0.1, 0.3)], (-1.15, sy * 0.66, 0.0), 0.02, (1.0, 0.75, 0.1))
        B((1.2, sy * 0.7, 0.58), (0.08, 0.08, 1.16), STONED, bevel=0.02)
    Cy(0.03, 1.1, (1.26, -0.72, 1.65), "white", verts=8)
    for i in range(4):
        for j in range(3): B((1.3 + 0.12 * i + 0.06, -0.72, 2.12 - 0.12 * j), (0.12, 0.02, 0.12), DKC if (i + j) % 2 == 0 else "white")
    cone(-1.5, -0.95, 0.6)
def b_car_gas():
    B((0, 0, 0.08), (2.6, 1.5, 0.16), STONE2, bevel=0.05)
    for sx in (-1, 1): Cy(0.09, 2.3, (sx * 1.05, 0.35, 1.3), "white", verts=12)
    B((0, 0.1, 2.5), (2.9, 1.7, 0.26), REDC, bevel=0.07); B((0, 0.1, 2.5), (2.93, 1.73, 0.08), "white"); o = B((0, 0.1, 2.36), (1.6, 0.9, 0.04), "cream"); o.data.materials[0] = mat((1.0, 0.96, 0.75), 0.4, 1.2)
    B((0, 0.0, 0.84), (0.7, 0.5, 1.36), "yellow", bevel=0.09); B((0, 0.0, 1.56), (0.76, 0.56, 0.14), REDC, bevel=0.04); B((0, -0.26, 1.1), (0.46, 0.03, 0.34), "glass", bevel=0.02)
    S(0.1, (0, -0.27, 0.62), (1, 0.4, 1.3), REDC); chain([(0.36, 0, 1.2), (0.6, -0.15, 0.6), (0.52, -0.3, 0.36), (0.44, -0.3, 0.9)], 0.035, DKC); B((0.42, -0.31, 1.0), (0.1, 0.1, 0.24), DKC, bevel=0.03)
    Cy(0.05, 1.9, (-1.6, -0.5, 0.95), "white", verts=10); flatcaps(Cy(0.36, 0.1, (-1.6, -0.5, 2.05), REDC, (R90, 0, 0), None, 24)); S(0.15, (-1.6, -0.57, 2.0), (1, 0.3, 1.4), "yellow")
    cone(1.5, -0.7, 0.55); To(0.2, 0.09, (1.05, 0.2, 0.26), DKC); To(0.2, 0.09, (1.05, 0.2, 0.44), DKC)
def b_car_wash():
    BL = (0.25, 0.6, 0.98); B((0, 0, 0.06), (2.8, 1.6, 0.12), STONE2, bevel=0.04)
    for sx in (-1, 1): B((sx * 1.2, 0.1, 1.15), (0.32, 1.3, 2.1), BL, bevel=0.08)
    B((0, 0.1, 2.35), (2.8, 1.4, 0.44), BL, bevel=0.1); B((0, 0.72, 1.15), (2.2, 0.06, 2.1), (0.12, 0.2, 0.4)); B((0, -0.62, 2.72), (1.8, 0.14, 0.56), "white", bevel=0.06)
    gm = mat((0.7, 0.9, 1.0), 0.1, 0.3)
    for k in range(5): o = S(0.13 + 0.04 * (k % 2), (-0.6 + k * 0.3, -0.72, 2.72 + 0.07 * math.sin(k * 2)), (1, 0.4, 1), "sky"); o.data.materials[0] = mat((0.4, 0.75, 1.0), 0.2, 0.2)
    for sx in (-1, 1):
        for k in range(7): flatcaps(Cy(0.3, 0.26, (sx * 0.72, -0.15, 0.3 + k * 0.26), (0.95, 0.3, 0.5) if k % 2 else (1, 0.85, 0.25), verts=18))
    for k in range(7): flatcaps(Cy(0.24, 0.24, (-0.72 + k * 0.24, -0.3, 1.98), (0.3, 0.8, 0.9) if k % 2 else "white", (0, R90, 0), None, 18))
    for (x, y, z, r) in [(-1.55, -0.7, 0.3, 0.2), (-1.4, -0.85, 0.72, 0.14), (1.5, -0.75, 0.4, 0.24), (1.3, -0.95, 0.9, 0.15), (1.72, -0.5, 1.1, 0.12), (-1.7, -0.4, 1.2, 0.11), (0.2, -0.95, 0.25, 0.16), (-0.3, -1.0, 0.6, 0.11), (1.0, -0.6, 3.05, 0.14), (-1.05, -0.6, 3.1, 0.18), (-0.7, -0.6, 3.4, 0.1)]:
        o = S(r, (x, y, z), (1, 1, 1), "glass"); o.data.materials[0] = gm; S(r * 0.25, (x - r * 0.4, y - r * 0.6, z + r * 0.4), (1, 1, 1), "white", seg=10, ring=6)
def b_car_shop():
    W = (1.0, 0.78, 0.3); RF = (0.3, 0.5, 0.85)
    B((0, 0.3, 1.0), (2.8, 1.8, 2.0), W, bevel=0.06); Fp([(-1.55, 0), (1.55, 0), (0, 0.95)], (0, 0.3, 2.0), 2.0, RF); Fp([(-1.3, 0), (1.3, 0), (0, 0.8)], (0, -0.62, 2.0), 0.06, W)
    B((-0.45, -0.61, 0.78), (1.5, 0.06, 1.56), (0.07, 0.08, 0.12)); B((-0.45, -0.64, 1.38), (1.5, 0.08, 0.4), (0.82, 0.84, 0.9), bevel=0.02)
    for k in range(3): B((-0.45, -0.69, 1.25 + k * 0.13), (1.5, 0.02, 0.02), STONED)
    B((-0.45, -0.62, 1.62), (1.7, 0.1, 0.12), "white", bevel=0.02)
    for sx in (-1, 1): B((-0.45 + sx * 0.82, -0.62, 0.8), (0.12, 0.1, 1.6), "white", bevel=0.02)
    B((0.9, -0.61, 1.15), (0.6, 0.06, 0.6), "white", bevel=0.02); B((0.9, -0.64, 1.15), (0.48, 0.06, 0.48), "glass", bevel=0.02)
    B((0, -0.66, 2.3), (1.3, 0.08, 0.44), REDC, bevel=0.05); tube((-0.35, -0.72, 2.2), (0.3, -0.72, 2.4), 0.05, "silver"); To(0.1, 0.04, (0.36, -0.72, 2.42), "silver", (R90, 0, 0)); S(0.07, (-0.38, -0.72, 2.19), (1, 1, 1), "silver")
    for k in range(3): To(0.23, 0.1, (1.05, -1.0, 0.11 + 0.2 * k), DKC); Cy(0.12, 0.05, (1.05, -1.0, 0.11 + 0.2 * k), "lgrey", verts=12)
    To(0.23, 0.1, (1.55, -0.85, 0.3), DKC, (rad(72), 0, rad(20))); B((-1.65, -0.85, 0.16), (0.5, 0.3, 0.3), REDC, bevel=0.05); B((-1.65, -0.85, 0.34), (0.3, 0.06, 0.06), DKC)
    Cy(0.12, 0.3, (-1.2, -1.0, 0.15), (0.2, 0.6, 0.9), verts=14); Co(0.05, 0.14, (-1.2, -1.0, 0.36), "yellow", (0, 0, 0), None, 0.02, 10); cone(1.7, -0.3, 0.5)
    B((0.8, 0.5, 2.7), (0.3, 0.3, 0.7), REDC, bevel=0.04); B((0, 0.3, 0.04), (3.0, 2.4, 0.08), STONE2, bevel=0.03)
def b_car_wheel():
    Z = 2.5; R = 1.75; W = "white"
    B((0, 0.1, 0.08), (3.0, 1.3, 0.16), (0.3, 0.55, 0.95), bevel=0.05)
    for sy in (-1, 1):
        for sx in (-1, 1): tube((sx * 1.1, sy * 0.38 + 0.1, 0.12), (0, sy * 0.3 + 0.1, Z), 0.07, (0.9, 0.3, 0.45))
        To(R, 0.055, (0, sy * 0.22 + 0.1, Z), W, (R90, 0, 0)); To(R * 0.5, 0.04, (0, sy * 0.22 + 0.1, Z), W, (R90, 0, 0))
        for k in range(8): a = k * TAU / 8 + 0.2; tube((0, sy * 0.22 + 0.1, Z), (R * math.cos(a), sy * 0.22 + 0.1, Z + R * math.sin(a)), 0.025, W, 6)
    Cy(0.2, 0.8, (0, 0.1, Z), REDC, (R90, 0, 0), None, 16); o = Fp(starpts(0.24, 0.1), (0, -0.32, Z), 0.04, "gold")
    gc = [(0.95, 0.25, 0.3), (1, 0.8, 0.2), (0.3, 0.7, 0.95), (0.4, 0.8, 0.4), (0.95, 0.5, 0.8), (1, 0.55, 0.15), (0.6, 0.4, 0.9), (0.3, 0.8, 0.8)]
    for k in range(8):
        a = k * TAU / 8 + 0.2; x, z = R * math.cos(a), Z + R * math.sin(a); tube((x, -0.12, z), (x, 0.32, z), 0.03, W, 6)
        B((x, 0.1, z - 0.26), (0.46, 0.36, 0.3), gc[k], bevel=0.07); B((x, 0.1, z - 0.06), (0.52, 0.42, 0.06), W, bevel=0.02)
        for s in (-1, 1): tube((x + s * 0.18, 0.1, z - 0.1), (x, 0.1, z), 0.015, W, 6)
    B((-1.15, -0.55, 0.5), (0.5, 0.45, 0.7), (1.0, 0.8, 0.2), bevel=0.05); Fp([(-0.36, 0), (0.36, 0), (0, 0.3)], (-1.15, -0.55, 0.85), 0.56, REDC); B((-1.15, -0.78, 0.58), (0.3, 0.03, 0.26), "glass")
    bm = mat((1.0, 0.95, 0.6), 0.3, 2.0)
    for k in range(16): a = k * TAU / 16; o = S(0.05, (R * math.cos(a), -0.14, Z + R * math.sin(a)), (1, 1, 1), "cream"); o.data.materials[0] = bm

# ------------------------------------------------------------------ Train Station
def b_train_bench():
    for sx in (-1, 1):
        B((sx * 0.6, 0, 0.22), (0.07, 0.5, 0.44), DKC, bevel=0.02); B((sx * 0.6, 0.22, 0.62), (0.07, 0.07, 0.8), DKC, bevel=0.02, rot=(rad(-8), 0, 0)); tube((sx * 0.6, -0.25, 0.44), (sx * 0.6, 0.2, 0.66), 0.03, DKC)
    for k in range(3): B((0, -0.16 + k * 0.17, 0.46), (1.5, 0.14, 0.05), WOODC, bevel=0.02)
    for k in range(3): B((0, 0.24 + 0.03 * k, 0.66 + k * 0.16), (1.5, 0.05, 0.13), WOODC, bevel=0.02, rot=(rad(-8), 0, 0))
def b_train_signal():
    Cy(0.07, 2.0, (0, 0, 1.0), DKC, verts=12); Cy(0.24, 0.1, (0, 0, 0.05), STONE, verts=16)
    for k in range(4): Cy(0.075, 0.2, (0, 0, 0.3 + k * 0.4), "white", verts=12)
    B((0, 0, 2.35), (0.48, 0.3, 0.86), DKC, bevel=0.08); B((0, 0, 2.82), (0.6, 0.4, 0.07), DKC, bevel=0.02)
    for k, (c, e) in enumerate([((1, 0.15, 0.12), 0.5), ((0.2, 0.95, 0.35), 2.5)]):
        o = S(0.15, (0, -0.14, 2.56 - k * 0.4), (1, 0.5, 1), c); o.data.materials[0] = mat(c, 0.3, e); B((0, -0.2, 2.7 - k * 0.4), (0.34, 0.14, 0.04), DKC, bevel=0.01)
    for k in range(5): tube((0.12, 0.1, 0.4 + k * 0.3), (0.3, 0.1, 0.4 + k * 0.3), 0.015, "silver", 6)
    tube((0.3, 0.1, 0.3), (0.3, 0.1, 1.7), 0.015, "silver", 6)
def b_train_balloon():
    Cy(0.06, 1.1, (0, 0, 0.55), WOODC, verts=10); Cy(0.2, 0.08, (0, 0, 0.04), STONE, verts=14); S(0.09, (0, 0, 1.12), (1, 1, 1), "gold")
    bc = [(0.95, 0.25, 0.3), (1, 0.8, 0.2), (0.3, 0.7, 0.95), (0.4, 0.8, 0.4), (0.95, 0.5, 0.8), (0.6, 0.4, 0.9), (1, 0.55, 0.15)]
    for k in range(7):
        a = k * TAU / 7; r = 0.42 if k else 0.0; p = (r * math.cos(a), 0.6 * r * math.sin(a), 2.15 + 0.22 * (k % 3) + (0.35 if k == 0 else 0))
        tube((0, 0, 1.12), p, 0.008, "white", 5); S(0.27, p, (1, 1, 1.18), bc[k]); Co(0.05, 0.07, (p[0], p[1], p[2] - 0.33), bc[k], (0, 0, 0), None, 0.0, 8); S(0.06, (p[0] - 0.1, p[1] - 0.18, p[2] + 0.12), (1, 1, 1), "white", seg=10, ring=6)
def b_train_gate():
    B((-0.9, 0, 0.45), (0.4, 0.4, 0.9), "white", bevel=0.05); B((-0.9, 0, 0.95), (0.48, 0.48, 0.12), REDC, bevel=0.03); o = S(0.11, (-0.9, -0.22, 0.6), (1, 0.5, 1), REDC); o.data.materials[0] = mat(REDC, 0.3, 2.0)
    for k in range(8):
        a = rad(24); x0 = -0.8 + k * 0.33 * math.cos(a); B((x0 + 0.16 * math.cos(a), -0.05, 0.82 + (k * 0.33 + 0.16) * math.sin(a)), (0.34, 0.09, 0.13), REDC if k % 2 == 0 else "white", None, (0, -a, 0), bevel=0.015)
    B((-1.12, -0.05, 0.72), (0.3, 0.14, 0.2), DKC, bevel=0.03, rot=(0, rad(-24), 0))
    Cy(0.05, 2.0, (0.95, 0.15, 1.0), "white", verts=10); Cy(0.2, 0.08, (0.95, 0.15, 0.04), STONE, verts=14)
    for a in (38, -38): B((0.95, 0.1, 1.85), (1.15, 0.05, 0.17), "white", None, (0, rad(a), 0), bevel=0.02); B((0.95, 0.07, 1.85), (1.15, 0.03, 0.05), REDC, None, (0, rad(a), 0))
    for sx in (-1, 1): o = S(0.1, (0.95 + sx * 0.2, 0.08, 1.3), (1, 0.5, 1), REDC); o.data.materials[0] = mat(REDC, 0.3, 1.5 if sx > 0 else 0.3)
    B((0.95, 0.12, 1.3), (0.62, 0.06, 0.24), DKC, bevel=0.03)
def b_train_clock():
    G = (0.15, 0.4, 0.32); Cy(0.3, 0.14, (0, 0, 0.07), G, verts=20); Cy(0.2, 0.2, (0, 0, 0.22), G, verts=16); Cy(0.075, 1.7, (0, 0, 1.1), G, verts=12); S(0.13, (0, 0, 0.5), (1, 1, 1.4), G); S(0.12, (0, 0, 1.9), (1, 1, 1), "gold")
    flatcaps(Cy(0.5, 0.26, (0, 0, 2.45), G, (R90, 0, 0), None, 32))
    for sy in (-1, 1):
        o = flatcaps(Cy(0.43, 0.02, (0, sy * 0.135, 2.45), "white", (R90, 0, 0), None, 32)); o.data.materials[0] = mat((1.0, 0.99, 0.94), 0.4, 0.25)
        for k in range(12): a = k * TAU / 12; B((0.36 * math.sin(a), sy * 0.15, 2.45 + 0.36 * math.cos(a)), (0.03, 0.01, 0.07 if k % 3 == 0 else 0.04), DKC, None, (0, a, 0))
        B((0, sy * 0.155, 2.57), (0.035, 0.012, 0.26), DKC); B((0.09, sy * 0.155, 2.5), (0.2, 0.012, 0.035), DKC, None, (0, rad(-30), 0)); S(0.035, (0, sy * 0.16, 2.45), (1, 0.4, 1), REDC)
    Co(0.12, 0.2, (0, 0, 3.05), "gold", (0, 0, 0), None, 0.0, 10); S(0.07, (0, 0, 2.97), (1, 1, 1), G)
def b_train_tower():
    R = (0.85, 0.16, 0.14)
    for sx in (-1, 1):
        for sy in (-1, 1): tube((sx * 0.62, sy * 0.62, 0), (sx * 0.45, sy * 0.45, 1.75), 0.06, WOODD)
    for z, k in ((0.6, 0.57), (1.3, 0.5)):
        for sx in (-1, 1): tube((sx * k, -k, z), (sx * k, k, z), 0.035, WOODD, 6); tube((-k, sx * k, z), (k, sx * k, z), 0.035, WOODD, 6)
    tube((-0.57, -0.57, 0.6), (0.5, -0.5, 1.3), 0.03, WOODD, 6); tube((0.57, -0.57, 0.6), (-0.5, -0.5, 1.3), 0.03, WOODD, 6)
    B((0, 0, 1.78), (1.3, 1.3, 0.1), WOODC, bevel=0.03); Cy(0.74, 1.1, (0, 0, 2.38), R, verts=28)
    for z in (1.98, 2.38, 2.78): To(0.745, 0.035, (0, 0, z), DKC)
    Co(0.86, 0.6, (0, 0, 3.23), (0.5, 0.1, 0.1), (0, 0, 0), None, 0.0, 28); S(0.09, (0, 0, 3.56), (1, 1, 1), "gold")
    chain([(-0.7, -0.2, 2.0), (-1.25, -0.2, 2.2), (-1.35, -0.2, 1.75)], 0.06, "silver");
    for k in range(7): tube((0.3, -0.72, 0.25 + k * 0.25), (0.56, -0.72, 0.25 + k * 0.25), 0.015, "silver", 6)
    for x in (0.3, 0.56): tube((x, -0.72, 0.1), (x, -0.72, 1.85), 0.018, "silver", 6)
    txt("H2O", (0, -0.76, 2.38), 0.3, "white", None, (R90, 0, 0), 0.01)
def b_train_hill():
    F = -0.75
    S(1.5, (0, 0.5, 0.2), (1.35, 0.85, 1.25), GRASS); S(0.9, (-1.5, 0.45, 0.1), (1.2, 0.9, 0.9), GRASSD); S(0.85, (1.55, 0.5, 0.1), (1.2, 0.9, 0.85), (0.3, 0.62, 0.27))
    B((0, F + 0.3, 0.85), (1.9, 0.6, 1.7), STONE, bevel=0.14); portal(F); track(F - 0.9, F + 0.1)
    tree(-1.0, 0.7, 0.62); tree(1.15, 0.75, 0.55, GRASSD); tree(0.2, 0.9, 0.7, (0.36, 0.76, 0.32))
    for k in range(5): Co(0.05, 0.26, (-0.75 + k * 0.38, F + 0.3, 1.8), GRASS, (rad(8 * (k - 2)), 0, 0), None, 0.0, 6)
    bush(-1.35, F - 0.1, 0.24); bush(1.4, F - 0.15, 0.22, GRASSD); flower(-0.85, F - 0.5, "yellow"); flower(0.9, F - 0.55, "hotpink"); flower(1.75, F - 0.3, "white")
    Cy(0.03, 0.6, (0.8, F - 0.35, 0.3), "white", verts=8); flatcaps(Cy(0.16, 0.03, (0.8, F - 0.37, 0.66), "yellow", (R90, 0, 0), None, 4))
def b_train_bridge():
    L = 4.4; DZ = 1.5
    B((0, 0, DZ + 0.15), (L, 1.0, 0.3), STONE, bevel=0.04)
    for k in range(4):
        x = -L / 2 + 0.3 + k * (L - 0.6) / 3; B((x, 0, DZ / 2), (0.42, 0.92, DZ), STONE2 if k % 2 else STONE, bevel=0.04); S(1.0, (x, 0, DZ), (0.66, 0.44, 0.72), STONE)
        for j in range(3): B((x, -0.47, 0.2 + j * 0.4), (0.44, 0.03, 0.03), STONED)
    for sy in (-1, 1):
        B((0, sy * 0.46, DZ + 0.42), (L, 0.08, 0.26), STONE2, bevel=0.02)
        for k in range(12): B((-L / 2 + 0.2 + k * (L - 0.4) / 11, sy * 0.46, DZ + 0.6), (0.14, 0.1, 0.12), STONED, bevel=0.02)
    for sx in (-1, 1): B((0, sx * 0.2, DZ + 0.33), (L, 0.05, 0.06), "silver")
    for k in range(15): B((-L / 2 + 0.15 + k * (L - 0.3) / 14, 0, DZ + 0.31), (0.1, 0.62, 0.04), WOODD)
    o = S(1.0, (0, 0, 0.0), (2.5, 1.05, 0.07), WATER); o.data.materials[0] = mat((0.4, 0.75, 1.0), 0.15, 0.15)
    for sx in (-1, 1): S(0.5, (sx * 2.25, 0.1, 0.05), (1.0, 1.3, 0.6), GRASS); bush(sx * 2.3, -0.6, 0.22, GRASSD if sx > 0 else LEAF)
    for (x, y) in [(-0.7, -0.75), (0.75, -0.7), (0.1, 0.72)]: S(0.14, (x, y, 0.07), (1.2, 1, 0.7), STONE2)
    B((0.9, 0, DZ + 0.62), (0.7, 0.4, 0.42), REDC, bevel=0.08); B((0.4, 0, DZ + 0.66), (0.34, 0.4, 0.5), (0.2, 0.42, 0.9), bevel=0.07); Cy(0.06, 0.22, (1.1, 0, DZ + 0.92), DKC, verts=10)   # a tiny train crossing
    for i in range(3): S(0.1 + 0.035 * i, (1.05 - 0.14 * i, 0, DZ + 1.12 + 0.16 * i), (1, 1, 1), "white")
    for x in (0.55, 1.05): Cy(0.09, 0.44, (x, 0, DZ + 0.42), DKC, (R90, 0, 0), None, 12)
ACTS["none"] = lambda h: None
BUILD = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_")}
