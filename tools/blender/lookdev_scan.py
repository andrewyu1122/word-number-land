# blender -b --python tools/blender/lookdev_scan.py -- <list.txt: "name path.blend" per line> <out.json>
# Classify every saved model by how its materials are built: "emission" (unlit baked-texture import: lights do nothing until
# lookdev.convert_emission() rebuilds it), "textured" (Principled BSDF with an image texture) or "flat" (code-built, plain colours).
import bpy, sys, json
argv = sys.argv[sys.argv.index('--') + 1:]; out = {}
for line in open(argv[0], encoding='utf-8'):
    if not line.strip(): continue
    name, path = line.strip().split(' ', 1)
    try: bpy.ops.wm.open_mainfile(filepath=path)
    except Exception as e: out[name] = "error"; continue
    kinds = set()
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        for s in o.material_slots:
            m = s.material
            if not m or not m.node_tree: continue
            ids = {n.bl_idname for n in m.node_tree.nodes}
            tex = any(n.bl_idname == "ShaderNodeTexImage" and n.image for n in m.node_tree.nodes)
            if "ShaderNodeBsdfPrincipled" not in ids and "ShaderNodeEmission" in ids and tex: kinds.add("emission")
            elif tex: kinds.add("textured")
            else: kinds.add("flat")
    out[name] = "emission" if "emission" in kinds else "textured" if "textured" in kinds else "flat"
json.dump(out, open(argv[1], 'w'), indent=0); print("SCANNED", len(out))
