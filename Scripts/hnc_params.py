"""
Heat-N-Clean Glass Oven — SHARED PARAMETERS (single source of truth for the current build)

Read by Scripts/build_current_package.py (FAB_PACKAGE_2026-11-12), Scripts/build_print_set.py,
Scripts/measure_package.py and Scripts/verify_steps.py.
2026-11-08: insulation_gap 24.6 -> 20.6 (glass slurper fit); see CURRENT.md.
2026-11-08 R2: body_raise = 2.66, the body is taller ABOVE the seat so the real ceramic stack (95.3) ends flush
with the 05 cap top; see CURRENT.md.
2026-11-12: insulation_gap 20.6 -> 14.6, air gap 4.4 -> 3.0, top cap lip past the outer tube 1.5 -> 0.5 (the smallest glass
slurper, 21 mm bowl-to-bend, must straddle the top cap ring: ring 28.4 -> 20.0); see CURRENT.md.

Units: millimetres. Origin: chamber axis = Z. z=0 is the ceramic-disk seat
reference used by the generator (housing_top_z = 91 is the chamber rim).
"""
import math
import numpy as np

# ── Sheet / material ───────────────────────────────────────────────
sheet_metal_thickness = 1.2          # OUTER / structural parts: 02, 04, 05, 07, 08, 11 (304SS 1.2 mm)
# 2026-09-09 (Matt, asked 2026-08-07): INNER parts drop to 0.8 mm — they only shield the
# ceramic and carry no load. Applies to 01 inner wall, 03 support ring, 06 lid inner tube,
# 09 lid ceramic holder, 12 hold-down ring. Mating diameters are held: inner-wall ID 141.7
# (ring seats inside it), outer tube 152.1/154.5 untouched, so the air gap grows 4.0 -> 4.4.
inner_sheet_thickness = 0.8

# ── Ceramic reference dims (drive the metal interfaces) ────────────
cylinder_height = 91
disk_thickness = 5.5
disk_body_h = 4.5
disk_lip_h = 1.0
outer_diameter = 92.5
inner_diameter = 81.5
ceramic_outer_r = outer_diameter / 2          # 46.25
ceramic_inner_r = inner_diameter / 2          # 40.75

# 2026-11-08 R2 (Matt, calipers on the REAL ceramic): bare heater core 90.4 tall (= Tianrun's 10/21 number),
# core + ceramic base plate = 95.3. The 10/16 seat raise came from a gap measured on the plastic print and left the real
# ceramic 2.66 proud of the cap. Fix: everything ABOVE the seat goes up body_raise; the seat (03) and below do not move.
ceramic_core_h_real = 90.4                   # bare core, measured
ceramic_stack_real = 95.3                    # core + base plate, measured
base_disk_t_real = round(ceramic_stack_real - ceramic_core_h_real, 3)   # 4.9 base plate overall thickness
seat_z = -0.44                               # 03's raised seat face (2026-10-16, unchanged)
cap_top_z_r1 = 92.2                          # 05 cap top before R2 (tube top 91 + 1.2 cap sheet)
body_raise = round(seat_z + ceramic_stack_real - cap_top_z_r1, 3)       # 2.66 -> cap top 94.86 = ceramic top

# ── Glass slots (4 of them, from the top edge) ─────────────────────
slot_width = 10.5
slot_depth = 23.5
gaps = [46.25, 46.25, 46.25, 108.68]
circumference = math.pi * outer_diameter
scale_factor = circumference / (sum(gaps) + 4 * slot_width)

slot_positions = []
current_arc_position = 0
for i in range(4):
    center_arc = current_arc_position + (slot_width * scale_factor) / 2
    angle = (center_arc / circumference) * 360
    slot_positions.append(angle)
    current_arc_position += (slot_width + gaps[i]) * scale_factor
# slot_positions ≈ [6.54, 77.19, 147.84, 218.50] deg
slot_arc_half_deg = (slot_width * scale_factor / 2 / circumference * 360)  # ≈ 6.53 deg

# ── Tube walls (twin-wall chamber) ─────────────────────────────────
# 2026-11-08 (Matt): 24.6 -> 20.6 so a glass terp slurper (31.0 mm bowl-to-joint gap) straddles the top cap ring
# (33.8 measured on the print -> ~29.8). Every radius at or outside the inner tube moves in 4.0; thicknesses do not.
# 2026-11-12 (Matt): 20.6 -> 14.6 and the air gap 4.4 -> 3.0 and the top cap lip 1.5 -> 0.5, for his smallest slurper
# (21 mm bowl-to-bend): ring ceramic edge -> top cap edge 28.4 -> 20.0. NOT a uniform shift: inner tube in 6.0,
# outer tube in 7.4, top cap edge in 8.4.
insulation_gap = 14.6
housing_inner_r = ceramic_outer_r + insulation_gap      # 60.85  -> inner tube ID 121.7 (133.7 on 2026-11-08, 141.7 before)
housing_outer_r = housing_inner_r + inner_sheet_thickness  # 61.65 -> inner tube OD 123.3 (135.3 on 2026-11-08)
air_gap = 3.0                                           # REAL gap, inner tube OD -> outer tube ID (4.4 before 2026-11-12;
                                                        # until then this read 4 and was added to the inner tube ID + 1.2)
mesh_inner_r = housing_outer_r + air_gap                # 64.65 -> outer tube ID 129.3 (144.1 on 2026-11-08)
mesh_outer_r = mesh_inner_r + sheet_metal_thickness     # 65.85  -> outer tube OD 131.7 (146.5 on 2026-11-08)
perf_mid_r = (mesh_inner_r + mesh_outer_r) / 2          # 65.25
# Top cap lip past the outer tube OD (2026-11-12: 1.5 -> 0.5). 05's plate edge has always been 0.1 inside that line.
# The bottom cap 04 and lid top disk 08 keep their 1.2 skirts OUTSIDE the outer tube (they carry the bottom and upper
# lid bolt rings), and a 1.2 sheet + clearance cannot fit in 0.5, so they stay 1.5 past the outer tube.
top_cap_lip = 1.5   # 2026-11-16 Matt: lip (outer skirt) back on 05, never remove it
top_cap_edge_r = mesh_outer_r + top_cap_lip - 0.1       # 66.25 -> 05 ring Ø132.5, 20.0 from the ceramic OD
skirt_cap_lip = 1.5
vent_r = air_gap / 2                                    # 05 + 09 vents: Ø3.0 = the air gap (Ø3.5 before 2026-11-12, did not fit 3.0)
vent_ring_r = housing_outer_r + air_gap / 2             # 63.15, centre of the air gap
wire_hole_r = 53.5                                      # 03 / 04 lead + TC holes (r 58 before 2026-11-12: now inside 03's bolt wall)
lead_hole_angles = (145.0, 173.0)                       # 03 bead holes (unchanged). heater lead holes (2026-11-20
                                                        # r 53.5 (the beaded lead passes); 04 gets Ø11.5 at r 49 (lead_hole_r04) so the Ø22.1
                                                        # insulator lip sits on the 04 floor inside the 01 tube, body down out of the oven.
                                                        # 28 deg apart = lips 1.6 mm clear; 12.5 deg off the 185.5 seat + bottom bolts, 19.5 off the 125.5 leg.
                                                        # 160 / 170 before; 185 / 195 clashed with the 185.5 bolt; 180 / 190 before 2026-11-12
lead_hole_r04 = 49.0                                    # through 2026-11-28 (kept for regression rebuilds)
# 2026-12-01 (Matt: "it has to have room ... from each other and nuts"): real Skutt lip measured 22.3, body 11.3 in a Ø12 hole.
# 04 insulator holes leave 03's angles: r 49 -> 40, 145/173 -> 143/182.5 (searched against the real CAD nuts). Gaps: lip-lip 4.7, lip to the loose bottom nuts 4.5,
# lip to the leg screw heads 4.5 (each ~0.35 less if the insulator sits off-centre in its hole). Lead bends from 03 (r 53.5) to 04 in the 25 mm chamber.
lead_hole_r04_new = 40.0
lead_hole_angles04 = (143.0, 182.5)
# 2026-12-01 (Matt: thermocouple exit must look clean, a rubber grommet could get hot): the K-type TC cable leaves 04 through a 3rd Skutt
# porcelain insulator (spare from the 4 bought), same Ø12 hole, r 40 at 314.6 (right under the core temp hole); forks cut, fed through, spare forks re-crimped.
# Gaps: 6.9 to the nearest loose bottom nut, 26.9 to a leg screw head, 50.8 to the lead insulators. 03 keeps its Ø6.4 TC hole at r 53.5 / 315.
tc_hole_04 = (314.6, 40.0)
lead_hole_d03 = 10.0                                    # 03 lead holes (2026-11-21, Ø8 -> Ø10: the Ø8 tapered porcelain beads pass with 1 mm clear)
lead_hole_d = 12.0                                      # 04 only (2026-12-01 Matt: real Skutt insulator body measured 11.3 OD / 5.0 bore; 11.5 -> 12.0 so it drops in, measured lip Ø22.3 covers)
seat_step_r = 47.25                                     # 03 riser = the centering wall line (52 before 2026-11-12)
leg_r = housing_inner_r - 6.85                          # 54.0 leg circle (Ø108; r 60 on 2026-11-08, r 64 before)

# ── Z reference levels ─────────────────────────────────────────────
lip_top_z = -disk_thickness                             # -5.5  ceramic seat face (held)
lip_z = lip_top_z - inner_sheet_thickness                # -6.3  (was -6.7 at 1.2)
# 2026-08-14: REVERTED to the original -31.7 / 122.7. On 2026-08-13 this was changed to
# -43.7 / 134.7 on the false belief that the DXF flats said 134.7 and disagreed with the
# STEP. They never did — 134.7 was a bounding box that included the drawing's title text.
# The DXFs state it themselves: "Flat: 452.7 x 122.7 mm" and "Flat: 485.4 x 122.7 mm".
# 122.7 is correct and always was, and it is what the fab shop built.
housing_bottom_z = -(disk_thickness + sheet_metal_thickness) - 25   # -31.7 (held, independent of the ring lip)
housing_top_z = cylinder_height + body_raise            # 93.66 tube tops (91 before 2026-11-08 R2)
mesh_height = housing_top_z - housing_bottom_z          # 125.36 (outer tube height; 122.7 before 2026-11-08 R2)

# ── Perforations on the outer mesh tube (Ø4 @ 6 mm) ────────────────
perf_hole_r = 2                  # Ø4 holes
perf_spacing = 6                 # 6 mm pitch
perf_n_ang = int((2 * np.pi * perf_mid_r) / perf_spacing)   # 76 per row (80 before 2026-11-08)
perf_n_z = int((mesh_height - 10) / perf_spacing)           # ≈ 18 rows
perf_holes = []
for zi in range(perf_n_z):
    z = housing_bottom_z + 5 + zi * perf_spacing
    offset = (perf_spacing / 2) if (zi % 2) else 0          # stagger alt rows by 3 mm
    for ai in range(perf_n_ang):
        ang = (ai / perf_n_ang) * 360 + np.degrees(offset / perf_mid_r)
        perf_holes.append((ang, z))

# ── M6 clamp-bolt rings (Ø6.6 radial holes through BOTH walls) ─────
ring_screw_hole_r = 3.3                                  # M6 clearance, Ø6.6
# 2026-11-12 (Matt, 4:50 AM): 5 bolts per ring, 72 deg apart, centred between the 4 glass slots (6.54/77.19/147.84/218.50),
# every bolt >= 33 deg from a slot. Was 6 per ring at 52.4 + n*60 (52.4, 112.4, 172.4, 232.4, 292.4, 352.4).
ring_screw_angles = [41.5 + 72 * k for k in range(5)]   # 41.5, 113.5, 185.5, 257.5, 329.5
# (angle_list, z) for each ring:
ring_screw_sets = [
    (ring_screw_angles,  59.0 + body_raise),    # top spacer ring (61.66; 59.0 before R2, it moves up with the cap)
    (ring_screw_angles, -24.0),    # bottom ring (also clamps the bottom cap lip)
    (ring_screw_angles,   2.15),   # seat / support-ring flange
]
# 2026-12-07 (Matt approved): the 5 ceramic spacer rings (C5) are GONE (the factory says a 2.6 mm wall ceramic ring with
# side-drilled holes cracks). Each M6 bolt that crosses the 3.0 air gap (01/06 OD -> 02/07 ID) carries one 304 stainless
# spacer sleeve: bottom 5, seat 5, top 5 + 2 body hinge, lower lid 5 + 2 lid hinge, upper lid 5 = 29 per oven.
# 2026-12-07 later (Matt approved): the sleeves are SPOT-WELDED to the OUTSIDE of 01 (17: bottom 5, seat 5, top 5 + 2 hinge)
# and 06 (12: lower lid 5 + 2 hinge, upper lid 5), part of those weldments like the weld nuts, so nothing is loose. 02 / 07
# slide down over them, so the sleeve is 2.5 long (not the full 3.0 gap): its outer corners stay ~0.3 off the 02/07 bore.
sleeve_od, sleeve_id, sleeve_len = 10.0, 7.0, 2.0       # 2026-12-18 (Matt): length 2.5 -> 2.0 (+0/-0.1), ID 6.4 -> 7.0; OD 10.0 +/-0.2
sleeve_id_1128, sleeve_len_1128 = 6.4, 2.5              # FAB_PACKAGE_2026-11-28 (HNC_GEN=2026-11-28 rebuilds it)
sleeves_per_oven = 29
sleeves_on_01, sleeves_on_06 = 17, 12

# ── Heater groove on the INNER housing (helical channel) ───────────
groove_start_height = 66.5
groove_end_height = 15.5
num_wraps = 30
groove_depth = 1.0
groove_width = 1.2

# ── Functional through-holes in the inner housing / bottom ─────────
slot_2_end_angle = slot_positions[2] + (slot_width * scale_factor / 2 / circumference * 360)
groove_seam_angle = slot_2_end_angle + (gaps[2] * scale_factor / 2 / circumference * 360)
slot_3_end_angle = slot_positions[3] + (slot_width * scale_factor / 2 / circumference * 360)
hole_position_angle = slot_3_end_angle + (108.68 * (2/3) / circumference * 360)
hole_diameter = 6.4
hole_bottom_height = 5
hole_center_height = hole_bottom_height + hole_diameter / 2  # 8.2
air_gap_mid_r = housing_outer_r + air_gap / 2               # 63.15 (old generator only)
wire_hole_angle = groove_seam_angle
wire_hole_diameter = 8
wire_top_z = groove_start_height      # 66.5
wire_bot_z = groove_end_height        # 15.5
tc_cable_hole_angle = hole_position_angle
tc_cable_hole_z = hole_center_height  # 8.2

# ── Leg / standoff bolt holes (3) in the bottom region ─────────────
leg_hole_r = leg_r                    # 54.0 (the package value, build_current_package.py)
bolt_hole_size = 6.6                  # Ø6.6 (M6 clearance; the bolt rings)
# 2026-11-12 (Matt, 5:19 AM: "smaller screws, everything can be adjusted and thought out for perfection"): legs back to
# EVEN 120 deg, M5 leg screws. 3 legs on 120 deg vs 5 bolts on 72 deg: the best a leg can be from its nearest bolt is
# 12 deg (legs at 41.5 + 12 + 24n). Of the two such patterns, 5.5 / 125.5 / 245.5 is the one far from the wire holes
# (34.5 deg from the 160 lead, 69.5 from the 315 TC; 29.5 / 149.5 / 269.5 puts a foot 10.5 deg from the 160 lead).
# Two legs are 12 deg from a bolt (5.5: 36 from both), which at r 54 needs the smaller M5 head (Ø8.5) next to an M6 nut.
# Was 77.5 / 221.5 / 293.5 (uneven, M6) earlier on 2026-11-12, 40 / 160 / 280 before.
leg_angles = [5.5, 125.5, 245.5]
leg_screw = "M5 x 50 socket head cap screw ISO 4762, A2 stainless, + M5 x 25 x 1.5 A2 penny washer + M5 nut under the tray"   # penny washer since 2026-12-03 (0.8 mm tray)
leg_hole_d = 5.5                      # M5 clearance (ISO 273 medium) in 03, 04, 14 and the feet (Ø6.6 for M6 before)
tray_drop = 14.3                      # 2026-12-01 Matt: legs 1.5 in (38.1) so the 22 mm Skutt insulators (17.8 below 04) leave ~20 mm for the wires to turn; was 1.2 (25.0 feet). 14 tray 1.2 lower than the Sept 9 solid, so the 25.0 feet fit exactly between the
                                      # tray top (-57.9) and the 04 floor underside (-32.9); they were 1.2 into the 04 floor

# ── Tray 14 (2026-12-03, Matt "Yes, do it": thin lipped tray D is the real part 14) ──────────────────────────────────
# Pressed tray, 0.8 mm 430 stainless, plain mill finish (cheapest that won't rust; it doesn't need to match the oven).
# Rounded rectangle 270 x 170, R35 corners, oven axis 85 from the +x end (= the old square option B margin), so a
# 100 mm shelf runs out to -x, away from the hinge (292.5) and the cable notch (270). 7 mm lip turned UP with a rolled
# edge (Ø2.4 bead rolled outward), skirt turned DOWN to z -86 set in 5 mm from the outline; black silicone U-channel
# edge trim on the skirt edge (stands on z -90). Deck top stays at -71.0 (= -56.7 - tray_drop), so the 38.1 feet,
# M5 x 50 screws and the 3 leg holes don't move. Wires: Ø16 hole in the deck centre for a silicone grommet sized for
# ~1 mm panel, then under the deck and out a 20 x 10 notch (arched) in the back of the skirt at 270 deg.
# Leg screws clamp through an M5 x 25 x 1.5 A2 penny washer under the 0.8 sheet. Was: 3 mm steel plate 394.5 x 204.5.
tray_t = 0.8
tray_material = "0.8 mm 430 SS, plain mill finish"
tray_lx, tray_ly, tray_rc = 270.0, 170.0, 35.0
tray_cx = -50.0                       # outline centre x; the oven axis is at x 0 (85 from the +x end, 185 from the -x end)
tray_lip_h = 7.0                      # deck top to the top of the rolled edge
tray_bead = 2.4                       # rolled edge Ø
tray_skirt_inset = 5.0
tray_skirt_bottom_z = -86.0           # steel edge; skirt 14.2 below the deck underside
tray_trim = (5.0, 3.0, 4.0)           # silicone U-channel: width, grip up the edge, below the edge (stands on z -90)
tray_grommet_d = 16.0
tray_notch = (270.0, 20.0, 10.0)      # angle, width, height (arched top)
tray_washer = (25.0, 1.5)             # penny washer OD, thickness

# ── Bottom cap (02) ────────────────────────────────────────────────
bottom_cap_lip_height = 16
bottom_cap_outer_r = mesh_outer_r + skirt_cap_lip   # 67.35 -> Ø134.7 (149.5 on 2026-11-08, 157.5 before)
bottom_cap_z = housing_bottom_z - sheet_metal_thickness   # -32.9 (underside of disk top face at +1.2)
# bottom-cap drilled holes (angle, radius position, hole radius):
bottom_cap_holes = [
    (wire_hole_angle,       air_gap_mid_r, 4),
    (wire_hole_angle + 5,   air_gap_mid_r, 4),
    (tc_cable_hole_angle,   air_gap_mid_r, 3),
    *[(a, leg_hole_r, leg_hole_d / 2) for a in leg_angles],
]

# ── Cap shell (04a) ────────────────────────────────────────────────
cap_outer_r = mesh_outer_r + skirt_cap_lip   # 67.35 (04 / 08 skirts)
cap_inner_r = ceramic_inner_r               # 40.75
ceramic_grab_lip = 3
CAP_BOLT_Z = 59 + body_raise
CAP_BOLT_ANGLES = list(ring_screw_angles)
CAP_TAB_HALF_DEG = np.degrees(6.0 / cap_outer_r)    # ~12 mm-wide fingers
CAP_TAB_BOT = 55
CAP_BOLT_HOLE_R = 1.8                         # bolt-clearance bored in each finger (radial)

# hinge (placeholder) on the lid bolt at 257.5 deg since the 5-bolt rings (2026-11-12): the back bolt nearest the old
# 292.4 (the back, opposite the handle); 292.4 before
HINGE_ANGLE_DEG_1112 = 257.5                 # FAB_PACKAGE_2026-11-12 (and HINGE_2026-11-18): on the 257.5 lid bolt
# 2026-11-28 (Matt, 1:46 AM "Yes, make it real"): the hinge is centred in the slot-free arc, (218.50 + 6.54 + 360) / 2 = 292.5,
# on its OWN 2 radial M6 holes per leaf at 292.5 -/+ 6.0 (no longer on a ring bolt), each into a weld nut.
HINGE_ANGLE_DEG = 292.5
hinge_hole_angles = [HINGE_ANGLE_DEG - 6.0, HINGE_ANGLE_DEG + 6.0]   # 286.5, 298.5
# 2026-11-28: every M6 bolt (except 01's bottom row, loose nuts since later on 11-28) threads into a stainless M6 projection weld nut welded inside its part by Alice's shop
# (DIN 929 hex weld nut, A2 stainless: 10 across flats, 5 thick, corners up/down 11.55). Bore drawn Ø5.0 (thread minor).
weld_nut = dict(s=10.0, m=5.0, bore=5.0, spec="M6 hex projection weld nut, DIN 929, A2 (304) stainless")
HINGE_PIVOT_R = 81.5 - (24.6 - insulation_gap) - (4.4 - air_gap)   # 70.1 (77.5 on 2026-11-08, 81.5 before): moves with the outer tube
HINGE_PIVOT_Z = 97 + body_raise
HINGE_T_OFF = 14
HINGE_KN_LEN = 25/3                           # ≈ 8.333 each knuckle
HINGE_BARREL_OUTER_R = 4                       # Ø8 barrels
HINGE_BARREL_BORE_R = 2.6                       # Ø5.2 bore for the Ø5 pin
HINGE_FINGER_HALF_DEG = np.degrees(13.0 / cap_outer_r)

# ── Hold-down ring (04b) — flat web + 3 hanging walls ──────────────
HD_WEB_TOP = housing_top_z - sheet_metal_thickness    # 89.8
HD_GRAB_LIP_DROP = 3.0       # bore lip, at ceramic_inner_r
HD_FLAP_DROP = 10.0          # ceramic-OD flaps, at ceramic_outer_r
HD_EDGE_WALL_DROP = 6.0      # chamber-edge wall, at housing_inner_r
HD_WEB_DROP = 2.0            # flat web thickness band

# ── Hinge pin (05) ─────────────────────────────────────────────────
HINGE_PIN_R = 2.5            # Ø5 rod
HINGE_PIN_LEN = 30

# ── Convenience: principal manufacturing dimensions (for the report)
PRINCIPAL_DIMS = {
    "Inner tube ID (mm)": round(2*housing_inner_r, 2),
    "Inner tube OD (mm)": round(2*housing_outer_r, 2),
    "Outer tube ID (mm)": round(2*mesh_inner_r, 2),
    "Outer tube OD (mm)": round(2*mesh_outer_r, 2),
    "Outer tube height (mm)": round(mesh_height, 2),
    "Body raise above the seat, R2 (mm)": body_raise,
    "Ceramic stack, seat to cap top (mm)": ceramic_stack_real,
    "Sheet thickness outer (mm)": sheet_metal_thickness,
    "Sheet thickness inner (mm)": inner_sheet_thickness,
    "Glass slot W x D (mm)": f"{slot_width} x {slot_depth}",
    "Slot centers (deg)": [round(a, 2) for a in slot_positions],
    "Perf hole dia (mm)": 2*perf_hole_r,
    "Perf pitch (mm)": perf_spacing,
    "M6 hole dia (mm)": round(2*ring_screw_hole_r, 2),
    "M6 ring z-levels (mm)": [z for _, z in ring_screw_sets],
    "M6 ring angles (deg)": [round(a, 1) for a in ring_screw_angles],
    "Bottom cap blank dia (mm)": round(2*bottom_cap_outer_r, 2),
    "Bottom cap lip height (mm)": bottom_cap_lip_height,
    "Top cap 05 ring OD (mm)": round(2*top_cap_edge_r, 2),
    "Ring width ceramic OD to top cap edge (mm)": round(top_cap_edge_r - ceramic_outer_r, 2),
    "Bottom cap 04 / lid disk 08 OD (mm)": round(2*cap_outer_r, 2),
    "Hinge barrel dia (mm)": 2*HINGE_BARREL_OUTER_R,
    "Hinge pin dia x len (mm)": f"{2*HINGE_PIN_R} x {HINGE_PIN_LEN}",
}

if __name__ == "__main__":
    import json
    print(json.dumps({k: (v if not isinstance(v, list) else v) for k, v in PRINCIPAL_DIMS.items()}, indent=2, default=str))

# ── 2026-12-18 (Matt approved, one at a time; FAB_PACKAGE_2026-12-18) ───────────────────────────────────────────────
# 03 outside diameter 121.3 -> 120.3: plate edge AND bolt wall 0.7 inside 01's bore (0.2 before); the 5 seat bolts centre it,
# the raised core seat (r 36.25-47.25) does not change.
gap03_1218 = 0.7
# 05 top cap: its bolt holes to 01 (5 tabs + the 2 hinge-pad holes) become vertical slots, same Ø6.6 width, 2.0 longer,
# running DOWN from the old hole (the cap sits on the tube tops, so it can only ride UP on a taller core).
cap_slot_dz = 2.0
# 04 bottom cap: one Ø4.5 hole per heater lead for a stainless P-clip (MG wire strain relief, under the floor), 18 mm
# inboard of each Skutt insulator on the line the wire takes to the tray grommet: r 22 at 143 / 182.5 deg.
pclip_holes04 = [(143.0, 22.0), (182.5, 22.0)]
pclip_hole_d = 4.5
# Thermal fuse (~930 F, 1 per oven) on the INSIDE face of 01, low by the bottom of the coil, at 160 deg (between the two
# 03 lead holes 145 / 173, away from every bolt, sleeve, slot and the hinge). Holes in 01 (my read for sizes):
#   Ø3.4 at 154 deg z 26 : M3 screw for a small stainless P-clip holding the fuse body upright against 01 at 160 deg
#   Ø4.5 at 160 deg z 14 : both fuse leads out into the 01-02 air gap (fibreglass sleeved)
#   Ø4.5 at 160 deg z -16: leads back in, below 03's plate, into the 03-04 chamber where the heater splices are
fuse_angle = 160.0
fuse_holes01 = [(154.0, 26.0, 3.4), (160.0, 14.0, 4.5), (160.0, -16.0, 4.5)]   # (deg, z, Ø)
fuse_body = (4.5, 13.0, 26.0)                                                    # Ø, length, centre z (envelope for checks)
# Feet: stainless commercial feet (NOT ceramic): height 38.1 ±0.3, through hole 5.5-5.8, 3 per oven.
# Ring bolts (25): M6 x 16, A2, button head Allen socket (Matt buys). Stack head seat -> far end of the nut is 11.0-11.7 on every
# ring (checked in Scripts/check_2026-12-18.py), so 16 puts the tip 4.3-5.0 past the nut, clear of everything inside.
ring_bolt_len = 16.0
