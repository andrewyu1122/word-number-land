# 28 words remade with the new flow (.claude/skills/reference-and-critique + toy-lookdev), Dec 2026.
# Their previous pictures came from sessions whose builder code was not kept, so no saved model matched the art in the game.
# Each docstring is the feature card: silhouette / two unique features / proportions / colours / the look-alike to stay away from.
# (No web image search was available: the cards are written from general knowledge of the real thing, not from looked-up references.)
#   BUILDERS=builders_words6.py tools/blender/runw.sh full ./incoming/words piano:wiggle ...      (add opts lookdev=matte|gloss via render_word.py)
exec(open(PIPE + "/builders_car.py", encoding="utf-8").read().split("# ------------------------------------------------------------------ the 16 vehicles")[0])   # wheel / lights / glassf ...
exec(open(PIPE + "/builders_words5.py", encoding="utf-8").read().rsplit(chr(10) + "BUILD = {k[2:]", 1)[0])                                                   # finish / cap / pth ...
for _k in [k for k in list(globals()) if k.startswith("b_")]: del globals()[_k]
INKY = (0.06, 0.06, 0.1)
def blob(pts, c, parent=None):
    for (x, y, z, r) in pts: S(r, (x, y, z), (1, 1, 1), c, parent)
def legs_q(c, hoof, pts, top, r=0.1, parent=None, hr=None):
    out = []
    for (x, y) in pts:
        p = E((x, y, top), parent); Cy(r, top - 0.1, (x, y, (top + 0.1) / 2), c, parent=p, verts=14); S(hr or r * 1.25, (x, y - 0.02, 0.1), (1, 1.2, 0.8), hoof, p); out.append(p)
    return out

def b_piano():
    """Silhouette: tall box with a keyboard shelf sticking out of its front. Unique: a row of white keys with black keys on top; brass pedals.
    Proportions: body 1.8 wide x 1.5 high, shelf at 45 % height. Colours: #3B3A52 body, #FFFFFF keys, #F0C020 pedals. Not a: table / robot (keys must be the first thing seen)."""
    D = (0.05, 0.05, 0.1); K = (0.03, 0.03, 0.06)
    B((0, 0.25, 0.8), (1.9, 0.6, 1.6), D, bevel=0.06); B((0, 0.25, 1.63), (2.0, 0.7, 0.08), D, bevel=0.03); B((0, -0.25, 0.66), (1.9, 0.6, 0.16), D, bevel=0.04)
    for sx in (-1, 1): B((sx * 0.86, -0.25, 0.3), (0.14, 0.5, 0.6), D, bevel=0.04)
    for k in range(11): B((-0.8 + k * 0.16, -0.3, 0.76), (0.145, 0.46, 0.05), "white", bevel=0.012)
    for k in range(10):
        if k % 7 not in (2, 6): B((-0.72 + k * 0.16, -0.2, 0.81), (0.085, 0.27, 0.06), K, bevel=0.012)
    B((0, -0.07, 1.25), (0.9, 0.04, 0.36), (0.98, 0.95, 0.85), None, (rad(-14), 0, 0), bevel=0.01)
    for k in range(3): B((-0.25 + k * 0.25, -0.1, 1.2 + 0.06 * (k % 2)), (0.12, 0.02, 0.025), D)
    for x in (-0.14, 0.14): B((x, -0.12, 0.05), (0.12, 0.22, 0.05), "gold", bevel=0.02)
    face(1.22, -0.06, 0.62, 0.11, mouth_dz=0.0, mr=0.0, tongue=False); smile(0.98, -0.06, 0.1)
    return finish(2.2, maxw=3.0, turn=-28)
def b_guitar():
    """Silhouette: figure-eight body with a long thin neck. Unique: round sound hole with strings running over it; a head with six tuning pegs.
    Proportions: neck as long as the body, body lower bout 1.3 x the upper. Colours: #E8A040 wood, #6B3A1A neck, #F0C020 pegs. Not a: violin (no f-holes, no bow) / spoon."""
    W = (0.93, 0.6, 0.22); DN = (0.42, 0.22, 0.1)
    for (z, r) in ((0.62, 0.62), (1.3, 0.47)): flatcaps_(Cy(r, 0.34, (0, 0, z), W, (R90, 0, 0), None, 40)); flatcaps_(Cy(r * 0.9, 0.36, (0, 0, z), (0.98, 0.72, 0.36), (R90, 0, 0), None, 40))
    B((0, 0, 0.98), (0.72, 0.34, 0.4), W, bevel=0.03); B((0, 0, 0.98), (0.6, 0.36, 0.4), (0.98, 0.72, 0.36))
    flatcaps_(Cy(0.17, 0.38, (0, 0, 1.12), INKY, (R90, 0, 0), None, 24)); To(0.19, 0.025, (0, -0.19, 1.12), DN, (R90, 0, 0))
    B((0, -0.2, 0.42), (0.42, 0.06, 0.1), DN, bevel=0.02); B((0, -0.14, 2.25), (0.17, 0.1, 1.4), DN, bevel=0.03); B((0, -0.14, 3.08), (0.26, 0.1, 0.36), DN, bevel=0.04)
    for k in range(6): B((0, -0.2, 1.75 + k * 0.2), (0.17, 0.02, 0.02), "silver")
    for sx in (-1, 1):
        for k in range(3): S(0.05, (sx * 0.16, -0.14, 2.98 + k * 0.1), (1.4, 1, 1), "gold")
    for k in range(4): B((-0.045 + k * 0.03, -0.215, 1.7), (0.008, 0.008, 2.6), (0.9, 0.9, 0.95))
    eyes(0.8, -0.19, 0.27, 0.1); smile(0.6, -0.19, 0.09)
    return finish(2.6, maxw=2.6, turn=-30)
def flatcaps_(o):
    for p in o.data.polygons:
        if len(p.vertices) > 4: p.use_smooth = False
    return o
def b_cookie():
    """Silhouette: thick round disc with one bite missing. Unique: dark chocolate chips all over; a bitten edge with crumbs below.
    Proportions: thickness 1/6 of the diameter. Colours: #D9A05B dough, #4A2A14 chips. Not a: coin / button / circle (chips + bite)."""
    C = (0.86, 0.6, 0.32); CH = (0.26, 0.13, 0.06); R_ = 1.0
    ck = flatcaps_(Cy(R_, 0.34, (0, 0, R_), C, (R90, 0, 0), None, 48))
    for (x, z, r) in [(0.8, 1.82, 0.34), (1.02, 1.5, 0.22), (0.5, 2.0, 0.2)]:              # the bite: three scoops cut out of the edge
        cu = Cy(r, 0.8, (x, 0, z), C, (R90, 0, 0), None, 20); cu.hide_render = True; cu.hide_viewport = True; cu.display_type = 'WIRE'
        md = ck.modifiers.new("Bite", 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = cu
    rr = random.Random(3)
    for k in range(13):
        a = rr.uniform(0, TAU); d = rr.uniform(0.15, 0.8); x, z = d * math.cos(a), R_ + d * math.sin(a)
        if (x - 0.8) ** 2 + (z - 1.82) ** 2 < 0.3 or (x - 0.5) ** 2 + (z - 2.0) ** 2 < 0.12 or (abs(x) < 0.42 and 0.78 < z < 1.3): continue
        S(rr.uniform(0.08, 0.12), (x, -0.17, z), (1, 0.5, 1), CH)
    for (x, z) in [(1.15, 0.08), (1.35, 0.05), (1.0, 0.04)]: S(0.07, (x, -0.1, z), (1, 1, 0.7), C)
    face(1.12, -0.18, 0.24, 0.13, mouth_dz=0.3, mr=0.12)
    return finish(2.0, maxw=2.8, turn=-38)
def b_horse():
    """Silhouette: long legs, arched neck, long head, flowing mane and tail. Unique: a dark mane running down the neck; a long swishing tail.
    Proportions: legs = body height, head 1/3 of the body length. Colours: #9A5A28 coat, #2E1A0E mane/tail/hooves, #FFFFFF blaze. Not a: dog / cow / camel (mane + long tail, no humps)."""
    C = (0.6, 0.33, 0.14); D = (0.14, 0.08, 0.05); body = E((0, 0, 0))
    S(0.56, (0, 0.2, 1.45), (0.85, 1.4, 0.82), C, body); pth([(0, -0.5, 1.6), (0, -0.85, 2.05), (0, -0.95, 2.45)], 0.24, C, body)
    S(0.32, (0, -1.1, 2.6), (0.82, 1.35, 0.88), C, body); S(0.24, (0, -1.5, 2.46), (0.9, 1.0, 0.85), (0.74, 0.5, 0.3), body); S(0.1, (0, -1.3, 2.72), (0.5, 1.6, 0.4), "white", body)
    for sx in (-1, 1): Co(0.07, 0.2, (sx * 0.14, -0.93, 2.88), C, (0, rad(sx * 12), 0), body, 0.0, 8); S(0.03, (sx * 0.08, -1.72, 2.52), (1, 1, 1), INKY, body)
    for k in range(7): t = k / 6; S(0.2 - 0.03 * t, (0, -0.66 - 0.2 * (1 - abs(2 * t - 1)) + 0.25 * (1 - t), 2.66 - 0.95 * t), (0.6, 1, 1.2), D, body)
    S(0.12, (0, -1.0, 2.86), (0.7, 1.2, 0.8), D, body)
    legs = legs_q(C, D, [(-0.28, -0.3), (0.28, -0.3), (-0.28, 0.75), (0.28, 0.75)], 1.2, 0.11, body)
    for k in range(6): t = k / 5; S(0.17 - 0.07 * t, (0, 0.98 + 0.3 * math.sin(t * 2.2), 1.6 - 1.05 * t), (0.8, 1, 1.5), D, body)
    eyes(2.72, -1.3, 0.2, 0.09, parent=body); smile(2.4, -1.72, 0.08, parent=body, tongue=False)
    return finish(2.55, maxw=3.2, turn=-8, H={"body": body, "legs": legs, "legamp": 26})
def b_bow():
    """Silhouette: two big loops either side of a knot with two tails hanging. Unique: the round knot in the middle; V-cut ribbon tails.
    Proportions: each loop as big as the knot x 3, tails as long as a loop. Colours: #FF5FA2 ribbon, #D93A80 shade. Not a: butterfly / pretzel (tails + flat ribbon)."""
    P = (1.0, 0.36, 0.62); PD = (0.82, 0.2, 0.46)
    for sx in (-1, 1):
        To(0.5, 0.2, (sx * 0.72, 0, 1.45), P, (R90, 0, rad(sx * 12)), None, "o", (1.15, 0.8, 0.85)); S(0.3, (sx * 0.62, 0.02, 1.45), (1.3, 0.25, 0.8), PD)
        Fp([(-0.2, 0), (0.2, 0), (0.34, -1.0), (0.1, -0.82), (-0.14, -1.05)] if sx > 0 else [(-0.2, 0), (0.2, 0), (0.14, -1.05), (-0.1, -0.82), (-0.34, -1.0)], (sx * 0.24, 0.02, 1.3), 0.1, PD, None, (0, rad(sx * 16), 0))
    RB((0, -0.03, 1.45), (0.5, 0.44, 0.56), P, lv=2)
    face(1.5, -0.24, 0.11, 0.075, mouth_dz=0.16, mr=0.06)
    return finish(2.0, maxw=2.9, turn=-30)
def b_box():
    """Silhouette: cube with four flaps standing open on top. Unique: the open flaps; a strip of packing tape down the front.
    Proportions: cube 1.5, flaps half as tall as the box. Colours: #D8A866 cardboard, #B8843E inside, #F5E6C8 tape. Not a: block / gift (open, plain cardboard, no ribbon)."""
    C = (0.86, 0.64, 0.38); CI = (0.62, 0.42, 0.2); T = (0.97, 0.9, 0.76); L = 1.5
    B((0, 0, L / 2), (L, L, L), C, bevel=0.03); B((0, 0, L - 0.01), (L - 0.12, L - 0.12, 0.04), CI)
    for (dx, dy, rot) in [(0, -1, (rad(-35), 0, 0)), (0, 1, (rad(35), 0, 0)), (-1, 0, (0, rad(-35), 0)), (1, 0, (0, rad(35), 0))]:
        p = E((dx * L / 2, dy * L / 2, L)); B((dx * (L / 2 + 0.0), dy * (L / 2 + 0.0), L + 0.36), (L - 0.06 if dx == 0 else 0.05, 0.05 if dx == 0 else L - 0.06, 0.72), C, p, bevel=0.015); p.rotation_euler = rot
    B((0, -L / 2 - 0.005, L / 2 + 0.3), (0.26, 0.02, 0.9), T); B((0.42, -L / 2 - 0.005, 0.3), (0.34, 0.02, 0.24), "white")
    face(0.78, -L / 2 - 0.01, 0.3, 0.14, x=-0.1, mouth_dz=0.34, mr=0.12)
    return finish(2.1, maxw=3.0, turn=-30)
def _bird(body_c, wing_c, comb=True, tail_c=None, breast=None):
    """shared hen / chicken body: returns (body empty, wing pivots)"""
    body = E((0, 0, 0)); R_ = (0.92, 0.12, 0.12); Y = (1.0, 0.72, 0.1)
    S(0.62, (0, 0.1, 0.95), (0.9, 1.15, 0.95), body_c, body)
    if breast: S(0.45, (0, -0.25, 0.85), (0.8, 0.7, 0.9), breast, body)
    pth([(0, -0.35, 1.2), (0, -0.5, 1.7)], 0.27, body_c, body); S(0.34, (0, -0.55, 1.95), (0.95, 1.0, 1.0), body_c, body)
    if comb:
        for k, (y, r) in enumerate([(-0.72, 0.1), (-0.55, 0.13), (-0.38, 0.11)]): S(r, (0, y, 2.3), (0.5, 1, 1.2), R_, body)
    S(0.09, (0, -0.86, 1.72), (0.6, 0.7, 1.5), R_, body); Co(0.11, 0.24, (0, -0.94, 1.92), Y, (R90, 0, 0), body, 0.0, 10)
    for k in range(4): S(0.2, (0, 0.7 + 0.1 * k, 1.25 + 0.2 * k), (0.4, 0.8, 1.5), tail_c or wing_c, body, (rad(-25 - 8 * k), 0, 0))
    wings = []
    for sx in (-1, 1):
        p = E((sx * 0.5, 0.1, 1.2), body); S(0.36, (sx * 0.56, 0.18, 0.98), (0.35, 1.1, 0.85), wing_c, p); wings.append(p)
    eyes(2.02, -0.86, 0.17, 0.08, parent=body)
    return body, wings
def b_hen():
    """Silhouette: plump bird sitting low on a nest. Unique: straw nest with eggs under her; small red comb and wattle.
    Proportions: body twice the head, no legs showing. Colours: #8A4A20 feathers, #E8C060 straw, #FFFFFF eggs. Not a: duck (comb, pointed beak) / chicken (she sits on a nest)."""
    body, wings = _bird((0.56, 0.3, 0.13), (0.4, 0.2, 0.08), True, None, (0.72, 0.46, 0.24))
    for k, (R, z) in enumerate([(0.98, 0.14), (0.92, 0.3)]): To(R, 0.2, (0, 0.1, z), (0.72, 0.5, 0.22) if k else (0.56, 0.36, 0.14))
    S(0.9, (0, 0.1, 0.2), (1, 1, 0.25), (0.45, 0.28, 0.1))
    rr = random.Random(2)
    for k in range(34): a = k * 0.61; rr_ = 0.95 + 0.14 * math.sin(k * 1.7); cap((rr_ * math.cos(a), 0.1 + rr_ * math.sin(a), 0.14 + 0.12 * (k % 4)), (rr_ * math.cos(a + 0.75), 0.1 + rr_ * math.sin(a + 0.75), 0.3 + 0.1 * (k % 3)), 0.028, (0.95, 0.78, 0.4) if k % 2 else (0.82, 0.62, 0.28), None, 6)
    for (x, y) in [(-0.62, -0.62), (0.7, -0.5)]: S(0.17, (x, y, 0.42), (1, 1, 1.25), (1.0, 0.98, 0.92))
    return finish(2.3, maxw=3.0, turn=-25, H={"body": body, "wings": wings, "flap": 22})
def b_chicken():
    """Silhouette: upright bird on two thin legs with a fan tail. Unique: tall red comb + wattle; yellow legs with three toes.
    Proportions: legs 1/3 of the height, head 1/4. Colours: #FFFFFF feathers, #E8251F comb, #FFB81A beak/legs. Not a: duck (comb, legs) / hen (stands, white)."""
    body, wings = _bird((0.98, 0.97, 0.94), (0.86, 0.85, 0.82), True, (0.9, 0.88, 0.84))
    body.location.z = 0.55; Y = (1.0, 0.72, 0.1)
    for sx in (-1, 1):
        Cy(0.045, 0.6, (sx * 0.2, 0.1, 0.38), Y, verts=8)
        for k in (-1, 0, 1): cap((sx * 0.2, 0.1, 0.07), (sx * 0.2 + k * 0.13, -0.14, 0.04), 0.035, Y, None, 6)
    return finish(2.5, maxw=2.8, turn=-25, H={"body": body, "wings": wings, "flap": 26})
def _rodent(c, belly, ear_in, snout_len, ear_r, tail_c, tail_pts, tail_r):
    S(0.52, (0, 0.2, 0.62), (0.9, 1.3, 0.95), c); S(0.36, (0, 0.0, 0.5), (0.8, 1.0, 0.75), belly)
    S(0.4, (0, -0.5, 0.85), (0.95, 1.0, 0.92), c); Co(0.3, snout_len, (0, -0.8 - snout_len / 2 + 0.1, 0.78), c, (R90, 0, 0), None, 0.07, 16); S(0.08, (0, -0.83 - snout_len + 0.12, 0.78), (1, 1, 0.9), (1.0, 0.55, 0.62))
    for sx in (-1, 1):
        S(ear_r, (sx * 0.36, -0.35, 1.28), (1, 0.3, 1), c); S(ear_r * 0.68, (sx * 0.36, -0.42, 1.28), (1, 0.25, 1), ear_in)
        for k in (-1, 0, 1): cap((sx * 0.1, -0.78 - snout_len + 0.2, 0.74), (sx * 0.5, -0.86 - snout_len + 0.25, 0.74 + k * 0.1), 0.012, (0.95, 0.95, 0.95), None, 5)
        for y in (-0.25, 0.55): S(0.13, (sx * 0.34, y, 0.1), (1, 1.4, 0.7), (1.0, 0.7, 0.72))
    pth(tail_pts, tail_r, tail_c)
    eyes(0.98, -0.8, 0.19, 0.085)
def b_rat():
    """Silhouette: long low body, long pointed snout, very long bare tail. Unique: the long pink tail in a big S; two buck teeth.
    Proportions: tail longer than the body, snout 1/2 of the head. Colours: #6E7078 fur, #F4A0B0 tail/ears. Not a: mouse (longer snout, smaller ears, thick tail, teeth)."""
    _rodent((0.4, 0.41, 0.46), (0.7, 0.7, 0.74), (0.98, 0.62, 0.7), 0.55, 0.2, (0.98, 0.62, 0.7), [(0, 0.8, 0.3), (0.25, 1.2, 0.2), (0.6, 1.45, 0.12), (1.0, 1.4, 0.1), (1.25, 1.1, 0.1), (1.55, 1.0, 0.25)], 0.07)
    for sx in (-1, 1): B((sx * 0.045, -1.18, 0.62), (0.07, 0.03, 0.13), "white", bevel=0.01)
    return finish(1.5, maxw=3.2, turn=-22)
def b_mouse():
    """Silhouette: small round body with two huge round ears and a thin tail. Unique: ears as big as the head; a wedge of cheese in front of it.
    Proportions: ears = head, tail thin. Colours: #C9A27A fur, #F7B6C2 ears, #FFD23F cheese. Not a: rat (big ears, short snout, cheese) / hamster (tail, ears)."""
    _rodent((0.72, 0.56, 0.4), (0.96, 0.9, 0.8), (0.98, 0.7, 0.76), 0.3, 0.36, (0.98, 0.7, 0.76), [(0, 0.8, 0.3), (0.2, 1.15, 0.5), (0.1, 1.45, 0.8), (-0.15, 1.5, 1.1)], 0.035)
    Fp([(-0.36, 0), (0.36, 0), (0.36, 0.42)], (0.75, -0.95, 0.0), 0.4, (1.0, 0.8, 0.2))
    for (x, z) in [(0.82, 0.12), (1.0, 0.22)]: S(0.06, (x, -1.16, z), (1, 0.4, 1), (0.9, 0.62, 0.1))
    return finish(1.7, maxw=3.0, turn=-22)
def b_hamster():
    """Silhouette: a ball with tiny ears and no visible tail. Unique: bulging cheek pouches; a sunflower seed held in two tiny paws.
    Proportions: body = head (one ball), ears 1/8. Colours: #F2A64B fur, #FFFFFF belly/cheeks, #F7B6C2 nose. Not a: mouse (no tail, small ears) / bear."""
    O = (0.96, 0.62, 0.24); W = (1.0, 0.97, 0.9)
    S(0.8, (0, 0.05, 0.82), (1, 0.95, 1.02), O); S(0.6, (0, -0.25, 0.68), (0.9, 0.7, 0.95), W)
    for sx in (-1, 1):
        S(0.3, (sx * 0.42, -0.5, 0.92), (1, 0.8, 0.9), W); S(0.16, (sx * 0.42, -0.1, 1.6), (1, 0.4, 1), O); S(0.1, (sx * 0.42, -0.16, 1.6), (1, 0.3, 1), (0.98, 0.7, 0.76))
        S(0.1, (sx * 0.14, -0.74, 0.62), (1, 1, 0.9), (0.98, 0.78, 0.7)); S(0.16, (sx * 0.34, -0.45, 0.1), (1, 1.4, 0.6), (0.98, 0.78, 0.7))
    S(0.07, (0, -0.84, 1.1), (1.2, 0.7, 0.8), (0.98, 0.55, 0.62)); S(0.13, (0, -0.82, 0.66), (0.6, 0.4, 1.3), (0.2, 0.18, 0.2)); S(0.06, (0, -0.86, 0.7), (0.5, 0.3, 1.6), (0.95, 0.93, 0.88))
    eyes(1.22, -0.72, 0.26, 0.1); smile(0.98, -0.82, 0.06, tongue=False)
    return finish(2.0, maxw=2.6, turn=-25)
def b_turtle():
    """Silhouette: a dome on four stubby legs with a round head poking out. Unique: the patterned shell; a short pointed tail.
    Proportions: shell 2/3 of the length, head 1/4. Colours: #4CAF50 skin, #2E7D32 shell, #8BC34A plates. Not a: frog (shell) / rock."""
    G = (0.36, 0.72, 0.3); SH = (0.16, 0.45, 0.2); PL = (0.52, 0.76, 0.3); body = E((0, 0, 0))
    S(0.85, (0, 0.15, 0.55), (1.0, 1.15, 0.75), SH, body); S(0.86, (0, 0.15, 0.42), (1.05, 1.2, 0.3), (0.85, 0.78, 0.45), body)
    for (x, y, z, r) in [(0, 0.15, 1.16, 0.28), (-0.45, -0.2, 0.98, 0.22), (0.45, -0.2, 0.98, 0.22), (-0.5, 0.5, 0.98, 0.22), (0.5, 0.5, 0.98, 0.22), (0, -0.55, 0.95, 0.2), (0, 0.85, 0.95, 0.2)]: S(r, (x, y, z), (1, 1, 0.3), PL, body)
    S(0.34, (0, -1.05, 0.72), (0.95, 1.05, 0.95), G, body); cap((0, -0.75, 0.55), (0, -0.95, 0.65), 0.2, G, body)
    legs = []
    for (x, y) in [(-0.7, -0.45), (0.7, -0.45), (-0.7, 0.7), (0.7, 0.7)]:
        p = E((x * 0.8, y, 0.4), body); S(0.24, (x, y, 0.2), (1.1, 1.3, 0.8), G, p); legs.append(p)
    Co(0.1, 0.3, (0, 1.2, 0.35), G, (rad(-80), 0, 0), body, 0.0, 10)
    eyes(0.84, -1.36, 0.17, 0.085, parent=body); smile(0.62, -1.38, 0.08, parent=body)
    return finish(1.5, maxw=3.0, turn=-22, H={"body": body, "legs": legs, "legamp": 14})
def b_corn():
    """Silhouette: a tall rounded cob with leaves peeled down each side. Unique: rows of yellow kernels; green husk leaves + pale silk on top.
    Proportions: cob 3 x as tall as wide, leaves reach half way up. Colours: #FFD21F kernels, #5DAA3A husk, #F3E9B0 silk. Not a: banana / pineapple (kernel rows, husk)."""
    Y = (1.0, 0.78, 0.08); G = (0.3, 0.62, 0.2)
    S(0.5, (0, 0, 1.3), (1, 1, 2.3), (0.98, 0.72, 0.1))
    for i in range(11):
        z = 0.42 + i * 0.18; r = 0.5 * math.sqrt(max(0.02, 1 - ((z - 1.3) / 1.15) ** 2)); n = max(5, int(r * 22))
        for k in range(n): a = k * TAU / n + (i % 2) * math.pi / n; S(0.1, (r * math.cos(a), r * math.sin(a), z), (1, 1, 0.9), Y if (k + i) % 5 else (1.0, 0.86, 0.3), seg=10, ring=6)
    for (a, h, lean) in [(rad(200), 1.5, 34), (rad(-20), 1.6, -34), (rad(90), 1.2, 0), (rad(270), 0.8, 0)]:
        S(0.42, (0.5 * math.cos(a) * 1.1, 0.5 * math.sin(a) * 0.9, h * 0.55), (0.55, 0.3, h * 1.25), G, rot=(0, rad(lean), 0))
    for k in range(5): cap((0, 0, 2.42), (0.16 * math.cos(k * 1.3), 0.16 * math.sin(k * 1.3), 2.78), 0.025, (0.95, 0.9, 0.66), None, 6)
    Cy(0.16, 0.2, (0, 0, 0.1), G, verts=12)
    face(1.55, -0.52, 0.17, 0.1, mouth_dz=0.26, mr=0.09)
    return finish(2.6, maxw=2.6, turn=-28)
def b_snow():
    """Silhouette: a soft white mound with a little snow-capped pine and flakes in the air. Unique: falling round flakes; the tree's branches loaded with white.
    Proportions: mound 2 x as wide as high, tree 1/2 of the width. Colours: #FFFFFF snow, #DCEBFF shade, #2E7D32 pine. Not a: cloud (sits on the ground, tree) / ice / snowflake."""
    W = (1, 1, 1); SHc = (0.84, 0.91, 1.0)
    S(1.25, (0, 0.1, 0.0), (1.2, 0.95, 0.62), W); S(0.8, (-0.85, 0.35, 0.0), (1.1, 0.9, 0.62), SHc); S(0.7, (1.0, 0.3, 0.0), (1.1, 0.9, 0.55), SHc)
    Cy(0.08, 0.4, (0.75, 0.25, 0.75), (0.45, 0.28, 0.12), verts=10)
    for k, (z, r) in enumerate([(1.05, 0.46), (1.4, 0.36), (1.72, 0.25)]): Co(r, 0.5, (0.75, 0.25, z), (0.16, 0.48, 0.2), verts=16); S(r * 0.8, (0.75, 0.2, z - 0.12), (1, 1, 0.22), W)
    S(0.1, (0.75, 0.25, 1.98), (1, 1, 0.8), W)
    rr = random.Random(7)
    for k in range(14): S(rr.uniform(0.05, 0.085), (rr.uniform(-1.3, 1.3), rr.uniform(-0.5, 0.5), rr.uniform(0.95, 2.3)), (1, 1, 1), W)
    face(0.42, -0.98, 0.24, 0.12, x=-0.25, mouth_dz=0.0, mr=0.0, tongue=False); smile(0.2, -1.12, 0.1, x=-0.25)
    return finish(2.1, maxw=3.2, turn=-22)
def b_elephant():
    """Silhouette: huge body on four pillar legs with a long trunk and two big ears. Unique: the trunk curling upward; white tusks.
    Proportions: ears 1/2 of the head, trunk as long as the legs. Colours: #9AA5B8 skin, #F2C6D0 inner ear, #FFFFFF tusks. Not a: hippo / rhino (trunk, ears)."""
    G = (0.56, 0.62, 0.72); P = (0.95, 0.72, 0.78); body = E((0, 0, 0))
    S(0.8, (0, 0.3, 1.2), (0.95, 1.25, 0.95), G, body); S(0.6, (0, -0.75, 1.5), (1, 0.95, 1.0), G, body)
    for sx in (-1, 1):
        S(0.5, (sx * 0.72, -0.55, 1.6), (0.9, 0.22, 1.15), G, body, (0, 0, rad(sx * 22))); S(0.36, (sx * 0.74, -0.63, 1.6), (0.9, 0.18, 1.1), P, body, (0, 0, rad(sx * 22)))
        Co(0.07, 0.36, (sx * 0.24, -1.3, 1.12), "white", (rad(115), 0, 0), body, 0.0, 10)
    pth([(0, -1.2, 1.4), (0, -1.5, 1.05), (0, -1.75, 0.8), (0, -2.0, 0.85), (0, -2.1, 1.15), (0, -2.0, 1.45)], 0.15, G, body)
    legs = legs_q(G, (0.42, 0.47, 0.56), [(-0.42, -0.35), (0.42, -0.35), (-0.42, 0.85), (0.42, 0.85)], 0.8, 0.22, body, 0.24)
    cap((0, 1.25, 1.35), (0, 1.42, 0.85), 0.04, G, body); S(0.07, (0, 1.43, 0.78), (1, 1, 1.4), (0.3, 0.33, 0.4), body)
    eyes(1.72, -1.28, 0.27, 0.09, parent=body); smile(1.2, -1.22, 0.001, parent=body, tongue=False)
    return finish(2.3, maxw=3.3, turn=-10, H={"body": body, "legs": legs, "legamp": 16})
def b_jet():
    """Silhouette: a pointed tube with swept-back wings, a tall tail fin and two engines. Unique: wings angled sharply back; orange flame from the tail.
    Proportions: fuselage 5 x its width, wings start at the middle. Colours: #F4F6FA body, #2F6FE4 stripe/tail, #FF8A1F flame. Not a: rocket (wings, lies level) / propeller plane (no propeller)."""
    Wt = (0.96, 0.97, 1.0); BL = (0.16, 0.42, 0.92); body = E((0, 0, 0)); Z = 1.0
    S(0.36, (0, 0, Z), (1, 4.0, 1), Wt, body); Co(0.3, 0.7, (0, -1.5, Z - 0.02), Wt, (R90, 0, 0), body, 0.03, 20)
    S(0.24, (0, -0.85, Z + 0.2), (0.9, 1.9, 0.7), "glass", body); B((0, 0.1, Z - 0.02), (0.74, 2.2, 0.08), BL, body, bevel=0.02)
    for sx in (-1, 1):
        B((sx * 0.85, 0.5, Z - 0.1), (1.5, 0.6, 0.07), Wt, body, (0, 0, rad(sx * 28)), bevel=0.02); B((sx * 1.5, 0.92, Z - 0.1), (0.28, 0.5, 0.08), BL, body, (0, 0, rad(sx * 28)), bevel=0.02)
        Cy(0.15, 0.6, (sx * 0.72, 0.35, Z - 0.3), "lgrey", (R90, 0, 0), body, 16); Cy(0.11, 0.62, (sx * 0.72, 0.35, Z - 0.3), INKY, (R90, 0, 0), body, 12)
        B((sx * 0.42, 1.25, Z + 0.05), (0.7, 0.36, 0.06), Wt, body, (0, 0, rad(sx * 24)), bevel=0.02)
    B((0, 1.15, Z + 0.5), (0.07, 0.6, 0.8), BL, body, (rad(-24), 0, 0), bevel=0.02)
    for (y, r, c) in [(1.6, 0.26, (1.0, 0.5, 0.08)), (1.85, 0.18, (1.0, 0.78, 0.2))]: o = S(r, (0, y, Z), (1, 1.6, 1), c, body); o.data.materials[0] = mat(c, 0.4, 1.5)
    for x in (-0.2, 0.2): Cy(0.03, 0.4, (x, -0.5, 0.45), "lgrey", parent=body, verts=8); S(0.1, (x, -0.5, 0.22), (0.5, 1, 1), INKY, body)
    Cy(0.03, 0.4, (0, 1.0, 0.45), "lgrey", parent=body, verts=8); S(0.1, (0, 1.0, 0.22), (0.5, 1, 1), INKY, body)
    eyes(Z + 0.3, -1.3, 0.13, 0.085, parent=body); smile(Z - 0.03, -1.82, 0.07, parent=body, tongue=False)
    return finish(1.9, maxw=3.3, turn=-12, H={"wings": []})
def b_cloud():
    """Silhouette: a puffy heap of round bumps with a flatter bottom. Unique: bumps of different sizes along the top; pink cheeks.
    Proportions: 1.7 x as wide as high. Colours: #FFFFFF, #DDEBFF underside, #FFB3C7 cheeks. Not a: sheep (no legs) / snow (floats, no ground) / cotton."""
    W = (1, 1, 1)
    blob([(0, 0, 1.25, 0.72), (-0.75, 0.05, 1.1, 0.52), (0.78, 0.05, 1.12, 0.55), (-0.35, 0.05, 1.7, 0.5), (0.4, 0.05, 1.68, 0.46), (-1.2, 0.05, 0.95, 0.36), (1.25, 0.05, 0.98, 0.36)], W)
    S(1.0, (0, 0.12, 0.82), (1.5, 0.75, 0.3), (0.84, 0.91, 1.0))
    for sx in (-1, 1): S(0.1, (sx * 0.46, -0.6, 1.08), (1.3, 0.4, 0.8), (1.0, 0.68, 0.78))
    face(1.28, -0.7, 0.24, 0.12, mouth_dz=0.3, mr=0.11)
    return finish(1.9, maxw=3.1, turn=-25)
def b_road():
    """Silhouette: a strip of grey road running away between two green verges. Unique: white dashes down the middle; a round road sign on a post.
    Proportions: road 3 x as long as wide, verges 1/4 of the width. Colours: #5C6370 asphalt, #FFFFFF dashes, #5DAA3A grass. Not a: river (dashes, grey) / ramp / rug."""
    B((0, 0.3, 0.08), (2.4, 3.4, 0.16), (0.36, 0.66, 0.26), bevel=0.05); B((0, 0.3, 0.14), (1.5, 3.42, 0.1), (0.3, 0.33, 0.4), bevel=0.02)
    for k in range(5): B((0, -1.05 + k * 0.68, 0.2), (0.12, 0.38, 0.02), "white")
    for sx in (-1, 1): B((sx * 0.68, 0.3, 0.2), (0.05, 3.38, 0.02), "yellow")
    Cy(0.035, 0.9, (0.98, -0.6, 0.6), "lgrey", verts=8); flatcaps_(Cy(0.24, 0.05, (0.98, -0.62, 1.15), (0.9, 0.15, 0.12), (R90, 0, 0), None, 24)); flatcaps_(Cy(0.17, 0.06, (0.98, -0.63, 1.15), "white", (R90, 0, 0), None, 24))
    for (x, y, s) in [(-0.98, 0.9, 0.3), (-1.0, -0.2, 0.22), (1.0, 1.3, 0.26)]: S(s, (x, y, 0.16 + s * 0.8), (1, 1, 1), (0.25, 0.58, 0.24)); Cy(0.04, 0.2, (x, y, 0.2), (0.45, 0.28, 0.12), verts=8)
    face(0.3, -1.42, 0.24, 0.12, mouth_dz=0.0, mr=0.0, tongue=False)
    return finish(1.5, maxw=3.2, turn=-18)
def b_foot():
    """Silhouette: an L shape - a short ankle on a long flat foot with five toes in a row. Unique: the round heel; toes stepping down in size with nails.
    Proportions: foot 2.5 x as long as the ankle is wide, big toe 2 x the little toe. Colours: #FFC8A0 skin, #FFE6E0 nails, #3F8CF2 cuff. Not a: hand (no thumb, heel) / shoe / toe (whole foot + ankle)."""
    SK = (1.0, 0.78, 0.62); NL = (1.0, 0.9, 0.88)
    S(0.45, (0, 0.55, 0.42), (1.0, 1.0, 0.9), SK); cap((0, 0.5, 0.5), (0, 0.5, 1.5), 0.34, SK); Cy(0.44, 0.55, (0, 0.5, 1.72), (0.25, 0.55, 0.95), verts=24); Cy(0.46, 0.1, (0, 0.5, 1.47), (0.18, 0.42, 0.8), verts=24)
    S(0.5, (0, -0.35, 0.36), (1.0, 1.9, 0.68), SK)
    for i, (x, r) in enumerate([(-0.36, 0.2), (-0.08, 0.15), (0.14, 0.14), (0.33, 0.13), (0.5, 0.11)]):
        y = -1.28 + 0.09 * i; S(r, (x, y, r + 0.02), (1, 1.25, 1), SK); S(r * 0.6, (x, y - r * 0.3, r * 1.75), (1, 1.1, 0.35), NL)
    eyes(1.12, 0.18, 0.15, 0.09); smile(0.86, 0.17, 0.08)
    return finish(2.0, maxw=3.0, turn=-30)
def b_trumpet():
    """Silhouette: a long tube ending in a wide flared bell, with a looped middle. Unique: three valve buttons on top; the cone-shaped bell.
    Proportions: bell diameter 1/3 of the length. Colours: #F0C020 brass, #FFFFFF buttons. Not a: horn / megaphone (valves + loop) / flute."""
    G = "gold"; Z = 0.95
    Cy(0.075, 2.2, (-0.3, 0, Z), G, (0, R90, 0), None, 14); Co(0.09, 0.95, (1.25, 0, Z), G, (0, R90, 0), None, 0.62, 32); To(0.62, 0.04, (1.72, 0, Z), G, (0, R90, 0))
    Cy(0.065, 1.2, (-0.25, 0, Z - 0.36), G, (0, R90, 0), None, 12)
    for x in (-0.85, 0.35): To(0.18, 0.065, (x, 0, Z - 0.18), G, (R90, 0, 0))
    B((-0.25, 0, Z - 0.16), (0.9, 0.3, 0.5), G, bevel=0.1)
    for k in range(3): Cy(0.1, 0.3, (-0.52 + k * 0.27, 0, Z + 0.2), G, verts=14); Cy(0.03, 0.16, (-0.52 + k * 0.27, 0, Z + 0.42), "silver", verts=8); S(0.085, (-0.52 + k * 0.27, 0, Z + 0.52), (1, 1, 0.5), "white")
    Co(0.11, 0.18, (-1.48, 0, Z), G, (0, -R90, 0), None, 0.05, 14)
    face(Z - 0.08, -0.16, 0.16, 0.09, x=-0.25, mouth_dz=0.19, mr=0.07)
    return finish(1.7, maxw=3.3, turn=-22)
def b_web():
    """Silhouette: a round wheel of threads. Unique: spokes from the centre crossed by rings; a small spider on a thread.
    Proportions: 8 spokes, 4 rings. Colours: #E8EEF8 thread, #3B3A52 spider, #FF5A5A spider dot. Not a: wheel / snowflake (rings + spider)."""
    Wc = (0.86, 0.9, 0.97); R_ = 1.1; cz = 1.2
    for k in range(8): a = k * TAU / 8 + 0.2; cap((0, 0, cz), (R_ * math.cos(a), 0, cz + R_ * math.sin(a)), 0.025, Wc, None, 6)
    for j, rr_ in enumerate((0.3, 0.55, 0.8, 1.05)):
        for k in range(8): a0 = k * TAU / 8 + 0.2; a1 = a0 + TAU / 8; cap((rr_ * math.cos(a0), 0, cz + rr_ * math.sin(a0)), (rr_ * math.cos(a1), 0, cz + rr_ * math.sin(a1)), 0.02, Wc, None, 6)
    cap((0.55, -0.1, cz + 0.6), (0.55, -0.1, cz + 0.05), 0.012, Wc, None, 5)
    S(0.2, (0.55, -0.12, cz - 0.1), (1, 0.8, 1), INKY); S(0.13, (0.55, -0.16, cz + 0.12), (1, 0.8, 1), INKY); S(0.05, (0.55, -0.28, cz - 0.1), (1, 0.5, 1), (1.0, 0.3, 0.3))
    for sx in (-1, 1):
        for k in range(4): cap((0.55, -0.12, cz - 0.05), (0.55 + sx * (0.3 + 0.03 * k), -0.12, cz + 0.2 - 0.14 * k), 0.018, INKY, None, 5)
    S(0.3, (0, -0.02, cz), (1, 0.3, 1), (0.95, 0.97, 1.0))
    face(cz + 0.04, -0.1, 0.11, 0.075, mouth_dz=0.15, mr=0.06)
    return finish(2.2, maxw=2.6, turn=-38)
def b_parrot():
    """Silhouette: upright bird with a big hooked beak and a long tail hanging below its perch. Unique: the curved two-tone beak; wings in three colours.
    Proportions: tail = body length, head 1/3 of the body. Colours: #E8251F body, #FFD21F + #2F6FE4 wings, #FFF4E0 face patch. Not a: chicken (hooked beak, long tail, perch) / other birds (red + blue + yellow)."""
    R_ = (0.92, 0.14, 0.12); Y = (1.0, 0.8, 0.1); BL = (0.16, 0.42, 0.92); body = E((0, 0, 0))
    cap((-1.0, 0, 0.75), (1.0, 0, 0.75), 0.09, (0.5, 0.32, 0.16), None, 12)
    S(0.5, (0, 0.05, 1.45), (0.9, 0.95, 1.3), R_, body); S(0.44, (0, -0.08, 2.25), (1, 1, 1), R_, body)
    for sx in (-1, 1): S(0.2, (sx * 0.2, -0.36, 2.3), (1, 0.4, 1.1), (1.0, 0.96, 0.88), body); cap((sx * 0.16, -0.1, 0.9), (sx * 0.16, -0.1, 0.78), 0.06, (0.5, 0.5, 0.56), body, 8)
    S(0.2, (0, -0.5, 2.12), (0.8, 1.0, 1.2), (1.0, 0.93, 0.78), body); Co(0.13, 0.3, (0, -0.6, 1.92), (1.0, 0.93, 0.78), (rad(160), 0, 0), body, 0.0, 10); S(0.12, (0, -0.42, 1.92), (0.8, 0.8, 0.7), INKY, body)
    wings = []
    for sx in (-1, 1):
        p = E((sx * 0.42, 0.1, 1.8), body)
        for k, c in enumerate((R_, Y, BL)): S(0.3 - 0.03 * k, (sx * 0.5, 0.12 + 0.05 * k, 1.55 - 0.3 * k), (0.32, 0.9, 1.1), c, p)
        wings.append(p)
    for k, c in enumerate((BL, R_, Y)): S(0.16, ((k - 1) * 0.14, 0.3, 0.45), (0.6, 0.5, 3.4), c, body, (rad(-10), 0, 0))
    eyes(2.38, -0.48, 0.2, 0.085, parent=body)
    return finish(2.6, maxw=2.6, turn=-25, H={"body": body, "wings": wings, "flap": 22})
def b_goat():
    """Silhouette: a slim four-legged animal with horns curving back and a beard. Unique: the chin beard; two ridged horns.
    Proportions: legs = body height, horns 1/2 of the head. Colours: #F5F2EA coat, #8A6A4A horns/hooves, #F7B6C2 nose. Not a: sheep (no wool, beard, horns) / dog / deer."""
    C = (0.96, 0.94, 0.9); H_ = (0.5, 0.38, 0.26); body = E((0, 0, 0))
    S(0.5, (0, 0.2, 1.2), (0.78, 1.35, 0.8), C, body); pth([(0, -0.45, 1.35), (0, -0.7, 1.8)], 0.2, C, body)
    S(0.28, (0, -0.85, 2.0), (0.85, 1.2, 0.9), C, body); S(0.17, (0, -1.15, 1.9), (0.9, 1.0, 0.8), (0.98, 0.8, 0.8), body)
    Co(0.1, 0.36, (0, -1.08, 1.6), C, (rad(190), 0, 0), body, 0.0, 10)
    for sx in (-1, 1):
        pth([(sx * 0.13, -0.75, 2.22), (sx * 0.2, -0.6, 2.55), (sx * 0.26, -0.35, 2.68), (sx * 0.3, -0.1, 2.6)], 0.055, H_, body)
        S(0.13, (sx * 0.34, -0.72, 2.0), (1.3, 0.5, 0.6), C, body, (0, rad(sx * 25), 0)); S(0.022, (sx * 0.06, -1.3, 1.92), (1, 1, 1), INKY, body)
    legs = legs_q(C, H_, [(-0.24, -0.3), (0.24, -0.3), (-0.24, 0.7), (0.24, 0.7)], 0.95, 0.075, body)
    Co(0.09, 0.3, (0, 0.92, 1.5), C, (rad(-40), 0, 0), body, 0.0, 10)
    eyes(2.1, -1.06, 0.15, 0.08, parent=body); smile(1.82, -1.3, 0.06, parent=body, tongue=False)
    return finish(2.5, maxw=3.0, turn=-10, H={"body": body, "legs": legs, "legamp": 26})
def b_butterfly():
    """Silhouette: four wide wings either side of a thin body. Unique: big round spots on the wings; two antennae with knobs.
    Proportions: wingspan 3 x the body length, upper wings 1.4 x the lower. Colours: #9B59D6 wings, #FF9F1C spots, #3B3A52 body. Not a: moth (bright, thin body) / bow / bird."""
    P = (0.62, 0.36, 0.86); O = (1.0, 0.62, 0.1); body = E((0, 0, 0)); cz = 1.3
    for (z, r) in [(cz - 0.45, 0.13), (cz - 0.2, 0.15), (cz + 0.1, 0.17), (cz + 0.42, 0.2)]: S(r, (0, 0, z), (1, 1, 1.25), INKY, body)
    wings = []
    for sx in (-1, 1):
        p = E((sx * 0.12, 0, cz), body)
        S(0.7, (sx * 0.78, 0.02, cz + 0.4), (1.0, 0.12, 0.85), P, p, (0, rad(-sx * 20), 0)); S(0.5, (sx * 0.62, 0.02, cz - 0.42), (1.0, 0.12, 0.85), (0.95, 0.45, 0.7), p, (0, rad(sx * 15), 0))
        for (x, z, r, c) in [(0.9, cz + 0.5, 0.2, O), (0.55, cz + 0.2, 0.12, "yellow"), (0.68, cz - 0.45, 0.15, "yellow")]: S(r, (sx * x, -0.07, z), (1, 0.2, 1), c, p)
        wings.append(p); cap((sx * 0.06, -0.05, cz + 0.6), (sx * 0.3, -0.1, cz + 1.05), 0.022, INKY, body, 6); S(0.06, (sx * 0.3, -0.1, cz + 1.08), (1, 1, 1), INKY, body)
    eyes(cz + 0.46, -0.17, 0.11, 0.07, parent=body); smile(cz + 0.3, -0.19, 0.05, parent=body, tongue=False)
    return finish(2.3, maxw=3.0, turn=-35, H={"body": body, "wings": wings, "flap": 38})
def b_pumpkin():
    """Silhouette: a squat ball with deep ribs and a short thick stalk. Unique: vertical grooves between fat lobes; a curly vine + leaf at the stalk.
    Proportions: 1.25 x as wide as high, stalk 1/5. Colours: #FF8C1A, #E06A00 grooves, #5A8A2A stalk. Not a: orange / tomato (ribs, stalk) / apple."""
    O = (1.0, 0.5, 0.06); OD = (0.82, 0.34, 0.02); G = (0.3, 0.5, 0.14)
    S(0.9, (0, 0, 0.82), (1, 1, 0.85), OD)
    for k in range(8): a = k * TAU / 8 + TAU / 16; S(0.5, (0.62 * math.cos(a), 0.62 * math.sin(a), 0.82), (0.95, 0.95, 1.5), O)
    pth([(0, 0, 1.5), (0.03, 0, 1.75), (0.14, 0, 1.92)], 0.11, G); S(0.3, (-0.3, 0.05, 1.62), (1.1, 0.8, 0.2), (0.3, 0.62, 0.22), rot=(0, rad(15), 0))
    pth([(0.1, -0.1, 1.55), (0.4, -0.2, 1.7), (0.55, -0.3, 1.55), (0.45, -0.38, 1.4), (0.58, -0.42, 1.28)], 0.028, (0.3, 0.62, 0.22))
    face(0.92, -1.05, 0.24, 0.13, x=-0.0, mouth_dz=0.3, mr=0.12)
    return finish(2.0, maxw=2.8, turn=-25)
def b_truck():
    """Silhouette: a short cab in front of a big tall box, on six wheels. Unique: the square cargo box much taller than the cab; double rear wheels.
    Proportions: box 2/3 of the length, wheels 1/4 of the height. Colours: #E8251F cab, #F4F6FA box, #3B3A52 chassis. Not a: car / bus (separate box) / van."""
    R_ = (0.92, 0.14, 0.12); body = E((0, 0, 0))
    B((0, 0, 0.5), (1.5, 3.2, 0.3), (0.12, 0.12, 0.18), body, bevel=0.06); B((0, -1.05, 1.05), (1.5, 1.05, 1.0), R_, body, bevel=0.14)
    B((0, 0.55, 1.4), (1.56, 2.05, 1.6), (0.96, 0.97, 1.0), body, bevel=0.08); B((0, 0.55, 0.9), (1.58, 2.07, 0.14), R_, body)
    glassf(body, -1.585, 1.22, 1.2, 0.46); sidewin(body, 0.75, -1.05, 1.22, 0.6, 0.42); bumper(body, -1.63, 1.5, 0.42, "lgrey"); lights(body, -1.6, 0.72, 0.54, 0.12)
    for sx in (-1, 1):
        for y in (-1.0, 0.6, 1.3): wheel(sx * 0.8, y, 0.38, 0.3)
    eyes(1.26, -1.63, 0.3, 0.14, parent=body); smile(0.88, -1.6, 0.13, parent=body)
    return finish(2.3, maxw=3.3, turn=-8, H={"body": body, "wheels": list(WHEELS)})
def b_moth():
    """Silhouette: a fat fuzzy body under two broad rounded wings swept down like a tent. Unique: feathery comb antennae; an eye-spot on each wing; the glowing lamp it flies to.
    Proportions: wings 2 x the body length, body 1/3 as wide as long. Colours: #B79A78 wings, #6E5A48 body, #FFD84A lamp. Not a: butterfly (dull, fat furry body, lamp) / bee."""
    Wg = (0.74, 0.62, 0.48); Wd = (0.56, 0.45, 0.34); Bd = (0.44, 0.36, 0.3); body = E((0, 0, 0)); cz = 1.1
    for k, (z, r) in enumerate([(cz - 0.45, 0.2), (cz - 0.18, 0.25), (cz + 0.12, 0.28), (cz + 0.4, 0.26)]): S(r, (0, 0, z), (1, 1, 1.1), Bd if k % 2 else (0.56, 0.46, 0.38), body)
    S(0.24, (0, -0.02, cz + 0.72), (1, 1, 1), Bd, body)
    wings = []
    for sx in (-1, 1):
        p = E((sx * 0.15, 0, cz + 0.3), body)
        S(0.78, (sx * 0.8, 0.03, cz + 0.12), (1.0, 0.1, 0.72), Wg, p, (0, rad(sx * 28), 0)); S(0.5, (sx * 0.55, 0.04, cz - 0.45), (1.0, 0.1, 0.7), Wd, p, (0, rad(sx * 40), 0))
        S(0.2, (sx * 0.95, -0.06, cz + 0.12), (1, 0.2, 1), Bd, p); S(0.11, (sx * 0.95, -0.08, cz + 0.12), (1, 0.2, 1), (0.98, 0.9, 0.7), p)
        for k in range(4): S(0.07, (sx * (0.4 + 0.3 * k), -0.05, cz - 0.42 - 0.02 * k + (0.5 if False else 0)), (1, 0.2, 1), Wd, p)
        wings.append(p)
        cap((sx * 0.08, -0.05, cz + 0.88), (sx * 0.36, -0.1, cz + 1.3), 0.022, Bd, body, 6)
        for k in range(5): cap((sx * (0.12 + 0.055 * k), -0.07, cz + 0.95 + 0.085 * k), (sx * (0.27 + 0.055 * k), -0.07, cz + 0.9 + 0.085 * k), 0.016, Bd, body, 5)
    o = S(0.3, (1.45, 0, 2.35), (1, 1, 1.15), (1.0, 0.85, 0.3)); o.data.materials[0] = mat((1.0, 0.85, 0.3), 0.3, 2.4); Cy(0.14, 0.2, (1.45, 0, 2.74), "lgrey", verts=12)
    for k in range(6): a = k * TAU / 6; cap((1.45 + 0.42 * math.cos(a), 0, 2.35 + 0.42 * math.sin(a)), (1.45 + 0.58 * math.cos(a), 0, 2.35 + 0.58 * math.sin(a)), 0.02, (1.0, 0.85, 0.3), None, 5)
    eyes(cz + 0.76, -0.22, 0.12, 0.075, parent=body); smile(cz + 0.58, -0.24, 0.055, parent=body, tongue=False)
    return finish(2.4, maxw=3.0, turn=-35, H={"body": body, "wings": wings, "flap": 26})
def b_octopus():
    """Silhouette: a big round head above eight curling arms. Unique: eight arms spread all round; rows of pale suckers under them.
    Proportions: head 1/2 of the height, arms as long as the head is wide. Colours: #F0563A body, #FFC2B0 suckers. Not a: jellyfish (thick curling arms, suckers) / spider / crab."""
    C = (0.94, 0.34, 0.22); L = (1.0, 0.76, 0.68)
    S(0.8, (0, 0.05, 1.5), (1, 0.95, 1.08), C)
    arms = []
    for k in range(8):
        a = k * TAU / 8 + TAU / 16; d = Vector((math.cos(a), math.sin(a), 0)); p = E(tuple(d * 0.4 + Vector((0, 0, 0.85))))
        pts = [d * 0.45 + Vector((0, 0, 0.85)), d * 0.85 + Vector((0, 0, 0.5)), d * 1.2 + Vector((0, 0, 0.2)), d * 1.55 + Vector((0, 0, 0.14)), d * 1.72 + Vector((0, 0, 0.36))]
        for j, (u, v) in enumerate(zip(pts, pts[1:])): cap(tuple(u), tuple(v), 0.24 - 0.045 * j, C, p, 10)
        for j in range(1, 4): S(0.055, tuple(pts[j] + Vector((0, 0, -0.16 + 0.03 * j))), (1, 1, 0.5), L, p)
        arms.append(p)
    for sx in (-1, 1): S(0.09, (sx * 0.5, -0.62, 1.3), (1.3, 0.4, 0.8), (1.0, 0.62, 0.6))
    face(1.62, -0.74, 0.3, 0.14, mouth_dz=0.36, mr=0.12)
    return finish(2.2, maxw=3.2, turn=-22, H={"tail": arms[0], "fins": arms[1:], "tailamp": 10})
# ---- second pass: weak pictures found by the full blind test after the look-dev re-render
def b_hand():
    """Silhouette: a flat palm with four long fingers fanned on top and a thumb sticking out to the side. Unique: the thumb at an angle; five separate fingertips with nails.
    Proportions: fingers as long as the palm is high, thumb 2/3 of a finger. Colours: #FFC8A0 skin, #FFE6E0 nails, #3F8CF2 cuff. Not a: foot (long fingers, thumb, no heel) / glove (skin, nails)."""
    SK = (1.0, 0.78, 0.62); SK2 = (0.92, 0.66, 0.5); NL = (1.0, 0.92, 0.9)
    RB((0, 0, 0.95), (1.15, 0.42, 1.0), SK, lv=2); Cy(0.36, 0.5, (0, 0, 0.3), (0.25, 0.55, 0.95), verts=24); cap((0, 0, 0.45), (0, 0, 0.6), 0.3, SK)
    for i, (x, L, a) in enumerate([(-0.42, 0.85, 14), (-0.14, 1.05, 4), (0.14, 1.0, -5), (0.42, 0.8, -15)]):
        d = Vector((-math.sin(rad(a)), 0, math.cos(rad(a)))); b = Vector((x, 0, 1.38)); t = b + d * L
        cap(tuple(b), tuple(t), 0.135, SK); S(0.085, tuple(t + Vector((0, -0.11, -0.02))), (1, 0.4, 1.2), NL)
        for k in (0.4, 0.7): S(0.02, tuple(b + d * (L * k) + Vector((0, -0.13, 0))), (5, 0.5, 1), SK2)
    cap((-0.52, 0, 0.85), (-1.05, 0, 1.35), 0.15, SK); S(0.09, (-1.07, -0.12, 1.36), (1, 0.4, 1.2), NL)
    for (x0, z0, x1, z1) in [(-0.35, 1.05, 0.4, 1.15), (-0.4, 0.8, 0.3, 0.85)]: cap((x0, -0.21, z0), (x1, -0.21, z1), 0.012, SK2, None, 5)
    face(1.02, -0.22, 0.2, 0.11, x=0.05, mouth_dz=0.0, mr=0.0, tongue=False); smile(0.72, -0.22, 0.1, x=0.05)
    return finish(2.5, maxw=2.8, turn=-35)
def b_nose():
    """Silhouette: a big nose alone - narrow bridge on top widening to a round tip with a wing each side. Unique: two dark nostrils on the underside of the tip; the round nostril wings.
    Proportions: tip 2 x as wide as the bridge, height 1.3 x width. Colours: #FFBFA0 skin, #F08A7A tip blush, #5A2A2A nostrils. Not a: face with glasses (nothing but the nose) / pear / foot."""
    SK = (1.0, 0.75, 0.6)
    for k in range(16): t = k / 15.0; S(0.26 + 0.42 * t ** 1.6, (0, 0.1 - 0.5 * t, 2.1 - 1.2 * t), (1, 1, 1), SK)
    for sx in (-1, 1):
        S(0.4, (sx * 0.58, -0.2, 0.78), (1, 1.05, 0.92), SK); S(0.17, (sx * 0.3, -0.78, 0.5), (1, 0.6, 0.8), (0.3, 0.12, 0.12), rot=(rad(-25), 0, 0))
    S(0.34, (0, -1.02, 1.0), (1.1, 0.4, 0.9), (1.0, 0.6, 0.55))
    eyes(1.85, -0.2, 0.15, 0.095)
    return finish(2.3, maxw=2.4, turn=-30)
def b_whale():
    """Silhouette: an enormous rounded body tapering to a wide two-lobed tail, a jet of water on top. Unique: the blowhole spout; pale grooved belly.
    Proportions: head 1/2 of the body, tail flukes as wide as the body is high. Colours: #2F7FD8 back, #EAF4FF belly, #9AD8FF spout. Not a: dolphin (no beak, no back fin, spout, huge head) / fish / shark."""
    BL = (0.16, 0.46, 0.86); WB = (0.92, 0.96, 1.0); body = E((0, 0, 0)); Z = 0.95
    S(0.95, (0, -0.2, Z), (0.95, 1.5, 0.95), BL, body); S(0.8, (0, -0.35, Z - 0.22), (0.9, 1.4, 0.75), WB, body)
    tp = E((0, 1.1, Z), body, "TailPiv"); pth([(0, 1.0, Z), (0, 1.6, Z + 0.2), (0, 2.0, Z + 0.55)], 0.3, BL, tp)
    for sx in (-1, 1): S(0.42, (sx * 0.42, 2.1, Z + 0.75), (1.2, 0.6, 0.28), BL, tp, (0, rad(-sx * 18), rad(sx * 30)))
    fins = []
    for sx in (-1, 1):
        p = E((sx * 0.8, -0.4, Z - 0.3), body); S(0.36, (sx * 1.0, -0.35, Z - 0.5), (1.1, 0.6, 0.22), BL, p, (0, rad(sx * 30), 0)); fins.append(p)
    wm = mat((0.6, 0.85, 1.0), 0.15, 0.35)
    for (x, z, r) in [(0, 0.35, 0.1), (0, 0.6, 0.1), (-0.14, 0.85, 0.1), (0.14, 0.85, 0.1), (-0.3, 0.98, 0.09), (0.3, 0.98, 0.09), (-0.42, 0.88, 0.07), (0.42, 0.88, 0.07)]:
        o = S(r, (x, -0.5, Z + 0.9 + z), (1, 1, 1.2), "sky", body); o.data.materials[0] = wm
    eyes(Z + 0.18, -1.52, 0.5, 0.11, parent=body); smile(Z - 0.2, -1.6, 0.2, parent=body, tongue=False)
    return finish(2.2, maxw=3.3, turn=-15, H={"body": body, "tail": tp, "fins": fins, "tailaxis": 0, "tailamp": 16})
def b_glove():
    """Silhouette: a pair of chunky knitted gloves, fingers up, wide ribbed cuffs. Unique: fluffy white cuff on each; knit rows across the fingers.
    Proportions: fingers 1/2 of the glove, cuff 1/4, the pair side by side. Colours: #E8251F wool, #FFFFFF cuffs, #FFD21F snowflake. Not a: hand (two of them, woollen, cuffs, no nails) / sock / mitten."""
    R_ = (0.9, 0.14, 0.14); RD = (0.7, 0.08, 0.1)
    for sx in (-1, 1):
        cx = sx * 0.72
        RB((cx, 0, 1.0), (1.0, 0.46, 0.9), R_, lv=2); RB((cx, 0, 0.4), (1.12, 0.56, 0.5), "white", lv=2)
        for k in range(5): B((cx - 0.42 + k * 0.21, -0.29, 0.4), (0.03, 0.02, 0.4), (0.86, 0.88, 0.92))
        for i, (dx, L) in enumerate([(-0.33, 0.55), (-0.11, 0.7), (0.11, 0.66), (0.33, 0.5)]):
            cap((cx + dx, 0, 1.35), (cx + dx, 0, 1.35 + L), 0.125, R_)
            for z in (0.25, 0.5): To(0.127, 0.012, (cx + dx, 0, 1.35 + L * z), RD)
        cap((cx - sx * 0.48, 0, 0.95), (cx - sx * 0.82, 0, 1.35), 0.14, R_)
        o = Fp(starpts(0.17, 0.07, 6), (cx, -0.25, 1.0), 0.03, "yellow")
    cap((-0.2, 0.05, 0.3), (0.2, 0.05, 0.3), 0.025, "white", None, 6)
    face(1.3, -0.24, 0.13, 0.085, x=-0.72, mouth_dz=0.0, mr=0.0, tongue=False); smile(0.74, -0.26, 0.07, x=-0.72)
    return finish(2.3, maxw=3.0, turn=-30)
def b_shoe():
    """Silhouette: a sneaker seen from the side - high heel collar, low rounded toe, thick sole. Unique: criss-cross white laces with a bow; a white rubber toe cap.
    Proportions: 2.2 x as long as high, sole 1/5 of the height. Colours: #E8251F canvas, #FFFFFF sole/laces/toe cap, #3B3A52 inside. Not a: slipper (laces, ankle collar, sole) / boot (low) / sock."""
    R_ = (0.9, 0.14, 0.14); W = (1, 1, 1)
    RB((0, 0, 0.14), (2.6, 1.0, 0.28), W, lv=2)
    RB((-0.6, 0, 0.5), (1.3, 0.9, 0.5), R_, lv=2); RB((0.6, 0, 0.74), (1.2, 0.9, 1.0), R_, lv=2); RB((-1.05, 0, 0.42), (0.5, 0.92, 0.42), W, lv=2)
    S(0.36, (0.65, 0, 1.25), (1.2, 0.95, 0.3), (0.06, 0.06, 0.12)); To(0.36, 0.06, (0.65, 0, 1.25), W, (0, 0, 0), None, "o", (1.2, 0.95, 1))
    RB((0.0, 0, 1.02), (0.6, 0.36, 0.2), W, None, (0, rad(28), 0), lv=2)
    for k in range(4):
        x = -0.55 + k * 0.22; z = 0.78 + k * 0.1
        for sgn in (-1, 1): cap((x, sgn * 0.2, z), (x + 0.16, -sgn * 0.2, z + 0.07), 0.03, W, None, 6)
    for sy in (-1, 1): To(0.12, 0.03, (0.3, sy * 0.14, 1.26), W, (0, rad(60), rad(sy * 30)))
    B((0.25, -0.46, 0.66), (0.75, 0.03, 0.11), W, None, (0, rad(20), 0)); Cy(0.13, 0.03, (0.85, -0.47, 0.8), W, (R90, 0, 0), None, 20)
    for k in range(7): B((-1.15 + k * 0.38, -0.5, 0.14), (0.06, 0.03, 0.2), (0.8, 0.82, 0.86))
    eyes(0.58, -0.47, 0.17, 0.1, x=-0.5); smile(0.36, -0.47, 0.09, x=-0.5)
    return finish(1.7, maxw=3.2, turn=-14)
BUILD = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("b_")}
