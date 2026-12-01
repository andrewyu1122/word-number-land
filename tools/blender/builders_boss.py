# The 7 world bosses (meadow tree, road robot, sky cloud king, sea octopus, room teddy, night owl, space alien) rebuilt as scripts
# (the Nov 2026 originals only survived as PNGs), with swappable faces and the reaction loops: idle, sleep, dance, hurt, laugh, ko.
# Render: blender -b --python tools/blender/render_boss.py -- meadow full "$PWD/incoming/bosses"
import random
import numpy as np
from mathutils import Matrix, Quaternion
exec(open(PIPE + "/builders_car.py", encoding="utf-8").read().split("# ------------------------------------------------------------------ the 16 vehicles")[0])
N = NFRAMES
INK = (0.06, 0.05, 0.08); PINK = (1.0, 0.62, 0.7); MOUTHC = (0.42, 0.05, 0.12); TONG = (1.0, 0.36, 0.42)
def flat(o):
    for p in o.data.polygons: p.use_smooth = False
    return o
def tube(a, b, r, c, parent=None, verts=8):
    va, vb = Vector(a), Vector(b); d = vb - va
    return Cy(r, max(d.length, 1e-4), tuple((va + vb) / 2), c, tuple(d.to_track_quat('Z', 'Y').to_euler()), parent, verts)
def chain(pts, r, c, parent=None, name="o"):
    out = []
    for a, b in zip(pts, pts[1:]): out.append(tube(a, b, r, c, parent))
    for p in pts: out.append(S(r, tuple(p), (1, 1, 1), c, parent, seg=10, ring=6))
    for o in out: o.name = name
    return out
def limb(a, b, r, c, parent, hand=None, hr=None):
    """capsule from a to b on its own pivot at a; returns (pivot, rest direction)"""
    p = E(tuple(a), parent, "Arm"); tube(a, b, r, c, p, 12); S(r, tuple(a), (1, 1, 1), c, p); S(hr or r * 1.5, tuple(b), (1, 1, 1), hand or c, p)
    return (p, (Vector(b) - Vector(a)).normalized())

# ------------------------------------------------------------------ faces: every eye / mouth exists in all its looks, one visible at a time
FACE = dict(eye=[], lid=[], hurt=[], laugh=[], ko=[], m_smile=[], m_open=[], m_laugh=[], m_ko=[])
def feye(x, y, z, r, parent, side=None):
    """one eye at (x, y, z) looking -Y: normal ball + closed lid + '>' / '<' + happy arc + spiral"""
    sx = side if side is not None else (-1 if x < -1e-6 else (1 if x > 1e-6 else 0)); p = Vector((x, y, z)); f = Vector((0, -1, 0)); yy = y - r * 0.56; t = r * 0.13
    FACE["eye"] += [S(r, p, (1, 0.5, 1), "white", parent, name="Eye"), S(r * 0.55, p + f * (r * 0.6), (1, 0.5, 1), "black", parent, name="Pupil", seg=16, ring=10),
                    S(r * 0.18, p + f * (r * 0.95) + Vector((-r * 0.25, 0, r * 0.35)), (1, 1, 1), "white", parent, name="Shine", seg=10, ring=6)]
    FACE["lid"] += chain([(x - r * 0.8, yy, z - r * 0.05), (x, yy, z - r * 0.2), (x + r * 0.8, yy, z - r * 0.05)], t, INK, parent, "Lid")
    if sx: FACE["hurt"] += chain([(x + sx * r * 0.6, yy, z + r * 0.6), (x - sx * r * 0.55, yy, z), (x + sx * r * 0.6, yy, z - r * 0.6)], t * 1.15, INK, parent, "Hurt")
    else: FACE["hurt"] += chain([(x - r * 0.6, yy, z + r * 0.6), (x + r * 0.6, yy, z - r * 0.6)], t * 1.15, INK, parent, "Hurt") + chain([(x - r * 0.6, yy, z - r * 0.6), (x + r * 0.6, yy, z + r * 0.6)], t * 1.15, INK, parent, "Hurt")
    FACE["laugh"] += chain([(x + r * 0.8 * math.cos(a), yy, z - r * 0.25 + r * 0.8 * math.sin(a)) for a in [math.pi * k / 8 for k in range(9)]], t * 1.1, INK, parent, "Laugh")
    FACE["ko"] += [S(r * 1.05, p, (1, 0.5, 1), "white", parent, name="Ko")] + chain([(x + r * 0.11 * k / 3 * 2.4 * math.cos(k * 0.8), yy - r * 0.02, z + r * 0.11 * k / 3 * 2.4 * math.sin(k * 0.8)) for k in range(11)], t * 0.85, INK, parent, "Ko")
def fmouth(x, y, z, r, parent):
    def grab(fn):
        before = set(bpy.data.objects); fn(); return list(set(bpy.data.objects) - before)
    FACE["m_smile"] += grab(lambda: (halfdisc((x, y, z), r, 0.05, MOUTHC, parent), halfdisc((x, y - 0.02, z - r * 0.35), r * 0.45, 0.05, TONG, parent)))
    FACE["m_open"] += [S(r * 0.95, (x, y, z - r * 0.5), (0.85, 0.22, 1.15), MOUTHC, parent, name="MOpen"), S(r * 0.55, (x, y - r * 0.12, z - r * 1.1), (0.9, 0.2, 0.55), TONG, parent, name="MOpen")]
    FACE["m_laugh"] += grab(lambda: (halfdisc((x, y, z + r * 0.2), r * 1.7, 0.05, MOUTHC, parent), halfdisc((x, y - 0.02, z - r * 0.55), r * 0.85, 0.05, TONG, parent),
                                     B((x, y - 0.03, z + r * 0.12), (r * 2.4, 0.03, r * 0.22), "white", parent, name="Teeth")))
    FACE["m_ko"] += chain([(x - r * 1.0 + r * 0.5 * k, y, z - r * 0.2 + r * 0.16 * (-1) ** k) for k in range(5)], r * 0.11, INK, parent, "MKo") + \
                    [S(r * 0.42, (x + r * 0.25, y - r * 0.12, z - r * 0.72), (0.8, 0.35, 1.25), TONG, parent, name="MKo")]
def cheeks(x, y, z, dx, r, parent, c=PINK):
    for sx in (-1, 1): S(r, (x + sx * dx, y, z), (1.2, 0.35, 0.8), c, parent, name="Cheek")
def face(look):
    """look: idle | sleep | hurt | laugh | ko"""
    on = dict(idle=("eye", "m_smile"), sleep=("lid", "m_smile"), hurt=("hurt", "m_open"), laugh=("laugh", "m_laugh"), ko=("ko", "m_ko"))[look]
    nob = globals().get('H', {}).get('beak')            # the owl has a beak: no smile at rest, mouths only for the reactions
    for k, objs in FACE.items():
        for o in objs: o.hide_render = (k not in on) or (bool(nob) and k == 'm_smile'); o.hide_viewport = o.hide_render
def face_key(look, f):
    face(look)
    for objs in FACE.values():
        for o in objs: o.keyframe_insert("hide_render", frame=f)

# ------------------------------------------------------------------ effects (parked at scale 0, world space)
FX = dict(sweat=[], star=[], ring=None, ringkids=[])
def make_fx():
    for k in range(3):
        o = S(0.09, (0, 0, 1), (1, 1, 1.5), (0.5, 0.82, 1.0), None, name="Sweat"); o.data.materials[0] = mat((0.5, 0.82, 1.0), 0.15, 0.3); o.scale = (0.001,) * 3; FX["sweat"].append(o)
    for k in range(4):
        o = Fp(starpts(0.17, 0.075), (0, 0, 1), 0.05, "gold", None, None, name="Star"); o.data.materials[0] = mat((1.0, 0.85, 0.15), 0.3, 1.6); o.scale = (0.001,) * 3; FX["star"].append(o)
    ring = E((0, 0, 1), None, "Ring"); FX["ring"] = ring; R = 0.55
    for k in range(6):
        a = k * TAU / 6; p = (R * math.cos(a), R * math.sin(a), 1 + 0.06 * (k % 2))
        if k % 2 == 0:
            o = Fp(starpts(0.15, 0.065), p, 0.05, "gold", ring, (0, 0, a + R90), name="RStar"); o.data.materials[0] = mat((1.0, 0.85, 0.15), 0.3, 1.6)
        else:                                       # a little bird flying round
            c = [(0.3, 0.6, 1.0), (1.0, 0.5, 0.6), (0.5, 0.85, 0.4)][k // 2]; b = E(p, ring, "Bird"); S(0.11, p, (1, 1.25, 0.95), c, b); S(0.075, (p[0], p[1] - 0.12, p[2] + 0.06), (1, 1, 1), c, b)
            Co(0.03, 0.08, (p[0], p[1] - 0.22, p[2] + 0.05), "orange", (R90, 0, 0), b, 0.0, 8); S(0.02, (p[0] - 0.045, p[1] - 0.17, p[2] + 0.09), (1, 1, 1), INK, b); S(0.02, (p[0] + 0.045, p[1] - 0.17, p[2] + 0.09), (1, 1, 1), INK, b)
            for sx in (-1, 1): S(0.09, (p[0] + sx * 0.12, p[1] + 0.02, p[2] + 0.05), (1.3, 0.8, 0.25), tuple(v * 0.8 for v in c), b, (0, rad(-sx * 30), 0))
            b.rotation_euler = (0, 0, a + math.pi)
    ring.scale = (0.001,) * 3
    for o in FX["sweat"] + FX["star"] + [ring]:
        bpy.context.view_layer.update(); mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw

# ------------------------------------------------------------------ the 7 bosses (all face -Y, stand on z=0)
def b_meadow():       # apple tree
    BR = PAL["brown"]; G = PAL["green"]; body = E((0, 0, 0), name="Body")
    S(0.52, (0, 0, 0.78), (0.9, 0.85, 1.3), BR, body)
    for (x, y) in [(-0.42, -0.2), (0.42, -0.2), (-0.3, 0.3), (0.32, 0.3), (0, -0.42)]: S(0.2, (x, y, 0.17), (1, 1, 0.85), BR, body)
    for (x, y, z, r) in [(0, 0.05, 2.0, 0.72), (-0.6, 0.05, 1.75, 0.52), (0.6, 0.0, 1.8, 0.52), (-0.3, -0.25, 2.4, 0.5), (0.35, 0.1, 2.45, 0.5), (0, 0.45, 1.85, 0.5), (0.05, -0.4, 1.7, 0.45), (0, 0, 2.7, 0.4)]: S(r, (x, y, z), (1, 1, 1), G, body)
    for (x, y, z) in [(0.5, -0.5, 2.25), (-0.2, -0.75, 1.75)]: S(0.1, (x, y, z), (1, 1, 1), "red", body)
    arms = [limb((sx * 0.4, -0.05, 0.95), (sx * 0.85, -0.1, 0.6), 0.075, BR, body, G, 0.17) for sx in (-1, 1)]
    for sx in (-1, 1): feye(sx * 0.17, -0.47, 0.95, 0.105, body)
    cheeks(0, -0.46, 0.78, 0.3, 0.06, body); fmouth(0, -0.5, 0.76, 0.1, body)
    return dict(body=body, arms=arms, head=Vector((0, 0, 3.0)), brow=Vector((0, -0.5, 1.15)), back=0.6)
def b_road():         # traffic robot
    Y = PAL["yellow"]; GR = PAL["dkgrey"]; VIS = (0.55, 0.75, 0.95); body = E((0, 0, 0), name="Body")
    flat(S(0.66, (0, 0, 1.3), (1, 0.95, 1.0), Y, body, seg=10, ring=7))
    flat(Co(0.82, 0.24, (0, 0, 1.92), "orange", (0, 0, 0), body, 0.55, 8)); Cy(0.03, 0.4, (0, 0, 2.22), GR, (0, 0, 0), body, 8); S(0.1, (0, 0, 2.45), (1, 1, 1), (0.9, 0.15, 0.15), body)
    flat(B((0, -0.52, 1.5), (0.95, 0.3, 0.42), VIS, body, bevel=0.0)); flat(B((0, -0.02, 1.5), (1.4, 0.7, 0.3), VIS, body))
    for sx in (-1, 1): B((sx * 0.26, -0.62, 1.02), (0.2, 0.05, 0.07), INK, body)
    for sx in (-1, 1):
        flat(S(0.22, (sx * 0.3, 0.0, 0.42), (1, 1, 1.5), GR, body, seg=8, ring=6)); flat(Co(0.3, 0.14, (sx * 0.3, -0.05, 0.07), (0.07, 0.07, 0.08), (0, 0, 0), body, 0.18, 8))
    a0 = limb((-0.6, 0, 1.45), (-1.0, -0.05, 1.0), 0.07, GR, body, Y, 0.17); a1 = limb((0.6, 0, 1.4), (0.75, -0.4, 0.9), 0.07, GR, body, (0.95, 0.9, 0.8), 0.14)
    bl = Fp([(-0.75, 0), (-0.55, 0.09), (0.55, 0.09), (0.75, 0), (0.55, -0.09), (-0.55, -0.09)], (0.55, -0.55, 0.88), 0.05, (0.6, 0.62, 0.68), a1[0], (0, rad(-12), rad(20)))   # the wrench-blade it carries
    for sx in (-1, 1): feye(sx * 0.19, -0.69, 1.52, 0.115, body)
    fmouth(0, -0.66, 1.22, 0.1, body)
    return dict(body=body, arms=[a0, a1], head=Vector((0, 0, 2.55)), brow=Vector((0, -0.7, 1.75)), back=0.7)
def b_sky():          # cloud king
    W = (1.0, 1.0, 1.0); body = E((0, 0, 0), name="Body")
    for (x, y, z, r) in [(0, 0, 1.3, 0.85), (-0.75, 0.1, 0.95, 0.6), (0.7, 0.05, 1.0, 0.62), (-0.35, 0.1, 1.9, 0.6), (0.4, 0.1, 1.85, 0.58), (0, 0.5, 1.2, 0.7), (-0.25, -0.35, 0.85, 0.55), (0.35, -0.3, 0.9, 0.5)]: S(r, (x, y, z), (1, 1, 1), W, body).data.materials.__setitem__(0, mat((1.0, 1.0, 1.0), 0.8, 0.42))
    cr = E((0, 0.05, 2.35), body, "Crown"); flat(Cy(0.33, 0.26, (0, 0.05, 2.45), "gold", (0, 0, 0), cr, 10))
    for k in range(6): a = k * TAU / 6; flat(Co(0.1, 0.26, (0.28 * math.cos(a), 0.05 + 0.28 * math.sin(a), 2.68), "gold", (0, 0, 0), cr, 0.0, 4))
    for k, c in enumerate([(0.3, 0.6, 1.0), (0.35, 0.75, 0.4), (0.6, 0.3, 0.8), (0.9, 0.2, 0.3)]): a = k * TAU / 4 - 1.2; S(0.06, (0.33 * math.cos(a), 0.05 + 0.33 * math.sin(a), 2.45), (1, 1, 1), c, cr)
    for sx in (-1, 1): feye(sx * 0.27, -0.8, 1.45, 0.14, body)
    cheeks(0, -0.76, 1.2, 0.5, 0.09, body); fmouth(0, -0.83, 1.18, 0.13, body)
    return dict(body=body, arms=[], head=Vector((0, 0, 2.85)), brow=Vector((0, -0.8, 1.8)), back=1.2, hover=0.3, crown=cr)
def b_sea():          # octopus queen
    P = PAL["purple"]; G = PAL["green"]; body = E((0, 0, 0), name="Body")
    S(0.82, (0, 0, 1.55), (1, 0.95, 1.12), P, body)
    To(0.6, 0.09, (0, 0, 2.3), G, (0, 0, 0), body)
    for k in range(6): a = k * TAU / 6 + 0.3; flat(Co(0.1, 0.5, (0.6 * math.cos(a), 0.6 * math.sin(a), 2.55), G, (rad(-12 * math.sin(a)), rad(12 * math.cos(a)), 0), body, 0.0, 5))
    S(0.09, (0.25, -0.56, 2.32), (1, 1, 1), "gold", body)
    arms = []
    for k in range(8):
        a = k * TAU / 8 + 0.2; d = Vector((math.cos(a), math.sin(a), 0)); p = E(tuple(d * 0.45 + Vector((0, 0, 0.95))), body, "Arm")
        for j in range(5): S(0.3 - 0.03 * j, tuple(d * (0.5 + 0.2 * j) + Vector((0, 0, 0.9 - 0.17 * j - 0.008 * j * j))), (1, 1, 1), P, p)
        S(0.15, tuple(d * 1.55 + Vector((0, 0, 0.1))), (1.2, 1.2, 0.7), P, p); arms.append((p, (d + Vector((0, 0, -0.5))).normalized()))
    for sx in (-1, 1): feye(sx * 0.3, -0.72, 1.6, 0.14, body)
    cheeks(0, -0.7, 1.33, 0.52, 0.09, body); fmouth(0, -0.76, 1.3, 0.12, body)
    return dict(body=body, arms=arms, head=Vector((0, 0, 2.85)), brow=Vector((0, -0.75, 1.95)), back=1.0, tent=True)
def b_room():         # teddy bear
    BR = PAL["brown"]; TAN = PAL["tan"]; body = E((0, 0, 0), name="Body")
    S(0.66, (0, 0.05, 0.78), (1, 0.95, 1.12), BR, body); S(0.58, (0, 0, 1.75), (1.05, 1, 0.98), BR, body)
    for sx in (-1, 1): S(0.2, (sx * 0.42, 0.05, 2.22), (1, 0.6, 1), BR, body); S(0.11, (sx * 0.42, -0.05, 2.22), (1, 0.5, 1), TAN, body)
    S(0.26, (0, -0.48, 1.6), (1.1, 0.8, 0.85), TAN, body); S(0.1, (0, -0.72, 1.68), (1.2, 0.8, 0.8), (0.03, 0.03, 0.03), body)
    for sx in (-1, 1): S(0.13, (sx * 0.16, -0.5, 1.2), (1.2, 0.7, 0.9), (0.85, 0.16, 0.16), body, (0, rad(sx * 20), 0))
    S(0.07, (0, -0.54, 1.2), (1, 1, 1), (0.7, 0.1, 0.1), body)
    for sx in (-1, 1): tube((sx * 0.35, -0.1, 0.35), (sx * 0.55, -0.75, 0.24), 0.2, BR, body, 12); S(0.26, (sx * 0.58, -0.85, 0.26), (1, 0.7, 1), TAN, body)
    arms = [limb((-0.56, 0, 1.2), (-1.02, -0.1, 0.8), 0.15, BR, body, TAN, 0.24), limb((0.56, 0, 1.2), (0.78, -0.5, 1.3), 0.15, BR, body, TAN, 0.24)]
    for sx in (-1, 1): feye(sx * 0.2, -0.52, 1.92, 0.105, body)
    fmouth(0, -0.67, 1.5, 0.085, body)
    return dict(body=body, arms=arms, head=Vector((0, 0, 2.5)), brow=Vector((0, -0.55, 2.15)), back=0.72)
def b_night():        # owl professor (v2: reads as an owl - round head, pale face discs, V brow, hooked beak, folded wings, feather scallops, talons)
    BR = PAL["brown"]; DB = (0.36, 0.2, 0.09); TAN = PAL["tan"]; CR = (0.97, 0.9, 0.74); GD = PAL["gold"]; OR = PAL["orange"]; body = E((0, 0, 0), name="Body")
    S(0.7, (0, 0.02, 0.95), (0.95, 0.88, 1.2), BR, body); S(0.52, (0, -0.28, 0.85), (0.85, 0.6, 1.05), TAN, body)
    S(0.72, (0, 0, 1.85), (1.08, 0.95, 0.88), BR, body)
    for row, (z, n, w) in enumerate([(1.08, 3, 0.2), (0.86, 4, 0.19), (0.64, 3, 0.2)]):                       # chest feathers
        for k in range(n): S(0.085, ((k - (n - 1) / 2) * w, -0.6 + 0.03 * abs(k - (n - 1) / 2) + (0.02 if row == 1 else 0.05), z), (1.1, 0.3, 0.75), BR, body)
    for sx in (-1, 1):
        flat(Co(0.2, 0.52, (sx * 0.5, 0.02, 2.5), BR, (0, rad(sx * 24), 0), body, 0.0, 6)); S(0.09, (sx * 0.56, -0.06, 2.42), (0.7, 0.4, 1.3), DB, body, (0, rad(sx * 24), 0))   # ear tufts
        S(0.34, (sx * 0.31, -0.5, 1.88), (1, 0.4, 1), CR, body); To(0.3, 0.035, (sx * 0.31, -0.66, 1.88), GD, (R90, 0, 0), body)                                              # face disc + glasses
        tube((sx * 0.06, -0.66, 2.1), (sx * 0.56, -0.6, 2.3), 0.06, DB, body)                                                                                                    # V brow
        for k in (-1, 0, 1): flat(Co(0.05, 0.2, (sx * 0.24 + k * 0.1, -0.3 - 0.06 * abs(k), 0.05), OR, (rad(96), 0, rad(-k * 22)), body, 0.0, 5))                                # talons
        S(0.11, (sx * 0.24, -0.2, 0.1), (1.3, 1.2, 0.7), OR, body)
    tube((-0.03, -0.66, 1.9), (0.03, -0.66, 1.9), 0.03, GD, body)
    flat(Co(0.13, 0.26, (0, -0.72, 1.66), OR, (rad(150), 0, 0), body, 0.0, 6)); S(0.1, (0, -0.68, 1.76), (1, 0.7, 0.7), OR, body)                                                # hooked beak
    arms = []
    for sx in (-1, 1):                                                                                                                                                             # folded wings on shoulder pivots
        a = Vector((sx * 0.6, 0.05, 1.35)); b = Vector((sx * 0.86, 0.0, 0.62)); p = E(tuple(a), body, "Arm"); d = (b - a)
        S(0.3, tuple((a + b) / 2), (0.42, 0.75, 1.5), DB, p, (0, rad(sx * 19), 0))
        for k in range(3): S(0.13, tuple(b + Vector((sx * 0.02, -0.14 + 0.14 * k, 0.05 * abs(k - 1)))), (0.45, 0.8, 1.3), BR, p, (0, rad(sx * 19), 0))
        arms.append((p, d.normalized()))
    hb = Vector((-0.9, -0.2, 0.62))                                                                  # the yellow wand with grey hex caps, in its left wing
    flat(Cy(0.15, 0.34, tuple(hb + Vector((-0.1, -0.12, 0.0))), GD, (R90, 0, rad(40)), arms[0][0], 6))
    for s in (-1, 1): flat(Cy(0.18, 0.08, tuple(hb + Vector((-0.1, -0.12, 0)) + Vector((math.sin(rad(-40)), -math.cos(rad(40)), 0)) * (0.21 * s)), (0.5, 0.5, 0.56), (R90, 0, rad(40)), arms[0][0], 6))
    for sx in (-1, 1): feye(sx * 0.31, -0.62, 1.88, 0.15, body)
    fmouth(0, -0.62, 1.5, 0.075, body)
    return dict(body=body, arms=arms, head=Vector((0, 0, 2.6)), brow=Vector((0, -0.65, 2.25)), back=0.72, beak=True)
def b_space():        # little alien in a bubble helmet
    G = PAL["green"]; G2 = (0.36, 0.72, 0.36); SH = PAL["grey"]; body = E((0, 0, 0), name="Body")
    S(0.42, (0, 0, 0.85), (1, 0.9, 1.15), G, body); S(0.62, (0, 0, 1.85), (1.05, 1, 0.95), G2, body)
    hm = mat((0.75, 0.88, 1.0), 0.1, 0.0).copy(); hm.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.18
    o = S(0.86, (0, 0, 1.9), (1, 1, 1), "glass", body, name="Helmet"); o.data.materials[0] = hm; H_["helmet"] = o
    To(0.82, 0.1, (0, 0, 1.4), SH, (rad(8), 0, 0), body); Cy(0.03, 0.3, (0, 0, 2.85), SH, (0, 0, 0), body, 8); S(0.09, (0, 0, 3.04), (1, 1, 1), (0.9, 0.15, 0.15), body)
    for sx in (-1, 1): tube((sx * 0.16, 0, 0.5), (sx * 0.18, 0, 0.12), 0.05, G, body); S(0.13, (sx * 0.18, -0.08, 0.07), (1, 1.5, 0.55), SH, body)
    arms = [limb((sx * 0.36, 0, 1.05), (sx * 0.72, -0.05, 0.72), 0.05, G, body, G, 0.12) for sx in (-1, 1)]
    feye(-0.2, -0.56, 1.92, 0.105, body); feye(0.17, -0.55, 2.05, 0.115, body); feye(0.38, -0.47, 1.9, 0.085, body, 1)
    fmouth(0.05, -0.6, 1.68, 0.095, body)
    return dict(body=body, arms=arms, head=Vector((0, 0, 3.15)), brow=Vector((0, -0.6, 2.25)), back=0.9)
H_ = {}
BOSS_NAMES = ["meadow", "road", "sky", "sea", "room", "night", "space"]

# ------------------------------------------------------------------ actions (SNAP / restore / world_pts come from render_boss.py)
def crv(f, pts):
    if f <= pts[0][0]: return pts[0][1]
    for (f0, v0), (f1, v1) in zip(pts, pts[1:]):
        if f <= f1: u = (f - f0) / (f1 - f0); u = (1 - math.cos(math.pi * u)) / 2; return v0 + (v1 - v0) * u
    return pts[-1][1]
def _root(f, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    ROOT.location = loc; ROOT.rotation_euler = rot; ROOT.scale = scale
    kf(ROOT, "location", f); kf(ROOT, "rotation_euler", f); kf(ROOT, "scale", f)
def _arm(i, f, target, k):
    """swing arm i towards the world direction `target` (k = 0 rest .. 1 fully there)"""
    if i >= len(H["arms"]): return
    piv, d = H["arms"][i]; q = d.rotation_difference(Vector(target).normalized()); q = Quaternion().slerp(q, max(0.0, min(1.0, k)))
    piv.rotation_euler = q.to_euler(); kf(piv, "rotation_euler", f)
def _arms_rest(f):
    for i in range(len(H["arms"])): _arm(i, f, H["arms"][i][1], 0.0)
def _fx(o, f, loc, s, rot=None):
    o.location = loc; o.scale = (max(s, 0.001),) * 3
    if rot is not None: o.rotation_euler = rot; kf(o, "rotation_euler", f)
    kf(o, "location", f); kf(o, "scale", f)
def a_idle(h): face("idle")
def a_sleep(h):
    face("sleep"); ROOT.rotation_euler = (rad(-5), 0, 0); ROOT.scale = (1.03, 1.03, 0.93)
    for i in range(len(h["arms"])): _arm(i, 1, (h["arms"][i][1] + Vector((0, 0, -1.2))), 0.6)
def a_dance(h):       # two hops, a sway, arms up in turn
    face("idle"); n = 24
    for f in range(1, n + 2):
        t = (f - 1) / n; w = TAU * 2 * t; hop = max(0.0, math.sin(w)) ** 0.8; sq = math.cos(w)
        _root(f, (0.12 * math.sin(TAU * t), 0, 0.32 * hop), (0, rad(9) * math.sin(TAU * t), 0), (1 - 0.04 * sq * (hop < 0.05), 1 - 0.04 * sq * (hop < 0.05), 1 + 0.07 * sq * (hop < 0.05)))
        for i in range(len(h["arms"])):
            sx = 1 if h["arms"][i][1].x > 0 else -1; up = (1 + math.sin(TAU * t + (0 if i % 2 == 0 else math.pi))) / 2
            _arm(i, f, (sx * 0.5, -0.2, 1.0) if not h.get("tent") else (h["arms"][i][1].x, h["arms"][i][1].y, 0.5), up * 0.9 + 0.05)
def a_hurt(h):        # 12 frames: knocked back, eyes > <, mouth wide open, sweat drops and little stars
    n = 12; K = [(1, 0), (3, 1), (5, 0.8), (8, 0.9), (12, 0)]; br = h["brow"]; hd = h["head"]
    for f in range(1, n + 1):
        k = crv(f, K); face_key("hurt" if f < 12 else "hurt", f); sh = 0.05 * math.sin(f * 2.4) * (1 if 3 <= f <= 9 else 0)
        _root(f, (sh, 0.16 * k, 0.05 * k), (rad(-17) * k, 0, rad(4) * math.sin(f * 2.4) * k), (1 + 0.05 * k, 1 + 0.05 * k, 1 - 0.07 * k))
        for i in range(len(h["arms"])):
            sx = 1 if h["arms"][i][1].x > 0 else -1; _arm(i, f, (sx * 0.9, 0.1, 0.9) if not h.get("tent") else (h["arms"][i][1].x * 1.3, h["arms"][i][1].y * 1.3, 0.35), k * 0.85)
        for i, o in enumerate(FX["sweat"]):
            u = (f - 2 - i * 0.8) / 8.0; a = rad(-55 + 55 * i)
            if 0 <= u <= 1: _fx(o, f, (hd.x + (0.3 + 0.45 * u) * math.sin(a), br.y + 0.25 * k, hd.z - 0.45 + (0.9 * u - 1.1 * u * u) * 1.2 + 0.3 * math.cos(a)), 1.0 * (1 - u ** 3), (0, -a * 0.6, 0))
            else: _fx(o, f, tuple(hd), 0.0)
        for i, o in enumerate(FX["star"][:3]):
            u = (f - 1 - i * 0.6) / 7.0; a = rad(-70 + 70 * i)
            if 0 <= u <= 1: _fx(o, f, (br.x + (0.3 + 0.35 * u) * math.sin(a), br.y - 0.35 - 0.2 * u, br.z - 0.5 + (0.45 + 0.55 * u) * math.cos(a)), (0.5 + 1.0 * u) * (1.0 if u < 0.6 else (1 - u) / 0.4), (0, rad(160) * u, 0))
            else: _fx(o, f, tuple(br), 0.0)
def a_laugh(h):       # 12-frame loop: eyes squeezed into arcs, big open laugh, pointing ahead / holding the belly, shaking up and down
    n = 12
    for f in range(1, n + 2):
        t = (f - 1) / n; w = TAU * 3 * t; b = (1 - math.cos(w)) / 2; face_key("laugh", f)
        _root(f, (0, 0.06, 0.1 * b), (rad(-9) + rad(3) * math.sin(w), 0, rad(3) * math.sin(TAU * t)), (1 + 0.035 * (1 - b), 1 + 0.035 * (1 - b), 1 - 0.06 * (1 - b)))
        if h.get("tent"):
            for i in range(len(h["arms"])): _arm(i, f, (h["arms"][i][1].x, h["arms"][i][1].y, 0.15 + 0.25 * math.sin(w + i)), 0.6)
        else:
            _arm(0, f, (-0.25, -1.0, 0.12 + 0.1 * math.sin(w)), 0.95); _arm(1, f, (-0.6, -0.75, -0.35 + 0.08 * math.sin(w)), 0.9)
def a_ko(h):          # 24 frames: spins twice, eyes turn to spirals, tongue out, topples over; stars and birds circle its head. Last frame = lying down.
    n = 24; u_ax = Vector((1, -1, 0)).normalized(); hd = h["head"]; ring = FX["ring"]      # topples straight away from the camera: the sprite box stays as narrow as the standing boss
    SP = [(1, 0), (12, 2 * TAU - math.pi / 4), (24, 2 * TAU - math.pi / 4)]          # two turns, ending face-on to the camera so the face stays visible on its back
    FALL = [(1, 0), (11, 0), (16, -80), (18, -66), (20, -75), (22, -72), (24, -72)]
    for f in range(1, n + 1):
        psi = SP[1][1] * min(1.0, ((f - 1) / 11.0)) ** 0.85 if f <= 12 else SP[1][1]; phi = rad(crv(f, FALL)); wob = rad(7) * math.sin(f * 1.3) * (1 if f <= 12 else 0)
        M = Matrix.Rotation(phi, 3, u_ax) @ Matrix.Rotation(wob, 3, 'X') @ Matrix.Rotation(psi, 3, 'Z')
        ROOT.rotation_euler = M.to_euler(); ROOT.location = (0, 0, 0); ROOT.scale = (1, 1, 1)
        face_key("idle" if f < 3 else "ko", f)
        for i in range(len(h["arms"])):
            d = h["arms"][i][1]; sx = 1 if d.x > 0 else -1
            _arm(i, f, (sx * 1.0, 0, 0.6 + 0.3 * math.sin(f * 1.5 + i)) if not h.get("tent") else (d.x, d.y, 0.3 * math.sin(f * 1.5 + i)), 0.8 if f <= 14 else 0.45)
        bpy.context.view_layer.update(); mz = minz_all()
        ROOT.location = (0, 0, -mz + (0.12 * abs(math.sin(f * 0.9)) if f <= 11 else 0.0)); kf(ROOT, "location", f); kf(ROOT, "rotation_euler", f); kf(ROOT, "scale", f)
        bpy.context.view_layer.update(); hp = ROOT.matrix_world @ Vector((hd.x, hd.y, hd.z - 0.35))
        s = crv(f, [(1, 0.001), (3, 0.001), (6, 1.1), (8, 1.0), (24, 1.0)])
        ring.location = (hp.x, hp.y, hp.z + 0.42); ring.scale = (s, s, s); ring.rotation_euler = (rad(10), 0, TAU * 1.5 * (f - 1) / n)
        kf(ring, "location", f); kf(ring, "scale", f); kf(ring, "rotation_euler", f)
BOSS_ACTS = [("idle", a_idle, 1), ("sleep", a_sleep, 1), ("dance", a_dance, 24), ("hurt", a_hurt, 12), ("laugh", a_laugh, 12), ("ko", a_ko, 24)]
ACTS["none"] = lambda h: None
BUILD = {k: globals()["b_" + k] for k in BOSS_NAMES}
