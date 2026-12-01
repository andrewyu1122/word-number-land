# Extra single words added after batch 4.  Run: BUILDERS=builders_words5.py tools/blender/runw.sh full ./incoming/words up:float
_SP = PIPE + "/"
for _f in ("builders_words.py", "builders_subsurf.py"):
    exec(open(_SP + _f, encoding="utf-8").read().split("BUILD = {k[2:]")[0])
for _k in [k for k in list(globals()) if k.startswith("b_")]: del globals()[_k]      # only this file's words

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
BUILD = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_")}
