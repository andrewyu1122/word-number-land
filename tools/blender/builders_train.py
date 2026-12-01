# Train Station builders — 16 trains (engine + one short wagon, eyes and mouth on the engine front), the tunnel "egg",
# and the train actions: drive, toot (whistle steam + two jumps), eat (a water tower pops up and fills the train), sleep, run.
# Built on the Car City helpers (lmat / wheel / lights / siren / glassf / beam ... from builders_car.py).
# Engine parts hang on `body`, wagon parts on `car` (both lean / bounce); wheels and coupling rods stay on ROOT;
# guideways (monorail beam, maglev slab, gondola cable) are un-parented so they never move.
exec(open(PIPE + "/builders_car.py", encoding="utf-8").read().split("# ------------------------------------------------------------------ the 16 vehicles")[0])

DK = (0.16, 0.17, 0.2); WOODC = (0.62, 0.4, 0.2); STEEL = (0.3, 0.31, 0.36)
Y0 = -1.7; LE = 1.58; GAP = 0.16; LW = 1.15; YW = Y0 + LE + GAP          # engine front, engine length, gap, wagon length, wagon front
GLOW = []; RODS = []
def flatcaps(o):
    for p in o.data.polygons:
        if len(p.vertices) > 4: p.use_smooth = False
    return o
def static(o):
    """leave ROOT: guideways stay put while the train hops / leans"""
    bpy.context.view_layer.update(); mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw; return o
def mk(ye=None, yc=None):
    body = E((0, Y0 + LE / 2 if ye is None else ye, 0.3), name="CarBody"); car = E((0, YW + LW / 2 if yc is None else yc, 0.3), name="Wagon"); return body, car
def rwheels(ys, r=0.22, x=0.5, hub="lgrey", tyre=STEEL, w=0.12):
    for sx in (-1, 1):
        for y in ys: wheel(sx * x, y, r, w, hub, tyre=tyre)
def frame(p, y0, L, W=1.06, c=DK, z=0.44): return B((0, y0 + L / 2, z), (W, L, 0.2), c, p, bevel=0.05)
def coupler(y, z=0.44): B((0, y, z), (0.14, GAP + 0.3, 0.1), DK, None, bevel=0.02)
def unit(p, y0, L, c, H=1.05, W=1.22, z0=0.52, roof=None, band=None, nwin=0, door=False, bev=0.13, winc="glass"):
    B((0, y0 + L / 2, z0 + H / 2), (W, L, H), c, p, bevel=bev)
    if roof: B((0, y0 + L / 2, z0 + H + 0.02), (W * 0.9, L * 0.92, 0.12), roof, p, bevel=0.05)
    if band: B((0, y0 + L / 2, z0 + H * 0.3), (W + 0.03, L - 0.14, H * 0.13), band, p)
    for sx in (-1, 1):
        for k in range(nwin):
            yy = y0 + 0.1 + (L - 0.2) * (k + 0.5) / nwin
            if door and k == nwin // 2:
                B((sx * (W / 2 + 0.008), yy, z0 + H * 0.5), (0.05, (L - 0.2) / nwin * 0.7, H * 0.8), tuple(v * 0.8 for v in (PAL[c] if isinstance(c, str) else c)), p, bevel=0.02)
                B((sx * (W / 2 + 0.02), yy, z0 + H * 0.66), (0.05, (L - 0.2) / nwin * 0.5, H * 0.3), winc, p, bevel=0.02)
            else: B((sx * (W / 2 + 0.008), yy, z0 + H * 0.66), (0.05, (L - 0.2) / nwin * 0.66, H * 0.32), winc, p, bevel=0.02)
def cabface(p, y0, H=1.05, W=1.22, z0=0.52, r=0.13, lamps=True):
    """windshield + head lights on a flat engine front; returns (eye, mouth) for tdone()"""
    glassf(p, y0, z0 + H * 0.68, W * 0.82, H * 0.4)
    if lamps: lights(p, y0 - 0.01, z0 + H * 0.17, W * 0.34, 0.09)
    return (z0 + H * 0.7, y0 - 0.04, 0.24, r), (z0 + H * 0.4, y0 - 0.025, 0.12)
def lamp1(p, loc, r=0.1):
    S(r * 1.25, (loc[0], loc[1] + r * 0.5, loc[2]), (1, 0.9, 1), DK, p); o = S(r, loc, (1, 0.6, 1), CREAM, p, name="HeadLight"); m = lmat(CREAM, 0.5); o.data.materials[0] = m; HL.append(m)
def steamloco(body, bc, cc, trim, y0=Y0, bl=1.0, br=0.42, cabl=0.6, chimc=None, domec=None, tyre=STEEL, hub="lgrey", roofc=None, facec=None, catch=None):
    """round boiler with the face on its front plate, chimney, dome, cab, cow-catcher, two driving wheels a side with a coupling rod"""
    zc = 0.58 + br
    frame(body, y0 + 0.08, bl + cabl - 0.1, 1.0)
    RC(br, bl, (0, y0 + bl / 2 + 0.02, zc), bc, (R90, 0, 0), body, lv=2)
    flatcaps(Cy(br * 0.84, 0.12, (0, y0 + 0.03, zc), facec or bc, (R90, 0, 0), body, 32)); To(br * 0.84, 0.035, (0, y0 - 0.02, zc), trim, (R90, 0, 0), body)
    Cy(0.11, 0.4, (0, y0 + 0.3, zc + br + 0.14), chimc or DK, (0, 0, 0), body, 16); flatcaps(Cy(0.16, 0.1, (0, y0 + 0.3, zc + br + 0.36), trim, (0, 0, 0), body, 20))
    S(0.15, (0, y0 + 0.66, zc + br - 0.02), (1, 1, 0.9), domec or trim, body)
    cy = y0 + bl + cabl / 2 - 0.04
    B((0, cy, 0.58 + 0.62), (1.12, cabl, 1.24), cc, body, bevel=0.1); B((0, cy, 0.58 + 1.27), (1.24, cabl + 0.18, 0.1), roofc or trim, body, bevel=0.04)
    for sx in (-1, 1): B((sx * 0.565, cy, 1.42), (0.05, cabl * 0.6, 0.36), "glass", body, bevel=0.02)
    B((0, y0 - 0.05, 0.3), (0.92, 0.3, 0.24), catch or trim, body, bevel=0.08)
    lamp1(body, (0, y0 + 0.02, zc + br + 0.08), 0.085)
    for sx in (-1, 1):
        for y in (y0 + 0.36, y0 + 0.94): wheel(sx * 0.5, y, 0.27, 0.12, hub, tyre=tyre)
        wheel(sx * 0.5, y0 + bl + cabl - 0.26, 0.18, 0.12, hub, tyre=tyre)
        rod = B((sx * 0.6, y0 + 0.65, 0.27 - 0.13), (0.04, 0.74, 0.06), "silver", None, bevel=0.015, name="Rod")
        for y in (y0 + 0.36, y0 + 0.94): S(0.045, (sx * 0.615, y, 0.14), (0.6, 1, 1), "gold", rod)
        RODS.append((rod, 0.13))
    eye = (zc + 0.1, y0 - 0.035, 0.165, 0.115); mouth = (zc - 0.12, y0 - 0.035, 0.1)
    return dict(eye=eye, mouth=mouth, chimney=(0, y0 + 0.3, zc + br + 0.42), whistle=(0, y0 + bl - 0.1, zc + br + 0.12), top=zc + br, back=y0 + bl + cabl)
def tdone(body, car, eye, mouth, back, chimney=None, whistle=None, water=None, **extra):
    """face + the pop-up props (all shrunk away at rest): smoke puffs, whistle steam, the water tower"""
    if eye: eyes(eye[0], eye[1], eye[2], eye[3], parent=body)
    smile(mouth[0], mouth[1], mouth[2], parent=body)
    src = chimney or (0, back - 0.2, 0.26); sm = []; pf = []
    for k in range(3):
        o = S(0.2, tuple(src), (1, 1, 0.9), (0.93, 0.93, 0.96), None, name="Smoke"); o.scale = (0.001,) * 3; sm.append(o)
    wh = whistle or (0, Y0 + 0.6, 1.62)
    for k in range(3):
        o = S(0.16, tuple(wh), (1, 1, 0.9), (1, 1, 1), None, name="Steam"); o.scale = (0.001,) * 3; pf.append(o)
    wy, wz = water or (Y0 + LE - 0.45, 1.6); tx = 1.42; tp = E((tx, wy, 0), None, "TowerPiv"); WT = (0.72, 0.46, 0.25)
    for sx in (-1, 1):
        for sy in (-1, 1): Cy(0.05, 1.6, (tx + sx * 0.3, wy + sy * 0.3, 0.8), WOODC, (0, 0, 0), tp, 8)
    B((tx, wy, 1.62), (0.9, 0.9, 0.08), WOODC, tp, bevel=0.02); Cy(0.46, 0.62, (tx, wy, 1.97), WT, (0, 0, 0), tp, 20)
    for z in (1.78, 2.14): To(0.465, 0.025, (tx, wy, z), DK, (0, 0, 0), tp)
    Co(0.54, 0.32, (tx, wy, 2.44), (0.75, 0.25, 0.2), (0, 0, 0), tp, 0.0, 20)
    beam((tx - 0.4, wy, 1.8), (0.14, wy, wz + 0.42), 0.09, "silver", tp, 0.0); S(0.07, (0.14, wy, wz + 0.42), (1, 1, 1), "silver", tp)
    o = Cy(0.05, 0.4, (0.14, wy, wz + 0.2), (0.4, 0.75, 1.0), (0, 0, 0), tp, 10, name="Water"); o.data.materials[0] = mat((0.45, 0.8, 1.0), 0.2, 0.5)
    for k in range(3): S(0.045, (0.14 + 0.1 * (k - 1), wy + 0.06 * (k % 2), wz + 0.04), (1, 1, 1.3), (0.45, 0.8, 1.0), tp, name="Drop")
    tp.scale = (0.001,) * 3
    h = dict(body=body, car=car, wheels=list(WHEELS), smoke=sm, steam=pf, tower=tp, back=back, chimney=chimney, whistle=wh, rods=list(RODS), glow=list(GLOW))
    h.update(extra); return h

# ------------------------------------------------------------------ wagons
def tender(car, c, stripe="yellow", y0=YW, tyre=STEEL, hub="lgrey"):
    frame(car, y0, LW, 1.0); B((0, y0 + LW / 2, 0.9), (1.1, LW, 0.74), c, car, bevel=0.1); B((0, y0 + LW / 2, 0.86), (1.13, LW - 0.2, 0.1), stripe, car)
    rr = random.Random(3)
    for k in range(9): S(rr.uniform(0.14, 0.2), (rr.uniform(-0.3, 0.3), y0 + 0.25 + rr.uniform(0, LW - 0.5), 1.27 + rr.uniform(0, 0.08)), (1, 1, 0.8), (0.07, 0.07, 0.08), car, name="Coal")
    rwheels((y0 + 0.28, y0 + LW - 0.28), 0.2, tyre=tyre, hub=hub)
def coach(car, c, band=None, roof=None, nwin=3, y0=YW, H=1.05, z0=0.52, bev=0.13, W=1.22, door=False, wheels=True):
    if wheels: frame(car, y0 + 0.05, LW - 0.1, 1.0); rwheels((y0 + 0.28, y0 + LW - 0.28), 0.2)
    unit(car, y0, LW, c, H, W, z0, roof, band, nwin, door, bev)
    B((0, y0 + LW + 0.005, z0 + H * 0.62), (W * 0.5, 0.05, H * 0.36), "glass", car, bevel=0.02)

# ------------------------------------------------------------------ the 16 trains
def b_steam():
    body, car = mk(); R = (0.9, 0.12, 0.1); BLU = (0.16, 0.4, 0.9)
    s = steamloco(body, R, BLU, "gold", chimc=(0.1, 0.16, 0.4), roofc=R, catch="yellow")
    tender(car, BLU); coupler(YW - GAP / 2)
    return tdone(body, car, s["eye"], s["mouth"], YW + LW, s["chimney"], s["whistle"], (YW + LW / 2, 1.3))
def _stream(c, band, nose2, y0=Y0, z0=0.52):
    """streamlined engine: box + a long low rounded nose, windshield above the nose"""
    body, car = mk()
    unit(body, y0 + 0.75, LE - 0.75, c, 1.05, 1.22, z0, None, band, 1, False, 0.2)
    RB((0, y0 + 0.5, z0 + 0.16), (1.2, 1.02, 0.3), nose2, body, lv=2); RB((0, y0 + 0.48, z0 + 0.34), (1.14, 0.98, 0.56), c, body, lv=2)
    glassf(body, y0 + 0.75, z0 + 0.76, 1.0, 0.42); lights(body, y0 + 0.07, z0 + 0.3, 0.4, 0.075)
    coach(car, c, band, None, 3, bev=0.2, z0=z0, wheels=False)
    for p, ya, L in ((body, y0 + 0.5, LE - 0.5), (car, YW, LW)): B((0, ya + L / 2, z0 - 0.06), (1.1, L - 0.1, 0.2), nose2, p, bevel=0.05)
    return body, car, (z0 + 0.8, y0 + 0.71, 0.24, 0.13), (z0 + 0.4, y0 + 0.0, 0.11)
def b_bullet():
    BLU = (0.12, 0.36, 0.9); body, car, e, m = _stream("white", BLU, BLU)
    rwheels((Y0 + 0.6, Y0 + LE - 0.3, YW + 0.28, YW + LW - 0.28), 0.19, 0.46); coupler(YW - GAP / 2)
    return tdone(body, car, e, m, YW + LW, None, (0, Y0 + 1.2, 1.62))
def b_maglev():
    G = (0.15, 0.72, 0.4); body, car, e, m = _stream("white", G, G, z0=0.66)
    static(B((0, -0.2, 0.14), (1.34, 3.9, 0.28), "lgrey", None, bevel=0.06, name="Guideway")); static(B((0, -0.2, 0.32), (0.34, 3.9, 0.12), DK, None, bevel=0.03, name="Guideway"))
    for p, ya, L in ((body, Y0 + 0.3, LE - 0.3), (car, YW, LW)):
        o = B((0, ya + L / 2, 0.47), (1.0, L - 0.1, 0.07), (0.3, 0.7, 1.0), p, bevel=0.02, name="Glow"); gm = lmat((0.3, 0.7, 1.0), 2.6); o.data.materials[0] = gm; GLOW.append(gm)
    coupler(YW - GAP / 2, 0.62)
    return tdone(body, car, e, m, YW + LW, None, (0, Y0 + 1.2, 1.76), (Y0 + LE - 0.45, 1.74), hover=True)
def _boxloco(c, roof, band, nwin=2, H=1.05, z0=0.52, door=False, bev=0.13, y0=Y0, L=LE):
    body, car = mk(); frame(body, y0 + 0.05, L - 0.1, 1.0); unit(body, y0, L, c, H, 1.22, z0, roof, band, nwin, door, bev)
    e, m = cabface(body, y0, H, 1.22, z0); return body, car, e, m
def b_diesel():
    O = (1.0, 0.5, 0.05); body, car, e, m = _boxloco(O, DK, DK, 2)
    for k in range(6): B((-0.5 + k * 0.2, Y0 - 0.03, 0.47), (0.2, 0.1, 0.2), "yellow" if k % 2 else DK, body)
    Cy(0.09, 0.3, (0.3, Y0 + 0.5, 1.72), DK, (0, 0, 0), body, 12); B((0, Y0 + 1.0, 1.66), (0.7, 0.5, 0.1), STEEL, body, bevel=0.03)
    for sx in (-1, 1): Co(0.07, 0.2, (sx * 0.12, Y0 + 0.18, 1.66), "gold", (R90, 0, 0), body, 0.03, 12)
    frame(car, YW + 0.05, LW - 0.1, 1.0); unit(car, YW, LW, DK, 1.0, 1.2, 0.52, STEEL, O, 0)
    for sx in (-1, 1): B((sx * 0.61, YW + LW / 2, 1.0), (0.04, 0.5, 0.8), O, car, bevel=0.02)
    rwheels((Y0 + 0.3, Y0 + LE - 0.3, YW + 0.28, YW + LW - 0.28)); coupler(YW - GAP / 2)
    return tdone(body, car, e, m, YW + LW, (0.3, Y0 + 0.5, 1.87), (0, Y0 + 0.18, 1.72))
def b_freight():
    G = (0.18, 0.62, 0.28); body, car, e, m = _boxloco(G, (0.1, 0.42, 0.18), "yellow", 1)
    Cy(0.1, 0.3, (0, Y0 + 0.45, 1.72), DK, (0, 0, 0), body, 12); S(0.1, (0, Y0 + 1.0, 1.66), (1, 1, 0.8), "gold", body)
    frame(car, YW, LW, 1.0); B((0, YW + LW / 2, 0.59), (1.14, LW, 0.1), WOODC, car, bevel=0.03)
    for (x, z) in ((-0.24, 0.86), (0.24, 0.86), (0, 1.26)):
        Cy(0.22, LW - 0.12, (x, YW + LW / 2, z), (0.5, 0.3, 0.14), (R90, 0, 0), car, 18)
        for sy in (-1, 1): flatcaps(Cy(0.19, 0.02, (x, YW + LW / 2 + sy * (LW - 0.12) / 2, z), (0.9, 0.72, 0.45), (R90, 0, 0), car, 18)); To(0.1, 0.012, (x, YW + LW / 2 + sy * (LW - 0.1) / 2, z), (0.7, 0.5, 0.28), (R90, 0, 0), car)
    for sx in (-1, 1):
        for y in (YW + 0.12, YW + LW - 0.12): B((sx * 0.52, y, 0.9), (0.06, 0.06, 0.62), STEEL, car)
    rwheels((Y0 + 0.3, Y0 + LE - 0.3, YW + 0.28, YW + LW - 0.28)); coupler(YW - GAP / 2)
    return tdone(body, car, e, m, YW + LW, (0, Y0 + 0.45, 1.87), (0, Y0 + 1.0, 1.76))
def b_passenger():
    C = (0.18, 0.44, 0.92); body, car, e, m = _boxloco(C, "lgrey", "white", 3)
    coach(car, C, "white", "lgrey", 3); rwheels((Y0 + 0.3, Y0 + LE - 0.3)); coupler(YW - GAP / 2)
    S(0.09, (0, Y0 + 0.6, 1.66), (1, 1, 0.8), "gold", body)
    return tdone(body, car, e, m, YW + LW, None, (0, Y0 + 0.6, 1.76))
def b_subway():
    C = (0.8, 0.82, 0.87); LN = (0.92, 0.2, 0.24); body, car, e, m = _boxloco(C, STEEL, LN, 3, door=True, bev=0.1)
    o = B((0, Y0 - 0.01, 1.52), (0.7, 0.05, 0.14), (1.0, 0.6, 0.1), body, bevel=0.02); gm = lmat((1.0, 0.6, 0.1), 0.8); o.data.materials[0] = gm; HL.append(gm)   # destination sign
    coach(car, C, LN, STEEL, 3, bev=0.1, door=True); rwheels((Y0 + 0.3, Y0 + LE - 0.3)); coupler(YW - GAP / 2)
    for p, ya, L in ((body, Y0, LE), (car, YW, LW)): B((0, ya + L / 2, 0.5), (1.24, L - 0.06, 0.16), STEEL, p, bevel=0.04)
    return tdone(body, car, e, m, YW + LW, None, (0, Y0 + 0.5, 1.68))
def b_tram():
    R = (0.9, 0.14, 0.14); body, car, e, m = _boxloco(R, "cream", "cream", 3, bev=0.16)
    coach(car, R, "cream", "cream", 3, bev=0.16); rwheels((Y0 + 0.3, Y0 + LE - 0.3)); coupler(YW - GAP / 2)
    for p, ya, L in ((body, Y0, LE), (car, YW, LW)): B((0, ya + L / 2, 0.48), (1.24, L - 0.06, 0.2), (0.6, 0.08, 0.08), p, bevel=0.05)
    pz = 1.66; pp = E((0, Y0 + 0.75, pz), body, "Panto"); a = Vector((0, Y0 + 0.55, pz)); b = Vector((0, Y0 + 1.0, pz + 0.3)); c = Vector((0, Y0 + 0.6, pz + 0.6))
    for sx in (-1, 1):
        beam(a + Vector((sx * 0.14, 0, 0)), b + Vector((sx * 0.14, 0, 0)), 0.035, STEEL, pp, 0.0); beam(b + Vector((sx * 0.14, 0, 0)), c + Vector((sx * 0.14, 0, 0)), 0.035, STEEL, pp, 0.0)
    B(tuple(c), (0.8, 0.07, 0.04), DK, pp); B((0, Y0 + 0.75, pz + 0.02), (0.5, 0.6, 0.06), STEEL, pp)
    S(0.1, (0, Y0 + 0.25, 1.68), (1, 1, 0.8), "gold", body)                                                      # bell
    return tdone(body, car, e, m, YW + LW, None, (0, Y0 + 0.25, 1.78), (Y0 + LE - 0.3, 1.6), panto=pp)
def b_monorail():
    P = (0.58, 0.3, 0.86); PD = (0.4, 0.18, 0.66); body, car = mk()
    static(B((0, -0.2, 0.3), (0.44, 3.9, 0.5), "lgrey", None, bevel=0.06, name="Beam"))
    for y in (-1.5, 1.1): static(B((0, y, 0.06), (0.8, 0.4, 0.12), "grey", None, bevel=0.03, name="Beam"))
    unit(body, Y0, LE, P, 0.95, 1.22, 0.66, None, "white", 3, False, 0.2); e, m = cabface(body, Y0, 0.95, 1.22, 0.66)
    coach(car, P, "white", None, 3, H=0.95, z0=0.66, bev=0.2, wheels=False)
    for p, ya, L in ((body, Y0, LE), (car, YW, LW)):
        for sx in (-1, 1): B((sx * 0.45, ya + L / 2, 0.52), (0.26, L - 0.12, 0.44), PD, p, bevel=0.08)
    coupler(YW - GAP / 2, 0.8)
    return tdone(body, car, e, m, YW + LW, None, (0, Y0 + 0.5, 1.7), (Y0 + LE - 0.4, 1.64))
def b_gondola():
    Y = (1.0, 0.78, 0.08); TOP = 2.6; body = E((0, 0, TOP), name="CarBody")
    RB((0, 0, 1.0), (1.26, 1.36, 1.3), Y, body, lv=2); B((0, 0, 0.66), (1.3, 1.4, 0.14), (0.9, 0.2, 0.16), body, bevel=0.04); B((0, 0, 1.68), (1.0, 1.1, 0.1), "white", body, bevel=0.04)
    glassf(body, -0.68, 1.22, 0.98, 0.52); sidewin(body, 0.63, 0, 1.22, 0.95, 0.48); B((0, 0.68, 1.22), (0.98, 0.08, 0.52), "glass", body, bevel=0.03)
    lights(body, -0.69, 0.84, 0.4, 0.08)
    beam((0, 0, 1.7), (0, 0, TOP - 0.1), 0.1, "silver", body, 0.02); B((0, 0, TOP + 0.02), (0.26, 0.8, 0.2), DK, body, bevel=0.05)
    for y in (-0.26, 0.26):
        p = E((0, y, TOP + 0.1), body, "Wheel"); flatcaps(Cy(0.13, 0.1, (0, y, TOP + 0.1), "red", (0, R90, 0), p, 20))
        for k in range(3): a = k * TAU / 3; B((-0.06, y + 0.07 * math.cos(a), TOP + 0.1 + 0.07 * math.sin(a)), (0.02, 0.04, 0.04), "white", p, (a, 0, 0))
        WHEELS.append(p)
    static(Cy(0.035, 4.0, (0, 0, TOP - 0.035), DK, (R90, 0, 0), None, 10, name="Cable"))
    return tdone(body, None, (1.26, -0.72, 0.24, 0.13), (0.94, -0.705, 0.12), 0.7, None, (0, -0.3, 1.78), (0.2, 1.72), hang=True)
def b_toytrain():
    W1 = (0.88, 0.68, 0.42); W2 = (0.76, 0.54, 0.3); R = (0.9, 0.15, 0.12); BLU = (0.18, 0.42, 0.9); G = (0.2, 0.68, 0.3); body, car = mk()
    s = steamloco(body, W1, R, BLU, chimc=BLU, domec=G, tyre=R, hub="yellow", roofc=G, facec=W2, catch=G)
    frame(car, YW, LW, 1.0, W2); B((0, YW + LW / 2, 0.6), (1.14, LW, 0.12), W1, car, bevel=0.04)
    B((-0.25, YW + 0.3, 0.86), (0.4, 0.4, 0.4), R, car, bevel=0.05); B((0.25, YW + 0.32, 0.82), (0.36, 0.36, 0.32), "yellow", car, bevel=0.05)
    flatcaps(Cy(0.2, 0.42, (0.2, YW + 0.84, 0.87), BLU, (0, 0, 0), car, 20)); Fp([(-0.22, 0), (0.22, 0), (0, 0.38)], (-0.24, YW + 0.84, 0.66), 0.36, G, car)
    S(0.15, (-0.25, YW + 0.3, 1.2), (1, 1, 1), BLU, car)
    rwheels((YW + 0.28, YW + LW - 0.28), 0.2, tyre=R, hub="yellow"); coupler(YW - GAP / 2)
    return tdone(body, car, s["eye"], s["mouth"], YW + LW, s["chimney"], s["whistle"], (Y0 + 0.66, s["top"] + 0.12))
def b_circus():
    R = (0.9, 0.12, 0.12); Y = (1.0, 0.8, 0.1); body, car = mk()
    s = steamloco(body, R, Y, "gold", chimc=(0.2, 0.3, 0.8), roofc=R, catch=Y)
    for y in (Y0 + 0.44, Y0 + 0.8): To(0.43, 0.045, (0, y, 1.0), Y, (R90, 0, 0), body)
    frame(car, YW, LW, 1.0); B((0, YW + LW / 2, 0.64), (1.18, LW, 0.2), R, car, bevel=0.05); B((0, YW + LW / 2, 1.62), (1.24, LW + 0.06, 0.16), R, car, bevel=0.06)
    for sx in (-1, 1):
        for k in range(5): Cy(0.03, 0.86, (sx * 0.53, YW + 0.1 + k * (LW - 0.2) / 4, 1.13), "gold", (0, 0, 0), car, 8); S(0.11, (sx * 0.6, YW + 0.12 + k * (LW - 0.24) / 4, 1.55), (0.5, 1, 1), Y, car)
        for k in range(3): Fp(starpts(0.085, 0.035), (sx * 0.6, YW + 0.25 + k * (LW - 0.5) / 2, 0.64), 0.02, "gold", car, (0, 0, R90))
    for y in (YW + 0.04, YW + LW - 0.04):
        for k in range(4): Cy(0.03, 0.86, (-0.36 + k * 0.24, y, 1.13), "gold", (0, 0, 0), car, 8)
    S(0.27, (0, YW + LW / 2, 1.02), (1, 1, 1), (0.2, 0.5, 0.95), car); To(0.272, 0.03, (0, YW + LW / 2, 1.02), Y, (0, 0, 0), car)
    Fp(starpts(0.13, 0.055), (0, YW + LW / 2 - 0.26, 1.06), 0.03, "white", car)
    rwheels((YW + 0.28, YW + LW - 0.28), 0.2, tyre=(0.2, 0.3, 0.8), hub="gold"); coupler(YW - GAP / 2)
    return tdone(body, car, s["eye"], s["mouth"], YW + LW, s["chimney"], s["whistle"], (Y0 + 0.66, s["top"] + 0.12))
def b_xmastrain():
    G = (0.1, 0.55, 0.25); R = (0.88, 0.1, 0.12); body, car = mk()
    s = steamloco(body, G, R, "gold", chimc=R, roofc="white", catch=R, facec=(0.2, 0.68, 0.34))
    To(0.4, 0.075, (0, Y0 - 0.03, 1.0), (0.05, 0.38, 0.14), (R90, 0, 0), body)                                        # wreath round the face
    for k in range(10): a = k * TAU / 10 + 0.3; S(0.035, (0.4 * math.cos(a), Y0 - 0.1, 1.0 + 0.4 * math.sin(a)), (1, 1, 1), R if k % 2 else "gold", body)
    for sx in (-1, 1): S(0.1, (sx * 0.1, Y0 - 0.1, 1.42), (1.3, 0.6, 0.8), R, body, (0, rad(sx * 25), 0))
    S(0.05, (0, Y0 - 0.12, 1.42), (1, 1, 1), "gold", body)
    BC = [(1.0, 0.15, 0.1), (1.0, 0.8, 0.1), (0.2, 0.5, 1.0), (0.3, 0.9, 0.3)]
    for sx in (-1, 1):
        for k in range(5): siren(body, (sx * 0.37, Y0 + 0.22 + k * 0.17, 1.26 + 0.03 * (k % 2)), BC[(k + (sx > 0)) % 4], math.pi * (k % 2), (0.055,) * 3, True)
    for k in range(6): siren(car, (-0.58, YW + 0.1 + k * 0.19, 1.12 - 0.05 * (k % 2)), BC[k % 4], math.pi * (k % 2), (0.05,) * 3, True)
    frame(car, YW, LW, 1.0); B((0, YW + LW / 2, 0.86), (1.12, LW, 0.66), R, car, bevel=0.1); B((0, YW + LW / 2, 1.16), (1.15, LW + 0.02, 0.1), "white", car, bevel=0.04)
    for (x, y, sz, c, rc) in [(-0.22, YW + 0.32, 0.44, (0.2, 0.5, 0.95), "yellow"), (0.24, YW + 0.42, 0.36, "white", R), (0.02, YW + 0.84, 0.42, "gold", G)]:
        B((x, y, 1.2 + sz / 2), (sz, sz, sz), c, car, bevel=0.03); B((x, y, 1.2 + sz / 2), (sz * 1.03, sz * 0.2, sz * 1.03), rc, car); B((x, y, 1.2 + sz / 2), (sz * 0.2, sz * 1.03, sz * 1.03), rc, car)
        S(sz * 0.16, (x, y, 1.22 + sz), (1.5, 1.5, 0.7), rc, car)
    rwheels((YW + 0.28, YW + LW - 0.28), 0.2, hub="gold"); coupler(YW - GAP / 2)
    return tdone(body, car, s["eye"], s["mouth"], YW + LW, s["chimney"], s["whistle"], (Y0 + 0.66, s["top"] + 0.12))
def b_minecart():
    O = (1.0, 0.55, 0.08); y0 = -1.5; L = 1.25; yw = y0 + L + GAP; body, car = mk(y0 + L / 2, yw + 0.55)
    frame(body, y0 + 0.05, L - 0.1, 1.0); unit(body, y0, L, O, 0.86, 1.16, 0.5, DK, DK, 1, False, 0.14); e, m = cabface(body, y0, 0.86, 1.16, 0.5, 0.12, lamps=False)
    lamp1(body, (0, y0 + 0.08, 1.56), 0.15); B((0, y0 - 0.03, 0.44), (1.2, 0.12, 0.2), STEEL, body, bevel=0.04)
    frame(car, yw, 1.1, 0.9)
    bk = (0.36, 0.37, 0.42)
    for sx in (-1, 1): B((sx * 0.5, yw + 0.55, 0.88), (0.1, 1.06, 0.62), bk, car, bevel=0.03, rot=(0, rad(sx * 10), 0))
    for sy in (-1, 1): B((0, yw + 0.55 + sy * 0.5, 0.88), (1.0, 0.1, 0.62), bk, car, bevel=0.03, rot=(rad(-sy * 8), 0, 0))
    B((0, yw + 0.55, 0.62), (0.9, 1.0, 0.1), bk, car);
    for sx in (-1, 1): B((sx * 0.56, yw + 0.55, 1.19), (0.12, 1.2, 0.08), (0.5, 0.52, 0.58), car, bevel=0.02)
    rr = random.Random(9); GC = [(0.2, 0.8, 0.95), (0.95, 0.25, 0.5), (0.5, 0.9, 0.35), (0.7, 0.4, 0.95), (1.0, 0.8, 0.15)]
    for k in range(11):
        x = rr.uniform(-0.3, 0.3); y = yw + 0.2 + rr.uniform(0, 0.7); z = 1.14 + 0.2 * (1 - abs(x) / 0.3) * rr.uniform(0.4, 1); r = rr.uniform(0.11, 0.17); c = GC[k % 5]
        a = Co(r, r * 1.1, (x, y, z + r * 0.5), c, (rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), rr.uniform(0, 3)), car, 0.0, 6); b = Co(r, r * 0.7, (x, y, z - r * 0.4), c, (math.pi, 0, 0), car, 0.0, 6)
        gm = lmat(c, 0.35, 0.2); SIREN.append((gm, math.pi * (k % 2), tuple(c)))
        for o in (a, b): o.data.materials[0] = gm; [setattr(p, "use_smooth", False) for p in o.data.polygons]
    rwheels((y0 + 0.3, y0 + L - 0.3, yw + 0.26, yw + 0.84)); coupler(yw - GAP / 2)
    return tdone(body, car, e, m, yw + 1.1, None, (0, y0 + 0.7, 1.5), (y0 + L - 0.3, 1.42))
def b_handcar():
    Y = (1.0, 0.78, 0.08); R = (0.88, 0.14, 0.12); body = E((0, 0, 0.3), name="CarBody")
    B((0, 0, 0.44), (1.0, 2.2, 0.16), DK, body, bevel=0.04); B((0, 0, 0.56), (1.28, 2.36, 0.14), WOODC, body, bevel=0.04)
    for k in range(5): B((0, -0.9 + k * 0.45, 0.635), (1.2, 0.03, 0.01), (0.45, 0.28, 0.13), body)
    B((0, 0.1, 1.0), (0.36, 0.36, 0.76), R, body, bevel=0.07)
    lv = E((0, 0.1, 1.42), body, "Lever"); B((0, 0.1, 1.42), (0.11, 1.9, 0.1), DK, lv, bevel=0.03); S(0.1, (0, 0.1, 1.42), (1.6, 1, 1), "gold", lv)
    for sy in (-1, 1): Cy(0.04, 0.74, (0, 0.1 + sy * 0.93, 1.42), Y, (0, R90, 0), lv, 10)
    lv.rotation_euler = (rad(-10), 0, 0)
    B((0, -1.02, 1.0), (1.02, 0.16, 0.74), Y, body, bevel=0.1); B((0, -1.19, 0.5), (1.28, 0.1, 0.26), R, body, bevel=0.04)       # face board + bumper
    lamp1(body, (0, -1.06, 1.45), 0.1)
    B((0.28, 0.85, 0.82), (0.46, 0.46, 0.38), (0.8, 0.6, 0.34), body, bevel=0.03); B((-0.28, 0.9, 0.74), (0.4, 0.3, 0.22), (0.2, 0.45, 0.85), body, bevel=0.04)
    rwheels((-0.72, 0.72), 0.26, 0.52, "gold", R)
    return tdone(body, None, (1.1, -1.1, 0.23, 0.13), (0.86, -1.105, 0.11), 1.2, None, (0, -1.02, 1.5), (0.6, 1.1), lever=lv)
def b_snowplow():
    C = (0.2, 0.5, 0.95); O = (1.0, 0.55, 0.05); y0 = -1.55; L = 1.5; yw = y0 + L + GAP; body, car = mk(y0 + L / 2, yw + LW / 2)
    frame(body, y0 + 0.05, L - 0.1, 1.0); unit(body, y0, L, C, 1.12, 1.22, 0.56, "white", "white", 2); e, m = cabface(body, y0, 1.12, 1.22, 0.56, lamps=False)
    for sx in (-1, 1):
        B((sx * 0.355, y0 - 0.33, 0.47), (0.94, 0.09, 0.84), O, body, bevel=0.03, rot=(0, 0, rad(sx * 38))); B((sx * 0.355, y0 - 0.36, 0.86), (0.96, 0.14, 0.08), "yellow", body, bevel=0.02, rot=(0, 0, rad(sx * 38)))
        lamp1(body, (sx * 0.4, y0 - 0.0, 1.76), 0.08)
    Cy(0.07, 0.88, (0, y0 - 0.62, 0.47), "yellow", (0, 0, 0), body, 12)
    for k in range(4): S(0.16 + 0.03 * (k % 2), (-0.5 + k * 0.33, y0 - 0.52 + 0.2 * abs(k - 1.5), 0.1), (1.2, 1, 0.6), "white", body, name="Snow")
    frame(car, yw + 0.05, LW - 0.1, 1.0); B((0, yw + LW / 2, 0.88), (1.14, LW, 0.7), C, car, bevel=0.1); B((0, yw + LW / 2, 0.82), (1.17, LW - 0.2, 0.1), "white", car)
    S(0.5, (0, yw + LW / 2, 1.2), (0.95, 1.05, 0.5), "white", car, name="Snow"); S(0.26, (0.1, yw + LW / 2 - 0.2, 1.42), (1, 1, 0.7), "white", car, name="Snow")
    rwheels((y0 + 0.3, y0 + L - 0.3, yw + 0.28, yw + LW - 0.28)); coupler(yw - GAP / 2)
    S(0.09, (0, y0 + 0.9, 1.74), (1, 1, 0.8), "gold", body)
    return tdone(body, car, e, m, yw + LW, None, (0, y0 + 0.9, 1.84), (y0 + L - 0.35, 1.72))
TRAIN_NAMES = ["steam", "bullet", "diesel", "freight", "passenger", "subway", "tram", "monorail", "gondola", "maglev", "toytrain", "circus", "xmastrain", "minecart", "handcar", "snowplow"]

# ------------------------------------------------------------------ train actions (helpers from actions.py: crv, _rot, _root, set_eyes; SNAP_REST from tail2.py)
def _bob(o, f, dz=0.0, pitch=0.0, roll=0.0, s=(1, 1, 1)):
    if o is None: return
    l0, r0, s0 = SNAP_REST[o.name]
    o.location = (l0[0], l0[1], l0[2] + dz); o.rotation_euler = (r0[0] + pitch, r0[1] + roll, r0[2]); o.scale = (s0[0] * s[0], s0[1] * s[1], s0[2] * s[2])
    kf(o, "location", f); kf(o, "rotation_euler", f); kf(o, "scale", f)
def _spin(o, f, turns, axis=0):
    v = list(SNAP_REST[o.name][1]); v[axis] += TAU * turns * (f - 1) / N; o.rotation_euler = v; kf(o, "rotation_euler", f)
def _sc(o, f, s): o.scale = (s, s, s); kf(o, "scale", f)
def _roll(h, f, turns):
    for w in h["wheels"]: _spin(w, f, turns)
    th = TAU * turns * (f - 1) / N
    for rod, rc in h["rods"]:
        l0 = SNAP_REST[rod.name][0]; rod.location = (l0[0], l0[1] + rc * math.sin(th), l0[2] + rc * (1 - math.cos(th))); kf(rod, "location", f)
def _smoke(h, f, t, cyc, k=1.0, back=0.0):
    """puffs from the chimney (back > 0: they trail behind); trains without a chimney only raise dust at the rear when they run"""
    ch = h["chimney"]
    for i, o in enumerate(h["smoke"]):
        if k <= 0 or (not ch and back <= 0) or h.get("hang") or h.get("hover"): _sc(o, f, 0.001); continue
        u = (t * cyc + i / 3.0) % 1.0; s = k * (0.4 + 0.9 * u) * (1.0 if u < 0.7 else (1 - u) / 0.3)
        if ch: o.location = (ch[0] + 0.05 * math.sin(i * 2 + u * 5), ch[1] + back * u, ch[2] + 0.08 + (0.75 - 0.3 * min(back, 1.0)) * u)
        else: o.location = ((i - 1) * 0.22, h["back"] + 0.1 + 0.6 * u, 0.26 + 0.25 * u * u)
        kf(o, "location", f); _sc(o, f, max(s, 0.001))
def _glow(h, f, e):
    for m in h["glow"]: _mset(m, None, e, f)
def t_drive(h):
    for f in range(1, N + 2):
        t = (f - 1) / N; w = TAU * 2 * t; _root(f); _roll(h, f, 2); _smoke(h, f, t, 2, 0.8)
        if h.get("hang"): _bob(h["body"], f, pitch=rad(4) * math.sin(TAU * t), roll=rad(1.5) * math.sin(w))
        elif h.get("hover"): _bob(h["body"], f, dz=0.03 * math.sin(TAU * t)); _bob(h["car"], f, dz=0.03 * math.sin(TAU * t - 0.8)); _glow(h, f, 2.6 + 1.0 * math.sin(w))
        else: _bob(h["body"], f, dz=0.04 * (1 - math.cos(w)) / 2, pitch=rad(1.6) * math.sin(w + 1.0)); _bob(h["car"], f, dz=0.04 * (1 - math.cos(w - 1.2)) / 2, pitch=rad(-1.6) * math.sin(w))
        if "lever" in h: _rot(h["lever"], f, dx=rad(10) + rad(16) * math.sin(w))
        if "panto" in h: h["panto"].scale = (1, 1, 1 + 0.07 * math.sin(w)); kf(h["panto"], "scale", f)
def t_toot(h):        # two happy jumps, a puff of white steam from the whistle on each, lights flash
    Z = [(1, 0), (3, 0), (6, 1), (9, 0), (11, 0), (14, 1), (17, 0), (25, 0)]
    Q = [(1, 0), (3, -1), (6, 0.7), (9, -1), (11, -0.8), (14, 0.7), (17, -1), (20, 0.2), (25, 0)]
    wx, wy, wz = h["whistle"]
    for f in range(1, N + 2):
        t = (f - 1) / N; q = crv(f, Q); z = crv(f, Z); _roll(h, f, 0); _smoke(h, f, t, 1, 0.0)
        if h.get("hang"): _root(f); _bob(h["body"], f, pitch=rad(11) * math.sin(TAU * 2 * t) * crv(f, [(1, 0), (4, 1), (18, 1), (25, 0)]), s=(1 - 0.03 * q, 1 - 0.03 * q, 1 + 0.05 * q))
        else: _root(f, (0, 0, 0.32 * z), (0, 0, 0), (1 - 0.06 * q, 1 - 0.06 * q, 1 + 0.11 * q)); _bob(h["body"], f); _bob(h["car"], f, dz=0.06 * crv(f - 1.5, Z))
        fl = (1 - math.cos(TAU * 4 * t)) / 2
        for m in HL: _mset(m, None, 0.4 + 4.5 * fl, f)
        for m, ph, c in SIREN: _mset(m, None, 0.3 + 4.0 * max(0.0, math.sin(TAU * 4 * t + ph)), f)
        _glow(h, f, 2.6 + 2.0 * fl)
        for i, o in enumerate(h["steam"]):
            f0 = (3, 11, 12.5)[i]; u = (f - f0) / 8.0
            if 0 <= u <= 1:
                s = (0.5 + 1.5 * u) * (1.0 if u < 0.6 else (1 - u) / 0.4); dx = (-0.22, 0.22, 0.0)[i] * u
                o.location = (wx + dx, wy + 0.1 * u, wz + 0.32 * z + 0.1 + 0.75 * u); kf(o, "location", f); _sc(o, f, max(s, 0.001))
            else: _sc(o, f, 0.001)
        if "lever" in h: _rot(h["lever"], f, dx=rad(10) + rad(20) * math.sin(TAU * 2 * t))
        if "panto" in h: h["panto"].scale = (1, 1, 1 + 0.2 * z); kf(h["panto"], "scale", f)
def t_eat(h):         # the water tower pops up beside the train and fills it; the train sways happily
    ENV = [(1, 0), (5, 1), (20, 1), (25, 0)]; FU = [(1, 0.001), (4, 1.1), (6, 1.0), (20, 1.0), (23, 0.001), (25, 0.001)]
    for f in range(1, N + 2):
        t = (f - 1) / N; e = crv(f, ENV); w = TAU * 2 * t; _root(f); _roll(h, f, 0); _smoke(h, f, t, 1, 0.0)
        sq = (1 + 0.02 * e * math.sin(2 * w),) * 2 + (1 - 0.025 * e * math.sin(2 * w),)
        if h.get("hang"): _bob(h["body"], f, pitch=rad(3) * e * math.sin(w), s=sq)
        else: _bob(h["body"], f, dz=0.02 * e, roll=rad(3.5) * e * math.sin(w), s=sq); _bob(h["car"], f, dz=0.02 * e, roll=rad(3.5) * e * math.sin(w - 0.9))
        _sc(h["tower"], f, crv(f, FU)); _glow(h, f, 2.6)
        if "lever" in h: _rot(h["lever"], f, dx=rad(10) * (1 - e))
def t_sleep(h):       # parked: eyes closed, lights out, slow breathing
    set_eyes(False)
    for m in HL: _mset(m, (0.3, 0.31, 0.36), 0.0)
    for m, ph, c in SIREN: _mset(m, tuple(v * 0.5 for v in c), 0.0)
    for m in h["glow"]: _mset(m, (0.2, 0.3, 0.42), 0.0)
    for f in range(1, N + 2):
        t = (f - 1) / N; b = (1 - math.cos(TAU * t)) / 2; _root(f); _roll(h, f, 0); _smoke(h, f, t, 1, 0.0)
        s = (1 + 0.015 * b, 1 + 0.015 * b, 1 + 0.03 * b); d = -0.09 if h.get("hover") else -0.04
        if h.get("hang"): _bob(h["body"], f, pitch=rad(1.2) * math.sin(TAU * t), s=s)
        else: _bob(h["body"], f, dz=d + 0.03 * b, s=s); _bob(h["car"], f, dz=d + 0.03 * (1 - math.cos(TAU * t - 0.9)) / 2)
        if "lever" in h: _rot(h["lever"], f, dx=rad(10))
        if "panto" in h: h["panto"].scale = (1, 1, 0.45); kf(h["panto"], "scale", f)
def t_run(h):         # full speed: leaning forward, wheels a blur, smoke streaming back (gondola: gliding along its cable, swinging)
    for f in range(1, N + 2):
        t = (f - 1) / N; w = TAU * 3 * t; _root(f); _roll(h, f, 3); _smoke(h, f, t, 3, 1.25, 1.1)
        if h.get("hang"): _bob(h["body"], f, pitch=rad(9) + rad(6) * math.sin(TAU * 2 * t), roll=rad(2.5) * math.sin(TAU * 2 * t + 1))
        elif h.get("hover"):
            _bob(h["body"], f, dz=0.05 + 0.03 * math.sin(w), pitch=rad(3.5)); _bob(h["car"], f, dz=0.05 + 0.03 * math.sin(w - 1.0), pitch=rad(1.5)); _glow(h, f, 4.0 + 1.5 * math.sin(2 * w))
        else:
            _bob(h["body"], f, dz=0.05 + 0.025 * math.sin(2 * w), pitch=rad(5.5) + rad(1.2) * math.sin(w + 0.7)); _bob(h["car"], f, dz=0.03 + 0.025 * math.sin(2 * w - 1.3), pitch=rad(2.5) + rad(1.2) * math.sin(w))
        if "lever" in h: _rot(h["lever"], f, dx=rad(10) + rad(24) * math.sin(w))
        if "panto" in h: h["panto"].scale = (1, 1, 1 + 0.1 * math.sin(2 * w)); kf(h["panto"], "scale", f)
TRAIN_ACTS = dict(drive=t_drive, toot=t_toot, eat=t_eat, sleep=t_sleep, run=t_run)

# ------------------------------------------------------------------ the tunnel (the trains' "egg"): tunnel_s0..s3 + tunnel_hatch
def b_tunnel():
    ROCK = (0.62, 0.62, 0.67); ROCK2 = (0.74, 0.74, 0.79); ROCKD = (0.47, 0.48, 0.54); GR = (0.36, 0.68, 0.3); F = -0.55
    S(1.3, (0, 0.75, 0.3), (1.12, 0.95, 1.2), GR, name="Hill"); S(0.7, (-1.15, 0.5, 0.15), (1.1, 1.1, 0.9), (0.3, 0.6, 0.27), name="Hill"); S(0.6, (1.25, 0.6, 0.1), (1.1, 1.1, 0.9), (0.32, 0.63, 0.28), name="Hill")
    B((0, F + 0.35, 1.12), (2.25, 0.7, 2.24), ROCK, bevel=0.16, name="Wall")
    HW, SH = 0.62, 0.72; arch = [(-HW, 0), (HW, 0)] + [(HW * math.cos(math.pi * k / 16), SH + HW * math.sin(math.pi * k / 16)) for k in range(17)]
    inside = Fp(arch, (0, F - 0.005, 0.0), 0.04, (0.025, 0.025, 0.045), name="Inside")
    for k in range(9):                                                   # arch stones + jambs
        a = math.pi * k / 8; B((0.79 * math.cos(a), F - 0.03, SH + 0.79 * math.sin(a)), (0.3, 0.16, 0.3), ROCK2 if k % 2 == 0 else ROCKD, None, (0, R90 - a, 0), bevel=0.05, name="Stone")
    for sx in (-1, 1):
        for k in range(2): B((sx * 0.79, F - 0.03, 0.18 + k * 0.36), (0.3, 0.16, 0.34), ROCKD if k % 2 == 0 else ROCK2, None, bevel=0.05, name="Stone")
    rr = random.Random(2)
    for k in range(7): S(rr.uniform(0.07, 0.12), (rr.uniform(-1.0, 1.0), F - 0.005, rr.choice([1.75, 1.95, 2.1]) + rr.uniform(-0.05, 0.05)), (1.3, 0.3, 0.9), ROCKD, name="Pebble")
    flatcaps(Cy(0.27, 0.07, (0, F - 0.05, 1.93), (0.2, 0.42, 0.75), (R90, 0, 0), None, 24, name="Sign")); To(0.27, 0.03, (0, F - 0.07, 1.93), "white", (R90, 0, 0), name="Sign")
    cu = bpy.data.curves.new("Q", 'FONT'); cu.body = "?"; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = 0.52; cu.extrude = 0.02; cu.bevel_depth = 0.008
    q = bpy.data.objects.new("QMark", cu); scene.collection.objects.link(q); q.location = (0, F - 0.1, 1.94); q.rotation_euler = (R90, 0, 0)
    q.data.materials.append(mat((1.0, 0.82, 0.12), 0.4, 0.4)); par(q, ROOT)
    for sx in (-1, 1): B((sx * 0.3, F - 0.65, 0.07), (0.07, 1.3, 0.08), "silver", bevel=0.02, name="Rail")
    for k in range(4): B((0, F - 0.2 - k * 0.32, 0.03), (0.92, 0.15, 0.06), WOODC, bevel=0.015, name="Sleeper")
    for (x, s_) in ((-1.25, 0.3), (1.3, 0.26), (-1.55, 0.2)): S(s_, (x, F - 0.15, s_ * 0.6), (1.1, 0.9, 0.8), (0.3, 0.62, 0.27), name="Bush")
    for k in range(5): Co(0.05, 0.3, (-0.9 + k * 0.45, F + 0.3 + 0.1 * (k % 2), 2.36), GR, (rad(8 * (k - 2)), rad(10 * (k % 2)), 0), None, 0.0, 6, name="Grass")
    def em(o, c, e): m = mat(c, 0.4, e).copy(); o.data.materials[0] = m; return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    g1 = flatcaps(Cy(0.12, 0.02, (0, F - 0.03, 0.62), "yellow", (R90, 0, 0), None, 20, name="Glow1")); em(g1, (1.0, 0.85, 0.3), 2.5)                # s1: a little light deep inside
    g2 = [flatcaps(Cy(0.36, 0.02, (0, F - 0.03, 0.64), "yellow", (R90, 0, 0), None, 28, name="Glow2")), flatcaps(Cy(0.2, 0.02, (0, F - 0.045, 0.64), "white", (R90, 0, 0), None, 24, name="Glow2")),
          To(0.2, 0.035, (0, F - 0.05, 0.64), (0.5, 0.33, 0.06), (R90, 0, 0), name="Glow2")]                                                     # s2: bigger glow + the outline of a head lamp
    em(g2[0], (1.0, 0.72, 0.2), 1.3); em(g2[1], (1.0, 0.98, 0.8), 4.0)
    g3 = Fp(arch, (0, F - 0.03, 0.0), 0.02, (1.0, 0.95, 0.6), name="Glow3"); ginp = em(g3, (1.0, 0.92, 0.55), 2.4)                                # s3: light pours out
    rays = []
    for k in range(7):
        a = rad(-78 + k * 26); o = Co(0.012, 0.55, (0.98 * math.sin(a), F - 0.5, 0.72 + 0.98 * math.cos(a)), (1.0, 0.9, 0.4), (0, a, 0), None, 0.05, 8, name="Ray")
        o.data.materials[0] = mat((1.0, 0.85, 0.3), 0.4, 1.4); rays.append(o)
    wisps = [S(r, (x, F - 0.25 - 0.12 * i, z), (1, 0.8, 0.85), (1, 1, 1), name="Wisp") for i, (x, z, r) in enumerate([(-0.3, 0.2, 0.2), (0.25, 0.3, 0.16), (0.5, 1.25, 0.2), (0.72, 1.5, 0.14)])]
    puffs = []
    for k in range(11):
        a = rad(-80 + 160 * k / 10); o = S(rr.uniform(0.22, 0.34), (0.3 * math.sin(a), F - 0.2, 0.6), (1, 1, 0.9), (1, 1, 1), name="Puff"); puffs.append((o, a, rr.uniform(0.8, 1.25)))
    stars = []
    for k in range(9):
        a = rad(-90 + 180 * k / 8); st = Fp(starpts(0.26, 0.11), (0, F - 0.3, 0.7), 0.05, "gold", None, None, name="Star"); st.data.materials[0] = mat("gold", 0.3, 2.5); stars.append((st, a))
    def show(ob, on): ob.hide_render = not on; ob.hide_viewport = not on
    def state(k, tilt=True):
        show(g1, k == 1)
        for o in g2: show(o, k == 2)
        show(g3, k >= 3); ginp.default_value = 2.4
        for o in rays + wisps: show(o, k >= 3)
        for o, a, s in puffs: show(o, False)
        for st, a in stars: show(st, False)
        ROOT.rotation_euler = (0, rad(4) if (k == 3 and tilt) else 0, 0); ROOT.scale = (1.04, 1.04, 0.96) if (k == 3 and tilt) else (1, 1, 1)
    globals()['EXTRA_STILLS'] = [(f"{PREFIX}_s{k}", (lambda k=k: state(k))) for k in range(4)]
    state(0)
    return dict(state=state, show=show, puffs=puffs, stars=stars, rays=rays, wisps=wisps, ginp=ginp, F=F)
def tunnel_hatch(h):
    show = h["show"]; F = h["F"]
    def vis(ob, on, f): show(ob, on); ob.keyframe_insert("hide_render", frame=f); ob.keyframe_insert("hide_viewport", frame=f)
    h["state"](3, tilt=False)
    keys(ROOT, "rotation_euler", [(1, (0, 0, 0)), (2, (0, rad(5), 0)), (3, (0, rad(-5), 0)), (4, (0, rad(6), 0)), (5, (0, rad(-6), 0)), (6, (0, rad(4), 0)), (7, (0, 0, 0)), (25, (0, 0, 0))])
    keys(ROOT, "scale", [(1, (1, 1, 1)), (6, (1.05, 1.05, 0.93)), (7, (1.08, 1.08, 0.88)), (9, (0.93, 0.93, 1.12)), (12, (1.04, 1.04, 0.97)), (15, (1, 1, 1)), (25, (1, 1, 1))])
    keys(ROOT, "location", [(1, (0, 0, 0)), (7, (0, 0, 0)), (10, (0, 0, 0.2)), (13, (0, 0, 0)), (25, (0, 0, 0))])
    for f, v in [(1, 2.4), (7, 2.8), (9, 4.0), (14, 1.6), (25, 0.5)]: h["ginp"].default_value = v; h["ginp"].keyframe_insert("default_value", frame=f)
    for o in h["rays"]: vis(o, True, 1); vis(o, False, 8); vis(o, True, 9); vis(o, False, 15)
    for o in h["wisps"]: vis(o, True, 1); vis(o, False, 8)
    for o, a, s in h["puffs"]:
        vis(o, False, 1); vis(o, True, 8); vis(o, False, 23)
        p0 = Vector((0.3 * math.sin(a), F - 0.2, 0.6)); d = Vector((math.sin(a) * 0.95, -0.75, 0.2 + math.cos(a) * 0.6)) * s
        o.location = p0; kf(o, "location", 8); o.location = p0 + d * 0.8; kf(o, "location", 13); o.location = p0 + d * 1.15 + Vector((0, 0, 0.25)); kf(o, "location", 22)
        keys(o, "scale", [(8, (0.3, 0.3, 0.3)), (12, (1.3, 1.3, 1.15)), (17, (1.55, 1.55, 1.35)), (22, (0.05, 0.05, 0.05))])
    for st, a in h["stars"]:
        vis(st, False, 1); vis(st, True, 9); vis(st, False, 21)
        st.location = (0, F - 0.3, 0.7); kf(st, "location", 9); st.location = (math.sin(a) * 1.15, F - 0.8, 0.85 + math.cos(a) * 1.05); kf(st, "location", 20)
        st.scale = (0.3, 0.3, 0.3); kf(st, "scale", 9); st.scale = (1.4, 1.4, 1.4); kf(st, "scale", 14); st.scale = (0.2, 0.2, 0.2); kf(st, "scale", 20)
        st.rotation_euler = (0, 0, 0); kf(st, "rotation_euler", 9); st.rotation_euler = (0, rad(200), 0); kf(st, "rotation_euler", 20)
ACTS["hatch"] = tunnel_hatch
ACTS["dino"] = lambda h: None          # render_char.py builds with group "dino"; the real actions come from TRAIN_ACTS
BUILD = {k: globals()["b_" + k] for k in TRAIN_NAMES + ["tunnel"]}
