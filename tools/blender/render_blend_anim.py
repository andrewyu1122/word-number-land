# blender -b <thing>.blend --python tools/blender/render_blend_anim.py -- <name> <outdir (absolute)> <states> [kind] [family] [preview]
# Re-render a saved model with the toy look-dev, using the camera and the animation stored in the file (objects, toddler shapes and
# colours, medals, garden plants and animals, single-digit numbers).  <states> is a comma list:
#   idle        frame 1 of the saved scene            -> {name}_idle.png
#   <anim>:N    the saved animation, frames 1..N      -> {name}_<anim>_001..N.png      (jump:12, spin:24, move:12, bounce:12 ...)
#   still=<st>  frame 1 written as {name}_<st>.png   (garden growth stages: still=s1)
#   sleep       frame 1, eyes hidden + closed lids    -> {name}_sleep.png
# kind = matte | gloss (default matte), family = word | letter | number (exposure, see lookdev.P).
import bpy, sys, os
argv = sys.argv[sys.argv.index('--') + 1:]
name, out, states = argv[0], argv[1], argv[2].split(',')
rest = [a for a in argv[3:] if a != 'preview']; prev = 'preview' in argv[3:]
kind = rest[0] if rest else 'matte'; family = rest[1] if len(rest) > 1 else 'word'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookdev
s = bpy.context.scene; os.makedirs(out, exist_ok=True)
s.render.resolution_x = s.render.resolution_y = 256 if prev else 512; s.render.resolution_percentage = 100
lookdev.apply(s, kind, s.camera, family=family)
if prev: s.eevee.taa_render_samples = 16
for st in states:
    if ':' in st:
        a, n = st.split(':'); n = int(n)
        if prev: continue
        s.frame_start, s.frame_end = 1, n; s.render.filepath = f"{out}/{name}_{a}_###"; bpy.ops.render.render(animation=True)
    elif st == 'sleep':
        s.frame_set(1)
        eyes = [o for o in bpy.data.objects if o.name.split('.')[0] in ("Eye", "Pupil", "Shine")]
        for o in eyes: o.hide_render = True
        import bmesh
        for e in [o for o in eyes if o.name.split('.')[0] == "Eye"]:
            bpy.ops.mesh.primitive_cube_add(size=1); lid = bpy.context.active_object; lid.name = "Lid"
            lid.matrix_world = e.matrix_world.copy(); d = e.dimensions; sx, sy, sz = e.scale
            lid.scale = (sx * 1.7 / max(d.x / max(sx, 1e-6), 1e-6) * d.x, sy * 0.3, sz * 0.14 / max(d.z / max(sz, 1e-6), 1e-6) * d.z)
            lid.location.y -= d.y * 0.4; lid.data.materials.append(lookdev.mat("lid", (0.06, 0.05, 0.1), "matte")); lid.parent = e.parent; lid.matrix_parent_inverse = e.parent.matrix_world.inverted() if e.parent else lid.matrix_parent_inverse
        s.render.filepath = f"{out}/{name}_sleep.png"; bpy.ops.render.render(write_still=True)
        for o in eyes: o.hide_render = False
        for o in [o for o in bpy.data.objects if o.name.startswith("Lid")]: bpy.data.objects.remove(o, do_unlink=True)
    else:
        s.frame_set(1); tag = st.split('=')[1] if st.startswith('still=') else 'idle'
        s.render.filepath = f"{out}/{name}_{tag}.png"; bpy.ops.render.render(write_still=True)
print("DONE", name, flush=True)
