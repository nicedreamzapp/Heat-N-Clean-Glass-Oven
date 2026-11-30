# Build plan, 2026-11-28: weld nuts at every bolt, hinge at 292.5°

Package: `FAB_PACKAGE_2026-11-28`. 3D build animation: [viewer-oven.html#build](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build) (the "Old vs new" button shows the table below). All numbers are measured from the CAD by `Scripts/check_weld_nuts_2026-11-28.py` (output in `fit_check.txt` next to this file).

## Old way vs new way

| Bolt row | Before (2026-11-12) | Now (2026-11-28) |
|---|---|---|
| Bottom row ×5 | The nuts sat inside 01 and were sealed under 03 for good. | No weld nuts (changed 2026-11-28, later): 5 loose ISO 4032 M6 hex nuts, A2 stainless, no washers, held from above through 03's Ø72.5 hole. You bolt from outside, and you can take it apart later. |
| Seat row ×5 | You had to hold the nuts behind the 03 wall from inside the tube. | Welded to the 03 wall. Bolts from outside. |
| Top row ×5 | Impossible: the nuts were buried behind the core and 14.6 mm of insulation. | Welded inside the top of 01, so the core, insulation and cap go in first and the bolts go in last. |
| Lower lid row ×5 | You held the nuts behind the 09 wall. | Welded to 09. |
| Upper lid row ×5 | You held the nuts inside 06. | Welded inside 06. |
| Hinge | On a lid bolt at 257.5°. | Centred at 292.5° in the slot-free arc, on its own 2 holes per leaf, with weld nuts. |

Alice's shop makes the parts and welds the 24 weld nuts into them; every part ships separate and all assembly happens here in the US. Assembly is about 5-6 min vs 45-60+ (an estimate), and the oven can be taken apart for service.

旧方法和新方法：底圈 ×5：以前螺母在 01 里面，被 03 永久封住；现在不焊螺母，用 5 颗散装 M6 六角螺母（ISO 4032，A2 不锈钢，不加垫圈），从上面穿过 03 的 Ø72.5 中心孔扶住，从外面拧螺栓，以后能拆。座圈 ×5：以前要从管子里面扶住 03 墙后面的螺母；现在焊在 03 墙上。顶圈 ×5：以前装不了，螺母埋在加热芯和 14.6 mm 保温棉后面；现在焊在 01 顶部里面，先装加热芯、保温棉和顶盖，最后装螺栓。盖子下圈 ×5：以前要扶住 09 墙后面的螺母；现在焊在 09 上。盖子上圈 ×5：以前要在 06 里面扶住螺母；现在焊在 06 里面。合页：以前在 257.5° 的盖子螺栓上；现在中心在没有玻璃槽那段弧的 292.5°，每片有自己的 2 个孔和焊接螺母。Alice 的车间把 24 颗焊接螺母焊在零件内侧；零件分开发货，在美国组装。装配约 5-6 分钟，以前 45-60 分钟以上（估计），而且可以拆开维修。

## Weld nuts

M6 hex projection weld nut, DIN 929, A2 (304) stainless (10 across flats, 5 thick), face on the inside face of the wall, centred on the bolt hole. One corner up, except on 09 (flats up, see below).

| Part | Weld nuts | Where |
|---|---|---|
| 01 Inner Wall Tube | 7 | top ring 5 (z 61.66), hinge 2 (z 61.66 at 286.5° / 298.5°); bottom ring (z -24.0) is bare, no weld nuts |
| 03 Support Ring | 5 | inside the bolt wall, seat ring z 2.15 |
| 09 Lid Ceramic Holder | 7 | inside the bolt wall: lower lid ring 5 + hinge 2 (z 102.86 at 274.1° / 310.9°) |
| 06 Lid Inner Tube | 5 | upper lid ring, z 122.86 |

Total 24 weld nuts (01 ×7, 03 ×5, 06 ×5, 09 ×7), welded into the parts by Alice's shop; the parts ship separate.

Bolts: 25 ring bolts (as before) + hinge 2 × M6 x 16 (H1) + 2 × M6 x 18 (H2). 5 loose nuts on 01's bottom row: 5 loose M6 nuts ISO 4032 A2 (10 AF x 5.2), NO washers (a washer pushes the 185.5° nut into the 173° Skutt insulator lip; the nut alone is 0.42 mm clear). Insulation (Matt 2026-11-29): no pre-cut pad. Ceramic insulation fabric is packed tight with a tool, in 3 places: under the base disk before it goes on, around the base disk right after it goes on 03, and around the coil right before the top cap goes on (see the steps).

## 03 slides up from the bottom

03 (OD r 60.65) cannot go into 01 from the top: 01's top and hinge weld nuts reach in to r 55.90, a 4.75 mm overlap. 01's bottom row is bare, so 03 slides UP into 01 from the open bottom, past the bare bottom holes, to its seat holes (radial clear to 01 0.20 mm; its top stops 47.39 below the top nuts). Stand it on a 25 mm block until the 5 seat bolts are in. It still bolts and unbolts with its 5 seat bolts. All of this happens here in the US assembly; Alice's shop only makes the parts and welds the nuts in.

## Build steps (same as the animation)

1. 01 on the bench: 7 weld nuts (top row 5 + hinge 2), bottom row holes bare.
2. (the hard part) 03 (5 weld nuts) slides UP into 01 from the open bottom, past the bare bottom holes, to its seat holes; stand it on a 25 mm block.
3. Seat ceramic spacer over 01 at the seat holes.
4. 02 over everything.
5. 5 seat bolts through 02, spacer, 01 into 03's weld nuts; 03 fixed, block out.
6. Bottom ceramic spacer slides up into the 01/02 gap from below.
7. Bottom cap 04 (2 Skutt insulators in, 3 ceramic feet + M5 leg screws already on): set 01+02+03 into it.
8. 5 bottom bolts from outside through cap rim, 02, spacer, 01; loose M6 nut on each, held from above through 03's Ø72.5 hole (19.4 mm out and 22.8 mm down from the hole edge; fingertip or bent-nose pliers; A2 nuts aren't magnetic enough for a magnet holder).
9. Feed the 2 lead wires up through the insulators and 03's lead holes.
10. Top spacer. 11. Before the base disk goes on: stuff ceramic insulation fabric under where it will sit, through 03's Ø72.5 centre hole down to the 04 floor (25.4 mm of room under 03), packed tight with the packing tool and flat with the 03 seat. 12. Base disk on 03 (closes the hole). 13. Pack ceramic insulation fabric tight with a packing tool into the ring around the base disk (base disk to the 01 wall, 14.6 mm), up to the base disk top; keep the 2 lead wires standing up through it. 14. Core; crimp leads to the wires, push crimps down through 03's Ø10 lead holes. 15. Right before the top cap: pack ceramic insulation fabric tight with the tool all around the coil and kanthal, up under the cap ring (14.6 mm gap, 9.6 mm at each top weld nut: pack around the nuts).
16. Top cap 05. 17. 5 top bolts into 01's weld nuts. 18. H1 + 2 M6x16.
19-31. Lid as before: 09 (7 weld nuts), 06 (5 weld nuts) over the 09 wall, lower spacer, 07, 5 lower lid bolts into the 09 weld nuts, upper spacer, 08, 5 upper lid bolts into the 06 weld nuts, handle, lid insulation + lid disk, H2 (2 × M6 x 18 into its 09 weld nuts), lid on the hinge + pin H3, close.

装配步骤（零件分开发货，全部在美国组装）：1. 01 放在台面上：7 颗焊接螺母（顶圈 5 + 合页 2），底圈孔是空的。2.（难点）03（5 颗焊接螺母）从 01 敞开的底部向上滑入，经过空的底圈孔，到座圈孔位置；下面垫 25 mm 垫块。3. 座圈陶瓷垫圈套在 01 的座圈孔处。4. 02 套在外面。5. 5 颗座圈螺栓穿过 02、垫圈、01，拧进 03 的焊接螺母；03 固定，取出垫块。6. 底部陶瓷垫圈从下面向上滑入 01/02 间隙。7. 底盖 04（2 个 Skutt 绝缘子已装，3 个陶瓷脚和 M5 腿螺钉已装好）：把 01+02+03 放进去。8. 5 颗底部螺栓从外面穿过底盖边、02、垫圈、01；每颗配一个散装 M6 螺母，从上面穿过 03 的 Ø72.5 中心孔扶住（距孔边向外 19.4 mm、向下 22.8 mm；用指尖或尖嘴钳；A2 螺母磁性不够，不能用磁力吸取器）。9. 2 根引线从绝缘子和 03 的引线孔向上穿出。10. 顶部垫圈。11. 放底盘之前：把陶瓷保温布从 03 的 Ø72.5 中心孔塞到底盘下面，一直到 04 底板（03 下面 25.4 mm 空间），用填塞工具压紧，和 03 座面齐平。12. 底座圆盘放在 03 上（封住中心孔）。13. 用填塞工具把陶瓷保温布塞紧在底盘周围（底盘到 01 内壁 14.6 mm），塞到和底盘顶面平；2 根引线竖着穿出来。14. 加热芯；引线压接，压接头从 03 的 Ø10 引线孔推下。15. 装顶盖之前：用工具把陶瓷保温布塞紧在线圈和康铝丝周围，一直到顶盖环下面（间隙 14.6 mm，顶部焊接螺母处 9.6 mm，塞在螺母周围）。16. 顶盖 05。17. 5 颗顶部螺栓拧进 01 的焊接螺母。18. H1 + 2 颗 M6x16。19-31. 盖子同前。

## Tight spots and build challenges (measured)

| # | Where | Measured | Status / recommended fix |
|---|---|---|---|
| 1 | 03 into 01 past the weld nuts | 4.75 mm radial overlap from the top (blocked); from the open bottom it passes (bottom row bare), radial clear to 01 0.20 | Solved 2026-11-28 later: 03 slides UP into 01 from the bottom (above). Nothing to weld in a special order. |
| 2 | Skutt insulator lips (Ø22.1 on the 04 floor) to the 01 bottom loose nuts | 185.5° nut to the 173° lip 0.42 mm (no washers!); to the lead column 4.29; other nuts 13.91+ | Nut alone only, a washer would hit the lip. Turn 01 so the holes line up before it drops; check against a real insulator (its size is not published). |
| 3 | 01 hinge weld nut pair (286.5° / 298.5°) | 1.74 mm between the two nuts | Fine for projection welding one at a time. If the shop wants more room, H1 must get wider. |
| 4 | 03 heater lead holes to the nearest seat weld nut | 2.10 mm | OK, the beaded lead goes straight up. |
| 5 | M5 leg screw heads to the 01 bottom loose nuts | 113.5° and 257.5° nuts: 2.59 mm | OK. Also: the nuts are held through 03's hole, 25.4 mm of room under 03 (30.46 under the raised middle), nut corner 1.93 mm above the 04 floor, bolt tip 2.65 mm past the nut. |
| 6 | 09 weld nut top to the 09 wall top edge | 1.00 mm (was 0.23 with a corner up) | Fixed: 09 nuts are flats up. |
| 7 | 03 weld nut top to the 03 wall top edge | 0.58 mm | OK; flats up would cut the lead-hole gap in item 4. |
| 8 | 06 weld nut top to the 08 plate underside / 01 bottom loose nut corner to the 04 floor | 1.23 / 1.93 mm | OK. |
| 9 | Weld nuts to the ceramics | core 9.65 (01 top), base disk 8.65 and core 8.65 (03 seat), lid disk 8.65 (09) | OK. The side insulation is 9.6 thick at each nut instead of 14.6: pack around the nuts. |
| 10 | Spacer rings over 01 | 0.40 mm radial (nuts are inside 01) | OK. Seat and top spacers are still loose until their bolts go in (the old fiddly step). |
| 11 | 06 down over the 09 wall | 06 nuts stay 8.23 mm above the wall top | OK. |
| 12 | Tool access | every bolt head is outside; nearest: H2 wing 7.69 mm from the 257.5° lower lid bolt head, 9.99 from the 329.5° one; H1 22.0 / 24.3 mm from the top bolt heads | OK for a thin-wall 10 mm socket. |
| 13 | Lid opening on the hinge | 0.00 mm³ overlap at 15, 45, 90, 110, 135° | OK. |
| 14 | Bolts | every shank (at the M6 minor diameter) lines up with its holes and weld nut; no head touches a part | OK. |
| 15 | Bottom spacer ring height | Was 10 mm (z -29..-19): it rested on the 04 floor, holes 2.7 mm below the bolt line | Fixed (Matt 11-28 10:28 AM "Yes, 12.7 mm"): 12.7 tall, z -31.7..-19.0, stands on the 04 floor, holes on z -24; 2.0 mm from the Skutt lips (01 wall between), 16.15 below the seat spacer, Ø6 bolt clear in the Ø6.6 holes. The other 4 rings stay 10 mm. |
| 16 | Insulation packing (Matt 2026-11-29, replaces the rolled bottom pad) | Side gap coil to 01 wall 14.6 mm, 9.6 mm at each top and hinge weld nut; ring around the base disk 14.6 mm wide | Pack ceramic insulation fabric tight with a tool, at 3 steps: under the base disk (through 03's centre hole down to the 04 floor) right before it goes on, around the base disk right after it goes on 03 (keep the lead wires standing up through it), and around the coil and kanthal right before the top cap. Work it in around every weld nut so there are no voids. No pre-cut pad, nothing dropped through 03's hole. |
