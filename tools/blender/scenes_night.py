import bpy, math, random
from mathutils import Vector
SC = "__SCENE__"; OUT = "__OUT__"
NIGHT = SC.endswith("_night"); XMAS = False; BASE = SC.replace("_night", ""); LEVEL = 1
if BASE.startswith(("island_", "ranch_", "city_", "rail_")): LEVEL = int(BASE.split("_")[1]); BASE = BASE.split("_")[0]
import os; os.makedirs(OUT, exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras, bpy.data.curves, bpy.data.worlds):
    for d in list(coll):
        if d.users == 0: coll.remove(d)
scene = bpy.context.scene; rad = math.radians; TAU = math.tau; random.seed(7)
def mat(rgb, rough=0.8, emit=0.0):
    m = bpy.data.materials.new("m"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    for k in ("Specular IOR Level", "Specular"):
        if k in b.inputs: b.inputs[k].default_value = 0.1
    if emit: b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emit
    return m
def grad_mat(c_bottom, c_top, z0, z1):
    m = bpy.data.materials.new("sky"); m.use_nodes = True; nt = m.node_tree; nodes = nt.nodes; links = nt.links
    for n in list(nodes): nodes.remove(n)
    out = nodes.new("ShaderNodeOutputMaterial"); em = nodes.new("ShaderNodeEmission"); ramp = nodes.new("ShaderNodeValToRGB")
    geo = nodes.new("ShaderNodeNewGeometry"); sep = nodes.new("ShaderNodeSeparateXYZ"); mr = nodes.new("ShaderNodeMapRange")
    links.new(geo.outputs["Position"], sep.inputs[0]); links.new(sep.outputs["Z"], mr.inputs[0]); mr.inputs[1].default_value = z0; mr.inputs[2].default_value = z1
    links.new(mr.outputs[0], ramp.inputs[0]); ramp.color_ramp.elements[0].color = (*c_bottom, 1); ramp.color_ramp.elements[1].color = (*c_top, 1)
    links.new(ramp.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.0; links.new(em.outputs[0], out.inputs[0]); return m
def smooth(o):
    for p in o.data.polygons: p.use_smooth = True
def S(r, loc, scale=(1,1,1), m=None, rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=r, location=loc); o = bpy.context.active_object; o.scale = scale
    if rot: o.rotation_euler = rot
    o.data.materials.append(m); smooth(o); return o
def B(loc, scale, m, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.active_object; o.scale = scale
    if rot: o.rotation_euler = rot
    o.data.materials.append(m); return o
def Cy(r, d, loc, m, rot=(0,0,0), verts=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=loc, rotation=rot); o = bpy.context.active_object; o.data.materials.append(m); smooth(o); return o
def Co(r, d, loc, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, depth=d, location=loc, rotation=rot); o = bpy.context.active_object; o.data.materials.append(m); smooth(o); return o
def To(R, r, loc, m, rot=(0,0,0), scale=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=40, minor_segments=12); o = bpy.context.active_object; o.scale = scale; o.data.materials.append(m); smooth(o); return o
def plane(loc, sx, sy, m, rot=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.active_object; o.scale = (sx, sy, 1); o.data.materials.append(m); return o
def cloud(x, y, z, s=1.0, m=None):
    for (dx, dz, r) in [(0,0,0.9),(-1.0,-0.1,0.65),(1.0,-0.1,0.7),(0.4,0.5,0.6),(-0.5,0.4,0.55)]: S(r*s, (x+dx*s, y, z+dz*s), (1, 0.6, 1), m)
def tree(x, y, s=1.0, leaf=(0.35,0.7,0.3), trunk=(0.5,0.32,0.15)):
    Cy(0.18*s, 1.4*s, (x, y, 0.7*s), mat(trunk)); S(0.9*s, (x, y, 1.9*s), (1,1,0.9), mat(leaf)); S(0.6*s, (x-0.6*s, y, 1.5*s), (1,1,1), mat(leaf)); S(0.6*s, (x+0.6*s, y, 1.6*s), (1,1,1), mat(leaf))
def star_dots(n, zmin, zmax, y=60, spread=40, r=0.12, col=(1,1,0.9)):
    m = mat(col, 0.5, 4.0)
    for k in range(n): S(r*random.uniform(0.6,1.4), (random.uniform(-spread, spread), y - random.uniform(0, 5), random.uniform(zmin, zmax)), (1,1,1), m, None)
# ---------- camera / common ----------
scene.render.resolution_x, scene.render.resolution_y = 1200, 750; scene.render.resolution_percentage = 100
cd = bpy.data.cameras.new("C"); cd.lens = 35; cd.sensor_width = 36
cam = bpy.data.objects.new("Cam", cd); scene.collection.objects.link(cam); cam.location = (0, -9, 2.4); cam.rotation_euler = (rad(99), 0, 0); scene.camera = cam
world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
sun = bpy.data.lights.new("Sun", 'SUN'); sun.energy = 3.0; sun.angle = rad(10); so = bpy.data.objects.new("Sun", sun); scene.collection.objects.link(so); so.rotation_euler = (rad(50), rad(15), rad(-30))
def sky(c_bottom, c_top, ambient=(0.7,0.75,0.85), strength=0.6):
    plane((0, 90, 25), 400, 110, grad_mat(c_bottom, c_top, -20, 70), (rad(90), 0, 0))
    bg = world.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (*ambient, 1); bg.inputs[1].default_value = strength
def ground(col, depth=100):
    plane((0, depth/2 - 2, 0), 400, depth, mat(col))
if BASE == "meadow":
    sky((0.75, 0.9, 1.0), (0.4, 0.7, 1.0)); ground((0.5, 0.8, 0.35))
    for (x, y, r) in [(-14, 40, 9), (12, 45, 11), (-2, 55, 10), (22, 38, 8)]: S(r, (x, y, -r*0.55), (1, 0.7, 1), mat((0.45, 0.75, 0.35)))
    tree(-7, 12, 1.6); tree(7.5, 14, 1.4); tree(-12, 20, 2.0); tree(13, 22, 1.8)
    for k in range(24):
        x = random.choice([-1, 1]) * random.uniform(2.5, 9); y = random.uniform(2, 12); c = random.choice([(1,0.4,0.5),(1,0.85,0.2),(1,1,1),(0.7,0.5,1)])
        Cy(0.03, 0.3, (x, y, 0.15), mat((0.3,0.6,0.25))); S(0.12, (x, y, 0.33), (1,1,0.6), mat(c))
    cm = mat((1,1,1), 0.9); cloud(-9, 50, 14, 1.6, cm); cloud(10, 55, 17, 1.9, cm); cloud(2, 60, 20, 1.4, cm)
    S(1.6, (-13, 70, 24), (1,1,1), mat((1, 0.95, 0.6), 0.5, 3.0))
elif BASE == "sea":   # underwater
    sky((0.25, 0.65, 0.85), (0.1, 0.35, 0.7), (0.3, 0.6, 0.8), 0.9); ground((0.9, 0.82, 0.6))
    sun.energy = 2.0
    for (x, y, h, c) in [(-8, 8, 3.5, (0.2,0.6,0.3)), (-6.5, 12, 4.5, (0.3,0.7,0.35)), (9, 9, 4, (0.2,0.6,0.3)), (11, 14, 5, (0.3,0.7,0.35)), (-12, 20, 6, (0.25,0.65,0.3)), (14, 22, 6, (0.25,0.65,0.3))]:
        for k in range(5): S(0.35, (x + 0.35*math.sin(k*1.2), y, 0.4 + k*h/5), (1, 0.4, 1.3), mat(c), (0, rad(10*math.sin(k*1.2)), 0))
    for (x, y, r) in [(-9, 6, 1.2), (8, 5, 1.0), (-14, 15, 2.2), (15, 16, 2.4), (-13, 30, 3), (14, 34, 3)]: S(r, (x, y, r*0.35), (1.2, 1, 0.7), mat((0.6, 0.6, 0.65)))
    bm = mat((0.85, 0.95, 1.0), 0.2, 0.5)
    for k in range(30): S(random.uniform(0.08, 0.25), (random.uniform(-16, 16), random.uniform(5, 40), random.uniform(2, 12)), (1,1,1), bm)
    for k in range(6): S(0.5, (random.uniform(-16, 16), random.uniform(25, 45), random.uniform(4, 10)), (1.6, 0.5, 0.9), mat(random.choice([(1,0.6,0.2),(1,0.9,0.3),(0.9,0.4,0.6)])))
    for (x, y) in [(-11, 10), (12, 12)]:
        for k in range(5): a = k*0.6-1.2; Cy(0.12, 2.5, (x + 1.2*math.sin(a), y, 1.2), mat((1, 0.5, 0.55)), (0, a, 0))
elif BASE == "sky":
    sky((0.8, 0.92, 1.0), (0.35, 0.65, 1.0)); ground((0.95, 0.97, 1.0))
    cm = mat((1, 1, 1), 0.9)
    for (x, y, s) in [(-9, 4, 2.0), (-3, 6, 1.8), (4, 5, 2.2), (10, 6, 1.9), (-14, 10, 2.6), (15, 11, 2.4), (0, 14, 2.5), (-7, 18, 3), (8, 20, 3)]: cloud(x, y, 0.3*s, s, cm)
    cloud(-10, 45, 13, 1.6, cm); cloud(11, 50, 16, 2.0, cm); cloud(0, 60, 22, 1.5, cm); cloud(-16, 55, 20, 1.8, cm)
    S(1.8, (13, 70, 26), (1,1,1), mat((1, 0.95, 0.6), 0.5, 3.0))
    for (x, z) in [(-12, 18), (-10.5, 18.6), (-9, 18.2), (14, 21), (15.5, 21.5)]:
        for sx in (-1, 1): B((x + sx*0.35, 50, z + 0.15), (0.7, 0.05, 0.08), mat((0.2,0.2,0.3)), (0, rad(sx*-25), 0))
elif BASE == "road":
    sky((0.8, 0.9, 1.0), (0.45, 0.7, 1.0)); ground((0.5, 0.78, 0.35))
    plane((0, 48, 0.02), 9, 100, mat((0.42, 0.43, 0.48)))
    for k in range(25): B((0, 1 + k*4, 0.04), (0.3, 1.6, 0.02), mat((1, 0.9, 0.3)))
    for sx in (-1, 1):
        plane((sx*4.8, 48, 0.03), 0.6, 100, mat((0.85, 0.85, 0.85)))
        for k, (y, h, c) in enumerate([(10, 3, (1, 0.6, 0.5)), (16, 4.5, (0.6, 0.8, 1)), (24, 3.5, (1, 0.85, 0.5)), (34, 5, (0.8, 0.7, 1))]):
            x = sx * (8 + (k % 2)*2); B((x, y, h/2), (3.5, 3.5, h), mat(c)); Co(2.6, 1.6, (x, y, h + 0.8), mat((0.8, 0.3, 0.25)))
            for wz in range(int(h) - 1): B((x - sx*1.8, y, 1.2 + wz), (0.08, 0.8, 0.8), mat((0.95, 0.95, 0.7), 0.3, 0.3))
        tree(sx*7, 5, 1.3); tree(sx*12, 29, 1.6)
    cm = mat((1,1,1), 0.9); cloud(-8, 55, 16, 1.7, cm); cloud(9, 60, 19, 1.5, cm)
elif BASE == "space":
    sky((0.15, 0.1, 0.35), (0.03, 0.02, 0.1), (0.2, 0.15, 0.35), 0.5); ground((0.55, 0.55, 0.62))
    sun.energy = 2.5; so.rotation_euler = (rad(55), rad(-20), rad(30))
    star_dots(160, 6, 60)
    for (x, y, r) in [(-7, 6, 1.0), (6, 9, 1.3), (-13, 14, 1.8), (12, 18, 1.5), (-3, 25, 2)]: To(r, 0.25, (x, y, 0.0), mat((0.45, 0.45, 0.52)), scale=(1, 1, 0.6))
    S(3.5, (-13, 55, 20), (1,1,1), mat((1.0, 0.6, 0.3), 0.7)); To(5.5, 0.5, (-13, 55, 20), mat((1.0, 0.85, 0.6)), (rad(70), 0, rad(20)), (1,1,0.3))
    S(2.2, (13, 50, 14), (1,1,1), mat((0.4, 0.8, 1.0), 0.7)); S(1.2, (16, 45, 24), (1,1,1), mat((0.8, 0.8, 0.85), 0.8))
    for k in range(6): a = k; S(0.4, (13 + 2.6*math.cos(a), 50, 14 + 1.0*math.sin(a)), (1,1,1), mat((0.3, 0.6, 0.9), 0.7))
elif BASE == "island":
    sky((0.85, 0.95, 1.0), (0.3, 0.65, 1.0)); ground((0.98, 0.9, 0.62), 30)
    sun.energy = 3.4
    # sea beyond the beach, with a lighter shallow band and foam
    plane((0, 75, -0.02), 400, 95, mat((0.15, 0.55, 0.9), 0.3)); plane((0, 30.5, -0.01), 400, 5, mat((0.4, 0.8, 0.95), 0.3))
    for k in range(10): S(random.uniform(0.6, 1.2), (random.uniform(-30, 30), 28 + random.uniform(-0.6, 0.6), 0.0), (1, 0.35, 0.12), mat((1, 1, 1), 0.9))
    for k in range(14): B((random.uniform(-40, 40), random.uniform(36, 70), 0.0), (random.uniform(1.5, 3.5), 0.12, 0.05), mat((0.7, 0.9, 1.0), 0.3))
    # distant islet with volcano + smoke
    S(9, (14, 48, -4.5), (1, 0.7, 1), mat((0.3, 0.6, 0.3))); Co(6.5, 9.0, (14, 48, 4.4), mat((0.45, 0.35, 0.3))); Co(1.6, 1.0, (14, 48, 8.9), mat((0.95, 0.4, 0.15), 0.5, 1.5))
    for k in range(4): S(1.0 + 0.4*k, (14 + 0.6*k, 47 - 0.5*k, 10 + 1.5*k), (1, 0.8, 0.8), mat((0.85, 0.85, 0.9), 0.9))
    S(7, (-20, 50, -4), (1, 0.7, 1), mat((0.32, 0.62, 0.32)))
    # palms
    def palm(x, y, s=1.0, lean=0.0):
        for k in range(7): Cy(0.17*s*(1 - 0.05*k), 0.8*s, (x + lean*k*0.12*s, y, 0.3*s + k*0.62*s), mat((0.6, 0.42, 0.22)), (0, rad(-lean*8), 0))
        top = (x + lean*0.8*s, y, 4.5*s)
        for k in range(7):
            a = k*TAU/7; o = S(1.1*s, (top[0] + 1.3*s*math.cos(a), top[1] + 1.3*s*math.sin(a), top[2] - 0.35*s), (1.0, 0.32, 0.12), mat((0.25, 0.65, 0.3)), (0, rad(-22), a))
        for k in range(3): S(0.22*s, (top[0] + 0.25*s*math.cos(k*2.1), top[1] + 0.25*s*math.sin(k*2.1), top[2] - 0.2*s), (1,1,1), mat((0.5, 0.32, 0.15)))
    palm(-8.5, 9, 1.5, 0.6); palm(9.5, 11, 1.3, -0.5); palm(-13, 17, 1.7, 0.3); palm(14, 19, 1.5, -0.3)
    # rocks, shells, starfish, bushes kept at the sides
    for (x, y, r) in [(-10, 5, 0.9), (-11.5, 6.2, 0.6), (11, 6, 0.8)]: S(r, (x, y, r*0.35), (1, 0.8, 0.6), mat((0.6, 0.6, 0.62)))
    for (x, y) in [(-6.5, 3.2), (7.5, 2.8), (12.5, 4.5)]: S(0.25, (x, y, 0.1), (1, 0.8, 0.45), mat((1.0, 0.8, 0.85)))
    for k in range(5): a = k*TAU/5; S(0.14, (-9 + 0.3*math.cos(a), 2.2 + 0.3*math.sin(a), 0.06), (1.6, 0.7, 0.4), mat((1.0, 0.55, 0.3)), (0, 0, a))
    for (x, y, s) in [(-15, 12, 1.4), (16, 13, 1.2), (-12, 24, 1.5), (13, 25, 1.3)]: S(s, (x, y, s*0.5), (1, 0.8, 0.7), mat((0.3, 0.7, 0.3))); S(s*0.7, (x + s*0.8, y + 0.3, s*0.45), (1, 0.8, 0.7), mat((0.35, 0.75, 0.3)))
    if LEVEL >= 2:   # waterfall on the left hill + ferns
        S(4.5, (-7, 27, -1.0), (1, 0.8, 1.1), mat((0.3, 0.62, 0.3))); B((-6.5, 25, 2.0), (1.6, 1.0, 4.0), mat((0.5, 0.5, 0.55)))
        wm = mat((0.85, 0.95, 1.0), 0.3, 0.3); B((-6.5, 24.3, 2.4), (1.1, 0.25, 4.6), wm); S(0.9, (-6.5, 24.0, 0.25), (1.4, 1.0, 0.35), wm)
        for k in range(8): S(random.uniform(0.2, 0.4), (-6.5 + random.uniform(-0.9, 0.9), 23.6, random.uniform(0.2, 0.7)), (1, 0.7, 0.6), mat((1, 1, 1), 0.9))
        plane((-6.5, 22.5, 0.03), 5, 3, mat((0.4, 0.75, 0.95), 0.3))
        def fern(x, y, s=1.0):
            for k in range(7):
                a = k*TAU/7; S(0.9*s, (x + 0.8*s*math.cos(a), y + 0.8*s*math.sin(a), 0.5*s), (1.0, 0.28, 0.1), mat((0.25, 0.6, 0.25)), (0, rad(-35), a))
        fern(-9.5, 14, 1.2); fern(10.5, 15, 1.1); fern(-15, 10.5, 1.0); fern(15.5, 9.5, 1.3); fern(-3.2, 22, 1.2); fern(4.5, 24, 1.3)
    if LEVEL >= 3:   # second volcano, rainbow, flowers
        S(6, (-18, 46, -3), (1, 0.7, 1), mat((0.3, 0.6, 0.3))); Co(4.5, 6.5, (-18, 46, 3.2), mat((0.42, 0.33, 0.3))); Co(1.1, 0.8, (-18, 46, 6.5), mat((0.95, 0.4, 0.15), 0.5, 1.5))
        for k in range(3): S(0.8 + 0.3*k, (-18 - 0.5*k, 45.5, 7.4 + 1.2*k), (1, 0.8, 0.8), mat((0.85, 0.85, 0.9), 0.9))
        for i, c in enumerate([(1, 0.3, 0.3), (1, 0.6, 0.2), (1, 0.9, 0.3), (0.4, 0.8, 0.4), (0.4, 0.6, 1.0), (0.6, 0.4, 0.9)]):
            To(13 - i*0.55, 0.28, (0, 62, 2), mat(c, 0.8, 0.6), (rad(90), 0, 0))
        for k in range(26):
            x = random.choice([-1, 1]) * random.uniform(3, 14); y = random.uniform(4, 16); c = random.choice([(1,0.4,0.5),(1,0.85,0.2),(1,1,1),(0.7,0.5,1),(1,0.5,0.2)])
            Cy(0.03, 0.3, (x, y, 0.15), mat((0.3,0.6,0.25))); S(0.13, (x, y, 0.33), (1,1,0.6), mat(c))
        for (x, y, s) in [(-7, 24, 1.6), (8, 23, 1.5), (-17, 20, 1.3), (17, 22, 1.4)]: S(s, (x, y, s*0.5), (1, 0.8, 0.7), mat((0.3, 0.72, 0.3)))
        palm(-3, 24, 1.2, 0.4); palm(3.5, 25, 1.1, -0.4)
    cm = mat((1,1,1), 0.9); cloud(-11, 52, 15, 1.7, cm); cloud(6, 58, 19, 1.5, cm); cloud(20, 55, 17, 1.2, cm)
    S(1.7, (-16, 70, 26), (1,1,1), mat((1, 0.95, 0.6), 0.5, 3.0))
elif BASE == "reef":   # coral reef sea floor
    sky((0.3, 0.7, 0.9), (0.08, 0.3, 0.65), (0.3, 0.6, 0.8), 0.9); ground((0.92, 0.85, 0.62))
    sun.energy = 2.2
    def coral(x, y, s, c):
        for k in range(6):
            a = k*TAU/6 + 0.3; Cy(0.14*s, 1.4*s, (x + 0.3*s*math.cos(a), y + 0.3*s*math.sin(a), 0.7*s), mat(c), (rad(22*math.cos(a)), rad(22*math.sin(a)), 0))
            S(0.2*s, (x + 0.75*s*math.cos(a), y + 0.75*s*math.sin(a), 1.35*s), (1, 1, 1), mat(c)); Cy(0.1*s, 0.8*s, (x + 0.75*s*math.cos(a), y + 0.75*s*math.sin(a), 1.7*s), mat(c), (rad(-15*math.cos(a)), rad(-15*math.sin(a)), 0))
        Cy(0.3*s, 1.0*s, (x, y, 0.5*s), mat(c)); S(0.35*s, (x, y, 1.1*s), (1, 1, 1), mat(c))
    def brain(x, y, s, c):
        S(s, (x, y, s*0.5), (1, 1, 0.7), mat(c))
        for k in range(8): To(s*(0.3 + 0.08*k), s*0.05, (x, y, s*0.5 + 0.1*s*k*(1-k/9)), mat(tuple(v*0.8 for v in c)), scale=(1, 1, 1))
    def anemone(x, y, s, c):
        for k in range(14): a = k*TAU/14; Cy(0.07*s, 1.2*s, (x + 0.35*s*math.cos(a), y + 0.35*s*math.sin(a), 0.6*s), mat(c), (rad(18*math.cos(a+1)), rad(18*math.sin(a+1)), 0)); S(0.1*s, (x + 0.45*s*math.cos(a), y + 0.45*s*math.sin(a), 1.2*s), (1, 1, 1), mat((1, 0.6, 0.7)))
    def weed(x, y, h, c):
        for k in range(6): S(0.3, (x + 0.3*math.sin(k*1.1), y, 0.4 + k*h/6), (1, 0.4, 1.2), mat(c), (0, rad(12*math.sin(k*1.1)), 0))
    coral(-8.5, 14, 1.3, (1.0, 0.45, 0.4)); coral(9.5, 15, 1.2, (1.0, 0.6, 0.2)); coral(-13.5, 22, 1.6, (0.95, 0.35, 0.6)); coral(14, 24, 1.5, (0.6, 0.4, 0.9)); coral(0, 26, 1.4, (1.0, 0.5, 0.7))
    brain(-5, 17, 1.5, (0.95, 0.5, 0.3)); brain(6, 18, 1.3, (0.9, 0.7, 0.3)); brain(-11, 30, 2.2, (1.0, 0.45, 0.5)); brain(12, 32, 2.0, (0.5, 0.75, 0.9))
    anemone(-11, 12, 1.2, (0.9, 0.3, 0.6)); anemone(12, 12, 1.0, (0.3, 0.7, 0.6)); anemone(-2.5, 22, 1.5, (0.95, 0.55, 0.2)); anemone(3.5, 23, 1.4, (0.5, 0.4, 0.9))
    weed(-7.5, 16, 4, (0.2, 0.6, 0.35)); weed(8, 17, 4.5, (0.25, 0.65, 0.3)); weed(-16, 15, 5, (0.2, 0.55, 0.3)); weed(17, 16, 5, (0.25, 0.6, 0.35)); weed(-3, 34, 6, (0.2, 0.6, 0.35)); weed(4, 36, 6, (0.2, 0.6, 0.35))
    for (x, y, r) in [(-15, 36, 4), (14, 40, 5), (0, 48, 6), (-6, 42, 3)]: S(r, (x, y, r*0.3), (1.3, 1, 0.6), mat((0.4, 0.5, 0.65)))
    bm = mat((0.85, 0.95, 1.0), 0.2, 0.5)
    for k in range(32): S(random.uniform(0.08, 0.25), (random.uniform(-16, 16), random.uniform(5, 40), random.uniform(2, 13)), (1,1,1), bm)
    for k in range(8): S(0.5, (random.uniform(-16, 16), random.uniform(25, 45), random.uniform(4, 10)), (1.6, 0.5, 0.9), mat(random.choice([(1,0.6,0.2),(1,0.9,0.3),(0.9,0.4,0.6)])))
elif BASE == "library":   # warm children's reading corner (Read mode)
    sky((0.98, 0.9, 0.74), (0.98, 0.9, 0.74), (0.85, 0.75, 0.65), 0.55); ground((0.86, 0.66, 0.42))
    plane((0, 22, 10), 60, 22, mat((0.99, 0.9, 0.72)), (rad(90), 0, 0)); sun.energy = 2.0; sun.color = (1.0, 0.95, 0.85)
    for k in range(-24, 25): B((k*1.6, 26, 0.01), (0.05, 56, 0.02), mat((0.74, 0.54, 0.32)))
    B((0, 21.8, 0.4), (60, 0.3, 0.8), mat((1, 0.97, 0.9)))
    cols = [(0.92, 0.33, 0.3), (0.3, 0.55, 0.92), (0.35, 0.72, 0.42), (0.97, 0.78, 0.25), (0.72, 0.45, 0.85), (0.98, 0.55, 0.25), (0.3, 0.75, 0.78), (0.95, 0.5, 0.65)]
    def shelf(x0, w=6.2, hgt=9.2, rows=4):
        B((x0, 20.9, hgt/2), (w, 1.5, hgt), mat((0.72, 0.5, 0.3))); B((x0, 20.2, hgt/2), (w - 0.5, 0.3, hgt - 0.5), mat((0.55, 0.36, 0.2)))
        rh = (hgt - 0.6)/rows
        for r in range(rows):
            B((x0, 20.3, 0.3 + r*rh), (w - 0.3, 1.2, 0.16), mat((0.78, 0.56, 0.34))); x = x0 - w/2 + 0.45
            while x < x0 + w/2 - 0.5:
                bw = random.uniform(0.3, 0.55); bh = rh*random.uniform(0.6, 0.86); tilt = rad(random.choice([0, 0, 0, 0, 9]))
                B((x + bw/2, 20.0, 0.38 + r*rh + bh/2), (bw, 0.9, bh), mat(random.choice(cols)), (0, tilt, 0)); x += bw + 0.06
        B((x0, 20.9, hgt + 0.1), (w + 0.3, 1.7, 0.2), mat((0.78, 0.56, 0.34)))
    shelf(-11.2); shelf(11.2)
    S(0.8, (-12.2, 20.6, 10.1), (1, 1, 1), mat((0.4, 0.7, 0.9))); Cy(0.25, 0.3, (-12.2, 20.6, 9.35), mat((0.6, 0.4, 0.25)))                    # globe
    Cy(0.5, 0.7, (10.2, 20.6, 9.65), mat((0.85, 0.5, 0.35))); S(0.9, (10.2, 20.6, 10.6), (1, 1, 1.1), mat((0.4, 0.72, 0.4)))                    # plant
    # window with soft sunlight, high on the wall
    B((0, 21.7, 9.6), (7.0, 0.3, 5.4), mat((1, 1, 1))); B((0, 21.5, 9.6), (6.4, 0.2, 4.8), mat((0.5, 0.74, 0.95), 0.3, 0.0))
    B((0, 21.4, 9.6), (0.22, 0.1, 4.8), mat((1, 1, 1))); B((0, 21.4, 9.6), (6.4, 0.1, 0.22), mat((1, 1, 1)))
    S(1.0, (-1.6, 21.45, 10.9), (1, 0.05, 1), mat((1.0, 0.92, 0.55), 0.5, 1.2)); cm = mat((1, 1, 1), 0.9)
    for (dx, dz, r) in [(0, 0, 0.6), (-0.6, -0.1, 0.42), (0.6, -0.08, 0.45)]: S(r, (1.7 + dx, 21.45, 8.6 + dz), (1, 0.05, 1), cm)
    for sx in (-1, 1): B((sx*3.9, 21.3, 9.6), (1.1, 0.12, 6.0), mat((0.98, 0.72, 0.45)))
    for k in range(11):                                   # paper bunting between the shelves
        x = -6.5 + 13*k/10; z = 14.6 - 1.0*math.sin(math.pi*k/10)
        bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.5, depth=0.05, location=(x, 21.78, z), rotation=(rad(90), 0, rad(180))); o = bpy.context.active_object; o.data.materials.append(mat(cols[k % 8]))
    # push everything on the back wall away from the camera (same picture, but the floor now fills the bottom ~1/5)
    camv = Vector((0, -9, 2.4)); K_ = 2.0
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and o.location.y > 19.5 and o.location.y < 60 and o.location.z > 0.1:
            o.location = camv + (o.location - camv)*K_ + Vector((0, 0, 1.3)); o.scale = tuple(v*K_ for v in o.scale)
    # sun patch + soft rug on the floor
    plane((1.5, 12.5, 0.015), 6.5, 5.0, mat((0.95, 0.8, 0.52)), (0, 0, rad(18)))
    S(1.0, (0, 9.5, 0.02), (6.5, 3.4, 0.03), mat((0.62, 0.8, 0.82))); S(1.0, (0, 9.5, 0.03), (5.6, 2.8, 0.03), mat((0.78, 0.9, 0.9)))
    # little round table with stools on the right, floor cushions on the left
    Cy(1.6, 0.18, (9.0, 12.5, 1.55), mat((0.98, 0.85, 0.55)), verts=32); Cy(0.22, 1.5, (9.0, 12.5, 0.75), mat((0.75, 0.55, 0.35))); Cy(0.8, 0.12, (9.0, 12.5, 0.06), mat((0.75, 0.55, 0.35)))
    for k, c in enumerate([(0.92, 0.33, 0.3), (0.3, 0.55, 0.92), (0.97, 0.78, 0.25)]): B((9.0 + 0.1*k, 12.5, 1.72 + 0.16*k), (1.1, 0.8, 0.15), mat(c), (0, 0, rad(12*k)))
    for (x, y, c) in [(7.0, 10.6, (0.95, 0.5, 0.65)), (11.3, 11.0, (0.35, 0.72, 0.42))]: Cy(0.6, 0.16, (x, y, 0.95), mat(c)); Cy(0.12, 0.9, (x, y, 0.45), mat((0.75, 0.55, 0.35)))
    S(1.2, (-9.2, 12.0, 0.45), (1.2, 1.0, 0.45), mat((0.95, 0.6, 0.3))); S(0.9, (-11.3, 14.0, 0.4), (1.1, 1.0, 0.45), mat((0.6, 0.5, 0.9)))
    for k, c in enumerate([(0.35, 0.72, 0.42), (0.92, 0.33, 0.3)]): B((-7.4, 11.0 + 0.2*k, 0.1 + 0.17*k), (1.2, 0.9, 0.16), mat(c), (0, 0, rad(20 - 30*k)))
    B((-13.6, 16, 2.6), (0.25, 0.25, 5.2), mat((0.35, 0.35, 0.4))); Co(1.1, 1.2, (-13.6, 16, 5.6), mat((1, 0.85, 0.5), 0.8, 0.6))
elif BASE == "room":
    sky((0.8, 0.74, 0.62), (0.8, 0.74, 0.62), (0.7, 0.65, 0.6), 0.5); ground((0.8, 0.6, 0.4))
    plane((0, 22, 10), 60, 22, mat((0.9, 0.8, 0.66)), (rad(90), 0, 0)); sun.energy = 1.8
    for k in range(-12, 13): B((k*1.6, 11, 0.01), (0.06, 24, 0.02), mat((0.6, 0.42, 0.25)))
    B((0, 21.8, 0.4), (60, 0.3, 0.8), mat((1, 1, 1)))
    B((8.5, 21.6, 7.5), (6, 0.3, 6), mat((1, 1, 1))); B((8.5, 21.4, 7.5), (5.4, 0.2, 5.4), mat((0.6, 0.85, 1.0), 0.3, 0.25)); B((8.5, 21.3, 7.5), (0.25, 0.1, 5.4), mat((1,1,1))); B((8.5, 21.3, 7.5), (5.4, 0.1, 0.25), mat((1,1,1)))
    B((11.8, 21.2, 7.5), (1.0, 0.1, 6.6), mat((1, 0.6, 0.6))); B((5.2, 21.2, 7.5), (1.0, 0.1, 6.6), mat((1, 0.6, 0.6)))
    B((-9, 20.5, 4), (5, 1.6, 8), mat((0.75, 0.55, 0.35)))
    for sz in range(4):
        for k in range(6): B((-11 + k*0.75, 20.3, 1.2 + sz*2), (0.55, 1.2, 1.3), mat(random.choice([(0.9,0.3,0.3),(0.3,0.5,0.9),(0.3,0.7,0.4),(0.95,0.75,0.2),(0.7,0.4,0.8)])))
    B((-3.5, 20.6, 1.4), (1.5, 1.0, 2.8), mat((0.9, 0.9, 0.95))); S(0.45, (-3.5, 20.6, 3.0), (1,1,1), mat((0.4, 0.8, 0.4)))
    Cy(0.12, 6, (13, 19, 3), mat((0.3, 0.3, 0.35))); Co(1.6, 1.6, (13, 19, 6.8), mat((1, 0.85, 0.5), 0.8, 0.6))
elif BASE == "night":
    sky((0.12, 0.15, 0.4), (0.03, 0.03, 0.15), (0.15, 0.15, 0.35), 0.5); ground((0.12, 0.3, 0.2))
    sun.energy = 1.2; sun.color = (0.7, 0.8, 1.0)
    star_dots(120, 8, 60)
    S(2.2, (12, 60, 24), (1,1,1), mat((1.0, 0.98, 0.8), 0.6, 2.5))
    for (x, y, s) in [(-7, 12, 1.5), (-12, 18, 2.0), (8, 14, 1.6), (13, 20, 2.1), (-16, 26, 2.4), (17, 28, 2.3)]: tree(x, y, s, (0.1, 0.3, 0.2), (0.2, 0.15, 0.1))
    for (x, y, r) in [(-10, 40, 9), (9, 44, 10), (0, 52, 11)]: S(r, (x, y, -r*0.6), (1, 0.7, 1), mat((0.1, 0.25, 0.2)))
    fm = mat((1, 0.95, 0.4), 0.3, 6.0)
    for k in range(18): S(0.09, (random.uniform(-12, 12), random.uniform(3, 20), random.uniform(0.5, 3.5)), (1,1,1), fm)
elif BASE == "ranch":   # Horse Ranch: pasture, white fence, red barn far away, hay bales (levels 2/3 add more)
    sky((0.82, 0.94, 1.0), (0.35, 0.68, 1.0)); ground((0.46, 0.78, 0.33)); sun.energy = 2.3
    for (x, y, r, c) in [(-24, 62, 15, (0.4, 0.72, 0.33)), (8, 70, 18, (0.44, 0.76, 0.36)), (36, 60, 13, (0.38, 0.7, 0.32))]: S(r, (x, y, -r*0.55), (1.5, 0.7, 1), mat(c))
    for k in range(16): S(random.uniform(1.5, 3.0), (random.uniform(-30, 30), random.uniform(10, 40), -0.05), (1.6, 1, 0.03), mat((0.5, 0.82, 0.36)))   # lighter grass patches
    cm = mat((1, 1, 1), 0.9); cloud(-12, 55, 17, 1.7, cm); cloud(6, 60, 21, 1.5, cm); cloud(20, 52, 15, 1.3, cm)
    S(1.6, (-15, 70, 25), (1, 1, 1), mat((1, 0.95, 0.6), 0.5, 3.0))
    WIN = mat((1.0, 0.62, 0.18), 0.5, 1.7) if NIGHT else mat((0.5, 0.72, 0.92), 0.3)
    def prism(x, y, z, w, hgt, d, m):
        bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=1, depth=d, location=(x, y, z + hgt/3), rotation=(rad(90), 0, 0)); o = bpy.context.active_object
        o.scale = (w/1.732, hgt/1.5, 1); o.data.materials.append(m); return o
    def barn(x, y, s=1.0):
        red = mat((0.82, 0.14, 0.1)); wh = mat((1, 1, 0.97)); rf = mat((0.4, 0.3, 0.27))
        B((x, y, 3.0*s), (9*s, 7*s, 6*s), red); prism(x, y + 0.3*s, 6.25*s, 10.2*s, 4.0*s, 7.6*s, rf); prism(x, y - 0.05*s, 6*s, 9*s, 3.6*s, 7.1*s, red)
        B((x, y - 3.55*s, 2.0*s), (3.6*s, 0.2*s, 4.0*s), wh); B((x, y - 3.65*s, 1.9*s), (3.0*s, 0.2*s, 3.6*s), mat((0.6, 0.09, 0.07)))
        for a in (35, -35): B((x, y - 3.78*s, 1.9*s), (4.3*s, 0.1*s, 0.22*s), wh, (0, rad(a), 0))
        for sx in (-1, 1):
            B((x + sx*3.2*s, y - 3.55*s, 3.6*s), (1.5*s, 0.2*s, 1.7*s), wh); B((x + sx*3.2*s, y - 3.65*s, 3.6*s), (1.1*s, 0.2*s, 1.3*s), WIN)
            B((x + sx*4.45*s, y - 3.55*s, 3.0*s), (0.25*s, 0.25*s, 6*s), wh)
        B((x, y - 3.55*s, 7.3*s), (1.6*s, 0.2*s, 1.6*s), wh); B((x, y - 3.65*s, 7.3*s), (1.2*s, 0.2*s, 1.2*s), WIN)
        B((x, y - 3.55*s, 6.0*s), (9*s, 0.25*s, 0.25*s), wh)
        Cy(1.5*s, 6.5*s, (x + 6.6*s, y + 1*s, 3.25*s), mat((0.75, 0.76, 0.8))); S(1.5*s, (x + 6.6*s, y + 1*s, 6.5*s), (1, 1, 0.7), mat((0.62, 0.64, 0.7)))   # silo
    barn(9.5, 46, 0.9)
    wm = mat((1, 1, 0.97))
    for k in range(-13, 14):                                   # white fence across the pasture
        B((k*3.0, 30, 0.85), (0.3, 0.3, 1.7), wm); S(0.22, (k*3.0, 30, 1.75), (1, 1, 0.7), wm)
    for z in (0.65, 1.3): B((0, 30, z), (80, 0.12, 0.26), wm)
    hm = mat((0.95, 0.8, 0.42)); hm2 = mat((0.85, 0.66, 0.3))
    def bale(x, y, s=1.0, a=0):
        Cy(1.0*s, 1.5*s, (x, y, 1.0*s), hm, (0, rad(90), rad(a)), 28)
        for k in (-1, 1): To(1.0*s, 0.05*s, (x + k*0.4*s*math.cos(rad(a)), y + k*0.4*s*math.sin(rad(a)), 1.0*s), hm2, (0, rad(90), rad(a)))
    bale(-12.5, 21, 1.1, 25); bale(-15.5, 24.5, 1.0, -20); bale(14, 23, 1.1, -30)
    B((-9.6, 23.5, 0.45), (1.6, 1.0, 0.9), hm, (0, 0, rad(12))); B((-9.6, 23.5, 0.45), (0.2, 1.02, 0.92), hm2, (0, 0, rad(12)))
    for (x, y, s) in [(-19, 34, 1.9), (22, 36, 2.1), (-27, 40, 2.3)]: tree(x, y, s)
    for k in range(18):
        x = random.choice([-1, 1]) * random.uniform(5, 14); y = random.uniform(5, 15); c = random.choice([(1, 1, 1), (1, 0.85, 0.2), (1, 0.5, 0.6)])
        Cy(0.03, 0.3, (x, y, 0.15), mat((0.3, 0.6, 0.25))); S(0.12, (x, y, 0.33), (1, 1, 0.6), mat(c))
    if LEVEL >= 2:   # water trough, apple tree, jump
        B((-10.5, 14.5, 0.55), (3.4, 1.4, 1.1), mat((0.55, 0.36, 0.2))); B((-10.5, 14.5, 1.08), (3.0, 1.0, 0.08), mat((0.4, 0.75, 0.95), 0.2))
        for sx in (-1, 1): B((-10.5 + sx*1.5, 14.5, 0.3), (0.3, 1.6, 0.6), mat((0.45, 0.28, 0.15)))
        tree(12.5, 17, 2.0, (0.3, 0.66, 0.28))
        for k in range(9):
            a = k*2.4; S(0.24, (12.5 + 1.5*math.cos(a), 17 - 0.9 - 0.5*abs(math.sin(a*1.7)), 3.4 + 1.1*math.sin(a*0.9)), (1, 1, 0.95), mat((0.92, 0.14, 0.12)))
        for x in (11.2, 13.4, 14.2): S(0.22, (x, 15.2 + 0.3*math.sin(x), 0.2), (1, 1, 0.9), mat((0.92, 0.14, 0.12)))
        for sx in (-1, 1):                                     # jump with striped rails
            B((-4.5 + sx*2.2, 24, 1.0), (0.3, 0.3, 2.0), wm); S(0.26, (-4.5 + sx*2.2, 24, 2.1), (1, 1, 1), mat((0.9, 0.2, 0.2)))
        for z in (0.8, 1.45):
            for k in range(6): B((-4.5 - 1.75 + 0.7*k, 24, z), (0.7, 0.16, 0.2), mat((0.9, 0.2, 0.2)) if k % 2 == 0 else wm)
    if LEVEL >= 3:   # windmill, flower beds, colourful flags
        Co(2.6, 11, (-13, 44, 5.5), mat((0.97, 0.95, 0.9))); Co(2.2, 2.2, (-13, 44, 11.6), mat((0.75, 0.25, 0.2)))
        B((-13, 41.9, 2.0), (1.3, 0.2, 2.6), mat((0.5, 0.33, 0.2))); S(0.5, (-13, 42.4, 9.6), (1, 1, 1), mat((0.5, 0.33, 0.2)))
        for k in range(4): B((-13 + 2.6*math.cos(rad(25 + 90*k)), 42.2, 9.6 + 2.6*math.sin(rad(25 + 90*k))), (4.8, 0.12, 1.0), mat((1, 0.97, 0.85)), (0, -rad(25 + 90*k), 0))
        cols = [(1, 0.35, 0.4), (1, 0.8, 0.2), (0.7, 0.45, 0.95), (1, 0.55, 0.2), (1, 1, 1)]
        for (x0, y0) in [(-9.5, 9.5), (9.5, 10.5)]:
            S(1.0, (x0, y0, 0.05), (2.6, 1.3, 0.25), mat((0.5, 0.33, 0.2)))
            for k in range(14):
                x = x0 + random.uniform(-2.0, 2.0); y = y0 + random.uniform(-0.8, 0.8)
                Cy(0.04, 0.6, (x, y, 0.45), mat((0.3, 0.6, 0.25))); S(0.22, (x, y, 0.8), (1, 1, 0.7), mat(random.choice(cols)))
        fc = [(0.95, 0.25, 0.3), (1, 0.8, 0.2), (0.3, 0.7, 0.95), (0.4, 0.8, 0.4), (0.95, 0.5, 0.8), (1, 0.55, 0.15)]
        for sx in (-1, 1): Cy(0.15, 7.5, (sx*15, 28, 3.75), mat((0.6, 0.42, 0.25)))
        for k in range(19):
            x = -15 + 30*k/18; z = 7.3 - 1.6*math.sin(math.pi*k/18)
            bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.75, depth=0.06, location=(x, 28, z - 0.45), rotation=(rad(90), 0, rad(180))); o = bpy.context.active_object; o.data.materials.append(mat(fc[k % 6]))
        for k in range(18): Cy(0.03, 30/18*1.03, (-15 + 30*(k + 0.5)/18, 28, 7.3 - 1.6*math.sin(math.pi*(k + 0.5)/18)), mat((0.3, 0.3, 0.3)), (0, rad(90) + math.atan(1.6*math.pi/30*math.cos(math.pi*(k + 0.5)/18)), 0))
elif BASE == "city":   # Car City: road in front, kerb + sidewalk, colourful houses, traffic light, zebra crossing (levels 2/3 add more)
    sky((0.84, 0.94, 1.0), (0.36, 0.66, 1.0)); ground((0.34, 0.36, 0.41)); sun.energy = 2.4
    cm = mat((1, 1, 1), 0.9); cloud(-13, 60, 23, 1.8, cm); cloud(7, 64, 27, 1.5, cm); cloud(25, 58, 22, 1.3, cm)
    S(1.6, (-5, 74, 33), (1, 1, 1), mat((1, 0.95, 0.6), 0.5, 3.0))
    crng = random.Random(3)
    WON = mat((1.0, 0.7, 0.24), 0.5, 1.0); WOFF = mat((0.16, 0.2, 0.36), 0.3); WDAY = mat((0.62, 0.84, 0.98), 0.25)
    def win(): return (WON if crng.random() < 0.7 else WOFF) if NIGHT else WDAY
    wh = mat((1, 1, 0.97)); kerb = mat((0.8, 0.8, 0.83)); pave = mat((0.87, 0.84, 0.79)); dk = mat((0.2, 0.21, 0.25))
    def prism(x, y, z, w, hgt, d, m):
        bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=1, depth=d, location=(x, y, z + hgt/3), rotation=(rad(90), 0, 0)); o = bpy.context.active_object
        o.scale = (w/1.732, hgt/1.5, 1); o.data.materials.append(m); return o
    for k in range(-9, 10):                                    # centre line dashes (not on the zebra crossing)
        x = k*5.0 + 1.0
        if not (1.5 < x < 13.5): B((x, 19, 0.02), (2.6, 0.9, 0.04), wh)
    for k in range(5): B((3.8 + k*1.9, 21, 0.03), (1.1, 22, 0.05), wh)          # zebra crossing
    B((0, 33.6, 0.03), (200, 0.5, 0.05), mat((1, 0.85, 0.2)))                   # yellow edge line
    B((0, 34.6, 0.2), (200, 0.7, 0.4), kerb); plane((0, 45, 0.4), 200, 20, pave)
    plane((0, 85, 0.42), 400, 60, mat((0.45, 0.76, 0.36)))
    for (x, y, r, c) in [(-30, 78, 16, (0.42, 0.72, 0.36)), (4, 86, 20, (0.46, 0.76, 0.4)), (38, 76, 15, (0.4, 0.7, 0.34))]: S(r, (x, y, -r*0.5), (1.6, 0.7, 1), mat(c))
    def house(x, w, h, c, rc, gable):
        y = 47; z0 = 0.4; m = mat(c); B((x, y, z0 + h/2), (w, 6, h), m)
        if gable: prism(x, y, z0 + h, w + 0.8, 3.2, 6.6, mat(rc))
        else: B((x, y, z0 + h + 0.3), (w + 0.5, 6.4, 0.6), mat(rc)); B((x + w*0.25, y + 1, z0 + h + 1.3), (1.0, 1.0, 1.6), mat(rc))
        fy = y - 3.05
        B((x - w*0.22, fy, z0 + 1.5), (1.7, 0.2, 3.0), mat(rc)); S(0.12, (x - w*0.22 + 0.55, fy - 0.15, z0 + 1.5), (1, 1, 1), mat((1, 0.85, 0.3)))   # door + knob
        B((x + w*0.2, fy, z0 + 1.9), (2.2, 0.2, 1.7), wh); B((x + w*0.2, fy - 0.06, z0 + 1.9), (1.9, 0.2, 1.4), win())                               # shop window
        if not gable: B((x, fy - 0.5, z0 + 3.4), (w - 0.4, 1.1, 0.25), mat(rc), (rad(-18), 0, 0))                                                   # awning
        nf = int((h - 4.2) // 2.6)
        for f_ in range(nf):
            for sx in (-1, 1):
                zz = z0 + 5.4 + f_*2.6
                B((x + sx*w*0.23, fy, zz), (1.7, 0.2, 1.7), wh); B((x + sx*w*0.23, fy - 0.06, zz), (1.4, 0.2, 1.4), win())
    HS = [(-27.5, 7, 8.6, (1.0, 0.56, 0.46), (0.62, 0.22, 0.2), 1), (-20, 7, 10.6, (1.0, 0.84, 0.34), (0.3, 0.5, 0.8), 0), (-12.5, 7, 8.2, (0.56, 0.86, 0.7), (0.85, 0.4, 0.3), 1),
          (-5, 7, 11.4, (0.56, 0.72, 1.0), (0.92, 0.34, 0.36), 0), (2.5, 7, 9.0, (1.0, 0.66, 0.8), (0.5, 0.36, 0.7), 1), (10, 7, 12.4, (1.0, 0.66, 0.3), (0.3, 0.62, 0.5), 0),
          (17.5, 7, 9.6, (0.76, 0.68, 1.0), (0.4, 0.3, 0.6), 1), (25, 7, 11.0, (0.42, 0.8, 0.82), (0.9, 0.5, 0.2), 0)]
    for a in HS: house(*a)
    def lamp(x):
        pm = mat((0.25, 0.27, 0.33)); Cy(0.16, 8.6, (x, 35.8, 4.7), pm); B((x, 35.1, 8.9), (0.2, 1.7, 0.2), pm)
        S(0.5, (x, 34.4, 8.7), (1, 1.2, 0.6), mat((1, 0.93, 0.6), 0.4, 3.5 if NIGHT else 0.3))
        if NIGHT:
            ld = bpy.data.lights.new("Lamp", 'POINT'); ld.energy = 2400; ld.color = (1.0, 0.82, 0.5); ld.shadow_soft_size = 0.6
            lo = bpy.data.objects.new("Lamp", ld); scene.collection.objects.link(lo); lo.location = (x, 33.6, 7.8)
    lamp(-9); lamp(24.6)
    Cy(0.2, 6.4, (14.3, 35.6, 3.6), dk); B((14.3, 35.5, 7.6), (1.3, 0.9, 3.5), dk)                          # traffic light
    for k, (c, e) in enumerate([((1, 0.15, 0.12), 0.25), ((1, 0.8, 0.1), 0.25), ((0.2, 0.95, 0.35), 3.0)]): S(0.42, (14.3, 35.0, 8.7 - k*1.1), (1, 0.5, 1), mat(c, 0.4, e))
    for (x, s) in ([(-24, 1.5), (20.6, 1.4)] if LEVEL == 1 else [(-2.2, 1.3)]): tree(x, 39, s, (0.36, 0.72, 0.32))
    if LEVEL >= 2:   # gas station on the left, car wash on the right
        gr = mat((0.92, 0.2, 0.16)); gx = -17
        B((gx, 38.6, 6.3), (11.5, 6.4, 0.9), gr); B((gx, 35.35, 6.3), (11.5, 0.1, 0.34), wh)
        for sx in (-1, 1): Cy(0.3, 5.6, (gx + sx*4.6, 38.6, 3.1), wh)
        for sx, c in ((-1, (1, 0.8, 0.15)), (1, (0.25, 0.6, 0.95))):
            B((gx + sx*1.5, 38.2, 0.6), (2.0, 1.6, 0.4), kerb); B((gx + sx*1.5, 38.2, 2.0), (1.3, 1.0, 2.6), mat(c)); B((gx + sx*1.5, 37.66, 2.6), (0.9, 0.1, 0.8), win())
            Cy(0.07, 1.5, (gx + sx*1.5 + 0.8, 38.0, 1.8), dk); B((gx + sx*1.5 + 0.8, 37.8, 2.6), (0.22, 0.5, 0.3), dk)
        Cy(0.2, 9.5, (-23.6, 36.2, 5.1), wh); B((-23.6, 36.1, 9.2), (2.6, 0.4, 2.6), gr); S(0.75, (-23.6, 35.8, 9.2), (1, 0.3, 1.3), mat((1, 0.85, 0.2), 0.4, 1.5 if NIGHT else 0.0))   # sign with a drop
        bl = mat((0.25, 0.6, 0.98)); bx = 20.2
        for sx in (-1, 1): B((bx + sx*3.6, 38.6, 3.3), (0.9, 5.4, 5.8), bl)
        B((bx, 38.6, 6.7), (8.1, 5.4, 1.2), bl); B((bx, 41.2, 3.3), (6.4, 0.2, 5.8), mat((0.12, 0.2, 0.4)))
        B((bx, 36.0, 8.2), (5.4, 0.4, 1.8), mat((0.9, 0.93, 1.0)))
        for k in range(5): S(0.38 + 0.12*(k % 2), (bx - 1.9 + k*0.95, 35.7, 8.2 + 0.25*math.sin(k*2.0)), (1, 0.4, 1), mat((0.55, 0.85, 1.0), 0.2, 0.35 if NIGHT else 0.0))   # bubbles on the sign
        for sx in (-1, 1):
            for k in range(6): Cy(0.75, 0.8, (bx + sx*2.2, 37.4, 0.9 + k*0.8), mat((0.95, 0.3, 0.5) if k % 2 else (1, 0.85, 0.25)), verts=16)
        for k in range(6): Cy(0.6, 0.72, (bx - 1.8 + k*0.72, 37.0, 5.6), mat((0.3, 0.8, 0.9) if k % 2 else (1, 1, 1)), (0, rad(90), 0), 16)
    if LEVEL >= 3:   # suspension bridge far left, ferris wheel far right, chequered finish gantry over the road
        br = mat((0.92, 0.3, 0.22)); by = 76
        B((-28, by, 19), (60, 3, 1.3), br)
        for x in (-41, -17):
            for sy in (-1, 1): B((x, by + sy*1.6, 17), (1.6, 0.9, 34), br)
            for z in (24, 30): B((x, by, z), (1.4, 3.6, 1.0), br)
        def cab(x):
            u = (x + 29) / 12.0; return 21.5 + 12.0*u*u if abs(u) <= 1 else 33.5 - 12.5*(abs(u) - 1)
        for k in range(48):
            x0 = -53 + k; x1 = x0 + 1; z0 = cab(x0); z1 = cab(x1)
            if z0 < 19 or z1 < 19: continue
            Cy(0.22, math.hypot(1, z1 - z0)*1.05, (x0 + 0.5, by, (z0 + z1)/2), br, (0, rad(90) - math.atan2(z1 - z0, 1), 0), 8)
            if k % 2 == 0: Cy(0.08, z0 - 19, (x0, by, (z0 + 19)/2), br, (0, 0, 0), 6)
        for x in (-48, -35, -23, -11): B((x, by, 9.5), (1.8, 2.6, 19), mat((0.7, 0.7, 0.74)))
        fx, fyy, fz, R = 25.5, 68, 22, 11
        fm = mat((0.95, 0.95, 1.0), 0.5, 0.5 if NIGHT else 0.0); To(R, 0.3, (fx, fyy, fz), fm, (rad(90), 0, 0)); To(R*0.55, 0.2, (fx, fyy, fz), fm, (rad(90), 0, 0)); S(1.0, (fx, fyy - 0.3, fz), (1, 0.6, 1), mat((1, 0.4, 0.4)))
        gc = [(0.95, 0.25, 0.3), (1, 0.8, 0.2), (0.3, 0.7, 0.95), (0.4, 0.8, 0.4), (0.95, 0.5, 0.8), (1, 0.55, 0.15)]
        for k in range(12):
            a = k*TAU/12 + 0.2; Cy(0.12, R, (fx + R/2*math.cos(a), fyy, fz + R/2*math.sin(a)), fm, (0, rad(90) - a, 0), 8)
            gx_, gz_ = fx + R*math.cos(a), fz + R*math.sin(a)
            B((gx_, fyy - 0.5, gz_ - 1.0), (1.9, 1.4, 1.5), mat(gc[k % 6], 0.5, 0.9 if NIGHT else 0.0)); B((gx_, fyy - 0.5, gz_ - 0.1), (2.2, 1.6, 0.3), wh)
        for sx in (-1, 1): Cy(0.4, 24, (fx + sx*5, fyy + 1, 11), mat((0.5, 0.52, 0.6)), (0, rad(-sx*24.5), 0), 10)
        for sx in (-1, 1): Cy(0.22, 10.6, (sx*11, 31, 5.3), wh); S(0.4, (sx*11, 31, 10.8), (1, 1, 1), mat((0.95, 0.25, 0.3)))
        for i in range(22):
            for j in range(2): B((-10.5 + i*1.0, 31, 9.0 + j*1.0), (1.0, 0.16, 1.0), dk if (i + j) % 2 == 0 else wh)
elif BASE == "rail":   # Train Station: track + sleepers in front, small country station, signal, far mountains (levels 2/3 add more)
    sky((0.86, 0.95, 1.0), (0.38, 0.68, 1.0)); ground((0.48, 0.78, 0.36)); sun.energy = 2.4
    cm = mat((1, 1, 1), 0.9); cloud(-16, 62, 24, 1.7, cm); cloud(5, 66, 28, 1.5, cm); cloud(26, 58, 22, 1.3, cm)
    S(1.6, (9, 74, 33), (1, 1, 1), mat((1, 0.95, 0.6), 0.5, 3.0))
    crng = random.Random(5)
    WON = mat((1.0, 0.7, 0.24), 0.5, 1.0); WDAY = mat((0.62, 0.84, 0.98), 0.25)
    def win(): return WON if NIGHT else WDAY
    wh = mat((1, 1, 0.97)); dk = mat((0.2, 0.21, 0.25)); wood = mat((0.42, 0.27, 0.15)); steel = mat((0.62, 0.64, 0.7), 0.35)
    plane((0, 16, 0.01), 400, 21, mat((0.72, 0.66, 0.56)))                                   # ballast
    for k in range(60): S(crng.uniform(0.25, 0.5), (crng.uniform(-28, 28), crng.uniform(6.5, 26), 0.0), (1.3, 1, 0.25), mat((0.64, 0.58, 0.5) if k % 2 else (0.8, 0.74, 0.64)))
    for k in range(-16, 17): B((k*2.3, 16, 0.12), (0.95, 13.5, 0.24), wood)                  # sleepers
    for y in (11.2, 20.8): B((0, y, 0.38), (200, 0.5, 0.3), steel); B((0, y, 0.22), (200, 0.9, 0.08), mat((0.4, 0.42, 0.48)))
    for (x, r, h, c) in [(-34, 17, 26, (0.56, 0.64, 0.82)), (-8, 22, 34, (0.5, 0.58, 0.78)), (22, 18, 28, (0.58, 0.66, 0.84)), (44, 15, 22, (0.52, 0.6, 0.8))]:   # far mountains with snow caps
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, depth=h, location=(x, 118, h/2 - 1)); o = bpy.context.active_object; o.data.materials.append(mat(c)); smooth(o)
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r*0.3, depth=h*0.3, location=(x, 117.6, h*0.85 - 0.9)); o = bpy.context.active_object; o.data.materials.append(mat((1, 1, 1))); smooth(o)
    for (x, y, r, c) in [(-26, 80, 15, (0.42, 0.72, 0.36)), (10, 88, 19, (0.46, 0.76, 0.4)), (40, 78, 14, (0.4, 0.7, 0.34))]: S(r, (x, y, -r*0.5), (1.6, 0.7, 1), mat(c))
    def prism(x, y, z, w, hgt, d, m):
        bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=1, depth=d, location=(x, y, z + hgt/3), rotation=(rad(90), 0, 0)); o = bpy.context.active_object
        o.scale = (w/1.732, hgt/1.5, 1); o.data.materials.append(m); return o
    def lamp(x, y=33.2, h=7.2):
        pm = mat((0.2, 0.3, 0.26)); Cy(0.14, h, (x, y, h/2 + 1.0), pm); S(0.2, (x, y, h + 1.0), (1, 1, 1), pm)
        S(0.48, (x, y, h + 1.5), (1, 1, 1.1), mat((1, 0.93, 0.6), 0.4, 3.5 if NIGHT else 0.3)); Co(0.5, 0.4, (x, y, h + 2.1), pm)
        if NIGHT:
            ld = bpy.data.lights.new("Lamp", 'POINT'); ld.energy = 900; ld.color = (1.0, 0.82, 0.5); ld.shadow_soft_size = 0.6
            lo = bpy.data.objects.new("Lamp", ld); scene.collection.objects.link(lo); lo.location = (x, y - 1.6, h + 0.6)
    # platform + station house on the left
    B((-17, 36, 0.5), (26, 8, 1.0), mat((0.84, 0.82, 0.78))); B((-17, 32.1, 1.02), (26, 0.5, 0.06), mat((1, 0.85, 0.2)))
    cream = mat((1.0, 0.92, 0.74)); red = mat((0.8, 0.26, 0.2))
    B((-18, 38, 4.2), (12, 5, 6.4), cream); prism(-18, 38, 7.4, 14.5, 4.0, 6.4, red); B((-18, 35.2, 7.6), (14.2, 1.2, 0.3), red, (rad(-14), 0, 0))
    B((-18, 35.45, 2.7), (2.0, 0.2, 3.4), mat((0.36, 0.56, 0.5))); S(0.13, (-17.4, 35.3, 2.6), (1, 1, 1), mat((1, 0.85, 0.3)))
    for x in (-22, -14): B((x, 35.45, 3.9), (2.2, 0.2, 2.0), wh); B((x, 35.4, 3.9), (1.8, 0.2, 1.6), win())
    Cy(0.95, 0.3, (-18, 35.3, 8.6), wh, (rad(90), 0, 0)); Cy(0.8, 0.32, (-18, 35.28, 8.6), mat((1, 0.98, 0.9), 0.4, 1.2 if NIGHT else 0.0), (rad(90), 0, 0))            # clock
    B((-18, 35.08, 8.85), (0.1, 0.06, 0.6), dk); B((-17.8, 35.08, 8.6), (0.45, 0.06, 0.1), dk)
    B((-9.5, 34.6, 4.2), (3.4, 0.2, 1.1), mat((0.2, 0.42, 0.7))); B((-9.5, 34.5, 4.2), (2.8, 0.2, 0.3), wh)                                                    # station name board
    for x in (-10.8, -8.2): Cy(0.1, 3.4, (x, 34.7, 2.7), wh)
    B((-25.5, 34.6, 1.6), (2.6, 0.9, 0.2), wood); B((-25.5, 35.0, 2.2), (2.6, 0.15, 0.9), wood)
    for sx in (-1, 1): B((-25.5 + sx*1.1, 34.6, 1.25), (0.16, 0.8, 0.5), dk)                                                                                   # bench
    lamp(-27.5); lamp(-6.2)
    # signal on the right
    Cy(0.18, 8.5, (9.5, 28.5, 4.25), dk); B((9.5, 28.4, 8.6), (1.25, 0.8, 2.7), dk); B((9.5, 28.4, 10.1), (1.6, 1.0, 0.3), dk)
    for k, (c, e) in enumerate([((1, 0.15, 0.12), 0.25), ((0.2, 0.95, 0.35), 3.0)]): S(0.42, (9.5, 27.95, 9.2 - k*1.2), (1, 0.5, 1), mat(c, 0.4, e))
    for k in range(4): B((9.5, 28.45, 1.0 + k*0.9), (0.44, 0.44, 0.45), wh if k % 2 else dk)
    for k in range(-14, 15):                                                                                                                                  # fence behind the track
        if -31 < k*2.6 < -3: continue
        B((k*2.6, 29.6, 0.8), (0.24, 0.24, 1.6), wh)
    for z in (0.6, 1.2):
        B((16, 29.6, z), (38, 0.1, 0.22), wh); B((-45, 29.6, z), (28, 0.1, 0.22), wh)
    for (x, y, s) in [(25.5, 44, 2.2), (3.5, 50, 2.0), (-33, 46, 2.3)]: tree(x, y, s)
    for k in range(16):
        x = crng.uniform(-3, 28); y = crng.uniform(30.5, 36); c = crng.choice([(1, 1, 1), (1, 0.85, 0.2), (1, 0.5, 0.6)])
        Cy(0.04, 0.4, (x, y, 0.2), mat((0.3, 0.6, 0.25))); S(0.16, (x, y, 0.45), (1, 1, 0.6), mat(c))
    if LEVEL >= 2:   # water tower + level-crossing barrier on the right
        tw = mat((0.62, 0.4, 0.22)); tx, ty = 19.5, 34
        for sx in (-1, 1):
            for sy in (-1, 1): Cy(0.22, 7.6, (tx + sx*1.6, ty + sy*1.2, 3.8), tw, (rad(-sy*5), rad(sx*5), 0), 8)
        for z in (2.6, 5.2): B((tx, ty - 1.3, z), (3.6, 0.16, 0.2), tw)
        Cy(2.6, 3.4, (tx, ty, 9.3), mat((0.72, 0.46, 0.25)), verts=20)
        for z in (8.1, 9.3, 10.5): To(2.62, 0.09, (tx, ty, z), dk)
        Co(2.9, 1.8, (tx, ty, 11.9), mat((0.7, 0.24, 0.2))); S(0.25, (tx, ty, 12.9), (1, 1, 1), mat((1, 0.85, 0.3)))
        B((tx - 2.8, ty - 0.6, 7.9), (2.6, 0.3, 0.3), steel, (0, rad(-20), 0)); B((tx - 4.0, ty - 0.6, 6.9), (0.3, 0.3, 1.4), steel)                              # spout
        bx = 14.2
        B((bx, 27.2, 1.0), (0.9, 0.9, 2.0), wh); B((bx, 27.2, 2.1), (1.1, 1.1, 0.25), mat((0.9, 0.2, 0.2)))
        for k in range(8): B((bx + 1.0 + k*1.1, 27.1, 2.0 + k*0.5), (1.24, 0.22, 0.36), mat((0.92, 0.18, 0.16)) if k % 2 == 0 else wh, (0, rad(-24.5), 0))        # raised boom
        S(0.3, (bx, 26.7, 1.6), (1, 0.5, 1), mat((1, 0.15, 0.12), 0.4, 2.5 if NIGHT else 0.3))
        Cy(0.13, 6.0, (12.4, 28.6, 3.0), wh)
        for a in (38, -38): B((12.4, 28.4, 5.6), (3.2, 0.16, 0.5), wh, (0, rad(a), 0)); B((12.4, 28.34, 5.6), (3.2, 0.1, 0.16), mat((0.9, 0.2, 0.2)), (0, rad(a), 0))
    if LEVEL >= 3:   # stone viaduct far away, turntable, hot-air balloons
        st = mat((0.8, 0.74, 0.64)); vy = 70
        B((6, vy, 14.5), (74, 3.4, 2.0), st); B((6, vy - 1.75, 15.8), (74, 0.3, 0.9), mat((0.7, 0.64, 0.55)))
        for k in range(-3, 6):
            x = 6 + k*8.0; B((x, vy, 6.75), (2.2, 3.2, 13.5), st)
            S(1.0, (x, vy, 13.5), (4.0, 1.6, 3.4), st)                                    # haunches: neighbouring ones meet -> pointed arches
        B((27, vy, 16.6), (5.0, 1.6, 1.6), mat((0.85, 0.25, 0.2))); B((23.2, vy, 16.9), (2.2, 1.5, 2.2), mat((0.2, 0.42, 0.7))); Cy(0.3, 1.0, (28.6, vy, 17.8), dk)    # a tiny train on the viaduct
        for k in range(3): S(0.5 + 0.15*k, (28.8 + 0.9*k, vy, 18.9 + 0.7*k), (1, 1, 1), cm)
        Cy(4.6, 0.5, (2.5, 39, 0.3), mat((0.6, 0.6, 0.64)), verts=40); Cy(4.2, 0.56, (2.5, 39, 0.32), mat((0.5, 0.36, 0.22)), verts=40)                         # turntable
        for sy in (-1, 1): B((2.5, 39 + sy*0.9, 0.7), (8.2, 0.26, 0.22), steel, (0, 0, rad(18)))
        for k in range(-3, 4): B((2.5 + k*1.1*math.cos(rad(18)), 39 + k*1.1*math.sin(rad(18)), 0.62), (0.4, 2.6, 0.1), wood, (0, 0, rad(18)))
        bc = [((0.95, 0.3, 0.3), (1, 0.85, 0.25)), ((0.3, 0.62, 0.95), (1, 1, 1)), ((0.6, 0.4, 0.9), (1, 0.6, 0.75))]
        for i, (x, y, z, s) in enumerate([(-5, 62, 30, 2.6), (17, 76, 36, 2.0), (-30, 82, 34, 1.8)]):
            S(s, (x, y, z), (1, 1, 1.15), mat(bc[i][0], 0.5, 0.3 if NIGHT else 0.0))
            for k in range(4): S(s*1.005, (x, y, z), (0.24, 1, 1.15), mat(bc[i][1], 0.5, 0.3 if NIGHT else 0.0), (0, 0, k*math.pi/4))
            Co(s*0.55, s*0.9, (x, y, z - s*1.25), mat(bc[i][0]), (math.pi, 0, 0)); B((x, y, z - s*2.05), (s*0.42, s*0.42, s*0.36), mat((0.6, 0.4, 0.2)))

if XMAS:
    sun.energy = max(sun.energy, 2.8)
    snow = mat((0.97, 0.98, 1.0), 0.9)
    if BASE not in ("sea",): plane((0, 8, 0.012), 400, 20, snow)                       # snowy ground near the front
    for ob in [o for o in list(bpy.data.objects) if o.type == 'MESH' and o.scale.z > 0.3 and o.location.y < 40 and o.location.z > 0.8 and o.dimensions.z > 1.0]:
        d = ob.dimensions; S(max(d.x, d.y)*0.3, (ob.location.x, ob.location.y, ob.location.z + d.z*0.45), (1, 1, 0.3), snow)   # snow caps
    def snowman(x, y, s=1.0):
        S(0.9*s, (x, y, 0.8*s), (1, 1, 1), snow); S(0.65*s, (x, y, 2.0*s), (1, 1, 1), snow); S(0.45*s, (x, y, 2.9*s), (1, 1, 1), snow)
        Co(0.1*s, 0.5*s, (x, y - 0.6*s, 2.9*s), mat((1, 0.5, 0.1)), (rad(-90), 0, 0))
        for k in range(3): S(0.07*s, (x, y - 0.6*s, 1.6*s + k*0.35*s), (1, 1, 1), mat((0.1, 0.1, 0.1)))
        for sx in (-1, 1): S(0.07*s, (x + sx*0.17*s, y - 0.4*s, 3.05*s), (1, 1, 1), mat((0.1, 0.1, 0.1)))
        Cy(0.5*s, 0.1*s, (x, y, 3.3*s), mat((0.15, 0.15, 0.18))); Cy(0.35*s, 0.5*s, (x, y, 3.55*s), mat((0.15, 0.15, 0.18))); To(0.46*s, 0.08*s, (x, y, 2.45*s), mat((0.9, 0.2, 0.2)))
    snowman(-7.6, 7.8, 0.72); 
    def gift(x, y, s, c, rc):
        B((x, y, 0.5*s), (s, s, s), mat(c)); B((x, y, 0.5*s), (s*1.04, s*0.22, s*1.04), mat(rc)); B((x, y, 0.5*s), (s*0.22, s*1.04, s*1.04), mat(rc)); S(0.18*s, (x, y, 1.05*s), (1.4, 1.4, 0.6), mat(rc))
    gift(5.6, 6.4, 0.9, (0.9, 0.2, 0.25), (1, 0.85, 0.2)); gift(7.0, 7.6, 0.7, (0.3, 0.6, 1.0), (1, 1, 1)); gift(-9.8, 9.0, 0.75, (0.3, 0.75, 0.4), (0.95, 0.3, 0.3))
    cols = [(1, 0.1, 0.1), (0.1, 0.8, 0.2), (1, 0.75, 0.05), (0.15, 0.4, 1), (1, 0.2, 0.8)]
    for k in range(40):       # string lights across the scene
        x = -16 + 32*k/39; z = 6.5 + 1.2*math.cos(k*0.5); S(0.16, (x, 12, z), (1, 1, 1), mat(cols[k % 5], 0.4, 1.0))
    for k in range(39): Cy(0.015, 32/39*1.05, (-16 + 32*(k+0.5)/39, 12, 6.5 + 1.2*math.cos((k+0.5)*0.5)), mat((0.2, 0.3, 0.2)), (0, rad(90 + 12*math.sin((k+0.5)*0.5)), 0))
    fm = mat((1, 1, 1), 0.9, 0.3)
    for k in range(45): S(random.uniform(0.08, 0.16), (random.uniform(-18, 18), random.uniform(3, 30), random.uniform(0.5, 12)), (1, 1, 1), fm)
    tree(-6.5, 10, 1.4, (0.15, 0.5, 0.25)); 
    for k in range(12): a = k*1.7; S(0.16, (-6.5 + 1.1*math.cos(a), 10 - 0.6*abs(math.sin(a)), 2.0 + 0.9*math.sin(a*0.7)), (1,1,1), mat(cols[k % 5], 0.4, 0.8))
    Fp = None
    bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.45, depth=0.1, location=(-6.5, 10, 3.75), rotation=(rad(90), 0, 0)); st = bpy.context.active_object; st.data.materials.append(mat((1, 0.8, 0.1), 0.4, 1.0))
elif BASE == "stable_in":   # inside of a stall, SQUARE 1500x1500: background of the "Stable close-up" (index.html #stable)
    # the game crops it: phone portrait shows px x 400..1100 (full height), tablet landscape shows px y 458..1500 (full width).
    # the horse covers about x 440..1060, y 590..1370 -> keep that empty; the toolbar covers the bottom 20% -> straw only
    scene.render.resolution_x = scene.render.resolution_y = 1500
    cd.lens = 36; cam.location = (0, -10, 2.4); cam.rotation_euler = (rad(90), 0, 0); cd.shift_y = -110/1500   # horizon at px y 640; back wall (y = 0): 150 px per unit
    def W(px, py): return (px - 750)/150.0, 2.4 + (640 - py)/150.0
    bg = world.node_tree.nodes.get("Background"); bg.inputs[0].default_value = (1.0, 0.93, 0.84, 1); bg.inputs[1].default_value = 0.62
    sun.energy = 2.3; sun.color = (1.0, 0.95, 0.86); so.rotation_euler = (rad(48), 0, rad(-32))
    wood = [mat(c) for c in ((0.60, 0.33, 0.15), (0.64, 0.36, 0.17), (0.57, 0.31, 0.14), (0.62, 0.345, 0.155))]
    side = [mat(c) for c in ((0.52, 0.28, 0.12), (0.55, 0.30, 0.13))]
    beam = mat((0.40, 0.21, 0.09)); trim = mat((0.92, 0.80, 0.62)); iron = mat((0.42, 0.44, 0.52), 0.4)
    leather = mat((0.36, 0.13, 0.06)); brass = mat((0.95, 0.68, 0.2), 0.35); red = mat((0.82, 0.14, 0.1))
    wx0, wz1 = W(425, 375); wx1, wz0 = W(685, 645); wcx = (wx0 + wx1)/2; wcz = (wz0 + wz1)/2; ww = wx1 - wx0; wh_ = wz1 - wz0   # window opening
    pw = 0.72
    for k in range(-7, 8):                                      # back wall: vertical planks, cut open at the window
        x0, x1 = k*pw - pw/2 + 0.012, k*pw + pw/2 - 0.012; m = wood[(k*3) % 4]
        cuts = [x0] + [c for c in (wx0, wx1) if x0 < c < x1] + [x1]
        for a, b in zip(cuts, cuts[1:]):
            c = (a + b)/2
            for z0, z1 in ([(-0.1, wz0), (wz1, 7.6)] if wx0 < c < wx1 else [(-0.1, 7.6)]): B((c, 0.1, (z0 + z1)/2), (b - a, 0.2, z1 - z0), m)
    B((0, 0.24, 1.0), (12, 0.04, 2.2), beam); B((0, 0.24, 6.3), (12, 0.04, 2.6), beam)                              # dark gaps between the planks
    for sx in (-1, 1): B((wcx + sx*(ww/2 + 5), 0.24, 3.2), (10, 0.04, 3.8), beam)
    B((wcx, 0.24, wz1 + 0.75), (ww + 0.4, 0.04, 1.5), beam); B((wcx, 0.24, wz0 - 0.4), (ww + 0.4, 0.04, 0.8), beam)
    for sx in (-1, 1):                                          # side partitions: horizontal boards + corner posts
        for k in range(11): B((sx*4.75, -4.0, 0.33 + k*0.68), (0.2, 8.4, 0.655), side[k % 2]).visible_shadow = False   # no shadow: the sun must reach the hay corner
        B((sx*4.55, -0.16, 3.6), (0.42, 0.42, 7.6), beam)
    B((0, -0.2, 6.35), (9.6, 0.45, 0.5), beam); B((0, -0.05, 0.22), (9.6, 0.2, 0.44), beam)                          # ceiling beam, skirting board
    # window: blue sky, one cloud, green hill
    plane((wcx - 2, 9, 3), 30, 16, grad_mat((0.66, 0.87, 1.0), (0.32, 0.66, 1.0), 1.5, 5.5), (rad(90), 0, 0))
    S(5, (wcx - 4.4, 8, -2.95), (1.6, 0.2, 1), mat((0.46, 0.78, 0.33), 0.8, 0.25)); cloud(wcx - 1.0, 6, 3.95, 0.42, mat((1, 1, 1), 0.9, 0.35))
    for sx in (-1, 1): B((wcx + sx*(ww/2 + 0.08), -0.06, wcz), (0.2, 0.26, wh_ + 0.36), trim)
    B((wcx, -0.06, wz1 + 0.08), (ww + 0.36, 0.26, 0.2), trim); B((wcx, -0.12, wz0 - 0.08), (ww + 0.56, 0.42, 0.2), trim)
    B((wcx, 0.02, wcz), (0.09, 0.1, wh_), trim); B((wcx, 0.02, wcz), (ww, 0.1, 0.09), trim)
    def tube(pts, r, m, cyc=False):
        cu = bpy.data.curves.new("tube", 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.resolution_u = 10; cu.use_fill_caps = True
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1); sp.use_cyclic_u = cyc
        for bp, p in zip(sp.bezier_points, pts): bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
        o = bpy.data.objects.new("tube", cu); scene.collection.objects.link(o); cu.materials.append(m); return o
    def peg(x, z): Cy(0.17, 0.08, (x, -0.04, z), beam, (rad(90), 0, 0)); Cy(0.07, 0.42, (x, -0.22, z), trim, (rad(90), 0, 0)); S(0.1, (x, -0.43, z), (1, 1, 1), trim)
    def shoe(px, py, R):                                       # horseshoe, open end up (keeps the luck in)
        x, z = W(px, py); pts = [(x + R*math.sin(rad(a))*(1.0 if abs(a) < 100 else 0.93), -0.1, z - R*1.12*math.cos(rad(a))) for a in range(-145, 146, 29)]
        o = tube(pts, 0.105*R/0.45, iron); o.scale = (1, 0.7, 1)
        for a in (-105, -65, -28, 28, 65, 105): S(0.034*R/0.45, (x + R*math.sin(rad(a)), -0.145, z - R*1.12*math.cos(rad(a))), (1, 0.6, 1), beam)
    shoe(1000, 455, 0.42); shoe(1300, 640, 0.40)
    def bridle(px, py, s=1.0):                                 # halter with reins on a peg
        x, z = W(px, py); y = -0.24; P3 = lambda dx, dz, dy=0.0: (x + dx*s, y + dy, z + dz*s)
        peg(x, z)
        tube([P3(0, 0.1), P3(0.24, -0.12), P3(0.31, -0.6), P3(0.23, -1.05), P3(0, -1.17), P3(-0.23, -1.05), P3(-0.31, -0.6), P3(-0.24, -0.12)], 0.05*s, leather, True)
        tube([P3(-0.29, -0.4), P3(0, -0.47, -0.06), P3(0.29, -0.4)], 0.048*s, red); tube([P3(-0.27, -0.88), P3(0, -0.95, -0.07), P3(0.27, -0.88)], 0.048*s, leather)
        for sx in (-1, 1):
            To(0.1*s, 0.028*s, P3(sx*0.28, -0.9, -0.03), brass, (rad(90), 0, 0)); S(0.06*s, P3(sx*0.3, -0.4, -0.04), (1, 0.7, 1), brass)
        tube([P3(-0.28, -0.98), P3(-0.3, -1.35), P3(0, -1.62, -0.03), P3(0.3, -1.35), P3(0.28, -0.98)], 0.036*s, leather)
    bridle(840, 325, 0.92); bridle(1135, 575, 0.95)            # one for the phone crop (above the horse), one for the tablet crop (beside it)
    # straw floor: a warm base, very low mounds and thousands of thin stalks (one mesh per tint)
    ground((0.90, 0.66, 0.25), 24)
    for ob in [bpy.context.active_object]: ob.location = (0, -4, 0)
    for k in range(26): S(random.uniform(0.7, 1.5), (random.uniform(-4.5, 4.5), random.uniform(-7, -0.4), -0.03), (1.5, 1, 0.07), mat(random.choice([(0.93, 0.70, 0.29), (0.88, 0.63, 0.23), (0.95, 0.74, 0.34)])))
    def stalks(n, m, place, L=(0.22, 0.5), r=0.014):
        vs, fs = [], []
        for k in range(n):
            c, d = place(); d = d.normalized(); l = random.uniform(*L)/2; u = d.cross(Vector((0.13, 0.21, 1))).normalized()*r; v = d.cross(u).normalized()*r; b = len(vs)
            for e in (-l, l):
                for a in range(4): vs.append(c + d*e + (u if a % 2 == 0 else v)*(1 if a < 2 else -1))
            for a in range(4): fs.append((b + a, b + (a + 1) % 4, b + 4 + (a + 1) % 4, b + 4 + a))
        me = bpy.data.meshes.new("stalks"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("stalks", me); scene.collection.objects.link(o); me.materials.append(m); smooth(o); return o
    def fl(): return Vector((random.uniform(-4.7, 4.7), -0.15 - 7.2*random.random(), random.uniform(0.03, 0.09))), Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-0.12, 0.12)))
    def edge(): return Vector((random.uniform(-4.6, 4.6), -0.25 - 0.35*random.random(), random.uniform(0.04, 0.2))), Vector((random.uniform(-1, 1), random.uniform(-0.6, 0.6), random.uniform(-0.3, 0.6)))
    tint = [mat(c) for c in ((0.97, 0.78, 0.38), (0.90, 0.66, 0.26), (0.99, 0.84, 0.48), (0.82, 0.57, 0.20))]
    for k, m in enumerate(tint): stalks((1500, 1500, 1000, 700)[k], m, fl); stalks(130, m, edge)
    # hay bale (left corner) and water bucket (right corner)
    hx, hy, ha = -3.1, -1.35, rad(14); hay = mat((0.93, 0.74, 0.34)); twine = mat((0.80, 0.24, 0.16))
    def H(dx, dy, dz): return Vector((hx + dx*math.cos(ha) - dy*math.sin(ha), hy + dx*math.sin(ha) + dy*math.cos(ha), dz))
    B(H(0, 0, 0.62), (1.75, 1.05, 1.16), hay, (0, 0, ha))
    for sx in (-0.45, 0.45): B(H(sx, 0, 0.62), (0.07, 1.09, 1.2), twine, (0, 0, ha))
    ax = Vector((math.cos(ha), math.sin(ha), 0)); ay = Vector((-math.sin(ha), math.cos(ha), 0))
    def onbale():
        if random.random() < 0.6: return H(random.uniform(-0.85, 0.85), -0.535, random.uniform(0.08, 1.16)), ax + Vector((0, 0, random.uniform(-0.35, 0.35))) + ay*random.uniform(-0.1, 0.05)
        return H(random.uniform(-0.85, 0.85), random.uniform(-0.5, 0.5), 1.21), ax + ay*random.uniform(-0.6, 0.6) + Vector((0, 0, random.uniform(-0.05, 0.15)))
    for m in tint: stalks(110, m, onbale, (0.18, 0.4), 0.013)
    bx, by = 3.35, -1.5; blue = mat((0.16, 0.46, 0.82), 0.4)
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.42, radius2=0.56, depth=0.95, end_fill_type='NOTHING', location=(bx, by, 0.52)); o = bpy.context.active_object; o.data.materials.append(blue); smooth(o)
    To(0.56, 0.05, (bx, by, 1.0), blue); To(0.475, 0.035, (bx, by, 0.36), mat((0.95, 0.95, 0.97))); Cy(0.53, 0.03, (bx, by, 0.9), mat((0.45, 0.78, 0.97), 0.15), verts=40)
    tube([(bx - 0.57, by, 0.95), (bx - 0.42, by - 0.02, 1.42), (bx, by - 0.02, 1.62), (bx + 0.42, by - 0.02, 1.42), (bx + 0.57, by, 0.95)], 0.03, iron)
    for sx in (-1, 1): S(0.075, (bx + sx*0.57, by, 0.95), (1, 1, 1), iron)
    tube([(bx - 0.1, by - 0.02, 1.61), (bx, by - 0.02, 1.625), (bx + 0.1, by - 0.02, 1.61)], 0.06, trim)
    import sys; sys.path.insert(0, SCRIPTS); import lookdev
    for o in list(scene.objects):                               # linked look-dev recipe: rounded edges on every board (the bevel needs applied scale)
        if o.type == 'MESH' and o.name.startswith("Cube"): o.data.transform(__import__("mathutils").Matrix.Diagonal((*o.scale, 1))); o.scale = (1, 1, 1)
    lookdev.bevel_hard(scene); scene.eevee.shadow_ray_count = 3

def _bsdf(m): return m.node_tree.nodes.get("Principled BSDF") if m and m.node_tree else None
def _sat(c): return (max(c) - min(c)) / max(max(c), 1e-6)
def _glow(ob, k):
    for m in ob.data.materials:
        b = _bsdf(m)
        if not b or b.inputs["Emission Strength"].default_value > 0: continue
        c = tuple(b.inputs["Base Color"].default_value[:3])
        if _sat(c) > 0.45: b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = k

if NIGHT:
    rng = random.Random(21)
    reef = BASE == "reef"
    for m in bpy.data.materials:                       # sky gradient -> deep blue
        if m.name.startswith("sky") and m.node_tree:
            for n in m.node_tree.nodes:
                if n.bl_idname == "ShaderNodeValToRGB":
                    n.color_ramp.elements[0].color = ((0.05, 0.2, 0.42, 1) if reef else (0.12, 0.2, 0.5, 1))
                    n.color_ramp.elements[1].color = ((0.01, 0.05, 0.22, 1) if reef else (0.015, 0.03, 0.17, 1))
    bg = world.node_tree.nodes.get("Background"); bg.inputs[0].default_value = ((0.2, 0.36, 0.7, 1) if reef else (0.3, 0.4, 0.78, 1)); bg.inputs[1].default_value = AMB
    sun.energy = SUNE; sun.color = (0.6, 0.74, 1.0)
    if reef:
        for ob in bpy.data.objects:
            if ob.type == 'MESH' and not (ob.location.z > 3.5 and abs(ob.scale.x - 1.6) < 1e-3): _glow(ob, 0.32)
        pm = [mat((0.2, 1.0, 0.6), 0.3, 2.6), mat((0.2, 0.85, 1.0), 0.3, 2.6), mat((0.75, 1.0, 0.25), 0.3, 2.4)]
        for k in range(16): S(rng.uniform(0.09, 0.15), (rng.uniform(-11, 11), rng.uniform(4, 24), rng.uniform(1.2, 8.5)), (1, 1, 1), pm[k % 3])
    else:
        for ob in list(bpy.data.objects):
            if ob.type != 'MESH': continue
            b = _bsdf(ob.data.materials[0]) if ob.data.materials else None
            if not b: continue
            c = tuple(b.inputs["Base Color"].default_value[:3]); e = b.inputs["Emission Strength"].default_value
            if e >= 2.5 and ob.location.z > 20:        # the sun -> a pale moon
                b.inputs["Base Color"].default_value = (0.95, 0.97, 1.0, 1); b.inputs["Emission Color"].default_value = (0.92, 0.95, 1.0, 1); b.inputs["Emission Strength"].default_value = 2.6
                S(0.3, (ob.location.x - 0.5, ob.location.y - 1.7, ob.location.z + 0.4), (1, 0.3, 1), mat((0.8, 0.84, 0.95), 0.6, 1.9)); S(0.2, (ob.location.x + 0.6, ob.location.y - 1.7, ob.location.z - 0.5), (1, 0.3, 1), mat((0.8, 0.84, 0.95), 0.6, 1.9))
            elif abs(e - 1.5) < 1e-3 and c[0] > 0.9 and c[1] < 0.5:   # volcano crater: soft orange glow
                b.inputs["Emission Strength"].default_value = 2.0; b.inputs["Emission Color"].default_value = (1.0, 0.38, 0.08, 1)
                ld = bpy.data.lights.new("Lava", 'POINT'); ld.energy = 30000 * (ob.dimensions.x / 3.2) ** 2; ld.color = (1.0, 0.45, 0.12); ld.shadow_soft_size = 1.0
                lo = bpy.data.objects.new("Lava", ld); scene.collection.objects.link(lo); lo.location = (ob.location.x, ob.location.y - 0.5, ob.location.z + 1.3)
            elif abs(e - 0.6) < 1e-3 and ob.location.y > 60: b.inputs["Emission Strength"].default_value = 0.14      # rainbow: dim
        sm = [mat((1, 1, 0.9), 0.5, 5.0), mat((0.8, 0.9, 1.0), 0.5, 4.0)]
        for k in range(110): S(0.13 * rng.uniform(0.5, 1.5), (rng.uniform(-44, 44), 80 - rng.uniform(0, 4), rng.uniform(9, 46)), (1, 1, 1), sm[k % 2])
scene.render.engine = 'BLENDER_EEVEE'; scene.render.film_transparent = False
scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGB'; scene.render.image_settings.color_depth = '8'
scene.view_settings.view_transform = 'Standard'; scene.eevee.taa_render_samples = 64; scene.eevee.use_shadows = True
scene.render.filepath = f"{OUT}/{SC}.png"; bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/{SC}.blend"); print("DONE scene", SC)
