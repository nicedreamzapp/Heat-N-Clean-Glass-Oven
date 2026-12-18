"""Writes PARTS_LIST.md from FAB_PACKAGE_2026-11-28 (sizes measured from each STEP).  Run: .venv-cad/bin/python Scripts/make_parts_list.py"""
import os, sys, math
from build123d import *
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; TAG="2026-12-18"; P=R+f"FAB_PACKAGE_{TAG}/STEP/"
rows=[("01","Inner Wall Tube","内壁管","0.8 mm 430 SS or aluminized steel (whichever is cheaper)","ID 121.7 / OD 123.3, h 125.36, 4 glass slots 13.3, 17 M6 holes (5 per ring at 41.5 + n × 72° + 2 hinge at 286.5/298.5°); WELDMENT: 7 M6 weld nuts welded inside (top 5, hinge 2), the bottom 5 holes are bare inside (loose nuts); 17 spacer sleeves (15) spot-welded outside (bottom 5, seat 5, top 5 + hinge 2); 3 thermal fuse holes (Ø3.4 at 154° z 26, Ø4.5 at 160° z 14 and z -16)"),
("02","Outer Perforated Tube","外冲孔管","1.2 mm 304 SS","ID 129.3 / OD 131.7 (air gap 3.0), h 125.36, Ø4 @ 6 mm perforation (68 per row), 4 slots 10.5, 17 M6 holes (15 + 2 hinge)"),
("03","Support Ring","支撑环","0.8 mm 430 SS or aluminized steel (whichever is cheaper)","OD 120.3 (0.70 a side in 01, since 2026-12-18), raised ceramic seat r 36.25-47.25, 5 M6 in the bolt wall; WELDMENT: 5 M6 weld nuts welded inside the bolt wall; no leg holes; heater lead holes Ø10 at 145/173°, TC hole Ø6.4 at 315°, all r 53.5"),
("04","Bottom Cap","底盖","1.2 mm 304 SS","OD 134.7, skirt 17.2, 5 M6, 3 leg holes Ø5.5 on Ø108, 3 Skutt insulator holes Ø12 at r 40: 143/182.5° heater leads, 314.6° thermocouple; 2 P-clip holes Ø4.5 at r 22 (143/182.5°)"),
("05","One-Piece Top Cap","一体顶盖","1.2 mm 304 SS","ring OD 134.5, outer skirt (lip), 5 bolt tabs + hinge pad (28 wide at 292.5°, 2 M6), 4 grooves, 48 vents Ø3.0 on Ø126.3; the 7 bolt holes to 01 (5 tabs + 2 hinge pad) are vertical slots Ø6.6 x 8.6, 2 mm longer downward, so the cap can ride up to 2 mm on a taller core"),
("06","Lid Inner Tube","盖子内管","0.8 mm 430 SS or aluminized steel (whichever is cheaper)","ID 121.7 / OD 123.3, h 34.2, 12 M6 holes (10 + 2 hinge); WELDMENT: 5 M6 weld nuts welded inside (upper lid ring); 12 spacer sleeves (15) spot-welded outside (lower lid 5 + hinge 2, upper lid 5)"),
("07","Lid Outer Perforated Tube","盖子外冲孔管","1.2 mm 304 SS","ID 129.3 / OD 131.7, h 34.2, Ø4 @ 6 mm perforation, 12 M6 holes (10 + 2 hinge)"),
("08","Lid Top Disk","盖子顶盘","1.2 mm 304 SS","OD 134.7, skirt 14.2, 5 M6, 2 handle holes Ø4.5"),
("09","Lid Ceramic Holder","盖子陶瓷托架","0.8 mm 430 SS or aluminized steel (whichever is cheaper)","plate OD 131.6, bolt wall Ø121.3 (7 M6: 5 + 2 hinge at 274.1/310.9°), lip Ø128.9, 48 vents Ø3.0 on Ø126.3 (= 05), ceramic lid disk pocket; WELDMENT: 7 M6 weld nuts welded inside the bolt wall"),
("10","Lid Handle","提手","Ø8 304 SS rod","2 posts, M4 tapped 10 deep"),
("H1","Hinge Body Leaf","合页本体页","304 SS","at 292.5° on the 05 hinge pad, 28 wide, 2 radial M6 (286.5/298.5°) with Ø13 spot faces, both slotted 2 mm longer downward (rides up with 05), 2 outer knuckles Ø12"),
("H2","Hinge Lid Leaf","合页盖子页","304 SS","middle knuckle Ø12 + 2 side wings, 2 radial M6 (274.1/310.9°) into the 09 weld nuts"),
("H3","Hinge Pin","合页销","Ø6 304 SS rod","29 long + Ø10 x 1.5 head; H1 holes Ø6.1, H2 Ø6.4"),
("15","Spacer Sleeve (29 per oven, 2,900 for 100, supplied welded on 01 / 06 by the factory)","不锈钢隔套（每台 29 个，100 台 2,900 个，工厂焊在 01 / 06 上）","304 SS","OD 10.0 ±0.2, ID 7.0 (6.9-7.2), length 2.0 +0/-0.1, ends flat; 2-3 spot welds, no fillet; spot-welded to the outside of 01 (17: bottom 5, seat 5, top 5 + 2 hinge) and 06 (12: lower lid 5 + 2 hinge, upper lid 5), centred on each hole, hole clear; 2.0 in the 3.0 air gap so 02 / 07 slide over (1.00 at the centre, 0.80 at the corners). Size shown is the loose sleeve; it is also inside the 01 / 06 files. Replaces the C5 ceramic spacer ring (removed 2026-12-07)"),
("14","Tray","托盘","0.8 mm 430 SS, plain mill finish","pressed tray 270 × 170, R35 corners, 7 mm lip turned up with a Ø2.4 rolled edge, 14.2 mm skirt turned down (set in 5 mm, edge at z -86), oven axis 85 from one end (100 mm shelf); 3 leg holes Ø5.5 (M5) on Ø108 at 5.5/125.5/245.5°; Ø16 centre hole for the grommet; 20 × 10 arched cable notch in the back of the skirt (270°); deck top z -71.0 so the 38.1 mm (1.5 in) feet meet the 04 floor exactly")]
out=[f"# Parts list ({TAG})","",f"Generated from `FAB_PACKAGE_{TAG}` (the only current machining files, see [CURRENT.md](CURRENT.md)) by `Scripts/make_parts_list.py`. Sizes in mm; overall size and volume measured from each STEP file.","",
"Every M6 bolt except 01's bottom row threads into a stainless M6 projection weld nut (DIN 929, A2) that Alice's shop welds inside its part: 24 total (01 ×7, 03 ×5, 06 ×5, 09 ×7); the parts ship separate and are assembled in the US. 01's bottom 5 bolts take 5 loose M6 nuts (ISO 4032, A2), no washers, held from above through 03's Ø72.5 hole; 03 slides up into 01 from the open bottom. The hinge H1/H2/H3 is centred at 292.5° on its own 2 bolts per leaf. Build plan: [FAB_PACKAGE_2026-12-18/BUILD_PLAN.md](FAB_PACKAGE_2026-12-18/BUILD_PLAN.md).","",
"The top cap ring (ceramic OD to the 05 cap edge) is 20.0 mm so the smallest glass slurper fits: insulation 14.6, air gap 3.0, 05 edge 0.4 past the outer tube. The real ceramic stack (core 90.4 + base plate 4.9 = 95.3) ends flush with the 05 cap top. 5 M6 bolts per ring at 41.5/113.5/185.5/257.5/329.5°, between the 4 glass slots; hinge centred at 292.5°; 3 legs 120° apart at 5.5/125.5/245.5° with M5 leg screws.","",
"| # | Part | 零件 | Material | Key sizes | Overall (x × y × z) | Volume cm³ |","|---|---|---|---|---|---|---|"]
for no,en,zh,mat,key in rows:
    fn=[f for f in os.listdir(P) if f.startswith(no+"_")][0]; s=import_step(P+fn); bb=s.bounding_box()
    out.append(f"| {no} | {en} | {zh} | {mat} | {key} | {bb.max.X-bb.min.X:.1f} × {bb.max.Y-bb.min.Y:.1f} × {bb.max.Z-bb.min.Z:.1f} | {s.volume/1000:.2f} |")
out+=["","We supply (not in the machining package):","","| Item | Qty | Size |","|---|---|---|",
"| Ceramic heater core | 1 | Ø92.5 / Ø81.5, 90.4 tall (measured), 4 glass slots 10.5 |",
"| Ceramic base disk | 1 | Ø92.5, 4.9 thick (core + base = 95.3, measured) |",
"| Ceramic lid disk | 1 | Ø92.5 with raised centre |",
"| Stainless feet, commercial, NOT ceramic (not bought yet) | 3 (300 for 100) | 38.1 ±0.3 (1.5 in) tall, through hole Ø5.5-5.8; on Ø108 leg circle at 5.5/125.5/245.5° (120° apart), M5 leg screws |",
"| M6 bolts, A2 stainless | 29 | 25 ring bolts M6 x 16 (5 per ring × 5 rings, 41.5° + n × 72°) + hinge: 2 × M6 x 16 (H1) + 2 × M6 x 18 (H2). 24 thread into weld nuts, the 5 bottom bolts of 01 take loose nuts (next row) |",
"| M6 projection weld nuts, DIN 929, A2 stainless | 24 | welded by Alice's shop inside 01 (7), 03 (5), 06 (5), 09 (7); part of those parts in the files |",
"| Loose M6 hex nuts, ISO 4032, A2 stainless (10 AF x 5.2), no washers | 5 | on 01's bottom bolt row (z -24); held from above through 03's Ø72.5 hole |",
"| Ceramic insulation fabric | as needed (packed) | white ceramic fibre, packed tight with a tool in 3 places, in this order: under the ceramic base disk before it goes on (through 03's Ø72.5 centre hole down to the 04 floor); then, after the base disk AND the wound core are in, the ring around the base disk and the bottom of the coil (base disk to the 01 wall, 14.6 mm); then all around the coil and kanthal up under the cap ring right before the top cap goes on (14.6 mm gap, 9.6 mm at each top weld nut); no pre-cut pad |",
"| M4 screws | 2 | handle |",
"| Leg screws M5 x 50 | 3 | socket head ISO 4762, A2 stainless, + M5 x 25 x 1.5 penny washer + M5 nut under the tray |",
"| M5 x 25 x 1.5 penny (repair) washers, A2 stainless | 3 | under the 0.8 mm tray at each leg screw, spread the clamp |",
"| Silicone U-channel edge trim, black (stock colour), high-temp, for 1-2 mm panel | about 0.8 m (2.6 ft) per tray (skirt edge 789 mm around) | pushed onto the tray skirt's bottom edge, the tray stands on it; gap at the cable notch |",
"| Silicone panel grommet for a Ø16 hole, ~1 mm panel | 1 | in the tray's centre hole; the heater leads + thermocouple go down through it |","",
"Heater wiring (details and sources: [Wiring/Heater_Leads.md](Wiring/Heater_Leads.md), [Controller_Setup_Guide.md](Controller_Setup_Guide.md)):","","| Item | Qty | Size |","|---|---|---|",
"| Kanthal coil on the C1 core, doubled + twisted cold leads | 1 coil, 2 leads | last ~70 mm of each lead folded in half and twisted (Kanthal A1, 0.81 mm (20 AWG), 0.86 ohm/ft (2.81 ohm/m); 30 turns on C1 = about 28.5 ft of wire, about 24.5 ohms, about 590 W / 4.9 A at 120 V) |",
"| Porcelain beads, tapered (uxcell, Amazon B07WLWXHWS) | 10-12 per lead | measured OD 7.4, bore 3.2, ~7 long; pass 03's Ø10 lead holes (r 53.5, 145/173°) |",
"| High-temp butt splice, 12-10 AWG (Crimp Supply, Amazon B00NV6QXII) | 2 | about Ø6; kanthal in one end, MG wire in the other, crimped on the bench; sits in the 25 mm 03-04 chamber |",
"| MG high-temp wire, 14 AWG, 450 °C (KToyeang, Amazon B0D8BB2XW6) | 2 runs | fine under about 1500 W at 120 V |",
"| Skutt porcelain insulator ELPINS (The Ceramic Shop) | 3 | Matt owns 4; measured body Ø11.3, bore Ø5.0, lip Ø22.3 (length not measured); in 04's Ø12 holes at r 40: 143/182.5° heater leads, 314.6° thermocouple, lip on the floor |",
"| Stainless P-clip + M4 x 8 A2 screw + nyloc nut | 2 | strain relief on each MG wire just below its insulator: under the 04 floor on its own Ø4.5 hole (r 22, 143/182.5°) |",
"| K-type thermocouple, threaded tip | 1 | screwed into the core temp hole (Ø6.4 at 314.6°), thin braided cable out through 03's Ø6.4 hole and the 3rd Skutt insulator in 04; snip both forks (red + blue), feed through, re-crimp the spare forks from the TC kit, same colour on the same wire |",
"| Thermal fuse | 1 | ~930 °F, on the inside face of 01 at 160°, low by the coil, held by a small stainless P-clip on an M3 x 6 A2 screw + thin nut (01 hole Ø3.4); leads out and back in through 01's two Ø4.5 holes via the air gap to the 03-04 chamber, in series in one heater lead |",
"| Ground ring terminal, M5, stainless | 1 | on one leg screw under its nut + penny washer, under the tray (no extra hole) |",""]
open(R+"PARTS_LIST.md","w",encoding="utf-8").write("\n".join(out)); print("parts list ok")
