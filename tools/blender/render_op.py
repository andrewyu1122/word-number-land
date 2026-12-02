# blender -b --python tools/blender/render_op.py -- <outdir (absolute)> [preview]
# The four operator characters (op_plus, op_minus, op_times, op_equals: idle + bounce 12 f) with the toy look-dev.
# Sources: NUMSRC/op_plus_src.blend and op_times_src.blend (navy bars with a white outline bar behind, a face, a saved bounce).
# minus = the plus without its upright bar, equals = two of the flat bars; the bars get a finer subdivision and smooth shading.
import bpy, sys, os
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]; out = argv[0]; prev = 'preview' in argv
SRC = os.environ.get('NUMSRC', 'C:/Users/andrewy/game-assets/num')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookdev
os.makedirs(out, exist_ok=True)
for op in ('plus', 'minus', 'times', 'equals'):
    bpy.ops.wm.open_mainfile(filepath=f"{SRC}/op_{'times' if op == 'times' else 'plus'}_src.blend")
    s = bpy.context.scene; cam = bpy.data.objects['Camera34']; s.camera = cam; D = bpy.data.objects; coll = D['Root'].users_collection[0]
    if op in ('minus', 'equals'):
        for n in ('o.002', 'o.003'): D.remove(D[n], do_unlink=True)
    if op == 'equals':
        for n in ('o', 'o.001'):
            c = D[n].copy(); c.data = D[n].data.copy(); coll.objects.link(c); c.location.z -= 0.52; D[n].location.z += 0.52
        for o in D:
            if o.name.split('.')[0] in ('Eye', 'Pupil', 'Shine') or o.name == 'o.004': o.location.z += 0.52
    for o in D:
        if o.type != 'MESH': continue
        for md in o.modifiers:
            if md.type == 'SUBSURF':
                md.levels = md.render_levels = 3
                for p in o.data.polygons: p.use_smooth = True
    xs, ys = [], []
    for f in range(1, 13):
        s.frame_set(f); bpy.context.view_layer.update(); inv = cam.matrix_world.inverted()
        for o in s.objects:
            if o.type == 'MESH':
                for c in o.bound_box: p = inv @ (o.matrix_world @ Vector(c)); xs.append(p.x); ys.append(p.y)
    sc = max(max(xs) - min(xs), max(ys) - min(ys)) * 1.06
    cam.data.ortho_scale = sc; cam.data.shift_x = (max(xs) + min(xs)) / 2 / sc; cam.data.shift_y = (max(ys) + min(ys)) / 2 / sc
    s.frame_set(1); s.render.resolution_x = s.render.resolution_y = 256 if prev else 512; s.render.resolution_percentage = 100
    lookdev.apply(s, "gloss", cam, family="number")
    if prev: s.eevee.taa_render_samples = 16
    s.render.filepath = f"{out}/op_{op}_idle.png"; bpy.ops.render.render(write_still=True)
    if not prev:
        s.frame_start, s.frame_end = 1, 12; s.render.filepath = f"{out}/op_{op}_bounce_###"; bpy.ops.render.render(animation=True)
    print("DONE", op, flush=True)
