# Toy look-dev for Word & Number Land (.claude/skills/toy-lookdev): ONE place for light, world, materials, edges, colour.
#
#   import lookdev                       (after  sys.path.insert(0, <tools/blender>) )
#   m = lookdev.mat("body", (0.9, 0.5, 0.2), "matte")      # new material: matte | gloss | metal
#   lookdev.apply(scene, kind="matte")                       # after the model is built: lights, world, AO, colour management,
#                                                            # bevels on hard parts, and every existing material restyled
#
# Written against Blender 5.2 (property names checked on the installed build with dir(); anything optional sits in _try()).
# Nothing here touches the camera: the fit in tail2.py / tail_word.py decides the sprite size in the game.
import bpy, math
from mathutils import Vector

# ------------------------------------------------------------------ parameters (tune HERE, never per picture)
P = dict(
    key_w=380.0, key_size=5.0, key_az=45.0, key_el=50.0, key_k=5200,      # area light, 45 deg left of the camera, 50 deg up, warm white
    fill_ratio=0.30, fill_size=6.0, fill_az=-55.0, fill_el=12.0, fill_col=(0.86, 0.92, 1.0),
    rim_ratio=0.80, rim_size=3.0, rim_el=52.0, rim_col=(1.0, 1.0, 1.0),   # opposite the key, behind and above
    dist=9.0,
    sky_top=(0.80, 0.90, 1.0), sky_horizon=(1.0, 0.96, 0.90), sky_strength=0.6,
    matte=dict(rough=0.55, spec=0.42, sss=0.10, coat=0.0, metal=0.0),
    gloss=dict(rough=0.25, spec=0.5, sss=0.0, coat=0.2, metal=0.0),
    metal=dict(rough=0.30, spec=0.5, sss=0.0, coat=0.0, metal=1.0),
    grad=0.07,                    # top of a part is this much lighter than its bottom
    sat_boost=1.05,               # flat colours get this much more saturation: the stronger fill would otherwise wash pale colours out
    import_lift=1.2,              # converted emission imports: their texture already has shading painted in, so lift it or they come out dark
    white_from=0.80,              # colours whose darkest channel is above this count as white: (almost) no AO / gradient, or they go grey
    exposure=dict(word=1.0, letter=1.6, number=1.25),   # light multiplier per FAMILY (letters and numbers have always been lit harder)
    ao_dist=0.4, ao_floor=0.78,  # contact darkening: base colour is multiplied by ao_floor .. 1
    sss_scale=0.06,
    bevel_frac=0.07, bevel_min=0.012, bevel_max=0.05, bevel_segments=3,
    samples=64,
    navy=(0.024, 0.023, 0.09),    # #2B2A55 pupils
    dark_floor=(0.044, 0.042, 0.085),   # #3b3a52: darkest body colour allowed
)
EYE_WHITE = ("Eye", "Shine", "EyeRim"); PUPIL = ("Pupil",)
METAL_NAMES = ("gold", "silver")

def _try(fn):
    try: return fn()
    except Exception as e: print("lookdev: skipped", e); return None
def _bsdf(m): return m.node_tree.nodes.get("Principled BSDF") if m and m.use_nodes and m.node_tree else None
def _set(b, name, v):
    if name in b.inputs: b.inputs[name].default_value = v

# ------------------------------------------------------------------ colour management + render
def setup_color(scene):
    _try(lambda: setattr(scene.view_settings, "view_transform", "Standard")); _try(lambda: setattr(scene.view_settings, "look", "None"))
    scene.view_settings.exposure = 0.0; scene.view_settings.gamma = 1.0
def setup_render(scene):
    scene.render.engine = 'BLENDER_EEVEE'; scene.render.film_transparent = True
    ims = scene.render.image_settings; ims.file_format = 'PNG'; ims.color_mode = 'RGBA'; ims.color_depth = '8'
    ev = scene.eevee
    ev.taa_render_samples = P["samples"]; ev.use_shadows = True
    _try(lambda: setattr(ev, "shadow_ray_count", 3)); _try(lambda: setattr(ev, "shadow_step_count", 6))
    # ambient occlusion in EEVEE (5.x): horizon scan through the ray-tracing pipeline, AO only (no colour bleeding surprises)
    _try(lambda: setattr(ev, "use_raytracing", True)); _try(lambda: setattr(ev, "ray_tracing_method", 'SCREEN'))
    _try(lambda: setattr(ev, "use_fast_gi", True)); _try(lambda: setattr(ev, "fast_gi_method", 'AMBIENT_OCCLUSION_ONLY'))
    _try(lambda: setattr(ev, "fast_gi_distance", 0.6)); _try(lambda: setattr(ev, "fast_gi_quality", 0.5))

# ------------------------------------------------------------------ world: soft gradient sky (only fills shadows / tints reflections)
def setup_world(scene):
    w = bpy.data.worlds.new("ToySky"); w.use_nodes = True; nt = w.node_tree; scene.world = w
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputWorld"); bg = nt.nodes.new("ShaderNodeBackground"); ramp = nt.nodes.new("ShaderNodeValToRGB")
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); mr = nt.nodes.new("ShaderNodeMapRange")
    nt.links.new(geo.outputs["Incoming"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], mr.inputs[0])       # view direction: -1 looking up .. 1 looking down
    mr.inputs[1].default_value = 0.15; mr.inputs[2].default_value = -1.0; mr.inputs[3].default_value = 0.0; mr.inputs[4].default_value = 1.0
    nt.links.new(mr.outputs[0], ramp.inputs[0]); ramp.color_ramp.elements[0].color = (*P["sky_horizon"], 1); ramp.color_ramp.elements[1].color = (*P["sky_top"], 1)
    nt.links.new(ramp.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = P["sky_strength"]; nt.links.new(bg.outputs[0], out.inputs[0])
    return w

# ------------------------------------------------------------------ three-point light, placed relative to the CAMERA so "left" is left in the picture
def _aim(o, t): o.rotation_euler = (Vector(t) - o.location).to_track_quat('-Z', 'Y').to_euler()
def setup_lights(scene, cam=None, height=2.2, family="word"):
    cam = cam or scene.camera; ex = P["exposure"].get(family, 1.0)
    for o in [o for o in scene.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o, do_unlink=True)
    k = max(1.0, height / 2.5); c = Vector((0, 0, height / 2)); D = P["dist"] * k
    back = cam.matrix_world.to_quaternion() @ Vector((0, 0, 1)); back.z = 0; back.normalize()        # from the subject towards the camera, on the ground plane
    az0 = math.atan2(back.y, back.x)
    def place(name, az_deg, el_deg, watts, size, col, kelvin=None):
        az = az0 + math.radians(az_deg); el = math.radians(el_deg)                                     # + = to the camera's left
        ld = bpy.data.lights.new(name, 'AREA'); ld.energy = watts * k * k * ex; ld.size = size * k; ld.color = col
        if kelvin: _try(lambda: (setattr(ld, "use_temperature", True), setattr(ld, "temperature", kelvin)))
        _try(lambda: setattr(ld, "use_shadow", True))
        lo = bpy.data.objects.new(name, ld); scene.collection.objects.link(lo)
        lo.location = c + D * Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el))); _aim(lo, c); return lo
    # camera-left is clockwise seen from above for this rig, so "left" = negative azimuth offset from the back vector
    key = place("Key", -P["key_az"], P["key_el"], P["key_w"], P["key_size"], (1, 1, 1), P["key_k"])
    fill = place("Fill", -P["fill_az"], P["fill_el"], P["key_w"] * P["fill_ratio"], P["fill_size"], P["fill_col"])
    rim = place("Rim", -P["key_az"] + 180.0, P["rim_el"], P["key_w"] * P["rim_ratio"], P["rim_size"], P["rim_col"])
    return key, fill, rim

# ------------------------------------------------------------------ materials
def _boost(rgb):
    import colorsys
    h, s_, v = colorsys.rgb_to_hsv(*rgb[:3]); return colorsys.hsv_to_rgb(h, min(1.0, s_ * P["sat_boost"]), v)
def _soft_nodes(m, rgb, src=None, lift=1.0):
    """base colour = (rgb, or the texture / colour node already plugged in) x (top-to-bottom gradient) x (ambient occlusion); returns the output socket"""
    nt = m.node_tree; N = nt.nodes; L = nt.links
    white = src is None and min(rgb[:3]) >= P["white_from"]; grad = P["grad"] * (0.4 if white else 1.0); floor = 0.94 if white else P["ao_floor"]
    if src is None:
        col = N.new("ShaderNodeRGB"); col.outputs[0].default_value = (*(rgb if white else _boost(rgb)), 1); col.label = "ToyBase"; src = col.outputs[0]
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
    g = N.new("ShaderNodeMapRange"); L.new(sep.outputs["Z"], g.inputs[0]); g.inputs[3].default_value = 1.0 - grad / 2; g.inputs[4].default_value = 1.0 + grad / 2
    ao = N.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = P["ao_dist"]; _try(lambda: setattr(ao, "samples", 16))
    a = N.new("ShaderNodeMapRange"); L.new(ao.outputs["AO"], a.inputs[0]); a.inputs[3].default_value = floor; a.inputs[4].default_value = 1.0
    mul = N.new("ShaderNodeMath"); mul.operation = 'MULTIPLY'; L.new(g.outputs[0], mul.inputs[0]); L.new(a.outputs[0], mul.inputs[1])
    if lift != 1.0:
        lf = N.new("ShaderNodeMath"); lf.operation = 'MULTIPLY'; L.new(mul.outputs[0], lf.inputs[0]); lf.inputs[1].default_value = lift; mul = lf
    mix = N.new("ShaderNodeVectorMath"); mix.operation = 'SCALE'; mix.label = "ToyMix"; L.new(src, mix.inputs[0]); L.new(mul.outputs[0], mix.inputs["Scale"])
    return mix.outputs[0]
def _floor_dark(rgb):
    """no pure-black / pure-grey bodies: lift very dark colours to the navy-grey floor"""
    r, g, b = rgb[:3]
    if max(r, g, b) < 0.06: f = P["dark_floor"]; return (max(r, f[0]), max(g, f[1]), max(b, f[2]))
    return (r, g, b)
def _style(m, rgb, kind, emit=0.0):
    b = _bsdf(m); k = P[kind]; nt = m.node_tree
    src = None
    for l in list(b.inputs["Base Color"].links):                 # a texture or colour node already drives the colour: keep it, only shade it
        if l.from_node.label not in ("ToyBase", "ToyMix"): src = l.from_socket
        nt.links.remove(l)
    nt.links.new(_soft_nodes(m, rgb, src, m.get("toy_lift", 1.0)), b.inputs["Base Color"])
    _set(b, "Roughness", k["rough"]); _set(b, "Metallic", k["metal"]); _set(b, "Specular IOR Level", k["spec"])
    _set(b, "Coat Weight", k["coat"]); _set(b, "Coat Roughness", 0.08)
    _set(b, "Subsurface Weight", k["sss"]); _set(b, "Subsurface Scale", P["sss_scale"])
    if "Subsurface Radius" in b.inputs: b.inputs["Subsurface Radius"].default_value = tuple(0.35 + 0.65 * c for c in rgb[:3])   # scatters in the body colour: soft, not waxy
    if emit: _set(b, "Emission Color", (*rgb, 1)); _set(b, "Emission Strength", emit)
    m["toy_kind"] = kind; return m
def mat(name, rgb, kind="matte", emit=0.0):
    """new soft-vinyl material. kind: matte (animals, food, cloth) | gloss (vehicles, plastic, eyes) | metal (coins, key, trumpet)"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    return _style(m, _floor_dark(rgb), kind, emit)
def convert_emission(scene):
    """Sketchfab-style imports are an Emission shader with a baked texture: lights do nothing to them.
    Rebuild each as a Principled BSDF driven by the same texture (alpha kept) so the rig and the toy materials apply."""
    n = 0
    for m in bpy.data.materials:
        if not (m.use_nodes and m.node_tree) or _bsdf(m): continue
        nt = m.node_tree; tex = next((x for x in nt.nodes if x.bl_idname == "ShaderNodeTexImage" and x.image), None)
        out = next((x for x in nt.nodes if x.bl_idname == "ShaderNodeOutputMaterial" and x.is_active_output), None)
        if not tex or not out or not any(x.bl_idname == "ShaderNodeEmission" for x in nt.nodes): continue
        b = nt.nodes.new("ShaderNodeBsdfPrincipled"); b.name = "Principled BSDF"
        nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
        if any(x.bl_idname == "ShaderNodeBsdfTransparent" for x in nt.nodes): nt.links.new(tex.outputs["Alpha"], b.inputs["Alpha"])
        for l in list(out.inputs["Surface"].links): nt.links.remove(l)
        nt.links.new(b.outputs["BSDF"], out.inputs["Surface"]); m["toy_lift"] = P["import_lift"]; n += 1
    return n
def restyle(scene, kind="matte"):
    """convert every material already on the model (built by wb.py's mat()) to the toy look, keeping its colour"""
    use = {}                                                     # material -> names of the objects using it
    for o in scene.objects:
        if o.type in ('MESH', 'FONT', 'CURVE'):
            for s in o.material_slots:
                if s.material: use.setdefault(s.material, set()).add(o.name.split('.')[0])
    for m, names in use.items():
        b = _bsdf(m)
        if not b or m.get("toy_kind"): continue
        rgb = tuple(b.inputs["Base Color"].default_value[:3]); emit = b.inputs["Emission Strength"].default_value if "Emission Strength" in b.inputs else 0.0
        alpha = b.inputs["Alpha"].default_value if "Alpha" in b.inputs else 1.0
        k = kind
        if names & set(PUPIL) and max(rgb) < 0.1: rgb = P["navy"]; k = "gloss"
        elif names <= set(EYE_WHITE): k = "gloss"
        elif m.name.split('.')[0] in METAL_NAMES: k = "metal"
        elif alpha < 0.99 or m.name.split('.')[0] == "glass": k = "gloss"
        else:
            if max(rgb) < 0.12 and k == "gloss": k = "matte"     # tyres, soles, black trim: rubber, not lacquer
            rgb = _floor_dark(rgb)
        _style(m, rgb, k)
        if emit > 0: _set(b, "Emission Strength", emit)          # things that glow keep glowing

# ------------------------------------------------------------------ edges
def bevel_hard(scene):
    """every flat-shaded (hard-surface) part without a bevel gets one, wide enough to catch a highlight at 320 px"""
    n = 0
    for o in scene.objects:
        if o.type != 'MESH' or o.hide_render or not o.data.polygons: continue
        if any(md.type == 'BEVEL' for md in o.modifiers): continue
        if o.data.users > 1: o.data = o.data.copy()              # linked duplicates: the smooth flag below is per mesh, so each object needs its own
        flat = sum(1 for p in o.data.polygons if not p.use_smooth) / len(o.data.polygons)
        if flat < 0.5: continue
        d = [x for x in o.dimensions if x > 1e-4]
        if not d: continue
        w = max(P["bevel_min"], min(P["bevel_max"], min(d) * P["bevel_frac"]))
        if w > min(d) * 0.45: continue                           # too thin to bevel (decals, panel lines)
        md = o.modifiers.new("ToyBevel", 'BEVEL'); md.width = w; md.segments = P["bevel_segments"]; md.limit_method = 'ANGLE'; md.angle_limit = math.radians(40)
        _try(lambda: setattr(md, "harden_normals", True)); _try(lambda: setattr(md, "use_clamp_overlap", True))
        for p in o.data.polygons: p.use_smooth = True            # with the angle-limited bevel + hardened normals faces stay flat, edges round
        n += 1
    return n

# ------------------------------------------------------------------ everything
def apply(scene, kind="matte", cam=None, height=None, family="word"):
    if height is None:
        zs = [(o.matrix_world @ Vector(c)).z for o in scene.objects if o.type in ('MESH', 'FONT', 'CURVE') and not o.hide_render for c in o.bound_box]
        height = (max(zs) - min(zs)) if zs else 2.2
    setup_color(scene); setup_render(scene); setup_world(scene); setup_lights(scene, cam, height, family)
    nc = convert_emission(scene); restyle(scene, kind); nb = bevel_hard(scene)
    print("lookdev: applied kind=%s family=%s height=%.2f bevels=%d emission_converted=%d" % (kind, family, height, nb, nc))
