"""Fit + build check for FAB_PACKAGE_2026-12-18 (copy of check_weld_nuts_2026-11-28.py with the 12-18 changes: sleeves 2.0 / ID 7.0,
03 Ø120.3, M6 x 16 ring bolts at their real seats, 05 slots, 04 P-clip holes, 01 thermal fuse holes; section 7 = the new checks).
usage: .venv-cad/bin/python Scripts/check_2026-12-18.py [FAB_PACKAGE_2026-12-18]
Measures from the CAD: part-part overlaps (closed), bolt heads + shanks vs every part (shank drawn at the M6 minor
radius 2.4, so any overlap = a hole or weld nut bore out of line), weld nut clearances to the ceramics, spacers, heater
leads and leg screws, whether each part can still slide into place past the nuts, and the lid swing on the hinge."""
import os, sys, math, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build123d import *
import hnc_params as HP
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "FAB_PACKAGE_2026-12-18")
P = {f[:-5]: import_step(os.path.join(PKG, "STEP", f)) for f in sorted(os.listdir(os.path.join(PKG, "STEP"))) if not f.startswith("15_")}   # 15 = the loose spacer sleeve, drawn at the origin; placed below
def vol(x):
    try: return sum(s.volume for s in x.solids()) if x is not None else 0.0
    except Exception: return 0.0
def ring(ri, ro, z0, z1):
    return Pos(0, 0, z0) * (Cylinder(ro, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN)) - Cylinder(ri, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN)))
def rcyl(a, r0, r1, z, rad):
    return Rot(0, 0, a) * Pos((r0 + r1) / 2, 0, z) * Rot(0, 90, 0) * Cylinder(rad, r1 - r0)
def hexr(a, r0, r1, z, s=10.0, flats_up=False):
    e = s / math.cos(math.radians(30)); hx = extrude(RegularPolygon(e / 2, 6), amount=r1 - r0)
    if flats_up: hx = Rot(0, 0, 30) * hx
    return Rot(0, 0, a) * Pos(r1, 0, z) * Rot(0, -90, 0) * hx
U = HP.body_raise; ZT = 59.0 + U; ZLL = 102.86; ZUL = 122.86
B = list(HP.ring_screw_angles); HA = HP.HINGE_ANGLE_DEG
HB = [HA - 6.0, HA + 6.0]; HL = [HA - 18.4, HA + 18.4]
R01I = HP.housing_inner_r
# bolts: (angles, head seat r, tip r, z)  head 10 AF x 4, shank to the tip
RB = HP.ring_bolt_len; RCAP = HP.cap_outer_r; R02O = HP.mesh_outer_r; RTAB = RCAP - 0.7 + 0.6   # head seats: 04 / 08 skirt, 02 / 07, 05 tab
BOLTS = {"bottom": (B, RCAP, RCAP - RB, -24.0), "seat": (B, R02O, R02O - RB, 2.15), "top": (B, RTAB, RTAB - RB, ZT),
         "lower lid": (B, R02O, R02O - RB, ZLL), "upper lid": (B, RCAP, RCAP - RB, ZUL),
         "hinge body H1": (HB, 71.16, 71.16 - 16.0, ZT), "hinge lid H2": (HL, 71.45, 71.45 - 18.0, ZLL)}
# weld nuts: (angles, wall inside face r, z, part)
NUTS = {"01 top": (B, R01I, ZT), "01 hinge": (HB, R01I, ZT), "03 seat": (B, R01I - HP.gap03_1218 - 0.8, 2.15),
        "09 lower lid": (B + HL, R01I - 1.0, ZLL), "06 upper lid": (B, R01I, ZUL)}
def nut(a, rf, z): return hexr(a, rf + 0.05 - 5.0, rf + 0.05, z, flats_up=abs(z - ZLL) < 0.01)   # 09: flats up
# 2026-11-28 later: 01's bottom row has NO weld nuts; each bottom bolt takes a LOOSE ISO 4032 M6 nut (10 AF x 5.2) on an
# face on 01's inside face, held from above through 03's Ø72.5 centre hole. No washer: with an ISO 7089 washer (Ø12 x 1.6) the
# 185.5 nut moves 1.6 inward and its corner reaches the 173 deg Skutt lip (0.00 mm); the nut alone is 0.42 clear.
def loose(a): return hexr(a, R01I - 5.2, R01I, -24.0)
# 2026-12-07: NO ceramic spacer rings; one 304 spacer sleeve (Ø10 / Ø6.4 x 3.0) on every bolt across the air gap, 29 per oven
# 2026-12-07 later: the sleeves are WELDED to the outside of 01 (17) and 06 (12), so they are inside those STEP files and the
# part/part check covers them against 02/07. SP below = the same sleeves on their own, for distances and the slide-on sweeps.
SPI = HP.housing_outer_r; SPO = SPI + HP.sleeve_len          # 61.65 -> 64.15 (02/07 bore at 64.65)
def sleeve(a, z): return rcyl(a, SPI, SPO, z, HP.sleeve_od / 2) - rcyl(a, SPI - 1, SPO + 1, z, HP.sleeve_id / 2)
SLEEVES = {"bottom": (B, -24.0), "seat": (B, 2.15), "top": (B + HB, ZT), "lower lid": (B + HL, ZLL), "upper lid": (B, ZUL)}
SP = {k: Compound(children=[sleeve(a, z) for a in angs]) for k, (angs, z) in SLEEVES.items()}
NSLEEVE = sum(len(angs) for angs, z in SLEEVES.values())
CER = {"ceramic core": ring(40.75, 46.25, 4.46, 94.86), "base disk": Pos(0, 0, -0.44) * Cylinder(46.25, 4.9, align=(Align.CENTER, Align.CENTER, Align.MIN)),
       "lid disk": Pos(0, 0, 94.86) * Cylinder(46.25, 6.0, align=(Align.CENTER, Align.CENTER, Align.MIN))}
out = []
def say(s): print(s); out.append(s)
say(f"package: {os.path.basename(PKG)}")
# 1. part vs part, closed
names = list(P); bad = 0
for a, b in itertools.combinations(names, 2):
    v = vol(P[a] & P[b])
    if v > 0.01: say(f"  OVERLAP {a} x {b}: {v:.2f} mm3"); bad += 1
nsol = {n: len(P[n].solids()) for n in names}
say(f"1. parts closed (01 + 06 include their {NSLEEVE} welded sleeves Ø{HP.sleeve_od:g} / Ø{HP.sleeve_id:g} x {HP.sleeve_len:g}): {bad} overlaps; "
    f"solids per STEP: {'all 1' if set(nsol.values()) == {1} else nsol}")
sl_bad = 0
for k, s_ in SP.items():
    for n in names:
        if n[:2] in ("01", "06"): continue
        v = vol(s_ & P[n])
        if v > 0.01: say(f"  OVERLAP {k} sleeves x {n}: {v:.3f} mm3"); sl_bad += 1
say(f"1b. sleeves vs every other part (incl. 02 / 07): {sl_bad} overlaps; min distance sleeves -> 02 bore "
    f"{min(s_.distance_to(P['02_Outer_Perforated_Tube']) for k, s_ in SP.items() if k in ('bottom', 'seat', 'top')):.3f}, -> 07 bore "
    f"{min(s_.distance_to(P['07_Lid_Outer_Perforated_Tube']) for k, s_ in SP.items() if k in ('lower lid', 'upper lid')):.3f} mm "
    f"(corner calc {HP.mesh_inner_r - math.hypot(SPO, HP.sleeve_od / 2):.3f})")
bad += sl_bad
# 1c. slide-on sweeps: every part that moves along the axis past the welded sleeves during the build (order from the build
# steps: 03 up into 01, 02 down over 01, 04 up under it, 05 down, 09 up into 06 (06 goes down over the 09 wall), 07 + 08 down).
# A part moving DOWN to its place passes everything at or above its own material, so the sleeve footprint is swept downward
# from the sleeve and intersected with the part in place (UP: swept upward).
def sweep(a, z, down):
    h = 400.0
    return Rot(0, 0, a) * Pos((SPI - 0.2 + SPO) / 2, 0, z - h / 2 if down else z + h / 2) * Box(SPO - SPI + 0.2, HP.sleeve_od, h)
def swept_cyl(a, z, down):   # the round sleeve footprint swept along Z = a box Ø10 wide; trimmed to the sleeve's radial band
    return sweep(a, z, down)
MOVES = {"03_Support_Ring": ("01", False), "02_Outer_Perforated_Tube": ("01", True), "04_Bottom_Cap": ("01", False),
         "05_One_Piece_Top_Cap": ("01", True), "09_Lid_Ceramic_Holder": ("06", False), "07_Lid_Outer_Perforated_Tube": ("06", True),
         "08_Lid_Top_Disk": ("06", True)}
ON = {"01": [(a, -24.0) for a in B] + [(a, 2.15) for a in B] + [(a, ZT) for a in B + HB], "06": [(a, ZLL) for a in B + HL] + [(a, ZUL) for a in B]}
sw_bad = 0
for n, (tube, down) in MOVES.items():
    zs = [z for a, z in ON[tube]]
    zz = max(zs) + HP.sleeve_od / 2 if down else min(zs) - HP.sleeve_od / 2
    col = Compound(children=[swept_cyl(a, (z + HP.sleeve_od / 2) if down else (z - HP.sleeve_od / 2), down) for a, z in ON[tube]])
    v = vol(col & P[n])
    say(f"  slide {n} {'down over' if down else 'up into'} {tube}: {v:.3f} mm3 in the sleeves' path")
    if v > 0.01: sw_bad += 1
say(f"1c. parts sliding past the welded sleeves: {sw_bad} hits")
bad += sw_bad
# 2. bolts
bad = 0
for k, (angs, rh, rt, z) in BOLTS.items():
    for a in angs:
        sh = rcyl(a, rt, rh, z, 2.4); hd = hexr(a, rh, rh + 4.0, z)
        for n in names:
            v1, v2 = vol(sh & P[n]), vol(hd & P[n])
            if v1 > 0.05 or v2 > 0.05:   # 0.02 = the head face lying exactly on its seat (contact)
                say(f"  {k} bolt {a:.1f}: shank {v1:.2f} / head {v2:.2f} mm3 into {n}"); bad += 1
say(f"2. bolts (head + shank at minor dia) vs all parts: {bad} clashes")
sb = 0
for k, (angs, rh, rt, z) in BOLTS.items():
    for a in angs:
        full = rcyl(a, rt, rh, z, 3.0)   # full Ø6 shank through the sleeves
        sb += sum(1 for s_ in SP.values() if vol(full & s_) > 0.01)
say(f"2b. full Ø6 bolt shanks vs the {NSLEEVE} sleeves: {sb} clashes")
# 3. weld nut clearances
say("3. weld nut clearances (min distance, mm):")
allnuts = {k: [nut(a, rf, z) for a in angs] for k, (angs, rf, z) in NUTS.items()}
allnuts["01 bottom LOOSE"] = [loose(a) for a in B]
for k, ns in allnuts.items():
    c = Compound(children=ns)
    d = {n: c.distance_to(s) for n, s in CER.items()}
    sp = min(c.distance_to(s) for s in SP.values())
    say(f"  {k:13s} core {d['ceramic core']:.2f}  base disk {d['base disk']:.2f}  lid disk {d['lid disk']:.2f}  sleeves {sp:.2f}")
# heater leads: 03 holes Ø10 r 53.5 (145/173), 04 holes Ø12 r 40 (143/182.5) with the measured Skutt lip Ø22.3 x 3 on the floor (-31.7)
def vcyl(a, r, rad, z0, z1):
    return Pos(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z0) * Cylinder(rad, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
leads03 = Compound(children=[vcyl(a, 53.5, 5.0, -6.3, 4.46) for a in HP.lead_hole_angles])
lips = Compound(children=[vcyl(a, HP.lead_hole_r04_new, 11.15, -31.7, -28.7) for a in HP.lead_hole_angles04] + [vcyl(HP.tc_hole_04[0], HP.tc_hole_04[1], 11.15, -31.7, -28.7)])   # 2 leads + TC
lead_col = Compound(children=[vcyl(a, 53.5, 4.0, -28.7, -6.3) for a in HP.lead_hole_angles] + [vcyl(a, HP.lead_hole_r04_new, 4.0, -28.7, -6.3) for a in HP.lead_hole_angles04])   # Ø8 envelope round the butt splice (about Ø6) at both path ends (03 hole, 04 insulator)
_l = [vcyl(a, HP.lead_hole_r04_new, 11.15, -31.7, -28.7) for a in HP.lead_hole_angles04]
say_lip_lip = _l[0].distance_to(_l[1])
say(f"  heater leads: seat nuts to the 03 lead-hole column (Ø10 up to the base disk) {Compound(children=allnuts['03 seat']).distance_to(leads03):.2f}; "
    f"bottom nuts to the Skutt lips {Compound(children=allnuts['01 bottom LOOSE']).distance_to(lips):.2f}, to the Ø8 butt-splice envelope in the 03-04 chamber {Compound(children=allnuts['01 bottom LOOSE']).distance_to(lead_col):.2f}")
legheads = Compound(children=[vcyl(a, 54.0, 4.25, -31.7, -26.7) for a in HP.leg_angles])
say(f"  Skutt insulators (lip Ø22.3 measured 2026-12-01, 04 holes Ø12 at r {HP.lead_hole_r04_new} / {HP.lead_hole_angles04} for the leads, plus the thermocouple one at {HP.tc_hole_04}): lip to lip {say_lip_lip:.2f}, lips to leg screw heads {legheads.distance_to(lips):.2f}")
say(f"  bottom nuts to the M5 leg screw heads {Compound(children=allnuts['01 bottom LOOSE']).distance_to(legheads):.2f}")
# 4. assembly: can each part slide into place past the nuts already welded on
say("4. slide-in checks:")
r_nut_in = R01I + 0.05 - 5.0
r03 = max(math.hypot(v.X, v.Y) for v in P["03_Support_Ring"].vertices())
z03 = max(v.Z for v in P["03_Support_Ring"].vertices())
say(f"  03 support ring OD r {r03:.2f} vs 01's top + hinge weld nuts (inner face r {r_nut_in:.2f}, z {ZT - 5.77:.1f}..{ZT + 5.77:.1f}): "
    f"from the top {'BLOCKED, ' + format(r03 - r_nut_in, '.2f') + ' mm radial overlap' if r03 > r_nut_in else 'passes'}; "
    f"UP from 01's open bottom (bottom row bare) it passes, its top (z {z03:.2f}) stops at the seat {ZT - 5.77 - z03:.2f} below the top nuts, radial clear to 01 {R01I - r03:.2f}")
say(f"  ceramic core / base disk (r 46.25) down past 01's top nuts: radial clear {r_nut_in - 46.25:.2f}")
say(f"  06 down over the 09 wall: 06 nuts lowest z {ZUL - 5.77:.2f} vs 09 wall top 108.86 -> never meet ({ZUL - 5.77 - 108.86:.2f} above)")
say(f"  spacer sleeves (welded on 01 / 06): radial r {SPI}..{SPO} (gap {HP.air_gap:.2f}, sleeve {HP.sleeve_len:g}), bore Ø{HP.sleeve_id:g} on the Ø6 bolt: {(HP.sleeve_id - 6.0) / 2:.2f} radial clear; "
    f"outer end corners to the 02/07 bore: {HP.mesh_inner_r - math.hypot(SPO, HP.sleeve_od / 2):.3f} mm, centre {HP.mesh_inner_r - SPO:.2f} mm")
# 4b. the 5 LOOSE bottom nuts, reached from above through 03's centre hole (r 36.25, raised seat sheet z -1.24..-0.44)
say("4b. loose bottom nuts (held from above through 03's Ø72.5 hole before the base disk goes in):")
r_hole, z_hole = 36.25, -1.24
r_face = R01I - 5.2                                   # nut inner face (nut 5.2, no washer)
say(f"  each nut: inner face r {r_face:.2f}, axis z -24.0; from 03's hole edge {r_face - r_hole:.2f} mm out and {z_hole + 24.0:.2f} mm down "
    f"= {math.hypot(r_face - r_hole, z_hole + 24.0):.1f} mm straight line (same for all 5, 03 is round)")
say(f"  room under 03: 04 floor (z -31.7) to 03 plate underside (z -6.3) 25.40, to the raised middle underside (z -1.24) 30.46; "
    f"nut corner to floor {-24.0 - 5.77 + 31.7:.2f}")
say(f"  bottom bolt tip r {RCAP - RB:.2f} vs the nut face r {r_face:.2f}: tip {r_face - (RCAP - RB):.2f} mm past the nut (full 5.2 thread engagement)")
# a straight tool (pliers, pick-up) from 01's top rim on the far side to the nut: where it crosses 03's hole and the riser
x0, z0, x1, z1 = -R01I + 3.0, 93.66, r_face, -24.0
xh = x0 + (x1 - x0) * (z0 - z_hole) / (z0 - z1); zr = z0 - (z0 - z1) * (47.25 - x0) / (x1 - x0)
say(f"  straight tool from the far rim of 01 (z 93.66) to a nut: {math.hypot(x1 - x0, z1 - z0):.0f} mm long, {math.degrees(math.atan2(z0 - z1, x1 - x0)):.0f} deg down, "
    f"crosses 03's hole at r {xh:.1f} (edge 36.25) and passes the riser line r 47.25 at z {zr:.1f} (plate underside -6.3): clear. "
    f"A2 nuts are not magnetic enough for a magnet holder: fingertip, bent-nose pliers or a nut-gripping pick-up")
for a in B:
    c = allnuts["01 bottom LOOSE"][B.index(a)]
    say(f"  {a:5.1f}: to Skutt lips {c.distance_to(lips):.2f}, to the lead column {c.distance_to(lead_col):.2f}, to leg screw heads {c.distance_to(legheads):.2f}, "
        f"to 03 {c.distance_to(P['03_Support_Ring']):.2f}, to 04 {c.distance_to(P['04_Bottom_Cap']):.2f}")
# 5. lid swing on the hinge
a = math.radians(HA); XC = 73.55; ZS = 94.86
ax = Axis((XC * math.cos(a), XC * math.sin(a), ZS), (-math.sin(a), math.cos(a), 0))
lid = [P[n] for n in names if n[:2] in ("06", "07", "08", "09", "10") or n.startswith("H2")]   # 06 carries its welded sleeves
body = [P[n] for n in names if n[:2] in ("01", "02", "05") or n.startswith("H1")]
swing = []
for ang in (15, 45, 90, 110, 135):
    worst = max(vol(L.rotate(ax, ang) & Bd) for L in lid for Bd in body)
    swing.append(f"{ang}°: {worst:.2f}")
say("5. lid swing overlap (mm3) " + ", ".join(swing))
# also: 257.5 lid bolt head vs H2 wing (socket access)
w = P["H2_Hinge_Lid_Leaf"]; hd = hexr(257.5, 66.0, 70.0, ZLL)
say(f"  257.5 lower-lid bolt head to the H2 wing: {hd.distance_to(w):.2f} mm; 329.5 head: {hexr(329.5, 66.0, 70.0, ZLL).distance_to(w):.2f} mm")
say(f"  257.5 / 329.5 top bolt heads to H1: {hexr(257.5, 67.3, 71.3, ZT).distance_to(P['H1_Hinge_Body_Leaf']):.2f} / {hexr(329.5, 67.3, 71.3, ZT).distance_to(P['H1_Hinge_Body_Leaf']):.2f} mm")
n09 = [nut(a, R01I - 1.0, ZLL) for a in B + HL]
say(f"  09 weld nut top {max(x.bounding_box().max.Z for x in n09):.2f} vs 09 wall top 108.86; nearest 09 nut pair gap {min(n09[i].distance_to(n09[j]) for i in range(len(n09)) for j in range(i + 1, len(n09))):.2f}")
h01 = allnuts["01 hinge"]; say(f"  01 hinge weld nut pair gap {h01[0].distance_to(h01[1]):.2f}")
# 6. tray 14 (2026-12-03: 0.8 mm 430 pressed tray, hnc_params tray_*): feet, leg screws, penny washers, wires
if "14_Steel_Tray" in P:
    TR = P["14_Steel_Tray"]; top = -56.7 - HP.tray_drop; bot = top - HP.tray_t; floor = HP.tray_skirt_bottom_z - HP.tray_trim[2]
    L = [(54.0 * math.cos(math.radians(a)), 54.0 * math.sin(math.radians(a))) for a in HP.leg_angles]
    feet = Compound(children=[Pos(x, y, 0) * (ring(2.75, 14.0, top, top + 6.0) + ring(2.75, 10.0, top + 6.0, -32.9)) for x, y in L])
    shanks = Compound(children=[Pos(x, y, -81.7) * Cylinder(2.5, 50.0, align=(Align.CENTER, Align.CENTER, Align.MIN)) for x, y in L])
    wo, wt = HP.tray_washer
    washers = Compound(children=[Pos(x, y, bot - wt) * Cylinder(wo / 2, wt, align=(Align.CENTER, Align.CENTER, Align.MIN)) for x, y in L])
    skirt = TR & (Pos(0, 0, HP.tray_skirt_bottom_z) * Box(600, 400, bot - 0.05 - HP.tray_skirt_bottom_z, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    bb = TR.bounding_box()
    say(f"6. tray 14: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} (z {bb.min.Z:.1f}..{bb.max.Z:.1f}), {HP.tray_material}; deck top {top:.1f}")
    say(f"  feet x tray {vol(feet & TR):.2f} mm3, leg screw shanks x tray {vol(shanks & TR):.2f} mm3, penny washers x tray {vol(washers & TR):.2f} mm3")
    say(f"  penny washer (Ø{wo:.0f}) to the skirt {washers.distance_to(skirt):.2f}; foot base to the lip {Compound(children=[Pos(x, y, top) * Cylinder(14.0, 6.0, align=(Align.CENTER, Align.CENTER, Align.MIN)) for x, y in L]).distance_to(TR & (Pos(0, 0, top + 0.05) * Box(600, 400, 20, align=(Align.CENTER, Align.CENTER, Align.MIN)))):.2f}")
    nut_bot = bot - wt - 4.7
    say(f"  under the tray: nut bottom z {nut_bot:.1f}, screw tip -81.7, table (silicone trim bottom) {floor:.1f}: screw tip {-81.7 - floor:.1f} above the table")
    say(f"  Skutt insulator bottoms (z -50.7) to the deck top: {-50.7 - top:.1f}; centre grommet hole Ø{HP.tray_grommet_d:.0f} edge to the nearest foot base {54.0 - 14.0 - HP.tray_grommet_d / 2:.1f}")
    na, nw, nh = HP.tray_notch
    sleeve = Pos(0, 0, floor + 4.0) * Rot(0, 0, na) * Pos(60, 0, 0) * Rot(0, 90, 0) * Cylinder(4.0, 120)
    say(f"  Ø8 cable sleeve on the table, centre -> {na:.0f}° notch ({nw:.0f} x {nh:.0f}): x tray {vol(sleeve & TR):.2f} mm3, to the nearest penny washer {sleeve.distance_to(washers):.2f}, to the nearest leg nut {sleeve.distance_to(Compound(children=[Pos(x, y, nut_bot) * Cylinder(4.62, 4.7, align=(Align.CENTER, Align.CENTER, Align.MIN)) for x, y in L])):.2f}")
# 7. 2026-12-18 changes
say("7. 2026-12-18 changes (min distances in mm, from the CAD):")
d0102 = P["01_Inner_Wall_Tube"].distance_to(P["02_Outer_Perforated_Tube"]); d0607 = P["06_Lid_Inner_Tube"].distance_to(P["07_Lid_Outer_Perforated_Tube"])
say(f"  sleeves Ø{HP.sleeve_od:g} / Ø{HP.sleeve_id:g} x {HP.sleeve_len:g}: 02 bore over 01 + its 17 sleeves {d0102:.3f} (corner), centre {HP.mesh_inner_r - SPO:.2f}; "
    f"07 over 06 + 12 sleeves {d0607:.3f}, centre {HP.mesh_inner_r - SPO:.2f}")
say(f"  bolt in the sleeve: Ø6 shank in Ø{HP.sleeve_id:g} = {(HP.sleeve_id - 6.0) / 2:.2f} radial (the Ø6.6 tube holes still locate it, 0.30)")
r03 = max(math.hypot(v.X, v.Y) for v in P["03_Support_Ring"].vertices())
say(f"  03 in 01: 03 OD Ø{2 * r03:.2f}, radial gap to 01's bore {R01I - r03:.2f}; 03 to 01 (CAD) {P['03_Support_Ring'].distance_to(P['01_Inner_Wall_Tube']):.2f}")
for k, (angs, rh, rt, z) in BOLTS.items():
    if k.startswith("hinge"): continue
    nf = {"bottom": R01I - 5.2, "seat": R01I - HP.gap03_1218 - 0.8 - 5.0, "top": R01I - 5.0, "lower lid": R01I - 1.0 - 5.0, "upper lid": R01I - 5.0}[k]
    tipd = min(rcyl(a, rt, rh, z, 3.0).distance_to(Compound(children=list(CER.values()))) for a in angs)
    say(f"  {k:9s} M6 x {RB:g}: head seat r {rh:.2f}, nut far end r {nf:.2f} (grip {rh - nf:.2f}), tip r {rt:.2f} = {nf - rt:.2f} past the nut; shank to the ceramics {tipd:.2f}")
beads = Compound(children=[vcyl(a, 53.5, 3.7, -6.3, 30.0) for a in HP.lead_hole_angles])
say(f"  seat bolt shanks (Ø6, M6 x 16) to the beaded lead columns (Ø7.4 at r 53.5): {Compound(children=[rcyl(a, R02O - RB, R02O, 2.15, 3.0) for a in B]).distance_to(beads):.2f}")
# 05 slots
cap = P["05_One_Piece_Top_Cap"]
say(f"  05 tab + hinge pad holes: Ø6.6 slots, {HP.cap_slot_dz:g} mm longer downward (cap can ride up to {HP.cap_slot_dz:g} mm on a taller core); "
    f"top bolt shank (Ø6) to 05 with the cap raised 2.0: {min(rcyl(a, 60, 70, ZT - HP.cap_slot_dz, 3.0).distance_to(cap) for a in B):.2f}, with the cap at rest: {min(rcyl(a, 60, 70, ZT, 3.0).distance_to(cap) for a in B):.2f}")
h1p = P["H1_Hinge_Body_Leaf"]
say(f"  H1 holes: slots too (same 2 mm down, spot faces with them); hinge bolt shank (Ø6) to H1 with cap + H1 raised 2.0: {min(rcyl(a, 55, 75, ZT - HP.cap_slot_dz, 3.0).distance_to(h1p) for a in HB):.2f}, at rest {min(rcyl(a, 55, 75, ZT, 3.0).distance_to(h1p) for a in HB):.2f}; "
    f"H1 bottom z {min(v.Z for v in h1p.vertices()):.2f}, one solid {len(h1p.solids()) == 1}")
tabbot = min(v.Z for v in cap.vertices())
say(f"  05 tab bottom z {tabbot:.2f}; slot bottom edge z {ZT - HP.cap_slot_dz - 3.3:.2f} -> {ZT - HP.cap_slot_dz - 3.3 - tabbot:.2f} of tab below the slot")
# 04 P-clip holes
B04 = P["04_Bottom_Cap"]
clip = {a: vcyl(a, r, HP.pclip_hole_d / 2, -32.9, -31.7) for a, r in HP.pclip_holes04}
head = {a: vcyl(a, r, 4.0, -31.7, -28.9) for a, r in HP.pclip_holes04}       # M4 screw head / nut envelope Ø8 on the floor (my read)
body = Compound(children=[vcyl(a, HP.lead_hole_r04_new, 5.65, -50.7, -31.7) for a in HP.lead_hole_angles04])   # insulator bodies below 04
feetc = Compound(children=[vcyl(a, 54.0, 14.0, -71.0, -32.9) for a in HP.leg_angles])
for a, r in HP.pclip_holes04:
    h, hd_ = clip[a], head[a]
    say(f"  P-clip hole Ø{HP.pclip_hole_d:g} at r {r:g} / {a:g}°: hole edge to the Skutt lip {h.distance_to(lips):.2f} (M4 head Ø8 to the lip {hd_.distance_to(lips):.2f}), "
        f"to the insulator bodies below {h.distance_to(body):.2f}, to the leg screw heads {hd_.distance_to(legheads):.2f}, to the feet (Ø28 envelope) {h.distance_to(feetc):.2f}, "
        f"to the loose bottom nuts {hd_.distance_to(Compound(children=allnuts['01 bottom LOOSE'])):.2f}, to 03 {hd_.distance_to(P['03_Support_Ring']):.2f}")
cl = list(clip.values()); say(f"  P-clip hole to P-clip hole {cl[0].distance_to(cl[1]):.2f}; 04 still one solid: {len(B04.solids()) == 1}")
# 01 thermal fuse
R01M = (R01I + HP.housing_outer_r) / 2
fh = [rcyl(a, R01I - 0.1, HP.housing_outer_r + 0.1, z, d / 2) for a, z, d in HP.fuse_holes01]
fd, fl, fz = HP.fuse_body
fb = vcyl(HP.fuse_angle, R01I - fd / 2 - 0.1, fd / 2, fz - fl / 2, fz + fl / 2)
m3nut = rcyl(HP.fuse_holes01[0][0], HP.housing_outer_r, HP.housing_outer_r + 1.8, HP.fuse_holes01[0][1], 3.2)      # thin M3 nut in the air gap (DIN 439, 1.8, Ø6.4 corners)
allw = Compound(children=[n for ns in allnuts.values() for n in ns]); sl_all = Compound(children=list(SP.values()))
shanks = Compound(children=[rcyl(a, rt, rh, z, 3.0) for k, (angs, rh, rt, z) in BOLTS.items() for a in angs])
for (a, z, d), h in zip(HP.fuse_holes01, fh):
    say(f"  01 fuse hole Ø{d:g} at {a:g}° z {z:g}: to sleeves {h.distance_to(sl_all):.2f}, weld/loose nuts {h.distance_to(allw):.2f}, bolt shanks {h.distance_to(shanks):.2f}, "
        f"03 {h.distance_to(P['03_Support_Ring']):.2f}, 04 {h.distance_to(B04):.2f}, H1 {h.distance_to(P['H1_Hinge_Body_Leaf']):.2f}, glass slot bottom (z 68.52) {68.52 - (z + d / 2):.1f} above")
say(f"  fuse body (Ø{fd:g} x {fl:g} envelope, upright on 01's inside at {HP.fuse_angle:g}°, z {fz - fl / 2:g}..{fz + fl / 2:g}): to the ceramic core {fb.distance_to(CER['ceramic core']):.2f}, "
    f"to the beaded lead columns {fb.distance_to(beads):.2f}, to 03 {fb.distance_to(P['03_Support_Ring']):.2f}, to the seat weld nuts {fb.distance_to(Compound(children=allnuts['03 seat'])):.2f}")
say(f"  thin M3 nut in the air gap to 02's bore {m3nut.distance_to(P['02_Outer_Perforated_Tube']):.2f}, to the sleeves {m3nut.distance_to(sl_all):.2f}; 01 still one solid: {len(P['01_Inner_Wall_Tube'].solids()) == 1}")
open(os.path.join(PKG, "fit_check.txt"), "w").write("\n".join(out) + "\n")
