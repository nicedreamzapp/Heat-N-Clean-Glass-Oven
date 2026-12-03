"""Tray OPTIONS for Matt to pick from (2026-12-03). Concept only: does NOT touch part 14, FAB_PACKAGE or PRINT_SET.

Matt 12/3: "if we use our own controller it will not be mounted on the tray so i think having the tray small would be
ideal or even round and having silicone on the bottom ridge of tray would be ideal   need to see it to know what i want"

All three are 1.5 mm 304 stainless (spun / pressed shell, not the 3 mm laser-cut + welded tray 14).
Deck top stays at z -71.0 so the 38.1 mm ceramic feet, M5 x 50 leg screws and the 3 leg holes (Ø5.5 on Ø108 at
5.5 / 125.5 / 245.5 deg) are unchanged.  Cable exit: Ø16 hole in the deck centre for a silicone grommet (the 2 MG leads
at r40 143 / 182.5 and the TC at r40 314.6 all drop 40 mm to it, equal runs), then under the deck and out a 20 x 10 mm
notch in the bottom ridge at 270 deg (back).  Silicone: high-temp silicone U-channel edge trim pushed onto the ridge edge.

  A  round Ø170, turned-down skirt 15 mm, silicone trim on the skirt edge
  B  rounded square 170 x 170 (R35 corners), same skirt + trim
  D  rounded rectangle 270 x 170 (R35), oven 85 from the +x end, 100 mm shelf to -x (Matt's pick 12/3)
  C  round Ø200 pan, 10 mm raised drip lip, welded Ø180 foot ring underneath with the trim on its edge

Out: Tray_Options_2026-12-03/<opt>_tray.step / .stl, <opt>_silicone.stl, grommet.stl, + GLBs for the render.
Run: .venv-cad/bin/python Scripts/build_tray_options_2026-12-03.py
"""
import math, os
from build123d import (Box, Cylinder, Pos, Rot, RectangleRounded, Circle, extrude, export_step, export_stl, Plane,
                       Location)
import trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Tray_Options_2026-12-03")
os.makedirs(OUT, exist_ok=True)

T = 1.5                       # sheet
DECK_TOP = -71.0              # = tray 14 top today (feet 38.1 from here to the 04 underside -32.9)
DECK_BOT = DECK_TOP - T
EDGE_Z = -86.0                # steel bottom edge of the skirt / foot ring
TRIM_W, TRIM_UP, TRIM_DN = 5.0, 3.0, 4.0     # U-trim: 5 wide, grips 3 up the edge, 4 below it -> stands on z -90
FLOOR = EDGE_Z - TRIM_DN
LEG_R, LEG_A, LEG_D = 54.0, (5.5, 125.5, 245.5), 5.5
GROM_D = 16.0
NOTCH_A, NOTCH_W, NOTCH_H = 270.0, 20.0, 10.0


def zslab(sk, z0, z1):
    return Pos(0, 0, z0) * extrude(sk, z1 - z0)


def holes(part):
    for a in LEG_A:
        x, y = LEG_R * math.cos(math.radians(a)), LEG_R * math.sin(math.radians(a))
        part -= Pos(x, y, DECK_TOP - T / 2) * Cylinder(LEG_D / 2, 10)
    part -= Pos(0, 0, DECK_TOP - T / 2) * Cylinder(GROM_D / 2, 10)
    return part


def notch(part, r):
    # 20 wide x 10 tall slot up from the bottom edge, rounded top, radial at NOTCH_A
    a = math.radians(NOTCH_A)
    zc = EDGE_Z + NOTCH_H - NOTCH_W / 2                         # arch centre (top of the arch = EDGE_Z + NOTCH_H)
    cut = Pos(0, 0, (zc + EDGE_Z - 10) / 2) * Box(NOTCH_W, 40, zc - (EDGE_Z - 10))
    cut += Pos(0, 0, zc) * Rot(90, 0, 0) * Cylinder(NOTCH_W / 2, 40)
    cut = Rot(0, 0, NOTCH_A - 90) * Pos(0, r, 0) * cut         # local +y -> NOTCH_A
    return part - cut, cut


def round_shell(r_out, skirt_r=None, lip_h=0.0):
    deck = zslab(Circle(r_out), DECK_BOT, DECK_TOP)
    part = deck
    if lip_h:
        part += zslab(Circle(r_out) - Circle(r_out - T), DECK_TOP, DECK_TOP + lip_h)
    sr = skirt_r or r_out
    part += zslab(Circle(sr) - Circle(sr - T), EDGE_Z, DECK_BOT)
    part = holes(part)
    part, cut = notch(part, sr)
    wall_c = sr - T / 2
    sil = zslab(Circle(wall_c + TRIM_W / 2) - Circle(wall_c - TRIM_W / 2), FLOOR, EDGE_Z + TRIM_UP) - cut
    return part, sil


def rect_shell(lx, ly, rc, cx=0.0):
    # rounded rectangle lx (along x) by ly, centred at x = cx (the oven axis stays at the origin)
    P = Pos(cx, 0, 0)
    deck = zslab(P * RectangleRounded(lx, ly, rc), DECK_BOT, DECK_TOP)
    wall = zslab(P * (RectangleRounded(lx, ly, rc) - RectangleRounded(lx - 2 * T, ly - 2 * T, rc - T)), EDGE_Z, DECK_BOT)
    part = holes(deck + wall)
    part, cut = notch(part, ly / 2)
    o, i = TRIM_W / 2 - T / 2, TRIM_W / 2 + T / 2       # trim centred on the wall
    sil = zslab(P * (RectangleRounded(lx + 2 * o, ly + 2 * o, rc + o) - RectangleRounded(lx - 2 * i, ly - 2 * i, rc - i)),
                FLOOR, EDGE_Z + TRIM_UP) - cut
    return part, sil


def pressed_tray(lx, ly, rc, cx, t, lip_h, inset, bead=2.4):
    """D2 (Matt 12/3: "it needs to have a lip so that it has a ridge like the under neath also it needs to be way thinner
    metal"): t-thick pressed tray, lip turned UP lip_h at the outline with a rolled bead on top (rolled outward),
    skirt turned DOWN to EDGE_Z set in `inset` from the outline (so a flange shows the sheet), U-trim on the skirt edge."""
    from build123d import fillet, Axis
    P = Pos(cx, 0, 0)
    RR = lambda dx, r: P * RectangleRounded(lx + 2 * dx, ly + 2 * dx, r + dx)
    deck_bot = DECK_TOP - t
    deck = zslab(RR(0, rc), deck_bot, DECK_TOP)
    lip = zslab(RR(0, rc) - RR(-t, rc), DECK_TOP, DECK_TOP + lip_h - bead / 2)
    bd = zslab(RR(bead - t, rc) - RR(-t, rc), DECK_TOP + lip_h - bead, DECK_TOP + lip_h)
    try:
        bd = fillet(bd.edges().filter_by(Axis.Z, reverse=True), bead / 2 - 0.05)
    except Exception as e:
        print("bead fillet skipped:", e)
    sk = zslab(RR(-inset, rc - inset) - RR(-inset - t, rc - inset), EDGE_Z, deck_bot)
    part = deck + lip + bd + sk
    for a in LEG_A:
        x, y = LEG_R * math.cos(math.radians(a)), LEG_R * math.sin(math.radians(a))
        part -= Pos(x, y, DECK_TOP - 1) * Cylinder(LEG_D / 2, 10)
    part -= Pos(0, 0, DECK_TOP - 1) * Cylinder(GROM_D / 2, 10)
    part, cut = notch(part, ly / 2 - inset)
    o, i = TRIM_W / 2 - t / 2 - inset, TRIM_W / 2 + t / 2 + inset
    sil = zslab(RR(o, rc - inset) - RR(-i, rc - inset), FLOOR, EDGE_Z + TRIM_UP) - cut
    # leg hardware at true size for the thin deck: M5 x 50 SHCS on the 04 floor, M5 x 25 x 1.5 A2 penny (repair)
    # washer under the deck (spreads the clamp over Ø25 on 0.8 sheet), M5 nut
    from build123d import Compound
    hw = []
    for a in LEG_A:
        x, y = LEG_R * math.cos(math.radians(a)), LEG_R * math.sin(math.radians(a))
        hw += [Pos(x, y, -31.7 + 2.5) * Cylinder(4.25, 5.0), Pos(x, y, -31.7 - 25) * Cylinder(2.5, 50),
               Pos(x, y, deck_bot - 0.75) * (Cylinder(12.5, 1.5) - Cylinder(2.7, 1.5))]
        from build123d import RegularPolygon
        hw.append(Pos(x, y, deck_bot - 1.5 - 4.7) * extrude(RegularPolygon(8.0 / math.sqrt(3), 6), 4.7))
    hw = Compound(children=hw)
    print(f"D2 nut bottom z {deck_bot - 1.5 - 4.7:.1f}, screw tip -81.7, table {FLOOR}: tip clear {-81.7 - FLOOR:.1f}")
    return part, sil, hw


def square_shell(side, rc):
    return rect_shell(side, side, rc)


def grommet():
    # silicone panel grommet in the Ø16 hole: Ø22 flanges top + bottom, Ø9 bore
    g = Pos(0, 0, DECK_TOP + 1.0) * Cylinder(11, 2.0) + Pos(0, 0, DECK_BOT - 1.0) * Cylinder(11, 2.0)
    g += Pos(0, 0, DECK_TOP - T / 2) * Cylinder(GROM_D / 2, T)
    return g - Pos(0, 0, DECK_TOP - T / 2) * Cylinder(4.5, 20)


def save(shape, name, step=True):
    stl = os.path.join(OUT, name + ".stl")
    export_stl(shape, stl, tolerance=0.02, angular_tolerance=0.1)
    if step:
        export_step(shape, os.path.join(OUT, name + ".step"))
    trimesh.load(stl).export(os.path.join(OUT, name + ".glb"))
    bb = shape.bounding_box()
    print(f"{name:14s} {bb.size.X:7.1f} x {bb.size.Y:7.1f} x {bb.size.Z:5.1f}  z {bb.min.Z:6.1f}..{bb.max.Z:6.1f}"
          f"  vol {shape.volume/1000:6.1f} cm3  steel kg {shape.volume*7.93e-6:5.2f}" if step else
          f"{name:14s} {bb.size.X:7.1f} x {bb.size.Y:7.1f} x {bb.size.Z:5.1f}")


opts = {
    "A": round_shell(85.0),
    "B": square_shell(170.0, 35.0),
    "C": round_shell(100.0, skirt_r=90.0, lip_h=10.0),
    # D (Matt 12/3 picked: "i like the more rectangle tray to one side"): 270 x 170, oven 85 from the +x end (same as B),
    # 100 mm shelf out to -x, away from the hinge (292.5) and the back notch (270)
    "D": rect_shell(270.0, 170.0, 35.0, cx=-50.0),
}
for k, (tray, sil) in opts.items():
    save(tray, f"tray_{k}")
    save(sil, f"tray_sil_{k}", step=False)
# D2 = D redone thin with a lip (Matt 12/3): 0.8 mm 304, 7 mm lip up with a rolled bead, skirt set in 5 mm, 14.2 mm down
t2, s2, hw2 = pressed_tray(270.0, 170.0, 35.0, -50.0, 0.8, 7.0, 5.0)
save(t2, "tray_D2"); save(s2, "tray_sil_D2", step=False); save(hw2, "tray_hw_D2", step=False)
save(grommet(), "tray_grommet", step=False)

# clash checks against the fixed hardware under the deck
nut_r = 8.0 / math.sqrt(3)
print("leg nut bottom z", round(DECK_BOT - 1 - 4.7, 1), " screw tip z -81.7  floor z", FLOOR,
      " tip clearance to table", round(-81.7 - FLOOR, 1))
for a in LEG_A:   # distance from the cable line (centre -> NOTCH_A) to each leg nut
    d = abs(LEG_R * math.sin(math.radians(a - NOTCH_A)))
    print(f"leg {a}: nut/washer edge to cable centreline {d - 5.0:.1f} mm (cable r ~3.5)")
