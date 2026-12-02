# blender -b --python tools/blender/render_number.py -- <outdir (absolute)> <numbers: "11-99" or "12,20,35"> [preview]
# Rebuild a two-digit number character (11..99) from saved parts and render it with the toy look-dev (gloss, family "number").
# No model was ever saved for most of n11..n100, so this composes them the way the originals were made:
#   tens   = white ten-columns (taken from NUMSRC/n27_src.blend): up to 3 in one row, from 40 on a front row and a back row
#            (back row +1.15 in x, +1.45 in y, standing on a 0.9 slab);
#   ones   = the single-digit character NUMSRC/n{d}.blend, scaled 1.3, standing right of the front row (its left arm removed);
#   arms   = the tens' left arm, the ones' right arm (round tens: two tens arms);
#   label  = the small numeral above; round tens 20..90 wear their hat / glasses.
# Output: n{N}_idle.png, for 11..20 also n{N}_jump_001..024.png and n{N}_sleep.png.  The camera is fitted per number
# (tools/align_num.py re-crops everything afterwards).  n0..n10, nq and n100 are rendered from their own files with
# render_blend_anim.py.  NUMSRC defaults to C:/Users/andrewy/game-assets/num.
import bpy, sys, os, math
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]
out = argv[0]; prev = 'preview' in argv
nums = []
for part in argv[1].split(','):
    if '-' in part: a, b = part.split('-'); nums += list(range(int(a), int(b) + 1))
    else: nums.append(int(part))
SRC = os.environ.get('NUMSRC', 'C:/Users/andrewy/game-assets/num')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookdev
rad = math.radians; os.makedirs(out, exist_ok=True)
UNIT = ("TBlk", "TCore", "Eye", "EyeRim", "Pupil", "Shine", "Mouth", "Tongue", "Leg", "Foot")
KZ = [(1, 0), (4, 0), (6, .35), (12, 1.3), (17, .45), (19, 0), (22, 0), (24, 0)]                                     # the jump saved in n10.blend
KS = [(1, 1, 1), (4, 1.12, .78), (6, .9, 1.22), (12, 1, 1.02), (17, .93, 1.12), (19, 1.22, .74), (22, .96, 1.06), (24, 1, 1)]
KA = [(1, .733), (4, 1.012), (6, 1.745), (12, 2.88), (17, 2.269), (19, .524), (22, .908), (24, .733)]
base = lambda o: o.name.split('.')[0]

def build(N):
    bpy.ops.wm.open_mainfile(filepath=f"{SRC}/n27_src.blend")
    s = bpy.context.scene; root = bpy.data.objects['Root']; coll = root.users_collection[0]
    k, d = N // 10, N % 10
    ones = bpy.data.objects['OnesPiv']     # the two-column 7 of 27: kept for x7, removed otherwise
    kill = [] if d == 7 else [o for o in bpy.data.objects if o.parent and (o.parent == ones or o.parent.parent == ones)] + [ones]
    onesobjs = [o for o in bpy.data.objects if o == ones or (o.parent and (o.parent == ones or o.parent.parent == ones))]
    unit = []
    for o in bpy.data.objects:
        if o in kill or o in onesobjs or o.parent != root or base(o) not in UNIT: continue
        if o.location.x < 0: o.location.x += 1.15; unit.append(o)
        else: kill.append(o)
    for o in kill: bpy.data.objects.remove(o, do_unlink=True)
    def link(o): coll.objects.link(o); return o
    def M(name, c):
        m = bpy.data.materials.new(name); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1); return m
    def fin(m, sc=None, rot=None, smooth=True):
        o = bpy.context.active_object
        if sc: o.scale = sc
        if rot: o.rotation_euler = rot
        if smooth:
            for p in o.data.polygons: p.use_smooth = True
        o.data.materials.append(m); o.parent = root; return o
    def sph(r, loc, m, sc=None): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=32, ring_count=16); return fin(m, sc)
    def cyl(r, h, loc, m, rot=None): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=40); return fin(m, None, rot)
    def cone(r1, r2, h, loc, m, rot=None): bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=loc, vertices=32); return fin(m, None, rot)
    def tor(R, r, loc, m, rot=None): bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, major_segments=40, minor_segments=12); return fin(m, None, rot)
    def box(dims, loc, m, rot=None): bpy.ops.mesh.primitive_cube_add(size=1, location=loc); return fin(m, dims, rot, False)

    nf = k if k <= 3 else (k + 1) // 2; nb = k - nf
    front = [(i - (nf - 1) / 2) * 2.3 for i in range(nf)]; back = [front[i] + 1.15 for i in range(nb)]
    cols = [(x, 0, 0) for x in front] + [(x, 1.45, 0.9) for x in back]
    sets = [unit] + [[link(o.copy()) for o in unit] for _ in cols[1:]]
    for objs, off in zip(sets, cols):
        for o in objs: o.location = o.location + Vector(off)
    if nb:
        box((back[-1] - back[0] + 2.5, 1.4, 0.9), ((back[0] + back[-1]) / 2, 1.45, 0.45), bpy.data.materials['TenSeam'])
    armL = bpy.data.objects['ArmPiv']; armL.location.x = front[0] - 1.0; armL.rotation_euler = (0, 0.733, 0)
    top = 5.28 + (0.9 if nb else 0); otop = 0; ox = 0
    piv = front[-1] + 0.8
    if d == 7:
        ones.location.x = piv; armR = bpy.data.objects['ArmPiv.001']; armR.rotation_euler = (0, -0.733, 0); otop = 5.54; ox = piv + 1.3
    elif d == 9:                            # the tall two-column 9 of 19 (saved asleep: show the eyes again)
        with bpy.data.libraries.load(f"{SRC}/n19_src.blend") as (df, dt): dt.objects = list(df.objects)
        loaded = [o for o in dt.objects if o is not None]; o9 = next(o for o in loaded if base(o) == 'OnesPiv')
        keep = [o for o in loaded if o == o9 or (o.parent and (o.parent == o9 or o.parent.parent == o9))]
        for o in keep: link(o); o.hide_render = False; o.hide_viewport = False
        for o in loaded:
            if o not in keep: bpy.data.objects.remove(o, do_unlink=True)
        o9.parent = root; o9.location.x = piv; armR = next(o for o in keep if base(o) == 'ArmPiv'); armR.rotation_euler = (0, -0.733, 0); otop = 6.84; ox = piv + 1.3
    elif d:
        with bpy.data.libraries.load(f"{SRC}/n{d}.blend") as (df, dt): dt.objects = list(df.objects)
        loaded = [o for o in dt.objects if o is not None]
        oroot = next(o for o in loaded if o.type == 'EMPTY' and o.parent is None)
        bx = [o.location.x for o in loaded if o.name.startswith('Blk')]; bz = [o.location.z for o in loaded if o.name.startswith('Blk')]
        cx = sum(bx) / len(bx); drop = [o for o in loaded if o.type in ('CAMERA', 'LIGHT', 'FONT')]
        pivs = [o for o in loaded if o.type == 'EMPTY' and o.name.startswith('ArmPiv')]
        for p in pivs:
            if p.location.x < cx: drop += [p] + [c for c in loaded if c.parent == p]
        armR = next(p for p in pivs if p.location.x > cx)
        for o in loaded:
            if o in drop: continue
            link(o); o.animation_data_clear()
        for o in drop: bpy.data.objects.remove(o, do_unlink=True)
        T = piv + 0.65 - 1.3 * min(bx)
        oroot.parent = root; oroot.location = (T, 0, 0); oroot.rotation_euler = (0, 0, 0); oroot.scale = (1.3, 1.3, 1.3)
        armR.rotation_euler = (0, -0.733, 0); otop = 1.3 * (max(bz) + 0.48); ox = T + 1.3 * cx
    else:
        bpy.context.view_layer.update(); kids = [(c, armL.matrix_world.inverted() @ c.matrix_world) for c in armL.children]; armR = link(armL.copy())
        from mathutils import Matrix
        for c, rel in kids: c2 = link(c.copy()); c2.parent = armR; c2.matrix_parent_inverse = Matrix.Identity(4); c2.matrix_basis = rel
        armR.location.x = front[-1] + 1.0; armR.rotation_euler = (0, -0.733, 0)
    lab = bpy.data.objects['DigitObj']; lab.data.body = str(N)
    if nb: lab.location = ((back[0] + back[-1]) / 2, 1.45, top + 0.8); lab.data.size = 1.0
    elif otop > top: lab.location = (ox - 0.6, -0.6, otop + 0.6)
    else: lab.location = ((front[0] + front[-1]) / 2, 0, top + (1.5 if d == 0 else 0.6))

    # hats of the round tens: on the front ten nearest the middle (x = 0 or 1.15)
    if d == 0 and k >= 2:
        x0 = 0.0 if nf % 2 else 1.15; Z = 5.28; ink = bpy.data.materials.get('Ink.001') or bpy.data.materials.get('Ink') or M('Ink', (0.08, 0.07, 0.1))
        if k == 2:
            r = M('CapRed', (0.9, 0.12, 0.12)); sph(0.98, (x0, 0, Z), r, (1, 0.72, 0.5)); sph(0.62, (x0 + 0.35, -0.85, Z + 0.06), r, (1.0, 1.0, 0.1)); sph(0.1, (x0, 0, Z + 0.5), r)
        elif k == 3:
            y = M('BowYellow', (1.0, 0.85, 0.1))
            for sx in (-1, 1): cone(0.4, 0.1, 0.62, (x0 + sx * 0.36, 0, Z + 0.38), y, (0, rad(-sx * 90), 0))
            sph(0.17, (x0, 0, Z + 0.38), y)
            for ex in (x0 - 0.5, x0 + 0.5):
                for dx, a in ((-0.13, -22), (0, 0), (0.13, 22)): box((0.05, 0.05, 0.16), (ex + dx, -0.52, Z - 0.02 - abs(dx) * 0.25), ink, (0, rad(a), 0))
        elif k == 4:
            g = M('SpecGreen', (0.2, 0.7, 0.3))
            for ex in (x0 - 0.5, x0 + 0.5): tor(0.37, 0.05, (ex, -0.58, 4.88), g, (rad(90), 0, 0))
            box((0.3, 0.06, 0.07), (x0, -0.58, 4.95), g)
        elif k == 5:
            b = M('HelmBlue', (0.25, 0.55, 0.95)); y = M('DotYellow', (1.0, 0.85, 0.1)); sph(0.86, (x0, 0, Z), b, (1, 0.8, 0.52))
            for i in range(7):
                a = 2 * math.pi * i / 7; cone(0.14, 0.0, 0.34, (x0 + 0.72 * math.cos(a), 0.56 * math.sin(a), Z + 0.3), b, (rad(35) * math.sin(a), rad(35) * math.cos(a), 0))
                a2 = a + math.pi / 7; sph(0.07, (x0 + 0.82 * math.cos(a2), 0.66 * math.sin(a2), Z + 0.1), y)
            cone(0.16, 0.0, 0.36, (x0, 0, Z + 0.58), b)
        elif k == 6:
            p = M('ConePurple', (0.6, 0.35, 0.85)); y = M('DotYellow', (1.0, 0.85, 0.1)); cone(0.52, 0.03, 1.0, (x0, 0, Z + 0.5), p); sph(0.14, (x0, 0, Z + 1.05), M('PomPink', (1.0, 0.5, 0.7)))
            for i in range(5): a = i * 2.4; h = 0.15 + 0.14 * i; rr = 0.52 * (1 - h) + 0.02; sph(0.06, (x0 + rr * math.cos(a), rr * math.sin(a) - 0.0, Z + h), y)
        elif k == 7:
            g = M('BeretGreen', (0.35, 0.75, 0.35)); sph(0.98, (x0, 0, Z + 0.08), g, (1, 0.8, 0.3)); cyl(0.04, 0.3, (x0, 0, Z + 0.45), M('StalkYellow', (1.0, 0.85, 0.1)))
            box((0.7, 0.14, 0.04), (x0, 0, Z + 0.6), M('PropBlue', (0.3, 0.6, 0.95)), (0, 0, rad(25))); box((0.7, 0.14, 0.04), (x0, 0, Z + 0.62), M('PropPink', (1.0, 0.5, 0.7)), (0, 0, rad(115)))
        elif k == 8:
            dk = M('ShadeDark', (0.1, 0.1, 0.14)); pk = M('FramePink', (1.0, 0.55, 0.75))
            for ex in (x0 - 0.5, x0 + 0.5): box((0.68, 0.08, 0.44), (ex, -0.6, 4.86), dk)
            box((1.8, 0.1, 0.12), (x0, -0.6, 5.1), pk)
        elif k == 9:
            bk = M('HatBlack', (0.1, 0.1, 0.13)); rd = M('BandRed', (0.9, 0.12, 0.12))
            cyl(0.88, 0.1, (x0, 0, Z + 0.05), bk); cyl(0.56, 0.95, (x0, 0, Z + 0.55), bk); cyl(0.58, 0.2, (x0, 0, Z + 0.22), rd)
            for sx in (-1, 1): cone(0.15, 0.03, 0.26, (x0 + sx * 0.14, -0.53, 4.08), rd, (0, rad(-sx * 90), 0))
            sph(0.07, (x0, -0.55, 4.08), rd)
    return s, root, armL, armR

def fit(s, cam, frames):
    inv = None; xs, ys = [], []
    for f in frames:
        s.frame_set(f); bpy.context.view_layer.update(); inv = cam.matrix_world.inverted()
        for o in s.objects:
            if o.type not in ('MESH', 'FONT') or o.hide_render: continue
            for c in o.bound_box: p = inv @ (o.matrix_world @ Vector(c)); xs.append(p.x); ys.append(p.y)
    sc = max(max(xs) - min(xs), max(ys) - min(ys)) * 1.06
    cam.data.ortho_scale = sc; cam.data.shift_x = (max(xs) + min(xs)) / 2 / sc; cam.data.shift_y = (max(ys) + min(ys)) / 2 / sc

for N in nums:
    s, root, armL, armR = build(N); cam = bpy.data.objects['Camera34']; s.camera = cam; name = f"n{N}"
    s.render.resolution_x = s.render.resolution_y = 256 if prev else 512; s.render.resolution_percentage = 100
    jump = N <= 20
    if jump:
        for (f, z), (_, sx, sz), (_, a) in zip(KZ, KS, KA):
            root.location = (0, 0, z); root.scale = (sx, sx, sz); root.keyframe_insert("location", frame=f); root.keyframe_insert("scale", frame=f)
            armL.rotation_euler = (0, a, 0); armL.keyframe_insert("rotation_euler", frame=f); armR.rotation_euler = (0, -a, 0); armR.keyframe_insert("rotation_euler", frame=f)
    fit(s, cam, range(1, 25) if jump else [1]); s.frame_set(1); bpy.context.view_layer.update()
    lookdev.apply(s, "gloss", cam, family="number")
    if prev: s.eevee.taa_render_samples = 16
    s.render.filepath = f"{out}/{name}_idle.png"; bpy.ops.render.render(write_still=True)
    if jump:
        if not prev:
            s.frame_start, s.frame_end = 1, 24; s.render.filepath = f"{out}/{name}_jump_###"; bpy.ops.render.render(animation=True)
        for o in (root, armL, armR): o.animation_data_clear()
        s.frame_set(1); root.location = (0, 0, 0); root.scale = (1, 1, 1); armL.rotation_euler = (0, 0.35, 0); armR.rotation_euler = (0, -0.35, 0)
        bpy.context.view_layer.update()
        with bpy.data.libraries.load(f"{SRC}/n11_src.blend") as (df, dt): dt.objects = [n for n in df.objects if n == "Closed"]
        lid0 = dt.objects[0]; lidm = lookdev.mat("lid", (0.06, 0.05, 0.1), "matte"); coll = root.users_collection[0]
        for e in [o for o in bpy.data.objects if base(o) == "Eye" and o.users_collection]:
            w = e.matrix_world.translation.copy(); f = e.dimensions.x / 0.4
            lid = lid0.copy(); lid.data = lid0.data; coll.objects.link(lid); lid.parent = None; lid.matrix_world.identity()
            lid.location = (w.x, w.y - 0.03 * f, w.z + 0.07 * f); lid.scale = (f, f, f); lid.rotation_euler = (0, 0, 0)
            if lid.data.materials: lid.data.materials[0] = lidm
            else: lid.data.materials.append(lidm)
        for o in bpy.data.objects:
            if base(o) in ("Eye", "Pupil", "Shine", "Tongue", "Iris", "Lens"): o.hide_render = True
        s.render.filepath = f"{out}/{name}_sleep.png"; bpy.ops.render.render(write_still=True)
    print("DONE", name, flush=True)
