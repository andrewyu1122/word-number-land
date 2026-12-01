# blender -b <character>.blend --python tools/blender/lookdev_test.py -- <name> <matte|gloss|metal> <outdir (absolute)> [word|letter|number]
# Look-dev trial: renders the SAME saved model with the SAME camera twice -
#   <name>_old.png  the lights / world / materials exactly as saved in the .blend (the current pipeline)
#   <name>_new.png  after lookdev.apply()
import bpy, sys, os
argv = sys.argv[sys.argv.index('--') + 1:]
name, kind, out = argv[:3]; family = argv[3] if len(argv) > 3 else "word"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookdev
s = bpy.context.scene; os.makedirs(out, exist_ok=True)
# the pipeline saves the .blend after the sleep still: put the character back into its idle pose
for o in bpy.data.objects:
    if o.animation_data: o.animation_data_clear()
    base = o.name.split('.')[0]
    if base in ("Eye", "Pupil", "Shine", "EyeRim"): o.hide_render = False; o.hide_viewport = False
    if base in ("Lid", "Lash"): o.hide_render = True; o.hide_viewport = True
root = bpy.data.objects.get("Root")
if root: root.location = (0, 0, 0); root.rotation_euler = (0, 0, 0); root.scale = (1, 1, 1)
s.frame_set(1)
front = bpy.data.objects.get("CameraFront")           # letters: the idle tile is the front view
if front: s.camera = front
s.render.resolution_x = s.render.resolution_y = 512; s.render.resolution_percentage = 100; s.render.film_transparent = True
s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
print("LOOKDEV_TEST", name, "camera", s.camera.name, "lights", [(o.name, round(o.data.energy, 1)) for o in s.objects if o.type == 'LIGHT'],
      "view", s.view_settings.view_transform, "objects", len(bpy.data.objects))
s.render.filepath = f"{out}/{name}_old.png"; bpy.ops.render.render(write_still=True)
lookdev.apply(s, kind, family=family)
s.render.filepath = f"{out}/{name}_new.png"; bpy.ops.render.render(write_still=True)
print("DONE", name)
