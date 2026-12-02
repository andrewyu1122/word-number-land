# blender -b --python render_boss.py -- <meadow|road|sky|sea|room|night|space> <preview|full> <outdir (absolute)> [action,action | -] [matte|gloss]
# One boss, ONE camera for every state: {name}_idle.png, {name}_sleep.png, {name}_dance_001..024, {name}_hurt_001..012,
# {name}_laugh_001..012, {name}_ko_001..024 (768 px like the original boss renders; preview = 256 px, every 3rd frame).
import sys, os
argv = sys.argv[sys.argv.index('--') + 1:]
name, mode, outdir = argv[:3]; only = argv[3].split(',') if len(argv) > 3 and argv[3] != '-' else None; lookdev = argv[4] if len(argv) > 4 else None
P = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/')
src = open(P + '/wb.py', encoding='utf-8').read()
src = (src.replace('__NAME__', name).replace('__GROUP__', 'none').replace('__OUTDIR__', outdir.replace(os.sep, '/'))
          .replace('__IDLE__', 'True').replace('__ANIM__', 'False').replace('__FIXED__', 'None').replace('__MEAS__', 'False')
          .replace('__NFRAMES__', '24').replace('__BUILDERS__', 'builders_boss.py').replace('__RES__', '768'))
TAIL = r'''
import json as _json
from bpy_extras.object_utils import world_to_camera_view as w2c
os.makedirs(OUTDIR, exist_ok=True)
PREV = MODE == "preview"
LIGHT_K = 0.05; AMBIENT = 0.47        # flat, soft light like the original boss renders (colour on screen ~ 0.41 x base colour)
make_fx(); face("idle"); bpy.context.view_layer.update()
def _aim(o, t): o.rotation_euler = (Vector(t) - o.location).to_track_quat('-Z', 'Y').to_euler()
_cd = bpy.data.cameras.new("C34"); _cd.type = 'ORTHO'; _cd.ortho_scale = 4.0
cam = bpy.data.objects.new("Camera34", _cd); scene.collection.objects.link(cam); cam.location = (-9, -9, 6.8); _aim(cam, (0, 0, 1.2)); scene.camera = cam
def _area(nm, loc, e, size, col, target):
    ld = bpy.data.lights.new(nm, 'AREA'); ld.energy = e * LIGHT_K; ld.size = size; ld.color = col
    lo = bpy.data.objects.new(nm, ld); scene.collection.objects.link(lo); lo.location = loc; _aim(lo, target)
_area("Key", (-4, -5, 7), 900, 4, (1, 0.98, 0.95), (0, 0, 1.1)); _area("Fill", (6, -4, 3), 380, 5, (0.95, 0.97, 1), (0, 0, 1.1)); _area("Rim", (1, 6, 5), 300, 3, (1, 1, 1), (0, 0, 1.1))
bpy.context.view_layer.update(); INV = np.array(cam.matrix_world.inverted())
def world_pts(skip_fx=False):
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); out = []
    for ob in scene.objects:
        if ob.type != 'MESH' or ob.hide_render: continue
        if skip_fx and (ob.name.split('.')[0] in ("Sweat", "Star", "RStar") or ob.parent is None or (ob.parent and ob.parent.name.split('.')[0] in ("Ring", "Bird"))): continue
        ev = ob.evaluated_get(dg); me = ev.to_mesh(); n = len(me.vertices)
        if n:
            co = np.empty(n * 3, dtype=np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(np.float64)
            M = np.array(ev.matrix_world); out.append(co @ M[:3, :3].T + M[:3, 3])
        ev.to_mesh_clear()
    return np.concatenate(out) if out else np.zeros((1, 3))
def minz_all(): return float(world_pts(True)[:, 2].min())
def sbox():
    w = world_pts(); c = w @ INV[:3, :3].T + INV[:3, 3]; return (float(c[:, 0].min()), float(c[:, 0].max()), float(c[:, 1].min()), float(c[:, 1].max()))
SNAP = {o.name: (tuple(o.location), o.rotation_euler.copy(), tuple(o.scale), o.hide_render) for o in bpy.data.objects}
def restore():
    for o in bpy.data.objects:
        if o.animation_data: o.animation_data_clear()
        if o.name in SNAP: o.location, o.rotation_euler, o.scale = SNAP[o.name][0], SNAP[o.name][1], SNAP[o.name][2]; o.hide_render = SNAP[o.name][3]
    face("idle"); scene.frame_set(1)
ACTL = [a for a in BOSS_ACTS if not only or a[0] in only]
BX = {}
for nm, fn, n in BOSS_ACTS:                      # the camera always fits ALL states, even when only some are rendered
    restore(); fn(H); b = None
    for f in range(1, n + 1):
        scene.frame_set(f); s = sbox(); b = s if b is None else (min(b[0], s[0]), max(b[1], s[1]), min(b[2], s[2]), max(b[3], s[3]))
    BX[nm] = b
xmin = min(b[0] for b in BX.values()); xmax = max(b[1] for b in BX.values()); ymin = min(b[2] for b in BX.values()); ymax = max(b[3] for b in BX.values()); g = BX["idle"][2]
FEET = 0.2; Sc = max((ymax - g) / (1 - FEET - 0.04), (g - ymin) / (FEET - 0.03), (xmax - xmin) / 0.92)
cam.data.ortho_scale = Sc; cam.data.shift_x = ((xmin + xmax) / 2) / Sc; cam.data.shift_y = 0.5 + g / Sc - FEET
scene.render.resolution_x = scene.render.resolution_y = 256 if PREV else 768; scene.render.resolution_percentage = 100
pt = cam.matrix_world @ Vector(((xmin + xmax) / 2, g, -10.0)); bpy.context.view_layer.update(); v = w2c(scene, cam, pt)
if abs(v.y - FEET) > 0.01:
    cam.data.shift_x = -cam.data.shift_x; cam.data.shift_y = -cam.data.shift_y; bpy.context.view_layer.update(); v = w2c(scene, cam, pt)
print("REPORT", _json.dumps(dict(name=NAME, S=round(Sc, 3), feet=round(v.y, 3), box={k: [round(x, 2) for x in b] for k, b in BX.items()})), flush=True)
world = bpy.data.worlds.get("World") or bpy.data.worlds.new("World"); scene.world = world; world.use_nodes = True
bg = world.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (0.8, 0.8, 0.85, 1); bg.inputs[1].default_value = AMBIENT
scene.render.engine = 'BLENDER_EEVEE'; scene.render.film_transparent = True; ims = scene.render.image_settings; ims.file_format = 'PNG'; ims.color_mode = 'RGBA'; ims.color_depth = '8'
scene.view_settings.view_transform = 'Standard'; scene.eevee.use_shadows = True; scene.eevee.taa_render_samples = 16 if PREV else 64
if LOOKDEV:                               # toy look-dev replaces the flat boss light
    import sys as _sys; _sys.path.insert(0, PIPE); import lookdev as _ld; _ld.apply(scene, LOOKDEV, cam)
    if PREV: scene.eevee.taa_render_samples = 16
for nm, fn, n in ACTL:
    restore(); fn(H)
    if n == 1:
        scene.frame_set(1); scene.render.filepath = f"{OUTDIR}/{PREFIX}_{nm}.png"; bpy.ops.render.render(write_still=True); continue
    for f in (range(1, n + 1, 3) if PREV else range(1, n + 1)):
        if PREV and nm == "ko" and f == 22: f = 24
        scene.frame_set(f); scene.render.filepath = f"{OUTDIR}/{PREFIX}_{nm}_{f:03d}.png"; bpy.ops.render.render(write_still=True)
restore()
print("DONE", PREFIX, MODE, "S=%.2f" % Sc, flush=True)
'''
exec(compile('PIPE = r"' + P + '"' + chr(10) + 'MODE = "' + mode + '"; only = ' + repr(only) + '; LOOKDEV = ' + repr(lookdev) + chr(10) + src + TAIL, 'boss_' + name, 'exec'), {'__name__': '__main__'})
