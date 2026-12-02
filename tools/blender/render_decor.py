# blender -b --python render_decor.py -- <name e.g. dino_palm> <outdir (absolute)> [res] [matte|gloss]
# Shop decorations: ONE still {name}_idle.png, transparent, object centred with its base near the bottom edge.
import sys, os
argv = sys.argv[sys.argv.index('--') + 1:]
name, outdir = argv[:2]; res = argv[2] if len(argv) > 2 else '512'; lookdev = argv[3] if len(argv) > 3 else None
P = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/')
src = open(P + '/wb.py', encoding='utf-8').read()
src = (src.replace('__NAME__', name).replace('__GROUP__', 'none').replace('__OUTDIR__', outdir.replace(os.sep, '/'))
          .replace('__IDLE__', 'True').replace('__ANIM__', 'False').replace('__FIXED__', 'None').replace('__MEAS__', 'False')
          .replace('__NFRAMES__', '24').replace('__BUILDERS__', 'builders_decor.py').replace('__RES__', res))
src = src.replace('H = BUILD[NAME]() or {}', 'H = BUILD[NAME]() or {}' + chr(10) + 'SLEEP=None')
tail = open(P + '/tail_word.py', encoding='utf-8').read()
FIT = """_fit_decor()"""
tail = tail.replace('fit_camera(range(1,25), fixed=FIXED)', FIT).replace('bpy.ops.wm.save_as_mainfile', 'pass #')
assert FIT in tail
tail = '''
def _fit_decor(m=0.04):
    """fill the frame: the whole silhouette centred, its lowest point just above the bottom edge"""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    xmin, xmax, ymin, ymax, gx, gy = measure([1]); S = max(ymax - ymin, xmax - xmin) / (1 - 2 * m)
    cam.data.ortho_scale = S; cam.data.shift_x = ((xmin + xmax) / 2) / S; cam.data.shift_y = (ymin + (0.5 - m) * S) / S
    p = cam.matrix_world @ _V(((xmin + xmax) / 2, ymin, -10.0)); bpy.context.view_layer.update(); v = w2c(scene, cam, p)
    if abs(v.y - m) > 0.01 or abs(v.x - 0.5) > 0.01:
        cam.data.shift_x = -cam.data.shift_x; cam.data.shift_y = -cam.data.shift_y; bpy.context.view_layer.update(); v = w2c(scene, cam, p)
    return S, v.y
''' + tail
exec(compile('PIPE = r"' + P + '"' + chr(10) + 'LOOKDEV = ' + repr(lookdev) + chr(10) + src + tail, 'decor_' + name, 'exec'), {'__name__': '__main__'})
