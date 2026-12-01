# blender -b <word>.blend --python tools/blender/render_blend_word.py -- <name> <action> <matte|gloss> <outdir (absolute)> [preview]
# Re-render a word whose model only exists as a saved .blend (Sketchfab imports and a few early models: no builder script) with the
# toy look-dev: {name}_idle.png, {name}_{action}_001..024.png, {name}_sleep.png - the camera saved in the .blend is used unchanged.
# The .blend was saved in the sleep pose without animation, so the action is re-applied to Root (same curves as wb.py; parts such as
# wheels or wings cannot be animated because their handles were not saved).
import bpy, sys, os, math
argv = sys.argv[sys.argv.index('--') + 1:]
name, action, kind, out = argv[:4]; prev = len(argv) > 4 and argv[4] == 'preview'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookdev
s = bpy.context.scene; os.makedirs(out, exist_ok=True); N = 24; TAU = math.tau; rad = math.radians
ROOT = bpy.data.objects["Root"]
LIDS = [o for o in bpy.data.objects if o.name.split('.')[0] in ("Lid", "Lash")]
# the file is in its sleep pose: whatever is hidden now (and is not a lid) is the open eyes, whatever they were called in that batch
EYES = [o for o in bpy.data.objects if o.type in ('MESH', 'FONT', 'CURVE') and o not in LIDS and (o.hide_render or o.name.split('.')[0] in ("Eye", "Pupil", "Shine", "EyeRim"))]
def pose(sleep):
    for o in bpy.data.objects:
        if o.animation_data: o.animation_data_clear()
    for o in EYES: o.hide_render = sleep; o.hide_viewport = sleep
    for o in LIDS: o.hide_render = not sleep; o.hide_viewport = not sleep
    ROOT.location = (0, 0, 0); ROOT.rotation_euler = (rad(-6), 0, 0) if sleep else (0, 0, 0); ROOT.scale = (0.93, 0.93, 0.9) if sleep else (1, 1, 1); s.frame_set(1)
def kf(prop, f): ROOT.keyframe_insert(prop, frame=f)
def sine(prop, axis, amp, cycles, phase=0.0):
    for f in range(1, N + 2):
        v = list(getattr(ROOT, prop)); v[axis] = (1.0 if prop == "scale" else 0.0) * 0 + amp * math.sin(TAU * cycles * (f - 1) / N + phase) + (0.0); setattr(ROOT, prop, v); kf(prop, f)
def keys(prop, lst):
    for f, v in lst: setattr(ROOT, prop, v); kf(prop, f)
def a_hop():
    for f, z, sc in [(1,0,(1,1,1)),(4,0,(1.14,1.14,0.74)),(6,0.35,(0.9,0.9,1.24)),(12,1.2,(1,1,1.02)),(17,0.45,(0.93,0.93,1.12)),(19,0,(1.25,1.25,0.7)),(22,0,(0.96,0.96,1.06)),(24,0,(1,1,1))]:
        ROOT.location = (0, 0, z); ROOT.scale = sc; kf("location", f); kf("scale", f)
def a_drive(): sine("location", 2, 0.12, 2); sine("rotation_euler", 0, rad(6), 2, 1.0)
def a_fly(): sine("location", 2, 0.26, 1); sine("rotation_euler", 1, rad(7), 1, math.pi / 2); sine("rotation_euler", 0, rad(4), 1)
def a_swim(): sine("rotation_euler", 2, rad(10), 2, math.pi); sine("location", 2, 0.14, 1); sine("rotation_euler", 0, rad(4), 1, math.pi / 2)
def a_wiggle():
    sine("rotation_euler", 1, rad(22), 2)
    for f in range(1, N + 2): k = 1 + 0.10 * math.sin(TAU * 2 * (f - 1) / N + math.pi / 2); ROOT.scale = (k, k, 2 - k); kf("scale", f)
def a_spin():
    for f in range(1, N + 2): ROOT.rotation_euler = (0, 0, TAU * (f - 1) / N); kf("rotation_euler", f)
    keys("scale", [(1,(1,1,1)),(7,(0.9,0.9,1.12)),(13,(1.1,1.1,0.92)),(19,(0.9,0.9,1.12)),(25,(1,1,1))]); sine("location", 2, 0.12, 1, -math.pi / 2)
def a_float(): sine("location", 2, 0.3, 1); sine("rotation_euler", 1, rad(9), 1, math.pi / 2); sine("location", 0, 0.1, 1, math.pi / 2)
def a_grow(): keys("scale", [(1,(1,1,1)),(6,(0.78,0.78,0.7)),(14,(1.28,1.28,1.32)),(20,(0.94,0.94,0.92)),(25,(1,1,1))]); sine("rotation_euler", 1, rad(6), 1, math.pi / 2)
def a_flash():
    keys("location", [(1,(0,0,0)),(5,(0,0,0.45)),(9,(0,0,0)),(13,(0,0,0.45)),(17,(0,0,0)),(21,(0,0,0.38)),(25,(0,0,0))])
    keys("scale", [(1,(1,1,1)),(5,(0.88,0.88,1.22)),(9,(1.16,1.16,0.86)),(13,(0.88,0.88,1.22)),(17,(1.16,1.16,0.86)),(25,(1,1,1))])
ACTS = dict(hop=a_hop, jump=a_hop, drive=a_drive, fly=a_fly, swim=a_swim, wiggle=a_wiggle, spin=a_spin, float=a_float, grow=a_grow, flash=a_flash, ring=a_wiggle)
pose(False)
res = 256 if prev else 512
s.render.resolution_x = s.render.resolution_y = res; s.render.resolution_percentage = 100
lookdev.apply(s, kind)
if prev: s.eevee.taa_render_samples = 16
s.render.filepath = f"{out}/{name}_idle.png"; bpy.ops.render.render(write_still=True)
if not prev:
    ACTS[action](); s.frame_start, s.frame_end = 1, N
    s.render.filepath = f"{out}/{name}_{action}_###"; bpy.ops.render.render(animation=True)
pose(True); s.render.filepath = f"{out}/{name}_sleep.png"; bpy.ops.render.render(write_still=True)
print("DONE", name)
