# blender -b --python render_barn.py -- <outdir (absolute)> [name builders [matte|gloss]]     e.g. garage builders_car.py | tunnel builders_train.py
# Horse Ranch "egg": barn_s0..s3.png (door closed -> nearly open) + barn_hatch_001..024.png, all with ONE camera.
import sys, os
_a = sys.argv[sys.argv.index('--') + 1:]; out = _a[0]; nm = _a[1] if len(_a) > 1 else 'barn'; bld = _a[2] if len(_a) > 2 else 'builders_horse.py'; lookdev = _a[3] if len(_a) > 3 else None
P = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/')
src = open(P + '/wb.py', encoding='utf-8').read()
src = (src.replace('__NAME__', nm).replace('__GROUP__', 'hatch').replace('__OUTDIR__', out.replace(os.sep, '/'))
          .replace('__IDLE__', 'False').replace('__ANIM__', 'True').replace('__FIXED__', 'None').replace('__MEAS__', 'False')
          .replace('__NFRAMES__', '24').replace('__BUILDERS__', bld).replace('__RES__', '512'))
src = src.replace('H = BUILD[NAME]() or {}', 'H = BUILD[NAME]() or {}' + chr(10) + 'SLEEP=None')
tail = open(P + '/tail_word.py', encoding='utf-8').read()
stills = '''
for _o in bpy.data.objects:
    if _o.animation_data: _o.animation_data_clear()
for _m in bpy.data.materials:
    if _m.node_tree and _m.node_tree.animation_data: _m.node_tree.animation_data_clear()
scene.frame_set(1); ROOT.location = (0, 0, 0)
for _nm, _fn in EXTRA_STILLS:
    _fn(); bpy.context.view_layer.update()
    scene.render.filepath = f"{OUTDIR}/{_nm}.png"; bpy.ops.render.render(write_still=True)
print("DONE stills", flush=True)
'''
exec(compile('PIPE = r"' + P + '"' + chr(10) + 'LOOKDEV = ' + repr(lookdev) + chr(10) + src + tail + stills, 'barn', 'exec'), {'__name__': '__main__'})
