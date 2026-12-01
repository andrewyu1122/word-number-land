# Car City builders — 16 vehicles (round, eyes on the windshield, mouth on the front, big wheels), the garage "egg",
# and the car actions: drive, honk, eat (refuel / dig / tip / drum), sleep (parked, lights off), run (zoom with smoke; chopper + plane fly).
# All face -Y and stand on z=0.  Body parts hang on one "body" empty (bounces / leans); wheels stay on ROOT.
import random
exec(open(PIPE + "/builders_subsurf.py", encoding="utf-8").read().split("BUILD = {k[2:]")[0])
for _k in [k for k in list(globals()) if k.startswith("b_")]: del globals()[_k]

WHEELS = []; MATS = []; HL = []; SIREN = []
CREAM = (1.0, 0.93, 0.6); TYRE = (0.05, 0.05, 0.06)
def lmat(c, emit, rough=0.35):
    """own (animatable) light material; remembered so every action starts from the rest look"""
    c = PAL[c] if isinstance(c, str) else c
    m = mat(c, rough, emit).copy(); MATS.append((m, tuple(c), emit)); return m
def _mset(m, col=None, e=None, f=None):
    b = m.node_tree.nodes["Principled BSDF"]
    if col is not None: b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Emission Color"].default_value = (*col, 1)
    if e is not None: b.inputs["Emission Strength"].default_value = e
    if f:
        for k in ("Base Color", "Emission Color", "Emission Strength"): b.inputs[k].keyframe_insert("default_value", frame=f)
def car_reset():
    for m, c, e in MATS:
        if m.node_tree.animation_data: m.node_tree.animation_data_clear()
        _mset(m, c, e)
EXTRA_RESTORE = car_reset
def txt(s, loc, size, c, parent=None, rot=None, ext=0.02):
    cu = bpy.data.curves.new("T", 'FONT'); cu.body = s; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.extrude = ext
    o = bpy.data.objects.new("Txt", cu); scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot or (R90, 0, 0)
    o.data.materials.append(mat(c)); par(o, parent or ROOT); return o
SIDE = (R90, 0, -R90)                       # text / flat shapes on the left side (-X), readable from the camera
def beam(a, b, w, c, parent=None, bevel=0.03, d=None):
    va, vb = Vector(a), Vector(b); dv = vb - va
    return B(tuple((va + vb) / 2), (w, d or w, dv.length), c, parent, dv.to_track_quat('Z', 'Y').to_euler(), bevel=bevel)
def wheel(x, y, r, w=0.28, hub="lgrey", parent=None, side=None, tyre=TYRE):
    p = E((x, y, r), parent, "Wheel"); sx = side or (-1 if x < 0 else 1)
    o = Cy(r, w, (x, y, r), tyre, (0, R90, 0), p, 28); bm = o.modifiers.new("Bevel", 'BEVEL'); bm.width = min(0.07, w * 0.3); bm.segments = 3
    Cy(r * 0.56, w + 0.04, (x, y, r), hub, (0, R90, 0), p, 18)
    for k in range(3):
        a = k * TAU / 3; B((x + sx * (w / 2 + 0.025), y + r * 0.33 * math.cos(a), r + r * 0.33 * math.sin(a)), (0.03, r * 0.2, r * 0.2), "dkgrey", p, (a, 0, 0))
    S(r * 0.14, (x + sx * (w / 2 + 0.02), y, r), (0.6, 1, 1), "dkgrey", p)
    WHEELS.append(p); return p
def wheels4(x, ys, r, w=0.28, hub="lgrey"):
    for sx in (-1, 1):
        for y in ys: wheel(sx * x, y, r, w, hub)
def lights(body, y, z, dx, r=0.14):
    for sx in (-1, 1):
        o = S(r, (sx * dx, y, z), (1, 0.5, 1), CREAM, body, name="HeadLight"); m = lmat(CREAM, 0.5); o.data.materials[0] = m; HL.append(m)
def siren(body, loc, c, phase=0.0, size=(0.3, 0.22, 0.16), ball=False):
    o = S(size[0], loc, (1, 1, 1), c, body, name="Siren") if ball else B(loc, size, c, body, bevel=0.05, name="Siren")
    m = lmat(c, 0.35); o.data.materials[0] = m; SIREN.append((m, phase, tuple(c))); return o
def glassf(body, y, z, w, h): return B((0, y, z), (w, 0.08, h), "glass", body, bevel=0.03)
def sidewin(body, x, y, z, l, h):
    for sx in (-1, 1): B((sx * x, y, z), (0.06, l, h), "glass", body, bevel=0.03)
def bumper(body, y, w, z=0.3, c="grey"): return B((0, y, z), (w, 0.14, 0.16), c, body, bevel=0.04)
def done(body, eye, mouth, back, half_w, fuel=True, smoke_z=0.28, **extra):
    """eye = (z, y, spread, r), mouth = (z, y, r); adds the smoke puffs and the fuel pump (both shrunk away at rest)"""
    if eye: eyes(eye[0], eye[1], eye[2], eye[3], parent=body)
    smile(mouth[0], mouth[1], mouth[2], parent=body)
    sm = []
    for k in range(3):
        o = S(0.24, (0, back - 0.25, smoke_z), (1, 1, 0.9), (0.93, 0.93, 0.96), None, name="Smoke"); o.scale = (0.001,) * 3; sm.append(o)
    h = dict(body=body, wheels=list(WHEELS), smoke=sm, back=back, smoke_z=smoke_z)
    if fuel:
        fx = -(half_w + 0.5); fy = extra.get("fuel_y", 0.55); fp = E((fx, fy, 0), None, "FuelPiv")
        B((fx, fy, 0.5), (0.42, 0.36, 0.9), "red", fp, bevel=0.07); B((fx, fy, 1.0), (0.46, 0.4, 0.14), "white", fp, bevel=0.04)
        B((fx, fy - 0.19, 0.68), (0.26, 0.03, 0.2), "glass", fp); S(0.07, (fx, fy - 0.2, 0.36), (1, 0.4, 1.3), "yellow", fp)       # screen + a drop
        nz = extra.get("fuel_z", 0.62); tip = Vector((-half_w + 0.02, fy - 0.42, nz))
        pts = [Vector((fx + 0.2, fy, 0.82)), Vector((fx + 0.3, fy - 0.2, 0.3)), Vector((fx + 0.36, fy - 0.42, 0.34)), tip + Vector((-0.2, 0, 0.05))]
        for a, b in zip(pts, pts[1:]): beam(a, b, 0.06, "ink", fp, bevel=0.0)
        beam(tip + Vector((-0.24, 0, 0.07)), tip, 0.1, "yellow", fp); S(0.09, tuple(tip + Vector((-0.24, 0, 0.07))), (1, 1, 1), "dkgrey", fp)
        fp.scale = (0.001,) * 3; h["fuel"] = fp
    h.update(extra); return h

# ------------------------------------------------------------------ the 16 vehicles
def _sedan(c, cab=None, base_h=0.62):
    """the words-style car: rounded base + rounded cabin, glass all round"""
    body = E((0, 0, 0), name="CarBody"); cab = cab or c
    B((0, 0, 0.55), (1.5, 2.5, base_h), c, body, bevel=0.14); B((0, 0.2, 1.02), (1.2, 1.35, 0.6), cab, body, bevel=0.18)
    glassf(body, -0.5, 1.03, 1.0, 0.42); B((0, 0.9, 1.03), (1.0, 0.08, 0.4), "glass", body, bevel=0.03); sidewin(body, 0.6, 0.2, 1.03, 1.0, 0.38)
    bumper(body, -1.27, 1.4); bumper(body, 1.27, 1.4); lights(body, -1.26, 0.62, 0.52)
    for sx in (-1, 1): B((sx * 0.5, 1.27, 0.62), (0.26, 0.05, 0.12), "red", body, bevel=0.02)
    wheels4(0.78, (-0.82, 0.82), 0.34)
    return body
def b_racer():
    R = (0.93, 0.08, 0.08); body = E((0, 0, 0), name="CarBody")
    B((0, 0.15, 0.44), (1.5, 2.3, 0.44), R, body, bevel=0.16); B((0, -1.0, 0.4), (1.15, 1.0, 0.34), R, body, bevel=0.14)
    B((0, 0.3, 0.8), (1.0, 1.05, 0.5), R, body, bevel=0.2); glassf(body, -0.24, 0.82, 0.84, 0.36); sidewin(body, 0.5, 0.3, 0.84, 0.7, 0.26)
    B((0, -0.75, 0.585), (0.3, 1.3, 0.03), "white", body); B((0, 0.3, 1.055), (0.3, 0.9, 0.02), "white", body)               # racing stripe
    for sx in (-1, 1):
        B((sx * 0.55, 1.2, 0.9), (0.08, 0.2, 0.5), "dkgrey", body, bevel=0.02); B((sx * 0.84, 1.25, 1.14), (0.06, 0.5, 0.3), "white", body, bevel=0.02)
        Cy(0.2, 0.03, (sx * 0.762, 0.6, 0.45), "white", (0, R90, 0), body, 24)
    B((0, 1.25, 1.14), (1.7, 0.42, 0.08), R, body, bevel=0.03)                                                                  # tail wing
    txt("1", (-0.785, 0.6, 0.45), 0.34, "ink", body, SIDE); txt("1", (0.785, 0.6, 0.45), 0.34, "ink", body, (R90, 0, R90))
    Cy(0.26, 0.03, (0, -0.95, 0.585), "white", (0, 0, 0), body, 24); txt("1", (0, -0.95, 0.6), 0.4, "ink", body, (0, 0, rad(-45)))
    lights(body, -1.49, 0.44, 0.38, 0.11); B((0, -1.52, 0.27), (1.3, 0.2, 0.08), "dkgrey", body, bevel=0.03)
    for sx in (-1, 1): wheel(sx * 0.8, -0.85, 0.31, 0.3, "gold"); wheel(sx * 0.82, 0.85, 0.38, 0.36, "gold")
    for sx in (-1, 1): Cy(0.07, 0.3, (sx * 0.3, 1.36, 0.36), "lgrey", (R90, 0, 0), body, 12)
    return done(body, (0.86, -0.27, 0.2, 0.12), (0.4, -1.52, 0.1), 1.3, 0.75, fuel_z=0.5)
def b_police():
    body = _sedan("ink", "white")
    for sx in (-1, 1):
        B((sx * 0.752, 0.15, 0.56), (0.04, 1.05, 0.44), "white", body, bevel=0.015)
        st = Fp(starpts(0.17, 0.075), (sx * 0.78, 0.15, 0.56), 0.03, "gold", body, (0, 0, R90))
    B((0, 0.2, 1.36), (0.95, 0.26, 0.1), "lgrey", body, bevel=0.03)
    siren(body, (-0.3, 0.2, 1.46), (0.95, 0.1, 0.1), 0.0); siren(body, (0.3, 0.2, 1.46), (0.1, 0.3, 1.0), math.pi)
    B((0, -1.0, 0.868), (0.5, 0.4, 0.02), "white", body)
    return done(body, (1.08, -0.53, 0.26, 0.14), (0.56, -1.275, 0.14), 1.25, 0.75)
def b_taxic():
    body = _sedan("yellow")
    for sx in (-1, 1):
        for k in range(8):
            for j in range(2): B((sx * 0.752, -0.7 + k * 0.2, 0.5 + j * 0.1), (0.03, 0.2, 0.1), "ink" if (k + j) % 2 == 0 else "white", body)
    o = B((0, 0.2, 1.42), (0.72, 0.3, 0.2), "white", body, bevel=0.05); m = lmat((1.0, 0.95, 0.75), 0.4); o.data.materials[0] = m; HL.append(m)
    txt("TAXI", (0, 0.04, 1.42), 0.19, "ink", body, (R90, 0, 0)); txt("TAXI", (0, 0.36, 1.42), 0.19, "ink", body, (R90, 0, math.pi))
    return done(body, (1.08, -0.53, 0.26, 0.14), (0.56, -1.275, 0.14), 1.25, 0.75)
def _truck(cabc, chassis="dkgrey", L=3.0, r=0.38, cab_h=1.05, ys=(-0.95, 0.85)):
    """cab-over truck front: cab at the front (eyes on its windshield, mouth below), flat chassis behind"""
    body = E((0, 0, 0), name="CarBody"); f = -L / 2
    B((0, 0, 0.5), (1.5, L, 0.3), chassis, body, bevel=0.06)
    B((0, f + 0.5, 0.42 + cab_h / 2 + 0.1), (1.5, 1.0, cab_h), cabc, body, bevel=0.14)
    glassf(body, f + 0.02, 0.62 + cab_h * 0.56, 1.2, cab_h * 0.42); sidewin(body, 0.75, f + 0.5, 0.62 + cab_h * 0.56, 0.6, cab_h * 0.38)
    bumper(body, f - 0.03, 1.5, 0.42, "lgrey"); lights(body, f - 0.01, 0.66, 0.54, 0.12)
    wheels4(0.8, ys, r, 0.3)
    return body, f
def _tface(f, cab_h=1.05, r=0.14): return (0.62 + cab_h * 0.6, f - 0.02, 0.3, r), (0.62 + cab_h * 0.16, f - 0.035, 0.13)
def b_firetruck():
    R = (0.92, 0.1, 0.08); body, f = _truck(R, "dkgrey", 3.2)
    B((0, 0.5, 1.0), (1.5, 2.1, 0.8), R, body, bevel=0.1); B((0, 0.5, 0.8), (1.53, 2.0, 0.12), "white", body)
    for sx in (-1, 1):
        B((sx * 0.756, 0.9, 1.08), (0.04, 0.9, 0.36), "lgrey", body, bevel=0.02)
        To(0.2, 0.06, (sx * 0.79, -0.05, 1.08), "yellow", (0, R90, 0), body); Cy(0.1, 0.1, (sx * 0.79, -0.05, 1.08), "lgrey", (0, R90, 0), body, 12)     # hose reel
    lp = E((0, 1.45, 1.46), body, "Ladder")
    for sx in (-1, 1): B((sx * 0.3, 0.2, 1.52), (0.07, 2.6, 0.07), "silver", lp, bevel=0.02)
    for k in range(9): B((0, -0.95 + k * 0.29, 1.52), (0.6, 0.05, 0.05), "silver", lp)
    lp.rotation_euler = (rad(-7), 0, 0)
    Cy(0.05, 0.9, (0.55, 0.9, 1.46), "yellow", (R90, 0, 0), body, 10); S(0.07, (0.55, 0.43, 1.46), (1, 1.6, 1), "gold", body)                           # nozzle on the deck
    siren(body, (-0.35, f + 0.55, 1.78), (1.0, 0.12, 0.1), 0.0); siren(body, (0.35, f + 0.55, 1.78), (1.0, 0.12, 0.1), math.pi)
    e, m = _tface(f); return done(body, e, m, 1.6, 0.75, ladder=lp)
def b_ambulancec():
    body = E((0, 0, 0), name="CarBody"); R = (0.92, 0.12, 0.12)
    B((0, 0.3, 1.02), (1.5, 2.2, 1.3), "white", body, bevel=0.14); B((0, -1.05, 0.72), (1.46, 0.75, 0.7), "white", body, bevel=0.12)
    B((0, -0.2, 0.42), (1.52, 2.9, 0.22), "lgrey", body, bevel=0.05); B((0, 0.32, 0.72), (1.53, 2.1, 0.14), R, body)
    glassf(body, -0.8, 1.3, 1.2, 0.5); sidewin(body, 0.75, -0.35, 1.3, 0.55, 0.42)
    for sx in (-1, 1):
        B((sx * 0.765, 0.55, 1.22), (0.03, 0.56, 0.18), R, body); B((sx * 0.765, 0.55, 1.22), (0.03, 0.18, 0.56), R, body)
    B((0, -1.435, 0.86), (0.36, 0.03, 0.11), R, body); B((0, -1.435, 0.86), (0.11, 0.03, 0.36), R, body)
    B((0, -0.35, 1.7), (1.0, 0.24, 0.08), "lgrey", body, bevel=0.02)
    siren(body, (-0.32, -0.35, 1.79), (1.0, 0.12, 0.1), 0.0); siren(body, (0.32, -0.35, 1.79), (0.15, 0.35, 1.0), math.pi); siren(body, (0, 1.3, 1.72), (1.0, 0.12, 0.1), 0.0, (0.24, 0.18, 0.12))
    bumper(body, -1.44, 1.46, 0.4, "lgrey"); lights(body, -1.43, 0.62, 0.52, 0.12); wheels4(0.78, (-0.85, 0.9), 0.35)
    return done(body, (1.34, -0.83, 0.3, 0.14), (0.62, -1.445, 0.12), 1.4, 0.76)
def b_schoolbus():
    Y = (1.0, 0.76, 0.05); body = E((0, 0, 0), name="CarBody")
    B((0, 0.1, 1.0), (1.5, 2.9, 1.25), Y, body, bevel=0.14); B((0, -1.5, 0.74), (1.42, 0.6, 0.66), Y, body, bevel=0.12)
    B((0, 0.1, 1.66), (1.38, 2.7, 0.1), (1.0, 0.86, 0.3), body, bevel=0.04)
    glassf(body, -1.35, 1.25, 1.2, 0.52)
    for sx in (-1, 1):
        for k in range(4): B((sx * 0.752, -0.85 + k * 0.6, 1.3), (0.04, 0.44, 0.4), "glass", body, bevel=0.02)
        for z in (0.98, 0.6): B((sx * 0.757, 0.1, z), (0.03, 2.8, 0.06), "ink", body)
    sp = Cy(0.19, 0.04, (-0.8, -0.95, 0.8), (0.9, 0.1, 0.1), (0, R90, 0), body, 8); Cy(0.11, 0.05, (-0.81, -0.95, 0.8), "white", (0, R90, 0), body, 8)            # stop sign
    for sx, ph in ((-1, 0.0), (1, math.pi)): siren(body, (sx * 0.5, -1.33, 1.6), (1.0, 0.25, 0.05), ph, (0.11,) * 3, True)
    bumper(body, -1.8, 1.46, 0.42, "ink"); lights(body, -1.79, 0.72, 0.5, 0.12); wheels4(0.78, (-1.0, 1.0), 0.36)
    return done(body, (1.3, -1.38, 0.3, 0.14), (0.62, -1.825, 0.13), 1.55, 0.76)
def b_dumptruck():
    Y = (1.0, 0.72, 0.05); body, f = _truck(Y, "dkgrey", 3.2, 0.42, ys=(-1.0, 0.8))
    bp = E((0, 1.5, 0.72), body, "BedPiv"); O = (1.0, 0.55, 0.05)
    B((0, 0.45, 0.76), (1.56, 2.2, 0.14), O, bp, bevel=0.03)
    for sx in (-1, 1): B((sx * 0.72, 0.45, 1.15), (0.12, 2.2, 0.72), O, bp, bevel=0.04)
    B((0, -0.6, 1.2), (1.56, 0.12, 0.84), O, bp, bevel=0.04); B((0, -0.75, 1.66), (1.56, 0.5, 0.1), O, bp, bevel=0.03)        # front wall + cab guard
    B((0, 1.52, 1.1), (1.5, 0.08, 0.62), (0.85, 0.45, 0.05), bp, bevel=0.03)
    S(0.62, (0, 0.5, 1.28), (1.0, 1.45, 0.62), (0.5, 0.32, 0.16), bp, name="Dirt"); S(0.3, (0.2, 0.0, 1.5), (1, 1, 0.7), (0.56, 0.37, 0.2), bp, name="Dirt")
    siren(body, (0, f + 0.5, 1.84), (1.0, 0.55, 0.05), 0.0, (0.12,) * 3, True)
    e, m = _tface(f); return done(body, e, m, 1.6, 0.78, fuel=False, bed=bp)
def b_excavator():
    Y = (1.0, 0.74, 0.05); body = E((0, 0, 0), name="CarBody")
    for sx in (-1, 1):
        B((sx * 0.62, 0, 0.3), (0.42, 2.3, 0.56), "ink", None, bevel=0.2)
        for y in (-0.75, 0, 0.75): wheel(sx * 0.62, y, 0.2, 0.46, "lgrey")
    for w in WHEELS: w.location.z = 0.3                               # sprockets sit in the middle of the track
    Cy(0.5, 0.16, (0, 0.1, 0.66), "dkgrey", (0, 0, 0), body, 24)
    B((0, 0.35, 1.08), (1.4, 1.5, 0.7), Y, body, bevel=0.14); B((0, 1.0, 1.0), (1.3, 0.4, 0.5), "dkgrey", body, bevel=0.1)
    B((0, -0.35, 1.5), (1.0, 0.95, 1.0), Y, body, bevel=0.14); glassf(body, -0.83, 1.56, 0.8, 0.62)
    for sx in (-1, 1): B((sx * 0.5, -0.35, 1.58), (0.06, 0.66, 0.52), "glass", body, bevel=0.03)
    siren(body, (0, -0.2, 2.06), (1.0, 0.55, 0.05), 0.0, (0.11,) * 3, True)
    P0 = Vector((0.68, 0.0, 1.3)); P1 = P0 + 1.45 * Vector((0, -math.cos(rad(52)), math.sin(rad(52)))); P2 = P1 + 1.05 * Vector((0, -math.cos(rad(-62)), math.sin(rad(-62))))
    boom = E(tuple(P0), body, "Boom"); beam(P0, P1, 0.26, Y, boom, 0.06); S(0.16, tuple(P0), (1, 1, 1), "dkgrey", boom)
    stick = E(tuple(P1), boom, "Stick"); beam(P1, P2, 0.2, Y, stick, 0.05); S(0.15, tuple(P1), (1, 1, 1), "dkgrey", stick)
    beam(P0 + Vector((0, -0.25, 0.5)), P1 + Vector((0, 0.3, -0.1)), 0.08, "silver", boom, 0.0)                                 # piston
    bk = E(tuple(P2), stick, "Bucket"); S(0.12, tuple(P2), (1, 1, 1), "dkgrey", bk)
    B((0.68, P2.y - 0.05, P2.z - 0.24), (0.56, 0.5, 0.4), (0.9, 0.6, 0.05), bk, bevel=0.1)
    for k in range(3): Co(0.06, 0.16, (0.68 + (k - 1) * 0.18, P2.y - 0.3, P2.z - 0.44), "lgrey", (rad(125), 0, 0), bk, 0.0, 8)
    return done(body, (1.62, -0.86, 0.22, 0.13), (1.2, -0.84, 0.11), 1.2, 0.85, fuel=False, boom=boom, stick=stick, bucket=bk)
def b_mixer():
    C = (0.25, 0.55, 0.95); body, f = _truck(C, "dkgrey", 3.2, 0.4, ys=(-1.0, 0.85))
    B((0, 0.5, 0.74), (1.4, 2.1, 0.2), C, body, bevel=0.05)
    tp = E((0, 0.5, 1.42), body, "DrumTilt"); dr = E((0, 0.5, 1.42), tp, "Drum")
    S(0.74, (0, 0.5, 1.42), (1, 1.42, 1), "white", dr, name="DrumBody")
    for k in range(3): S(0.775, (0, 0.5, 1.42), (0.45, 1.36, 1), (1.0, 0.5, 0.1), dr, (0, k * TAU / 6, 0), name="Stripe")
    Cy(0.3, 0.3, (0, 1.6, 1.42), "lgrey", (R90, 0, 0), dr, 16)
    tp.rotation_euler = (rad(13), 0, 0)
    beam((0, 1.75, 1.75), (0, 2.02, 1.05), 0.34, "lgrey", body, 0.04, 0.1); B((0, 1.5, 1.05), (0.9, 0.3, 0.6), "dkgrey", body, bevel=0.06)   # chute + rear frame
    e, m = _tface(f); return done(body, e, m, 1.65, 0.78, fuel=False, drum=dr, spin=[(dr, 1, 1.0)])
def b_monster():
    C = (0.1, 0.16, 0.5); body = E((0, 0, 0), name="CarBody")
    B((0, 0, 1.32), (1.5, 2.5, 0.56), C, body, bevel=0.14); B((0, 0.15, 1.78), (1.24, 1.2, 0.56), C, body, bevel=0.18)
    glassf(body, -0.48, 1.8, 1.02, 0.4); sidewin(body, 0.62, 0.15, 1.8, 0.86, 0.34); B((0, 0.78, 1.8), (1.0, 0.08, 0.36), "glass", body, bevel=0.03)
    fl = [(0, 0), (0.75, 0.02), (0.5, 0.09), (1.0, 0.16), (0.6, 0.2), (1.25, 0.3), (0.62, 0.33), (0.9, 0.44), (0, 0.46)]
    for sx in (-1, 1):
        Fp(fl if sx < 0 else fl[::-1], (sx * 0.76, -1.2, 1.1), 0.03, (1.0, 0.45, 0.05), body, (0, 0, R90))
        Fp([(x * 0.6, 0.08 + z * 0.65) for x, z in (fl if sx < 0 else fl[::-1])], (sx * 0.775, -1.2, 1.1), 0.03, (1.0, 0.85, 0.1), body, (0, 0, R90))
        for y in (-0.85, 0.85): beam((sx * 0.5, y, 1.1), (sx * 0.86, y, 0.66), 0.1, "silver", body, 0.0)                           # suspension
    for k in (-1, 0, 1): Fp([(-0.14, 0), (0.14, 0), (0.05, 0.3), (0, 0.55), (-0.05, 0.3)], (k * 0.36, -0.9, 1.605), 0.02, (1.0, 0.5, 0.05), body, (-R90, 0, 0))   # flames on the hood
    B((0, 0, 0.82), (1.1, 2.3, 0.14), "dkgrey", body, bevel=0.04)
    for sx in (-1, 1): Cy(0.09, 0.7, (sx * 0.5, 0.95, 2.0), "silver", (0, 0, 0), body, 12)                                         # exhaust stacks
    bumper(body, -1.27, 1.5, 1.12, "lgrey"); lights(body, -1.26, 1.4, 0.52, 0.13)
    for sx in (-1, 1):
        for y in (-0.9, 0.9): wheel(sx * 1.0, y, 0.64, 0.56, (1.0, 0.5, 0.05))
    return done(body, (1.86, -0.51, 0.27, 0.14), (1.38, -1.275, 0.14), 1.3, 1.3, fuel_z=1.3, smoke_z=0.4)
def b_icecream():
    C = (0.62, 0.84, 1.0); P = (1.0, 0.6, 0.75); body = E((0, 0, 0), name="CarBody")
    B((0, 0.3, 1.06), (1.5, 2.2, 1.36), C, body, bevel=0.16); B((0, -1.05, 0.74), (1.46, 0.75, 0.72), C, body, bevel=0.12)
    B((0, -0.2, 0.42), (1.52, 2.9, 0.22), "white", body, bevel=0.05); B((0, 0.32, 0.66), (1.53, 2.1, 0.12), P, body)
    glassf(body, -0.8, 1.32, 1.2, 0.52); sidewin(body, 0.75, -0.4, 1.32, 0.45, 0.42)
    for sx in (-1, 1):
        B((sx * 0.757, 0.55, 1.24), (0.04, 1.0, 0.5), "glass", body, bevel=0.02); B((sx * 0.8, 0.55, 0.96), (0.14, 1.1, 0.05), "white", body, bevel=0.02)
        for k in range(5): B((sx * 0.86, 0.15 + k * 0.2, 1.58), (0.3, 0.2, 0.05), P if k % 2 == 0 else "white", body, (0, rad(sx * 24), 0))     # striped awning
    Co(0.26, 0.6, (0, 0.45, 2.02), (0.9, 0.66, 0.36), (math.pi, 0, 0), body, 0.0, 20)                                               # the big cone on the roof
    S(0.33, (0, 0.45, 2.42), (1, 1, 0.9), P, body); S(0.27, (0, 0.45, 2.76), (1, 1, 0.9), "cream", body); S(0.09, (0, 0.45, 3.02), (1, 1, 1), (0.9, 0.1, 0.15), body)
    for k in range(7): a = k * 0.9; S(0.03, (0.26 * math.cos(a), 0.45 + 0.26 * math.sin(a), 2.52 + 0.04 * (k % 2)), (1, 1, 1.6), ["yellow", "sky", "hotpink"][k % 3], body)
    bumper(body, -1.44, 1.46, 0.4, "white"); lights(body, -1.43, 0.64, 0.52, 0.12); wheels4(0.78, (-0.85, 0.9), 0.35, hub="pink")
    return done(body, (1.36, -0.83, 0.3, 0.14), (0.64, -1.445, 0.12), 1.4, 0.76)
def b_garbage():
    G = (0.2, 0.66, 0.26); GD = (0.12, 0.46, 0.18); body, f = _truck(G, "dkgrey", 3.2, 0.4, ys=(-1.0, 0.85))
    B((0, 0.4, 1.22), (1.52, 1.9, 1.24), G, body, bevel=0.14); B((0, 1.45, 1.05), (1.5, 0.6, 1.1), GD, body, bevel=0.2)
    for sx in (-1, 1):
        for k in range(4): B((sx * 0.765, -0.3 + k * 0.45, 1.22), (0.04, 0.08, 1.0), GD, body, bevel=0.015)
        Cy(0.3, 0.03, (sx * 0.775, 0.4, 1.3), "white", (0, R90, 0), body, 24)
        for k in range(3): a = k * TAU / 3; B((sx * 0.79, 0.4 + 0.15 * math.cos(a), 1.3 + 0.15 * math.sin(a)), (0.02, 0.16, 0.07), G, body, (a + 0.5, 0, 0))   # recycle mark
    B((0, 1.78, 0.62), (1.4, 0.2, 0.3), "dkgrey", body, bevel=0.05)
    siren(body, (0, f + 0.5, 1.84), (1.0, 0.55, 0.05), 0.0, (0.12,) * 3, True)
    e, m = _tface(f); return done(body, e, m, 1.7, 0.78)
def b_towtruck():
    C = (0.15, 0.42, 0.95); body, f = _truck(C, "dkgrey", 3.1, 0.4, ys=(-0.95, 0.85))
    B((0, 0.55, 0.78), (1.5, 2.0, 0.26), C, body, bevel=0.06); B((0, -0.25, 1.0), (1.4, 0.4, 0.5), C, body, bevel=0.08)
    for sx in (-1, 1): B((sx * 0.757, 0.55, 0.8), (0.03, 1.9, 0.09), "yellow", body)
    bp = E((0, 0.2, 0.95), body, "TowBoom"); A = Vector((0, 0.2, 0.95)); Bq = Vector((0, 1.75, 2.0))
    beam(A, Bq, 0.2, "yellow", bp, 0.05); beam(A + Vector((0, 0.9, 0)), A + (Bq - A) * 0.62, 0.12, "silver", bp, 0.02); S(0.13, tuple(Bq), (1, 1, 1), "dkgrey", bp)
    hk = E(tuple(Bq), bp, "Hook"); Cy(0.02, 0.8, (0, 1.75, 1.6), "ink", (0, 0, 0), hk, 8)
    To(0.13, 0.04, (0, 1.75, 1.08), "lgrey", (0, R90, 0), hk); B((0, 1.75, 1.2), (0.06, 0.06, 0.12), "lgrey", hk)
    siren(body, (-0.25, f + 0.5, 1.82), (1.0, 0.55, 0.05), 0.0, (0.26, 0.2, 0.14)); siren(body, (0.25, f + 0.5, 1.82), (1.0, 0.55, 0.05), math.pi, (0.26, 0.2, 0.14))
    e, m = _tface(f); return done(body, e, m, 1.6, 0.78, hook=hk)
def b_motorbike():
    R = (0.92, 0.1, 0.1); body = E((0, 0, 0), name="CarBody")
    wheel(0, -0.95, 0.44, 0.24, "lgrey", side=-1); wheel(0, 0.9, 0.46, 0.3, "lgrey", side=-1)
    S(0.4, (0, -0.1, 1.08), (0.8, 1.35, 0.72), R, body, name="Tank"); B((0, 0.62, 1.0), (0.42, 0.9, 0.2), "ink", body, bevel=0.09)                 # tank + seat
    B((0, 0.05, 0.62), (0.46, 0.8, 0.5), "lgrey", body, bevel=0.12); Cy(0.2, 0.5, (0, 0.05, 0.6), "dkgrey", (0, R90, 0), body, 16)             # engine
    B((0, 1.05, 0.98), (0.4, 0.6, 0.12), R, body, bevel=0.05, rot=(rad(14), 0, 0)); B((0, 1.33, 1.02), (0.3, 0.06, 0.1), (1.0, 0.3, 0.2), body, bevel=0.02)
    for sx in (-1, 1):
        beam((sx * 0.17, -0.95, 0.44), (sx * 0.17, -0.55, 1.42), 0.07, "silver", body, 0.0); Cy(0.035, 0.3, (sx * 0.5, -0.5, 1.52), "ink", (0, R90, 0), body, 10)
        Cy(0.03, 0.2, (sx * 0.45, -0.56, 1.66), "silver", (rad(-20), 0, 0), body, 8); Cy(0.09, 0.02, (sx * 0.45, -0.6, 1.76), "glass", (R90, 0, 0), body, 14)    # mirrors
    Cy(0.03, 0.9, (0, -0.5, 1.5), "silver", (0, R90, 0), body, 10)                                                                               # handlebar
    B((0, -0.98, 0.86), (0.3, 0.7, 0.08), R, body, bevel=0.03, rot=(rad(-8), 0, 0))                                                              # front fender
    B((0, -0.72, 1.3), (0.9, 0.3, 0.66), R, body, bevel=0.14)                                                                                    # headlight cowl
    Cy(0.07, 1.0, (-0.26, 0.75, 0.5), "silver", (rad(84), 0, 0), body, 12); Cy(0.1, 0.3, (-0.26, 1.2, 0.56), "dkgrey", (rad(84), 0, 0), body, 12)  # exhaust
    eyes(1.4, -0.87, 0.21, 0.17, parent=body, rim="silver")
    for o in bpy.data.objects:
        if o.name.split('.')[0] == "Eye": m = lmat((1.0, 0.98, 0.86), 0.35); o.data.materials[0] = m; HL.append(m)
    return done(body, None, (1.14, -0.885, 0.09), 1.3, 0.3, fuel_z=0.95)
def b_chopper():
    C = (0.16, 0.45, 0.95); body = E((0, 0, 0), name="CarBody")
    RB((0, -0.05, 1.2), (1.35, 2.0, 1.15), C, body, lv=2); RB((0, -0.82, 1.22), (1.12, 0.8, 0.82), "glass", body, lv=2)
    RB((0, 1.45, 1.38), (0.3, 1.7, 0.3), C, body, lv=2); RB((0, 2.25, 1.72), (0.08, 0.5, 0.66), "white", body, lv=1); RB((0, 2.2, 1.4), (0.7, 0.3, 0.06), "white", body, lv=1)
    B((0, 0.1, 1.2), (1.37, 0.9, 0.16), "white", body, bevel=0.03)
    for sx in (-1, 1):
        RC(0.06, 1.9, (sx * 0.5, -0.05, 0.3), "lgrey", (R90, 0, 0), body, lv=1)
        for y in (-0.5, 0.4): beam((sx * 0.5, y, 0.3), (sx * 0.38, y, 0.82), 0.07, "lgrey", body, 0.0)
    RC(0.09, 0.4, (0, -0.05, 1.92), "lgrey", (0, 0, 0), body, lv=1)
    rotor = E((0, -0.05, 2.14), body, "Rotor"); B((0, -0.05, 2.14), (3.5, 0.2, 0.05), "dkgrey", rotor, bevel=0.02); S(0.13, (0, -0.05, 2.16), (1, 1, 0.7), "gold", rotor)
    tr = E((0.14, 2.25, 1.72), body, "TailRotor"); B((0.14, 2.25, 1.72), (0.04, 0.62, 0.1), "dkgrey", tr); S(0.06, (0.16, 2.25, 1.72), (1, 1, 1), "gold", tr)
    o = S(0.1, (0, -1.02, 0.76), (1, 0.6, 1), CREAM, body, name="HeadLight"); m = lmat(CREAM, 0.5); o.data.materials[0] = m; HL.append(m)
    siren(body, (0, 0.45, 1.8), (1.0, 0.15, 0.1), 0.0, (0.08,) * 3, True)
    return done(body, (1.34, -1.2, 0.22, 0.13), (0.9, -1.13, 0.12), 1.2, 0.72, fuel_z=0.95, fly=True, spin=[(rotor, 2, 2.0), (tr, 0, 2.0)], smoke_z=0.5)
def b_plane():
    R = (0.92, 0.12, 0.12); body = E((0, 0, 0), name="CarBody"); Z = 1.0
    RC(0.46, 2.3, (0, 0.05, Z), "white", (R90, 0, 0), body, lv=2); RK(0.44, 1.1, (0, 1.45, Z + 0.08), "white", (rad(-84), 0, 0), body, lv=2, r2=0.12)
    Cy(0.44, 0.34, (0, -1.02, Z), R, (R90, 0, 0), body, 28); B((0, 0.2, Z - 0.02), (0.97, 2.0, 0.14), R, body, bevel=0.04)                        # cowling + stripe
    RB((0, -0.2, Z + 0.42), (0.84, 1.0, 0.62), "glass", body, lv=2)
    for sx in (-1, 1):
        B((sx * 1.15, 0.0, Z - 0.12), (1.7, 0.72, 0.09), "white", body, bevel=0.04, rot=(0, rad(-sx * 4), 0)); B((sx * 1.9, 0.0, Z - 0.05), (0.34, 0.74, 0.1), R, body, bevel=0.04, rot=(0, rad(-sx * 4), 0))
        B((sx * 0.5, 1.75, Z + 0.14), (0.8, 0.36, 0.07), "white", body, bevel=0.03); B((sx * 0.85, 1.75, Z + 0.14), (0.16, 0.37, 0.08), R, body, bevel=0.03)
        beam((sx * 0.55, -0.15, Z - 0.2), (sx * 0.62, -0.2, 0.3), 0.07, "lgrey", body, 0.0); wheel(sx * 0.64, -0.2, 0.24, 0.16, "lgrey")
    B((0, 1.8, Z + 0.52), (0.08, 0.5, 0.7), R, body, bevel=0.03, rot=(rad(-14), 0, 0)); wheel(0, 1.75, 0.12, 0.1, "lgrey", side=-1)
    beam((0, 1.7, Z - 0.25), (0, 1.75, 0.12), 0.05, "lgrey", body, 0.0)
    prop = E((0, -1.24, Z), body, "Prop"); B((0, -1.24, Z), (1.5, 0.05, 0.16), "dkgrey", prop, bevel=0.02); Co(0.16, 0.3, (0, -1.3, Z), R, (R90, 0, 0), prop, 0.0, 16)
    for sz in (-1, 1): B((sz * 0.68, -1.24, Z), (0.14, 0.055, 0.165), "yellow", prop)
    return done(body, (Z + 0.56, -0.67, 0.2, 0.15), (Z - 0.16, -1.215, 0.13), 1.6, 0.5, fuel_z=0.95, fuel_y=1.15, fly=True, spin=[(prop, 1, 2.0)], smoke_z=0.6)
CAR_NAMES = ["racer", "police", "firetruck", "ambulancec", "schoolbus", "taxic", "dumptruck", "excavator", "mixer", "monster", "icecream", "garbage", "towtruck", "motorbike", "chopper", "plane"]

# ------------------------------------------------------------------ car actions (helpers from actions.py: crv, _rot, _root, set_eyes; SNAP_REST from tail2.py)
def _body(h, f, dz=0.0, pitch=0.0, roll=0.0, s=(1, 1, 1)):
    b = h["body"]; l0, r0, s0 = SNAP_REST[b.name]
    b.location = (l0[0], l0[1], l0[2] + dz); b.rotation_euler = (r0[0] + pitch, r0[1] + roll, r0[2]); b.scale = (s0[0] * s[0], s0[1] * s[1], s0[2] * s[2])
    kf(b, "location", f); kf(b, "rotation_euler", f); kf(b, "scale", f)
def _spin(o, f, turns, axis=0):
    v = list(SNAP_REST[o.name][1]); v[axis] += TAU * turns * (f - 1) / N; o.rotation_euler = v; kf(o, "rotation_euler", f)
def _turn(h, f, wheel_turns, k=1.0):
    for w in h["wheels"]: _spin(w, f, wheel_turns)
    for (o, ax, turns) in h.get("spin", []): _spin(o, f, turns * k, ax)
def _sc(o, f, s): o.scale = (s, s, s); kf(o, "scale", f)
def c_drive(h):
    for f in range(1, N + 2):
        t = (f - 1) / N; w = TAU * 2 * t
        _root(f); _turn(h, f, 2); _body(h, f, dz=0.05 * (1 - math.cos(w)) / 2, pitch=rad(2.2) * math.sin(w + 1.0))
        if "boom" in h: _rot(h["boom"], f, dx=rad(3) * math.sin(w)); _rot(h["bucket"], f, dx=rad(6) * math.sin(w + 1))
        if "hook" in h: _rot(h["hook"], f, dx=rad(12) * math.sin(w + 0.8))
        if "ladder" in h: _rot(h["ladder"], f, dx=rad(1.2) * math.sin(w))
def c_honk(h):        # two happy jumps, headlights flash, sirens flash left / right
    Z = [(1, 0), (3, 0), (6, 1), (9, 0), (11, 0), (14, 1), (17, 0), (25, 0)]
    Q = [(1, 0), (3, -1), (6, 0.7), (9, -1), (11, -0.8), (14, 0.7), (17, -1), (20, 0.2), (25, 0)]
    for f in range(1, N + 2):
        t = (f - 1) / N; q = crv(f, Q)
        _root(f, (0, 0, 0.36 * crv(f, Z)), (0, 0, 0), (1 - 0.06 * q, 1 - 0.06 * q, 1 + 0.11 * q))
        _turn(h, f, 0)
        fl = (1 - math.cos(TAU * 4 * t)) / 2
        for m in HL: _mset(m, None, 0.4 + 4.5 * fl, f)
        for m, ph, c in SIREN: _mset(m, None, 0.3 + 5.0 * max(0.0, math.sin(TAU * 4 * t + ph)), f)
        if "hook" in h: _rot(h["hook"], f, dx=rad(16) * math.sin(TAU * 2 * t))
        if "bucket" in h: _rot(h["bucket"], f, dx=rad(-24) * crv(f, Z)); _rot(h["boom"], f, dx=rad(-8) * crv(f, Z))
        if "bed" in h: _rot(h["bed"], f, dx=rad(-7) * crv(f, Z))
def c_eat(h):         # refuelling: the pump pops up beside the car, the body sways happily (digger digs, dump truck tips, mixer turns its drum)
    ENV = [(1, 0), (5, 1), (20, 1), (25, 0)]; FU = [(1, 0.001), (4, 1.12), (6, 1.0), (20, 1.0), (23, 0.001), (25, 0.001)]
    for f in range(1, N + 2):
        t = (f - 1) / N; e = crv(f, ENV); w = TAU * 2 * t; _root(f)
        _turn(h, f, 0, 0.0 if "drum" in h else 1.0)
        if "boom" in h:      # one scoop: reach down, curl the bucket, lift
            d = crv(f, [(1, 0), (8, 1), (12, 1), (18, 0), (25, 0)]); c = crv(f, [(1, 0), (8, -0.25), (13, 1), (19, 1), (24, 0), (25, 0)])
            _rot(h["boom"], f, dx=rad(20) * d); _rot(h["stick"], f, dx=rad(-16) * d + rad(20) * c); _rot(h["bucket"], f, dx=rad(58) * c)
            _body(h, f, dz=0.0, pitch=rad(2.5) * d)
        elif "bed" in h:
            d = crv(f, [(1, 0), (9, 1), (15, 1), (22, 0), (25, 0)]); sh = rad(1.6) * math.sin(TAU * 6 * t) * (1 if 9 <= f <= 15 else 0)
            _rot(h["bed"], f, dx=rad(-44) * d + sh); _body(h, f, dz=0.02 * e, pitch=rad(-2) * d)
        elif "drum" in h:
            _spin(h["drum"], f, 10.0 / 6.0, 1); _body(h, f, dz=0.02 * e, roll=rad(3) * e * math.sin(w), s=(1 + 0.015 * e * math.sin(2 * w),) * 2 + (1 - 0.02 * e * math.sin(2 * w),))
        else:
            _body(h, f, dz=0.025 * e, roll=rad(4) * e * math.sin(w), s=(1 + 0.02 * e * math.sin(2 * w),) * 2 + (1 - 0.025 * e * math.sin(2 * w),))
        if "fuel" in h: _sc(h["fuel"], f, crv(f, FU))
def c_sleep(h):       # parked: eyes closed, lights out, slow breathing on the springs
    set_eyes(False)
    for m in HL: _mset(m, (0.3, 0.31, 0.36), 0.0)
    for m, ph, c in SIREN: _mset(m, tuple(v * 0.45 for v in c), 0.0)
    for f in range(1, N + 2):
        b = (1 - math.cos(TAU * (f - 1) / N)) / 2
        _root(f); _turn(h, f, 0, 0.0); _body(h, f, dz=-0.045 + 0.03 * b, s=(1 + 0.015 * b, 1 + 0.015 * b, 1 + 0.03 * b))
        if "boom" in h: _rot(h["boom"], f, dx=rad(14) - rad(1.5) * b); _rot(h["stick"], f, dx=rad(-6))
        if "ladder" in h: _rot(h["ladder"], f, dx=rad(5))
def c_run(h):         # zoom: nose down, wheels a blur, smoke puffs behind (chopper / plane: flying, rotor at full speed)
    fly = h.get("fly")
    for f in range(1, N + 2):
        t = (f - 1) / N; w = TAU * 3 * t
        if fly:
            _turn(h, f, 3, 2.0); w2 = TAU * 2 * t
            _root(f, (0, 0, 0.36 + 0.07 * math.sin(w2)), (rad(9) + rad(2.5) * math.sin(w2 + 1), rad(5) * math.sin(TAU * t), 0))
            _body(h, f)
        else:
            _root(f); _turn(h, f, 3, 2.0)
            _body(h, f, dz=0.04 + 0.03 * math.sin(2 * w), pitch=rad(6.5) + rad(1.5) * math.sin(w + 0.7))
            for i, o in enumerate(h["smoke"]):
                u = (t + i / 3.0) % 1.0; s = (0.35 + 1.0 * u) * (1.0 if u < 0.7 else (1 - u) / 0.3)
                o.location = ((i - 1) * 0.22, h["back"] + 0.1 + 0.6 * u, h["smoke_z"] + 0.25 * u * u); kf(o, "location", f); _sc(o, f, max(s, 0.001))
        if "boom" in h: _rot(h["boom"], f, dx=rad(-6) + rad(3) * math.sin(w)); _rot(h["bucket"], f, dx=rad(8) * math.sin(w + 1))
        if "hook" in h: _rot(h["hook"], f, dx=rad(-22) + rad(8) * math.sin(w))
CAR_ACTS = dict(drive=c_drive, honk=c_honk, eat=c_eat, sleep=c_sleep, run=c_run)

# ------------------------------------------------------------------ the garage (the cars' "egg"): garage_s0..s3 + garage_hatch
def b_garage():
    BL = (0.22, 0.52, 0.95); BD = (0.14, 0.36, 0.75); TR = (1, 1, 0.97); ROOF = (0.95, 0.35, 0.25)
    W, D, Hh = 2.4, 1.7, 1.75; F = -D / 2
    B((0, 0, Hh / 2), (W, D, Hh), BL, bevel=0.06, name="Walls")
    B((0, -0.06, Hh + 0.09), (W + 0.3, D + 0.3, 0.2), ROOF, bevel=0.06, name="Roof"); B((0, F - 0.1, Hh - 0.12), (W + 0.1, 0.1, 0.3), TR, bevel=0.03, name="Fascia")
    for sx in (-1, 1): B((sx * (W / 2 - 0.1), F - 0.03, Hh / 2), (0.22, 0.08, Hh), BD, bevel=0.03, name="Pillar")
    for sx in (-1, 1):                                                   # lamps beside the door, a tyre and an oil can outside
        o = S(0.09, (sx * (W / 2 - 0.1), F - 0.1, 1.42), (1, 0.7, 1), CREAM, name="Lamp"); o.data.materials[0] = mat(CREAM, 0.4, 1.2)
    To(0.2, 0.09, (-1.2, F - 0.42, 0.1), TYRE, name="Tyre"); To(0.2, 0.09, (-1.2, F - 0.42, 0.27), TYRE, name="Tyre")
    Co(0.12, 0.34, (1.15, F - 0.4, 0.17), (1.0, 0.45, 0.1), name="Cone"); B((1.15, F - 0.4, 0.015), (0.3, 0.3, 0.03), (1.0, 0.45, 0.1), name="Cone")
    DW, DH = 1.72, 1.36
    inside = B((0, F - 0.02, DH / 2), (DW, 0.04, DH), (0.07, 0.08, 0.12), name="Inside")
    glow = B((0, F - 0.03, DH / 2), (DW, 0.03, DH), (1.0, 0.86, 0.4), name="GlowPanel"); gm = mat((1.0, 0.82, 0.32), 0.5, 2.0).copy(); glow.data.materials[0] = gm
    ginp = gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    SH = (0.32, 0.2, 0.06); shadow = []                                  # s2: the shadow of two wheels and a low car body
    for sx in (-1, 1): shadow.append(Cy(0.24, 0.02, (sx * 0.45, F - 0.055, 0.25), SH, (R90, 0, 0), None, 24, name="Shadow"))
    shadow.append(B((0, F - 0.055, 0.46), (1.3, 0.02, 0.26), SH, bevel=0.0, name="Shadow"))
    beams = []                                                           # s3: two headlights and their beams
    for sx in (-1, 1):
        o = S(0.14, (sx * 0.45, F - 0.07, 0.5), (1, 0.4, 1), (1, 1, 0.85), name="Beam"); o.data.materials[0] = mat((1.0, 0.98, 0.8), 0.3, 5.0); beams.append(o)
        o = Co(0.14, 0.7, (sx * 0.52, F - 0.42, 0.45), (1, 0.95, 0.6), (rad(98), 0, rad(sx * 10)), None, 0.34, 20, name="Beam"); o.data.materials[0] = mat((1.0, 0.92, 0.5), 0.5, 1.1); beams.append(o)
    # roller door: slats that roll up from the bottom (the door shrinks towards the top), a handle and a big "?"
    door = E((0, F - 0.07, DH), name="DoorTop"); slats = []
    NS = 9
    for k in range(NS):
        z = DH - (k + 0.5) * DH / NS
        slats.append(B((0, F - 0.07, z), (DW, 0.07, DH / NS - 0.012), (0.86, 0.88, 0.93) if k % 2 == 0 else (0.76, 0.79, 0.86), door, bevel=0.012, name="Slat"))
    handle = B((0, F - 0.12, 0.12), (0.36, 0.05, 0.07), "dkgrey", door, bevel=0.02, name="Handle")
    cu = bpy.data.curves.new("Q", 'FONT'); cu.body = "?"; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = 1.2; cu.extrude = 0.03; cu.bevel_depth = 0.012
    q = bpy.data.objects.new("QMark", cu); scene.collection.objects.link(q); q.location = (0, F - 0.125, DH / 2 + 0.04); q.rotation_euler = (R90, 0, 0)
    q.data.materials.append(mat((1.0, 0.8, 0.12), 0.4, 0.3)); par(q, door)
    rr = random.Random(4); puffs = []
    for k in range(9):
        a = rad(-75 + 150 * k / 8); o = S(rr.uniform(0.2, 0.3), (0.3 * math.sin(a), F - 0.2, 0.5), (1, 1, 0.9), (0.95, 0.95, 0.98), name="Puff"); puffs.append((o, a, rr.uniform(0.8, 1.25)))
    stars = []
    for k in range(9):
        a = rad(-90 + 180 * k / 8); st = Fp(starpts(0.26, 0.11), (0, F - 0.3, 0.7), 0.05, "gold", None, None, name="Star"); st.data.materials[0] = mat("gold", 0.3, 2.5); stars.append((st, a))
    def show(ob, on): ob.hide_render = not on; ob.hide_viewport = not on
    OPEN = [0.0, 0.14, 0.5, 0.86]
    def setdoor(u):
        """u = how far the door is up (0 closed .. 1 fully rolled away)"""
        door.scale = (1, 1, max(1 - u, 0.02)); show(q, u < 0.3); show(handle, u < 0.95)
    def state(k, tilt=True):
        setdoor(OPEN[k]); show(inside, True); show(glow, k >= 1); ginp.default_value = (0, 0.5, 0.75, 1.1)[k]
        for o in shadow: show(o, k == 2)
        for o in beams: show(o, k >= 3)
        for o, a, s in puffs: show(o, False)
        for st, a in stars: show(st, False)
        ROOT.rotation_euler = (0, rad(4) if (k == 3 and tilt) else 0, 0); ROOT.scale = (1.04, 1.04, 0.96) if (k == 3 and tilt) else (1, 1, 1)
    globals()['EXTRA_STILLS'] = [(f"{PREFIX}_s{k}", (lambda k=k: state(k))) for k in range(4)]
    state(0)
    return dict(door=door, state=state, show=show, puffs=puffs, stars=stars, beams=beams, ginp=ginp, q=q, handle=handle, F=F)
def garage_hatch(h):
    show = h["show"]; door = h["door"]; F = h["F"]
    def vis(ob, on, f): show(ob, on); ob.keyframe_insert("hide_render", frame=f); ob.keyframe_insert("hide_viewport", frame=f)
    h["state"](3, tilt=False)
    vis(h["q"], False, 1); vis(h["handle"], True, 1); vis(h["handle"], False, 9)
    # the door rattles, then zips to the top; the garage squashes and jumps with it
    keys(door, "scale", [(f, (1, 1, v)) for f, v in [(1, 0.14), (2, 0.2), (3, 0.12), (4, 0.22), (5, 0.1), (6, 0.24), (7, 0.16), (9, 0.02), (25, 0.02)]])
    keys(ROOT, "rotation_euler", [(1, (0, 0, 0)), (2, (0, rad(5), 0)), (3, (0, rad(-5), 0)), (4, (0, rad(6), 0)), (5, (0, rad(-6), 0)), (6, (0, rad(4), 0)), (7, (0, 0, 0)), (25, (0, 0, 0))])
    keys(ROOT, "scale", [(1, (1, 1, 1)), (6, (1.05, 1.05, 0.93)), (7, (1.08, 1.08, 0.88)), (9, (0.93, 0.93, 1.12)), (12, (1.04, 1.04, 0.97)), (15, (1, 1, 1)), (25, (1, 1, 1))])
    keys(ROOT, "location", [(1, (0, 0, 0)), (7, (0, 0, 0)), (10, (0, 0, 0.22)), (13, (0, 0, 0)), (25, (0, 0, 0))])
    for f, v in [(1, 1.1), (7, 1.3), (9, 2.2), (14, 1.2), (25, 0.9)]: h["ginp"].default_value = v; h["ginp"].keyframe_insert("default_value", frame=f)
    for o in h["beams"]: vis(o, True, 1); vis(o, False, 8)
    for o, a, s in h["puffs"]:
        vis(o, False, 1); vis(o, True, 8); vis(o, False, 23)
        p0 = Vector((0.3 * math.sin(a), F - 0.2, 0.5)); d = Vector((math.sin(a) * 0.9, -0.7, 0.25 + math.cos(a) * 0.55)) * s
        o.location = p0; kf(o, "location", 8); o.location = p0 + d * 0.8; kf(o, "location", 13); o.location = p0 + d * 1.15 + Vector((0, 0, 0.25)); kf(o, "location", 22)
        keys(o, "scale", [(8, (0.3, 0.3, 0.3)), (12, (1.25, 1.25, 1.1)), (17, (1.5, 1.5, 1.3)), (22, (0.05, 0.05, 0.05))])
    for st, a in h["stars"]:
        vis(st, False, 1); vis(st, True, 9); vis(st, False, 21)
        st.location = (0, F - 0.3, 0.7); kf(st, "location", 9); st.location = (math.sin(a) * 1.15, F - 0.75, 0.85 + math.cos(a) * 1.05); kf(st, "location", 20)
        st.scale = (0.3, 0.3, 0.3); kf(st, "scale", 9); st.scale = (1.4, 1.4, 1.4); kf(st, "scale", 14); st.scale = (0.2, 0.2, 0.2); kf(st, "scale", 20)
        st.rotation_euler = (0, 0, 0); kf(st, "rotation_euler", 9); st.rotation_euler = (0, rad(200), 0); kf(st, "rotation_euler", 20)
ACTS["hatch"] = garage_hatch
ACTS["dino"] = lambda h: None          # render_char.py builds with group "dino"; the real actions come from CAR_ACTS
BUILD = {k: globals()["b_" + k] for k in CAR_NAMES + ["garage"]}
