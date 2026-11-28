Heat & Clean Glass Oven: machining files, 2026-11-28
Replaces every earlier package, including 2026-11-12. Metal parts only; we supply all ceramics.
14 parts: 01-10, 14, and the real hinge H1 / H2 / H3 (replaces the placeholder strap 11 and pin 13).
Build plan, old way vs new way: BUILD_PLAN.md in this folder.

LATEST, 2026-11-28 (updated later the same day): WELD NUTS AT EVERY BOLT EXCEPT 01'S BOTTOM ROW, HINGE MOVED TO 292.5 DEG
  WELD NUTS. Every M6 bolt except 01's bottom row now threads into a stainless M6 projection weld nut that your shop
  (Alice) welds to the inside face of the part. The parts ship to us separate; all assembly happens in the US. Every bolt
  goes in from the outside and can come back out for service. In the STEP / STL the nut is part of its part (a weldment,
  one solid). 01's bottom row (5 bolts, z -24.0) has NO weld nuts: those 5 bolts take loose ISO 4032 M6 hex nuts, A2
  stainless (10 AF x 5.2), no washers, that we hold from above through 03's Ø72.5 centre hole during assembly.
  Spec: M6 hex projection weld nut, DIN 929, A2 (304) stainless, 10 across flats, 5 thick, one corner straight up (on 09: flats up),
  centred on the bolt hole, face on the inside face of the wall. The files show the Ø6.6 clearance hole; if your weld
  nut has a pilot, open the hole in that one wall to the pilot diameter.
    01 Inner Wall Tube       7 weld nuts: top ring 5 (z 61.66), hinge 2 (z 61.66, 286.5 / 298.5 deg); bottom ring holes stay bare
    03 Support Ring          5 weld nuts on the inside of the bolt wall (seat ring, z 2.15)
    09 Lid Ceramic Holder    7 weld nuts on the inside of the bolt wall: lower lid ring 5 + hinge 2 (z 102.86, 274.1 / 310.9 deg)
    06 Lid Inner Tube        5 weld nuts (upper lid ring, z 122.86)
    Total 24 weld nuts (01 x7, 03 x5, 06 x5, 09 x7). Bolts: 25 ring bolts + 4 hinge bolts = 29 (5 of them use loose nuts). Ring bolt angles unchanged: 41.5 / 113.5 / 185.5 / 257.5 / 329.5 deg.
  ASSEMBLY (here in the US, not at your shop): 03 (r 60.65) cannot go into 01 from the top because 01's top and hinge weld
  nuts reach in to r 55.9. Since 01's bottom row is bare, 03 slides UP into 01 from the open bottom to its seat holes.
  Nothing has to be welded in a special order: weld the nuts into each part, then ship every part separate.
  HINGE. The hinge is now real (H1 body leaf, H2 lid leaf, H3 pin, all 304 stainless) and centred at 292.5 deg, the
  middle of the arc with no glass slot (slots at 218.5 and 6.5 deg), opposite the handle. It used to sit on the 257.5 deg
  lid bolt. Each leaf has its OWN 2 radial M6 holes with weld nuts:
    H1 body leaf    2 x M6 x 16 at 286.5 / 298.5 deg, z 61.66: through H1 (Ø13 spot face), the new 05 hinge pad, 02, the
                    top ceramic spacer, 01 -> weld nuts in 01 (top ring hinge pair)
    H2 lid leaf     2 x M6 x 18 at 274.1 / 310.9 deg, z 102.86: through the two side wings of H2, 07, the lower lid
                    ceramic spacer, 06, the 09 wall -> weld nuts on 09 (the holes sit in wings beside the knuckles,
                    because a bolt head under the knuckles would hit the body knuckles)
    H3 pin          Ø6 x 29 with a Ø10 x 1.5 head; H1 holes Ø6.1, H2 holes Ø6.4; pivot r 73.55, z 94.86 (the seam)
  Parts that change: 01, 02 (+2 holes), 03, 05 (hinge pad: the skirt carried down to the tab bottom, 28 wide at 292.5 deg,
  2 holes), 06 (+2 holes), 07 (+2 holes, perforation skipped around them), 09, H1, H2, H3. 04, 08, 10, 14 do not change.
  Checked in CAD: every STEP one solid; no part touches another; every bolt shank lines up with its holes and weld nut;
  the lid opens 15 to 135 deg with nothing touching. Weld nut to ceramic core 9.65 mm (01 top), 8.65 (03 seat).


EARLIER, 2026-11-12 (5:19 AM): THE 3 LEGS EVENLY 120 DEG APART AGAIN, M5 LEG SCREWS
  Legs at 5.5 / 125.5 / 245.5 deg, still r 54 (Ø108 leg circle). This replaces the uneven 77.5 / 221.5 / 293.5 below.
  With 5 bolts per ring (72 deg) and 3 legs (120 deg), the best a leg can be from its nearest bolt is 12 deg; that is
  too tight for an M6 screw head beside an M6 nut, so the leg screws are now M5 (M5 x 40 socket head cap screw,
  ISO 4762, A2 stainless, head Ø8.5, + M5 washer + nut under the tray). Nearest gap: screw head to a bottom bolt nut 2.6 mm.
  03 Support Ring, 04 Bottom Cap, 14 Steel Tray: 3 leg holes Ø5.5 (were Ø6.6) at 5.5 / 125.5 / 245.5 deg, r 54.
  14 Steel Tray: sits 1.2 mm lower, so the 25 mm ceramic feet fit exactly between the tray and the 04 floor
  (they were drawn 1.2 mm into the 04 floor). The open space inside the base does not change. Nothing else changes.

EARLIER, 2026-11-12 (later the same day): 5 BOLTS PER RING instead of 6
  Every bolt ring (top, bottom, seat, lower lid, upper lid) now has 5 M6 bolts, evenly spaced 72 deg apart, each one
  centred between the 4 glass slots (slots at 6.5 / 77.2 / 147.8 / 218.5 deg). Bolt angles, the same on every ring:
  41.5 / 113.5 / 185.5 / 257.5 / 329.5 deg (were 6 at 52.4 + n x 60). Each bolt is at least 33 deg from a glass slot.
  Total 25 M6 bolts + nuts (was 30). Bolt heights, hole sizes and diameters do not change.
  01, 02 Tubes                 5 M6 holes per ring (15 per tube; 06, 07: 10)
  03 Support Ring              5 seat bolt holes. Heater lead holes moved to 160 / 170 deg (were 185 / 195: the new
                               185.5 bolt would sit on them); thermocouple hole stays at 315 deg; all r 53.5.
                               Leg holes moved to 77.5 / 221.5 / 293.5 deg, still r 54 (were 40 / 160 / 280: the leg
                               at 40 sat under the 41.5 bolt). They are midway between bolts.
  04 Bottom Cap                5 M6 in the skirt; leg + wire holes as 03.
  05 One-Piece Top Cap         5 bolt tabs (were 6), at the bolt angles. Vents not changed (none near a tab).
  07 Lid Outer Perf. Tube      perforation holes next to the bolt holes follow the new bolt angles.
  08 Lid Top Disk, 09 Holder   5 bolt holes each.
  11 Hinge Strap, 13 Pin       on the lid bolt at 257.5 deg (was 292.4). Still a placeholder for your stock hinge.
  14 Steel Tray                3 leg holes at 77.5 / 221.5 / 293.5 deg, r 54.
  Ceramic spacer rings (we supply): 5 holes each.
  The table below (2026-11-12 first version) still gives every size; its bolt, leg and wire hole angles are replaced by these.

What changed on 2026-11-12 (since 2026-11-08 R2), and why:
  Our smallest glass slurper is only 21 mm from bowl to bend, and it has to sit across the top cap ring. The ring (from
  the ceramic outside edge to the outside edge of the 05 top cap) was 28.4 mm. It is now 20.0 mm.
  How: the side insulation is 14.6 mm (was 20.6), the air gap between the tubes is 3.0 mm (was 4.4), and the 05 top cap
  edge is 0.4 mm past the outer tube (was 1.4). Heights, sheet thicknesses, hole sizes, glass slot widths, bolt angles and
  bolt heights, the ceramic core and the ceramic lid disk do NOT change.

  Part                         2026-11-08 R2                 2026-11-12
  01 Inner Wall Tube           ID 133.7 / OD 135.3           ID 121.7 / OD 123.3
  02 Outer Perforated Tube     ID 144.1 / OD 146.5           ID 129.3 / OD 131.7
                               76 holes per row              68 holes per row (same Ø4, same 6 mm pitch, same rows)
  03 Support Ring              OD 133.3, bolt wall 131.7     OD 121.3, bolt wall 119.7
                               raised seat r 36.25-52        raised seat r 36.25-47.25: the step wall is now on the
                                                             centering wall line (one wall, r 46.45-47.25, down to the plate
                                                             and up around the ceramic base disk), to make room for:
                               leg holes on Ø120 (r 60)      leg holes on Ø108 (r 54)
                               wire holes r 58, 180/190/315  wire holes r 53.5 at 185 / 190->195 / 315 deg (the old r 58
                                                             would cut the bolt wall; the 2 heater lead holes turn 5 deg so
                                                             they clear the seat bolt and nut at 172.4 deg)
  04 Bottom Cap                OD 149.5                      OD 134.7 (skirt stays 1.5 past the outer tube: it carries the
                                                             bottom bolts, a 1.2 sheet cannot fit in 0.4)
                               leg + wire holes as 03        leg + wire holes as 03 (Ø108; r 53.5 at 185/195/315)
  05 One-Piece Top Cap         ring OD 149.3, width 28.4     ring OD 132.5, width 20.0 (0.4 past the outer tube)
                               skirt outside the outer tube  NO outer skirt any more (no room for a 1.2 sheet + clearance in
                                                             0.4). The 5 bolt tabs (72° apart) still come down OUTSIDE the outer tube
                                                             (14 wide, 1.2, 0.2 off the tube, outer face Ø134.5): they are
                                                             ears of the flat ring bent down to the top bolts.
                               4 grooves 25.1 long           4 grooves 17.7 long (still end just short of the outer tube)
                               inner sleeve 131.7/133.3      inner sleeve 119.7/121.3
                               48 vents Ø3.5 on Ø139.7       48 vents Ø3.0 on Ø126.3 (Ø3.0 = the new 3.0 air gap; Ø3.5 would
                                                             not fit). Same 48 angles.
  06 Lid Inner Tube            ID 133.7 / OD 135.3           ID 121.7 / OD 123.3
  07 Lid Outer Perf. Tube      ID 144.1 / OD 146.5           ID 129.3 / OD 131.7, 68 holes per row
  08 Lid Top Disk              OD 149.5                      OD 134.7 (skirt stays 1.5 past the outer tube, as 04)
  09 Lid Ceramic Holder        plate OD 146.4                plate OD 131.6
                               wall 131.7/133.3              wall 119.7/121.3
                               lip 142.1/143.7               lip 127.3/128.9
                               48 vents Ø3.5 on Ø139.7       48 vents Ø3.0 on Ø126.3, lined up with 05. The Ø3.0 now cuts
                                                             right through the small outer lip at each hole; the lip stays
                                                             between the holes and still locates 07.
  10 Lid Handle                not changed
  11 Hinge Strap, 13 Pin       moved in 7.4 mm with the lid outer tube (pivot r 70.1, was 77.5). Still a placeholder.
  14 Steel Tray                leg holes r 60                leg holes r 54 (Ø108). Outline not changed.
  Ceramic spacer rings (we supply): ID 124.1 / OD 129.3 (were 136.1 / 144.1), 10 mm tall (the bottom ring 12.7 mm since 2026-11-28, see below), wall 2.6 (was 4.0).
  Bolts: same 30 x M6, same angles and heights. The stack through the walls is 1.4 mm thinner, so the same bolts stick
  1.4 mm further past the nut (or use bolts 1-2 mm shorter).

  Please check on the next print: the top cap ring, measured from the ceramic edge to the cap edge, should be 20.0 mm.

Earlier change, 2026-11-08 R2 (still true, diameters now as above):
  We measured the REAL ceramic with calipers: the heater core is 90.4 mm tall (the same as your 10/21 measurement) and
  core + ceramic base plate together are 95.3 mm. In the last package the room from the ceramic seat (03, z -0.44) to the
  top of the 05 top cap was only 92.64 mm, so the real ceramic stood 2.66 mm ABOVE the top cap and the lid could not close.
  (The 10/16 seat raise was based on a gap measured on the plastic print, not on the real ceramic.)

  Fix: the body is 2.66 mm taller ABOVE the seat. The ceramic top is now exactly flush with the top of the 05 top cap
  (seat z -0.44 + 95.3 = cap top z 94.86).

  ONLY 01 AND 02 CHANGE SHAPE:
  01 Inner Wall Tube           height 122.7 -> 125.36 (+2.66, longer at the top). Top bolt ring (6 x M6) z 59 -> 61.66.
                               4 glass slots (13.3 wide) 2.66 higher: bottom z 65.86 -> 68.52.
  02 Outer Perforated Tube     height 122.7 -> 125.36 (+2.66, longer at the top). Top bolt ring z 59 -> 61.66.
                               4 glass slots 2.66 higher: bottom z 67.5 -> 70.16 (slot depth 23.5 from the top: same).
                               Perforation the same (Ø4, 6 mm pitch, same 12 rows, 76 per row); the 8 middle rows move up
                               1.33 so they stay evenly spaced in the taller wall, the top 2 rows move up 2.66.
  SAME PARTS, 2.66 mm HIGHER (no new drawing needed):
  05 Top Cap, 06, 07, 08, 09, 10 Handle, 11 + 13 Hinge, the top spacer ring, both lid spacer rings, and the top bolts and
  both lid bolt rows (z 100.2 / 120.2 -> 102.86 / 122.86). The 05 grooves keep their depth, so their bottoms (z 69.92) still
  meet the ceramic slots, which are measured from the ceramic top. The lid still sits on the cap; the 09 vents still line up
  with the 05 vents.
  NOT CHANGED: 03 Support Ring (the seat stays at z -0.44), 04 Bottom Cap, 14 Tray, the feet, leg screws, wire holes, the
  bottom and seat bolt rings, the insulation under the ceramic, all diameters, sheet thicknesses and hole sizes.
  Bolts: same M6 bolts, same lengths.

Earlier change, 2026-11-08 (first package, still true):
  A glass terp slurper has to sit across the top cap ring: its bowl goes in the chamber and its male joint hangs
  outside. The slurper's gap between bowl and joint is 31.0 mm, but the top cap ring on your plastic print measured
  33.8 mm. So the whole oven gets 8 mm smaller in diameter (4 mm smaller in radius). The ring becomes about 29.8 mm.

  How: the insulation between the ceramic heater and the inner tube is 4 mm thinner (20.6 mm, was 24.6 mm).
  The ceramic heater core and the ceramic lid disk do NOT change. Every metal part outside the ceramic moves in 4 mm.
  Sheet thickness, hole sizes, slot widths, perforation (Ø4 at 6 mm pitch), and all heights did NOT change then (R2 above
  changes the heights above the seat).
  The air gap between the two tubes does not change (4.4 mm). The bolts are the same length.

  Part                         Old (2026-10-16)              New (2026-11-08)               Change
  01 Inner Wall Tube           ID 141.7 / OD 143.3           ID 133.7 / OD 135.3            -8.0 dia
  02 Outer Perforated Tube     ID 152.1 / OD 154.5           ID 144.1 / OD 146.5            -8.0 dia
                               80 holes per row              76 holes per row (6 mm pitch kept)
  03 Support Ring              OD 141.3, bolt wall 139.7     OD 133.3, bolt wall 131.7       -8.0 dia
                               leg holes on Ø128 (r 64)      leg holes on Ø120 (r 60)        -8.0 dia
                               (raised seat r 36.25-52 and the 3 wire holes at r 58: NOT changed)
  04 Bottom Cap                OD 157.5                      OD 149.5                        -8.0 dia
                               leg holes on Ø128             leg holes on Ø120               (wire holes not changed)
  05 One-Piece Top Cap         OD 157.3 (tabs 157.9)         OD 149.3 (tabs 149.95)          -8.0 dia
                               ring width ceramic to edge 32.4   28.4                        -4.0
                               4 grooves 29.1 long           4 grooves 25.1 long             -4.0 each
                               inner sleeve 139.7/141.3      131.7/133.3; vents on Ø147.7 -> Ø139.7
  06 Lid Inner Tube            ID 141.7 / OD 143.3           ID 133.7 / OD 135.3            -8.0 dia
  07 Lid Outer Perf. Tube      ID 152.1 / OD 154.5           ID 144.1 / OD 146.5            -8.0 dia
  08 Lid Top Disk              OD 157.5                      OD 149.5                        -8.0 dia (handle holes not changed)
  09 Lid Ceramic Holder        OD 154.4, wall 139.7/141.3    OD 146.4, wall 131.7/133.3      -8.0 dia
                               lip 150.1/151.7               lip 142.1/143.7  (ceramic lid disk pocket NOT changed)
                               NEW: 48 vent holes Ø3.5 in the plate at r 69.85 (Ø139.7), at exactly the same
                               angles as the 48 vent holes in 05, so air goes straight up through both when the lid
                               is closed. The outer lip has a small notch at each hole (0.55 mm deep) so it clears the
                               Ø3.5; the lip stays everywhere else and still locates 07.
  10 Lid Handle                not changed
  11 Hinge Strap, 13 Pin       moved in 4 mm with the lid bolt at 292.4 deg (hinge pivot r 77.5, was 81.5)
  14 Steel Tray                3 leg holes moved in to r 60 (were r 64). Outline not changed.
  Ceramic spacer rings (we supply): ID 136.1 / OD 144.1 (were 144.1 / 152.1), heights not changed.
  All 6 bolt lines are at the same angles (52.4 deg + n x 60) and heights; only their radius moved in 4 mm.

  Please check on your next print: the top cap ring, measured the same way as the 33.8 mm, should now be about 29.8 mm.

Earlier change, 2026-10-16 (still true, sizes now as above):
  Your plastic print on the real ceramic showed the ceramic top 5.06 mm BELOW the top of the 05 top cap, and the
  ceramic glass slots about 5.3 mm deeper than the metal grooves. The ceramic does not change. We want the ceramic
  top FLUSH with the top of the metal top cap, so the lid sits flat. So only the metal changes:

  03 Support Ring: the middle of the ring (where the ceramic sits, r 36.25 to r 52) is raised 5.06 mm, with a short
     0.8 mm step wall at r 52. The ceramic seat is now at z -0.44 (was -5.5). The centering wall moves up with it.
     Still ONE part. The outer part of the ring, the 6 seat bolt holes, the 3 leg holes and the 3 wire holes do NOT
     move, so 02, 04, the bolts and the tray did not change then.
  05 Top Cap: the 4 metal glass grooves are 0.24 mm deeper (inside bottom z 67.26, was 67.5), so each groove bottom
     meets the ceramic slot bottom after the raise (5.3 - 5.06 = 0.24). Everything else on the cap is the same.
  01 Inner Wall Tube: the 4 glass slots (13.3 wide, round bottom) go 0.24 mm lower with the grooves, keeping 0.2 mm
     clearance around each groove.
  09 Lid Ceramic Holder: the pocket and top shelf that hold the ceramic lid disk are 1.2 mm higher. The ceramic lid
     disk now sits on the flush ceramic top: its flat face is level with the bottom of the lid, flush with the metal
     around it; only the raised centre goes into the ceramic.

Look at the 3D first:
  Base:  https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-base-full.html
  Lid:   https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-lid-full.html
  Whole oven, lid open: https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-complete.html

Earlier changes (already in the 2026-09-28 files, still true):
  05 Top Cap: ONE piece (not shell + ring). Flat top sits on the tube tops, open in the middle over the ceramic core.
  05 Top Cap: each of the 4 glass slots has a metal groove the exact shape of the ceramic slot (10.5 mm wide, round R5.25 bottom; depth updated 2026-10-16, see top) welded under the cap, flush with the ceramic slot and butted right against the ceramic. ONE groove per slot, from the ceramic straight out to the outer tube. The inner tube's 4 glass slots are widened (13.3 mm, round bottom) so the groove passes through, so the insulation is never open and the cap stays one piece.
     Sleeves hug the ceramic, the inner tube and the outer tube. 5 tabs, 72° apart, come down the outside and bolt through the
     top bolts. 4 glass slots straight through, lined up with the walls. Vent holes over the gap between the tubes.
  03 Support Ring: new short wall around the edge with 6 bolt holes (the seat bolts hold it).
     3 new holes in the flat plate for the heater wires (Ø8 x2) and thermocouple (Ø6.4).
  04 Bottom Cap: 3 holes right under those (same positions). Old wire holes near the edge are closed.
  01 Inner Wall Tube: no wire slot and no thermocouple hole anymore. Solid except the glass slots and bolt holes.
  08 Lid Top Disk: 6 holes in the skirt for the upper lid bolts.
  09 Lid Ceramic Holder: pocket that wraps the ceramic lid disk edge and holds it from above; 6 bolt holes in its upright wall.
  Lid parts sit 1.2 mm higher than before, on top of the top cap.
  Hinge: use your stock stainless butt hinge (approved Sept 11). Please add its screw holes to the top cap and lid; the strap + pin in these files is only a placeholder.
  Inside parts (01, 03, 06, 09) are 0.8 mm. Outside parts are 1.2 mm. Tray 3 mm.

Fit fixes, 2026-09-30 (same files, updated):
  03 / 04 / 14: the 3 leg screw holes moved in to r 64.0 (were r 65.85; now r 60.0, see 2026-11-08) so the screw heads clear the inner tube. 04's leg holes are now Ø6.6 (were Ø13.2).
  03 / 04: the 2 heater wire holes are at 180° and 190° (were 183° and 188°, which ran together into one slot).
  03: 0.2 mm clearance to the inner tube and to the ceramic base disk.
  01: all 4 glass slots are the same 13.3 mm now (one still had a step from the old wire slot).
  04: the old wire holes are fully closed, including the side wall.
  09: the upright wall and the small outer lip sit 0.2 mm inside the lid tubes (they overlapped the tube walls).
  06 / 07: 0.8 mm shorter at the bottom; they stand on 09's plate.
  08 / 10: the handle screws on. 2 x Ø4.5 holes in the lid top disk, M4 tapped hole 10 mm deep in each handle post, M4 screws from inside the lid.
  Change sheets (2026-11-12, old vs new): https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/change-sheets-2026-11-12.html


加热清洁玻璃炉：加工文件，2026-11-28
替换之前所有的文件包，包括 2026-11-12。只包括金属件，陶瓷件全部由我方提供。
14 个零件：01-10、14，以及真正的合页 H1 / H2 / H3（取代示意用的铰链片 11 和销 13）。
装配方案（旧方法和新方法对比）：本文件夹里的 BUILD_PLAN.md。

最新，2026-11-28（当天稍后更新）：除 01 底圈外，每颗螺栓都用焊接螺母，合页移到 292.5 度
  焊接螺母。除 01 底圈外，每颗 M6 螺栓现在都拧进一颗不锈钢 M6 凸焊螺母，由 Alice 的车间焊在零件的内侧面上。零件分开发货，在美国组装。
  每颗螺栓都从外面装，以后维修也能拆下来。STEP / STL 里螺母就是零件的一部分（焊接件，一个实体）。01 底圈（5 颗螺栓，z -24.0）
  不焊螺母：这 5 颗螺栓用散装 ISO 4032 M6 六角螺母（A2 不锈钢，对边 10 x 厚 5.2，不加垫圈），装配时我们从上面穿过 03 的 Ø72.5 中心孔扶住。
  规格：M6 六角凸焊螺母，DIN 929，A2（304）不锈钢，对边 10，厚 5，一个角朝正上方（09 上平边朝上），对准螺栓孔中心，贴在壁的内侧面。
  图纸上是 Ø6.6 通孔；如果 Alice 的车间所用的焊接螺母带定位凸台，请把那一层壁上的孔扩到凸台直径。
    01 内壁管         7 颗：顶圈 5（z 61.66）、合页 2（z 61.66，286.5 / 298.5 度）；底圈孔不焊螺母
    03 支撑环         5 颗，焊在螺栓立墙内侧（座圈，z 2.15）
    09 盖子陶瓷托架   7 颗，焊在螺栓立墙内侧：盖子下圈 5 + 合页 2（z 102.86，274.1 / 310.9 度）
    06 盖子内管       5 颗（盖子上圈，z 122.86）
    共 24 颗焊接螺母（01 x7、03 x5、06 x5、09 x7）。螺栓：25 颗圈螺栓 + 4 颗合页螺栓 = 29（其中 5 颗用散装螺母）。圈螺栓角度不变：41.5 / 113.5 / 185.5 / 257.5 / 329.5 度。
  装配（在美国进行，不在 Alice 的车间）：03（半径 60.65）不能从上面放进 01，因为 01 的顶圈和合页焊接螺母伸进到半径 55.9。01 底圈是空的，
  所以 03 从 01 敞开的底部向上滑入，到座圈孔位置。不需要特殊的焊接顺序：把螺母焊进各零件，然后零件分开发货。
  合页。现在是真正的合页（H1 本体页、H2 盖子页、H3 销，全部 304 不锈钢），中心在 292.5 度，即没有玻璃槽的那段弧的中间
  （槽在 218.5 和 6.5 度），正对提手。以前装在 257.5 度的盖子螺栓上。每片合页都有自己的 2 个径向 M6 孔和焊接螺母：
    H1 本体页   2 x M6 x 16，286.5 / 298.5 度，z 61.66：穿过 H1（Ø13 锪平面）、05 新的合页垫片、02、顶部陶瓷垫环、01 -> 01 里的焊接螺母
    H2 盖子页   2 x M6 x 18，274.1 / 310.9 度，z 102.86：穿过 H2 两侧的翼片、07、盖子下排陶瓷垫环、06、09 立墙 -> 09 上的焊接螺母
                （孔放在合页节两侧的翼片上，因为放在合页节下面的话螺栓头会碰到本体的合页节）
    H3 销       Ø6 x 29，头 Ø10 x 1.5；H1 孔 Ø6.1，H2 孔 Ø6.4；转轴半径 73.55，z 94.86（接缝）
  改动的零件：01、02（+2 孔）、03、05（合页垫片：裙边在 292.5 度处向下延伸到折边片底部，宽 28，2 孔）、06（+2 孔）、
  07（+2 孔，孔周围不冲孔）、09、H1、H2、H3。04、08、10、14 不变。
  CAD 检查：每个 STEP 都是一个实体；零件之间互不接触；每颗螺栓都对准它的孔和焊接螺母；盖子从 15 度开到 135 度都不碰。
  焊接螺母到陶瓷芯 9.65 mm（01 顶圈），8.65 mm（03 座圈）。


之前，2026-11-12（5:19）：3 个脚重新均布 120 度，脚螺丝改 M5
  脚在 5.5 / 125.5 / 245.5 度，仍是 r 54（Ø108 脚圆）。取代下面不均布的 77.5 / 221.5 / 293.5。
  每圈 5 颗螺栓（72 度）和 3 个脚（120 度）时，脚离最近的螺栓最多只能 12 度；M6 螺丝头放在 M6 螺母旁边太挤，所以脚螺丝改为
  M5（M5 x 40 内六角圆柱头螺丝 ISO 4762，A2 不锈钢，头 Ø8.5，托盘下面加 M5 垫片 + 螺母）。最小间隙：螺丝头到底部螺栓螺母 2.6 mm。
  03 支撑环、04 底盖、14 钢托盘：3 个脚孔 Ø5.5（原来 Ø6.6），在 5.5 / 125.5 / 245.5 度，r 54。
  14 钢托盘：下移 1.2 mm，25 mm 陶瓷脚正好在托盘和 04 底板之间（原来画进 04 底板 1.2 mm）。其他不改。

之前，2026-11-12（同一天稍后）：每圈螺栓从 6 颗改为 5 颗
  每一圈螺栓（顶部、底部、座圈、盖子下排、盖子上排）现在都是 5 颗 M6，间隔 72 度均布，每颗都在 4 个玻璃槽之间的正中
  （玻璃槽在 6.5 / 77.2 / 147.8 / 218.5 度）。每圈角度相同：41.5 / 113.5 / 185.5 / 257.5 / 329.5 度（原来 6 颗，52.4 + n x 60）。
  每颗螺栓离玻璃槽至少 33 度。一共 25 套 M6 螺栓 + 螺母（原来 30）。螺栓高度、孔径、直径都不改。
  01、02 管                    每圈 5 个 M6 孔（每根管 15 个；06、07 为 10 个）
  03 支撑环                    5 个座圈螺栓孔。加热线孔移到 160 / 170 度（原来 185 / 195：新的 185.5 度螺栓会压在上面）；
                               热电偶孔仍在 315 度；都在 r 53.5。
                               脚孔移到 77.5 / 221.5 / 293.5 度，仍是 r 54（原来 40 / 160 / 280：40 度的脚在 41.5 度螺栓下面）。
                               脚孔都在两颗螺栓的正中间。
  04 底盖                      裙边 5 个 M6；脚孔、线孔同 03。
  05 一体顶盖                  5 个螺栓折边片（原来 6 个），在螺栓角度上。通风孔不改（没有靠近折边片的）。
  07 盖子外冲孔管              螺栓孔旁边的冲孔跟着新的螺栓角度。
  08 盖子顶盘、09 托架         各 5 个螺栓孔。
  11 铰链片、13 销轴           装在 257.5 度的盖子螺栓上（原来 292.4）。仍是示意件，你们用标准合页。
  14 托盘                      3 个脚孔在 77.5 / 221.5 / 293.5 度，r 54。
  陶瓷垫圈环（我方提供）：每个 5 个孔。
  下面的表（2026-11-12 第一版）仍给出所有尺寸；其中螺栓、脚孔和线孔的角度以这里为准。

2026-11-12 的改动（和 2026-11-08 R2 相比）和原因：
  我们最小的玻璃 slurper 从碗到弯头只有 21 mm，它要跨放在顶盖圆环上。圆环（从陶瓷外边到 05 顶盖外边）原来是 28.4 mm，
  现在是 20.0 mm。
  做法：侧面保温层 14.6 mm（原来 20.6），两根管子之间的空气层 3.0 mm（原来 4.4），05 顶盖外边只比外管多出 0.4 mm
  （原来 1.4）。高度、板厚、孔径、玻璃槽宽、螺栓角度和高度、陶瓷加热芯和陶瓷盖盘都不改。

  零件                     2026-11-08 R2                    2026-11-12
  01 内壁管                内径 133.7 / 外径 135.3          内径 121.7 / 外径 123.3
  02 外冲孔管              内径 144.1 / 外径 146.5          内径 129.3 / 外径 131.7
                           每排 76 个孔                     每排 68 个孔（仍是 Ø4，孔距 6 mm，排数不变）
  03 支撑环                外径 133.3，螺栓墙 131.7         外径 121.3，螺栓墙 119.7
                           抬高座面 r 36.25-52              抬高座面 r 36.25-47.25：台阶墙现在和定位墙在同一圈
                                                            （一圈墙 r 46.45-47.25，向下到底板，向上围住陶瓷底盘），为了让出位置给：
                           脚孔 Ø120（r 60）                脚孔 Ø108（r 54）
                           线孔 r 58，180/190/315 度        线孔 r 53.5，185 / 195 / 315 度（原来的 r 58 会切到螺栓墙；
                                                            2 个加热线孔转 5 度，让开 172.4 度的座圈螺栓和螺母）
  04 底盖                  外径 149.5                       外径 134.7（裙边仍比外管多 1.5：它要装下排螺栓，0.4 放不下 1.2 板）
                           脚孔、线孔同 03                  脚孔、线孔同 03（Ø108；r 53.5，185/195/315 度）
  05 一体顶盖              圆环外径 149.3，宽 28.4          圆环外径 132.5，宽 20.0（比外管多 0.4）
                           外管外面有一圈裙边               不再有外裙边（0.4 里放不下 1.2 板加间隙）。5 个螺栓折边片（间隔 72°）仍在外管外面
                                                            （宽 14，厚 1.2，离外管 0.2，外面 Ø134.5）：是平圆环上的耳片往下折到上排螺栓。
                           4 条金属槽长 25.1                4 条金属槽长 17.7（仍停在外管里面一点）
                           内套边 131.7/133.3               内套边 119.7/121.3
                           48 个通风孔 Ø3.5，圆 Ø139.7      48 个通风孔 Ø3.0，圆 Ø126.3（Ø3.0 = 新的 3.0 空气层，Ø3.5 放不下）。角度不变。
  06 盖子内管              内径 133.7 / 外径 135.3          内径 121.7 / 外径 123.3
  07 盖子外冲孔管          内径 144.1 / 外径 146.5          内径 129.3 / 外径 131.7，每排 68 个孔
  08 盖子顶盘              外径 149.5                       外径 134.7（裙边仍比外管多 1.5，同 04）
  09 盖子陶瓷托架          底板外径 146.4                   底板外径 131.6
                           立墙 131.7/133.3                 立墙 119.7/121.3
                           外侧小边 142.1/143.7             外侧小边 127.3/128.9
                           48 个通风孔 Ø3.5，圆 Ø139.7      48 个通风孔 Ø3.0，圆 Ø126.3，和 05 对齐。Ø3.0 孔在每个孔处把外侧小边切通；
                                                            孔和孔之间小边保留，仍然给 07 定位。
  10 提手                  不改
  11 铰链片、13 销轴       跟着盖子外管往里移 7.4 mm（铰链轴 r 70.1，原来 77.5）。仍是示意件。
  14 托盘                  脚孔 r 60                        脚孔 r 54（Ø108）。外形不改。
  陶瓷垫圈环（我方提供）：内径 124.1 / 外径 129.3（原来 136.1 / 144.1），高 10 mm（底部垫圈从 2026-11-28 起高 12.7 mm），壁厚 2.6（原来 4.0）。
  螺栓：还是 30 个 M6，角度和高度不变。穿过的管壁总厚度少 1.4 mm，同样的螺栓在螺母外多出 1.4 mm（或用短 1-2 mm 的螺栓）。

  下一个样品请确认：从陶瓷边量到顶盖外边，顶盖圆环应为 20.0 mm。

之前的改动，2026-11-08 R2（仍然有效，直径以上面为准）：
  我们用卡尺量了真陶瓷：加热芯高 90.4 mm（和你们 10/21 量的一样），加热芯加陶瓷底盘一共 95.3 mm。
  上一版文件里，从陶瓷座面（03，z -0.44）到 05 顶盖顶面只有 92.64 mm，所以真陶瓷比顶盖高出 2.66 mm，盖子合不上。
  （10/16 的座面抬高是按塑料样品上量的间隙做的，不是按真陶瓷。）

  做法：座面以上的机体加高 2.66 mm。陶瓷顶面现在和 05 顶盖顶面完全齐平（座面 z -0.44 + 95.3 = 顶盖顶面 z 94.86）。

  只有 01 和 02 改形状：
  01 内壁管                高 122.7 -> 125.36（+2.66，上端加长）。上排螺栓孔（6 个 M6）z 59 -> 61.66。
                           4 个玻璃槽（宽 13.3）升高 2.66：槽底 z 65.86 -> 68.52。
  02 外冲孔管              高 122.7 -> 125.36（+2.66，上端加长）。上排螺栓孔 z 59 -> 61.66。
                           4 个玻璃槽升高 2.66：槽底 z 67.5 -> 70.16（从顶边量槽深 23.5：不变）。
                           冲孔不变（Ø4，孔距 6 mm，还是 12 排，每排 76 孔）；中间 8 排上移 1.33，在加高的管壁上保持均匀，
                           最上面 2 排上移 2.66。
  零件不变，只是高 2.66 mm（不需要新图纸）：
  05 顶盖、06、07、08、09、10 提手、11 + 13 铰链、顶部陶瓷垫环、盖子的 2 个垫环、上排螺栓和盖子两排螺栓
  （z 100.2 / 120.2 -> 102.86 / 122.86）。05 的金属槽深度不变，槽底（z 69.92）仍然对齐陶瓷槽（陶瓷槽从陶瓷顶面往下量）。
  盖子仍然放在顶盖上；09 的通风孔仍然和 05 的通风孔对齐。
  不改：03 支撑环（座面仍在 z -0.44）、04 底盖、14 托盘、脚、脚螺丝、线孔、下排和座圈螺栓、陶瓷下面的保温层、
  所有直径、板厚和孔径。螺栓：同样的 M6，同样长度。

之前的改动，2026-11-08（第一版，仍然有效）：
  玻璃 terp slurper 要跨放在顶盖圆环上：碗在炉膛里，公接头在外面。slurper 碗和接头之间的空隙是 31.0 mm，
  但你们塑料样品上的顶盖圆环量出来是 33.8 mm。所以整个炉子直径缩小 8 mm（半径缩小 4 mm），圆环变成约 29.8 mm。

  做法：陶瓷加热芯和内管之间的保温层薄 4 mm（20.6 mm，原来 24.6 mm）。
  陶瓷加热芯和陶瓷盖盘都不改。陶瓷外面的所有金属件都往里缩 4 mm。
  板厚、孔径、槽宽、冲孔（Ø4，孔距 6 mm）和所有高度当时都不改（上面的 R2 改了座面以上的高度）。两根管子之间的空气层不改（4.4 mm）。螺栓长度不变。

  零件                     原来（2026-10-16）               现在（2026-11-08）               变化
  01 内壁管                内径 141.7 / 外径 143.3          内径 133.7 / 外径 135.3          直径 -8.0
  02 外冲孔管              内径 152.1 / 外径 154.5          内径 144.1 / 外径 146.5          直径 -8.0
                           每排 80 个孔                     每排 76 个孔（孔距仍 6 mm）
  03 支撑环                外径 141.3，螺栓墙 139.7         外径 133.3，螺栓墙 131.7         直径 -8.0
                           脚孔在 Ø128（r 64）              脚孔在 Ø120（r 60）              直径 -8.0
                           （中间抬高的座面 r 36.25-52 和 r 58 的 3 个线孔：不改）
  04 底盖                  外径 157.5                       外径 149.5                       直径 -8.0
                           脚孔在 Ø128                      脚孔在 Ø120                      （线孔不改）
  05 一体顶盖              外径 157.3（折边片 157.9）       外径 149.3（折边片 149.95）      直径 -8.0
                           圆环宽度（陶瓷到边）32.4         28.4                             -4.0
                           4 条金属槽长 29.1                4 条金属槽长 25.1                每条 -4.0
                           内套边 139.7/141.3               131.7/133.3；通风孔圆 Ø147.7 -> Ø139.7
  06 盖子内管              内径 141.7 / 外径 143.3          内径 133.7 / 外径 135.3          直径 -8.0
  07 盖子外冲孔管          内径 152.1 / 外径 154.5          内径 144.1 / 外径 146.5          直径 -8.0
  08 盖子顶盘              外径 157.5                       外径 149.5                       直径 -8.0（提手孔不改）
  09 盖子陶瓷托架          外径 154.4，立墙 139.7/141.3     外径 146.4，立墙 131.7/133.3     直径 -8.0
                           外侧小边 150.1/151.7             142.1/143.7（陶瓷盖盘的槽位不改）
                           新增：底板上 48 个通风孔 Ø3.5，位于 r 69.85（Ø139.7），角度和 05 顶盖的 48 个通风孔完全一样，
                           盖子合上时空气直接穿过两层。外侧小边在每个孔处开一个小缺口（深 0.55 mm）让开 Ø3.5 孔；
                           其他地方小边保留，仍然给 07 定位。
  10 提手                  不改
  11 铰链片、13 销轴       跟着 292.4° 的盖子螺栓往里移 4 mm（铰链轴 r 77.5，原来 81.5）
  14 托盘                  3 个脚孔往里移到 r 60（原来 r 64）。外形不改。
  陶瓷垫圈环（我方提供）：内径 136.1 / 外径 144.1（原来 144.1 / 152.1），高度不改。
  6 条螺栓线的角度（52.4° + n x 60°）和高度都不变，只是半径往里 4 mm。

  请在下一个样品上确认：用量 33.8 mm 的同样方法量顶盖圆环，现在应该约 29.8 mm。

之前的改动，2026-10-16（仍然有效，尺寸以上面为准）：
  你们用真陶瓷试装的塑料样品显示：装上顶盖后，陶瓷顶面比 05 顶盖的顶面低 5.06 mm；陶瓷的玻璃槽比金属槽深约 5.3 mm。
  陶瓷不改。我们要陶瓷顶面和金属顶盖的顶面齐平，这样盖子才能平放。所以只改金属件：

  03 支撑环：中间放陶瓷的部分（r 36.25 到 r 52）抬高 5.06 mm，在 r 52 处有一圈 0.8 mm 的台阶。陶瓷座面现在在
     z -0.44（原来 -5.5）。定位墙跟着一起抬高。仍然是一整件。外圈、6 个座圈螺栓孔、3 个脚孔、3 个线孔都不动，
     所以当时 02、04、螺栓和托盘都不用改。
  05 顶盖：4 个金属玻璃槽加深 0.24 mm（槽内底 z 67.26，原来 67.5），抬高之后槽底正好对齐陶瓷槽底
     （5.3 - 5.06 = 0.24）。顶盖其他地方不变。
  01 内壁管：4 个玻璃槽（宽 13.3，圆底）跟着金属槽降低 0.24 mm，金属槽四周仍留 0.2 mm 间隙。
  09 盖子陶瓷托架：放陶瓷盖盘的槽位和上面的挡边抬高 1.2 mm。陶瓷盖盘现在放在齐平的陶瓷顶面上：平面和盖子底面
     一样高，和周围的金属齐平；只有中间凸起的部分伸进陶瓷里。

请先看3D：
  底座：https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-base-full.html
  盖子：https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-lid-full.html
  整机（盖子打开）：https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-complete.html

之前的改动（2026-09-28 文件里已有，仍然有效）：
  05 顶盖：改成一整件（不是外壳加压环）。平顶放在两根管子上面，中间对着陶瓷芯是开口的。
  05 顶盖：4个玻璃槽下面各焊一个金属槽，形状与陶瓷槽完全一样（宽10.5毫米，R5.25圆底；深度2026-10-16已更新，见上），紧贴陶瓷。每个槽是一整条，从陶瓷一直到外管。内管的4个玻璃槽加宽到13.3毫米（圆底），让金属槽穿过，保温棉不外露，顶盖仍是一整件。
     套边分别贴住陶瓷、内管和外管。6个折边片沿外侧往下，用最上面一排螺栓固定。4个玻璃槽直通，和管壁的槽对齐。两根管子之间的位置有通风孔。
  03 支撑环：边缘加一圈矮墙，上面有6个螺栓孔（用座圈螺栓固定）。平板上加3个孔：加热丝 Ø8 两个，热电偶 Ø6.4 一个。
  04 底盖：在这3个孔正下方加3个孔（位置相同）。靠边缘的旧线孔封掉。
  01 内壁管：不再有线槽和热电偶孔。除了玻璃槽和螺栓孔，其他地方都是实心的。
  08 盖子顶盘：裙边上加6个孔，用于盖子上排螺栓。
  09 盖子陶瓷托架：包住陶瓷盖盘边缘、从上方固定的槽位；立墙上有6个螺栓孔。
  盖子所有零件比以前高1.2mm，放在顶盖上面。
  铰链：用你们的现成不锈钢合页（9月11日已确认）。请在顶盖和盖子上加它的螺丝孔；文件里的铰链片和销只是示意。
  内部件（01、03、06、09）厚度0.8mm，外部件1.2mm，托盘3mm。

装配修正，2026-09-30（同一批文件，已更新）：
  03 / 04 / 14：3个脚螺丝孔往里移到 r 64.0（原来 r 65.85；现在 r 60.0，见 2026-11-08），螺丝头不再碰内管。04 的脚孔改为 Ø6.6（原来 Ø13.2）。
  03 / 04：2个加热线孔在 180° 和 190°（原来 183° 和 188°，两孔连成一条槽）。
  03：和内管、陶瓷底盘之间留 0.2mm 间隙。
  01：4个玻璃槽现在都是 13.3mm（其中一个还留着旧线槽的台阶）。
  04：旧线孔完全封住，包括侧壁。
  09：立墙和外侧小边都在盖子管子里面 0.2mm（原来和管壁重叠）。
  06 / 07：底部短 0.8mm，立在 09 的底板上。
  08 / 10：提手用螺丝固定。盖子顶盘上开 2 个 Ø4.5 孔，提手每个脚上攻 M4 螺纹孔（深 10mm），M4 螺丝从盖子里面往上拧。
  改动图（2026-11-12，新旧对比）：https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/change-sheets-2026-11-12.html
