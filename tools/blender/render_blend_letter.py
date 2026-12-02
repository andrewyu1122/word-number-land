# blender -b <letter>.blend --python tools/blender/render_blend_letter.py -- <name> <outdir (absolute)> [no] [preview]
# Re-render a letter character from its saved .blend with the toy look-dev (family "letter"):
#   {name}_jump_001..024.png  the jump saved in the file, 3/4 camera (Camera34)
#   {name}_idle.png           rest pose, FRONT camera (CameraFront) like the letter tiles in the game
#   {name}_no_001..012.png    only with "no" (lowercase): frown + head shake, front camera - same curves as letters_no.py
# Cameras are used exactly as saved; only lights, world and materials change.
import bpy, sys, os, math
argv = sys.argv[sys.argv.index('--') + 1:]
name, out = argv[:2]; do_no = "no" in argv[2:]; prev = "preview" in argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookdev
s = bpy.context.scene; os.makedirs(out, exist_ok=True); rad = math.radians
cam34 = bpy.data.objects.get("Camera34") or s.camera; front = bpy.data.objects.get("CameraFront") or cam34
root = bpy.data.objects["Root"]
s.render.resolution_x = s.render.resolution_y = 256 if prev else 512; s.render.resolution_percentage = 100
s.camera = cam34; lookdev.apply(s, "gloss", cam34, family="letter")
if prev: s.eevee.taa_render_samples = 16
if not prev:
    s.frame_start, s.frame_end = 1, 24
    s.render.filepath = f"{out}/{name}_jump_###"; bpy.ops.render.render(animation=True)
# idle: no animation, arms slightly out, front view; the lights follow the camera so the key stays on the left of the picture
for o in bpy.data.objects:
    if o.animation_data: o.animation_data_clear()
s.frame_set(1); root.location = (0, 0, 0); root.scale = (1, 1, 1); root.rotation_euler = (0, 0, 0)
arms = [o for o in bpy.data.objects if o.name.startswith("ArmPiv")]
for o in arms: o.rotation_euler = (0, rad(20) * (1 if o.location.x < 0 else -1), 0)
s.camera = front; lookdev.setup_lights(s, front, max(1.0, max(o.matrix_world.translation.z for o in bpy.data.objects if o.type == 'MESH') + 0.3), "letter")
s.render.filepath = f"{out}/{name}_idle.png"; bpy.ops.render.render(write_still=True)
if do_no and not prev:
    for o in bpy.data.objects:
        n = o.name.split('.')[0]
        if n == "Brow": o.rotation_euler = (0, rad(24) * (1 if o.location.x < 0 else -1), 0); o.location.z -= 0.035
        elif n == "Tongue": o.hide_render = True
        elif n == "Mouth": o.rotation_euler = (o.rotation_euler[0], o.rotation_euler[1] + math.pi, o.rotation_euler[2]); o.location.z -= 0.115; o.scale = (0.85, 1, 0.75)
    K = [(1, 0), (2.5, 24), (5, -24), (7.5, 24), (10, -24), (12, -6), (13, 0)]
    def val(f):
        for (f0, v0), (f1, v1) in zip(K, K[1:]):
            if f <= f1: u = (f - f0) / (f1 - f0); u = (1 - math.cos(math.pi * u)) / 2; return v0 + (v1 - v0) * u
        return 0
    for f in range(1, 14):
        a = val(f); root.rotation_euler = (0, 0, rad(a)); root.keyframe_insert("rotation_euler", frame=f)
        for o in arms:
            sx = 1 if o.location.x < 0 else -1; o.rotation_euler = (rad(-a * 0.5), rad(20 + abs(a) * 0.35) * sx, 0); o.keyframe_insert("rotation_euler", frame=f)
    s.frame_start, s.frame_end = 1, 12
    s.render.filepath = f"{out}/{name}_no_###"; bpy.ops.render.render(animation=True)
print("DONE", name, flush=True)
