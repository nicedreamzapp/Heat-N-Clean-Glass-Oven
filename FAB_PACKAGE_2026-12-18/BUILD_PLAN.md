# Build plan

Package: `FAB_PACKAGE_2026-11-28`. 3D build animation: [viewer-oven.html#build](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build). All numbers are measured from the CAD by `Scripts/check_weld_nuts_2026-11-28.py` (output in `fit_check.txt` next to this file).

## 2026-12-18 changes (Matt approved, one at a time)

1. Spacer sleeves (15): length 2.5 -> 2.0 (+0/-0.1), bore Ø6.4 -> Ø7.0, OD 10 unchanged. 02 / 07 slide over them with 1.00 mm at the centre, 0.80 at the corners. Spot welds only (2-3 spots), no fillet.
2. 03 Support Ring: OD 121.3 -> 120.3 (0.70 a side in 01's bore); its 5 seat bolts centre it; the raised core seat is unchanged.
3. Ring bolts: all 25 are M6 x 16 A2 (grip 11.0-11.7 to the far end of the nut, tip 4.3-5.0 past it, every tip clear of the ceramics by 3.6 or more).
4. Feet: 3 stainless commercial feet (NOT ceramic), 38.1 ±0.3 tall, Ø5.5-5.8 hole, screwed on with the M5 x 50 leg screws.
5. 05 Top Cap: the 5 tab holes and the 2 hinge-pad holes are vertical slots, Ø6.6 wide, 2 mm longer downward, so the cap can ride up to 2 mm on a taller core (it cannot go lower: it sits on the tube tops). Glass grooves stay lined up (no turning). The hinge body leaf H1's 2 holes (and their Ø13 spot faces) are slotted the same way, so the hinge rides up with the cap.
6. Ground: no new hole. Ring terminal (green/yellow ground wire) under the M5 nut + penny washer of one leg screw, under the tray.
7. P-clips: 04 has 2 new Ø4.5 holes at r 22 (143 and 182.5 deg), 18 mm inboard of each heater-lead Skutt insulator, on the line the MG wire takes to the tray grommet. Stainless P-clip under the floor on an M4 x 8 A2 screw + nyloc nut (head inside, under the insulation); each clip holds its MG wire just below the insulator so the splice never carries load.
8. Thermal fuse (~930 F, 1 per oven): on the INSIDE face of 01 at 160 deg (between the two 03 lead holes), body upright z 19.5-32.5, right by the bottom turns of the coil, 10 mm from the core, packed in with the insulation. 01 gets 3 holes: Ø3.4 at 154 deg z 26 (M3 x 6 A2 screw + thin nut in the air gap for a small stainless P-clip round the fuse body), Ø4.5 at 160 deg z 14 (both fuse leads out into the 01-02 gap, in fibreglass sleeving), Ø4.5 at 160 deg z -16 (back in, under 03, into the 03-04 chamber). There the fuse goes in series in one heater lead, between its butt splice and the MG wire (second high-temp butt splice). Fit it at step 12 with the coil, before the packing.
9. Leads: no slack loop anywhere; the leads are short and straight and the extra MG wire is pulled out underneath (steps 14 and 17).

## 2026-12-18 修改（Matt 逐条批准）

1. 隔套（15）：长度 2.5 -> 2.0（+0/-0.1），内孔 Ø6.4 -> Ø7.0，外径 10 不变。02 / 07 套上时中间间隙 1.00 mm，角处 0.80 mm。只点焊（2-3 点），不要角焊。
2. 03 支撑环：外径 121.3 -> 120.3（在 01 里每边 0.70）；5 颗座圈螺栓定中心；中间抬高的座面不变。
3. 圈螺栓：25 颗全部 M6 x 16 A2。
4. 脚：3 个不锈钢标准脚（不是陶瓷），高 38.1 ±0.3，孔 Ø5.5-5.8。
5. 05 顶盖：5 个耳孔和合页座 2 个孔改为竖直长孔，宽 6.6，向下加长 2 mm，顶盖可以随加热芯高度最多上浮 2 mm；玻璃槽仍然对齐（不能转动）。合页本体页 H1 的 2 个孔（和 Ø13 沉台）同样改为长孔，合页跟着顶盖一起上浮。
6. 接地：不加孔，接地线的圆形端子压在一颗腿螺钉的螺母下面（托盘下面）。
7. P 型线卡：04 新增 2 个 Ø4.5 孔，r 22，143 度和 182.5 度。
8. 温度保险丝（约 930°F，每台 1 个）：装在 01 内侧 160 度，靠近加热丝底部；01 新增 3 个孔：154 度 z 26 Ø3.4（M3 螺钉固定线卡），160 度 z 14 Ø4.5（引线出到 01-02 间隙），160 度 z -16 Ø4.5（引线回到 03-04 空腔）。
9. 引线不留余量弯，短而直。

## How it goes together

Every M6 bolt goes in from outside and threads into a stainless weld nut welded inside its part, except 01's bottom row, which takes 5 loose nuts held through 03's Ø72.5 centre hole. The hinge is centred at 292.5° on its own 2 holes per leaf, with weld nuts. Alice's shop makes the parts and welds the 24 weld nuts in; every part ships separate and all assembly happens here in the US. Assembly takes about 5-6 min, and the oven comes apart for service.

装配方式：每颗 M6 螺栓从外面拧进焊在零件内侧的不锈钢焊接螺母；01 底圈除外，用 5 颗散装螺母，从 03 的 Ø72.5 中心孔扶住。合页中心在 292.5°，每片有自己的 2 个孔和焊接螺母。Alice 的车间做零件并焊好 24 颗焊接螺母；零件分开发货，全部在美国组装。装配约 5-6 分钟，可以拆开维修。

## Weld nuts

M6 hex projection weld nut, DIN 929, A2 (304) stainless (10 across flats, 5 thick), face on the inside face of the wall, centred on the bolt hole. One corner up, except on 09 (flats up, see below).

| Part | Weld nuts | Where |
|---|---|---|
| 01 Inner Wall Tube | 7 | top ring 5 (z 61.66), hinge 2 (z 61.66 at 286.5° / 298.5°); bottom ring (z -24.0) is bare, no weld nuts |
| 03 Support Ring | 5 | inside the bolt wall, seat ring z 2.15 |
| 09 Lid Ceramic Holder | 7 | inside the bolt wall: lower lid ring 5 + hinge 2 (z 102.86 at 274.1° / 310.9°) |
| 06 Lid Inner Tube | 5 | upper lid ring, z 122.86 |

Total 24 weld nuts (01 ×7, 03 ×5, 06 ×5, 09 ×7), welded into the parts by Alice's shop; the parts ship separate.

Bolts: 25 ring bolts M6 x 16 (A2; head seat to the far end of the nut 11.0-11.7 mm on every ring, so the tip is 4.3-5.0 past the nut, checked in CAD) + hinge 2 × M6 x 16 (H1) + 2 × M6 x 18 (H2). 5 loose nuts on 01's bottom row: 5 loose M6 nuts ISO 4032 A2 (10 AF x 5.2), nut alone, no washers (the Skutt insulator lips sit 4.56 mm from the loose nuts). Insulation: ceramic insulation fabric is packed tight with a tool, in 3 places: under the base disk before it goes on (around the splices, with the core still hanging on its long leads), around the base disk and the bottom of the coil once the core is in, and all around the coil and kanthal right before the top cap goes on (see the steps). Heater wiring (beads, butt splices, 14 AWG MG wire, Skutt insulators): [Wiring/Heater_Leads.md](../Wiring/Heater_Leads.md).

## 03 slides up from the bottom

03 (OD r 60.15, Ø120.3 since 2026-12-18) cannot go into 01 from the top: 01's top and hinge weld nuts reach in to r 55.90, a 4.25 mm overlap. 01's bottom row is bare, so 03 slides UP into 01 from the open bottom, past the bare bottom holes, to its seat holes (radial clear to 01 0.70 mm; its top stops 47.39 below the top nuts). Stand it on a 25 mm block until the 5 seat bolts are in. It still bolts and unbolts with its 5 seat bolts. All of this happens here in the US assembly; Alice's shop only makes the parts and welds the nuts in.

## Build steps (same as the animation)

1. 01 on the bench. It arrives with 7 weld nuts inside (top row 5 + hinge 2) and 17 steel spacer sleeves (Ø10 × 2.0, bore Ø7.0, 304) spot-welded on the outside at the factory (bottom 5, seat 5, top 5 + 2 hinge); bottom row holes have no nuts.
2. (the hard part) 03 (5 weld nuts) slides UP into 01 from the open bottom, past the bare bottom holes, to its seat holes; stand it on a 25 mm block.
3. (sleeves are welded on 01 at the factory, nothing to place)
4. 02 slides down over the 17 welded sleeves (0.8 mm at the sleeve corners, 1.0 at the centre): keep it square, line its holes up with the sleeves.
5. 5 seat bolts through 02, the sleeve and 01 into 03's weld nuts; 03 fixed, block out.
6. (the bottom sleeves are welded on 01 at the factory, nothing to place)
7. Bottom cap 04 (3 Skutt insulators in: 2 for the heater leads, 1 for the thermocouple, 3 stainless feet + M5 leg screws already on, 2 stainless P-clips loosely on their M4 screws in the 2 Ø4.5 holes): set 01+02+03 into it.
8. 5 bottom bolts from outside through cap rim, 02, the sleeve and 01; loose M6 nut on each, held from above through 03's Ø72.5 hole (19.4 mm out and 22.8 mm down from the hole edge; fingertip or bent-nose pliers; A2 nuts aren't magnetic enough for a magnet holder).
9. (the top sleeves are welded on 01 at the factory, nothing to place)
10. Feed up from below: push each of the 2 MG high-temp wires (KToyeang 14 AWG) UP through its Skutt insulator in 04 (r 40, 143° / 182.5°) and through 03's Ø10 lead hole (r 53.5, 145° / 173°), until about 150 mm (6 in) of extra wire sticks up above 03. The 03-04 chamber is still empty; the thermocouple goes in later, from the core down (step 12).
11. Crimp up top: hold the core (wound kanthal) above the oven. Its doubled, twisted, beaded kanthal leads (porcelain beads 7.4 OD) are long, so they hang down to the MG wire ends; crimp a Crimp Supply high-temp butt splice joining each lead to its MG wire, in the open.
12. Thermocouple, same idea: with the core still up top, screw the K-type thermocouple's threaded tip into the core temp hole (314.6°), then feed its braided cable down through 03's Ø6.4 hole (315°) and the third Skutt insulator in 04 (r 40, 314.6°). The cable is very long; the extra comes out under the oven and is trimmed once the core is down (step 18).
13. Pull it down, core still hanging: gently pull each MG wire and the thermocouple cable from underneath while the core comes down to about 100 mm above 03, so the splices are drawn down through 03's lead holes into the empty 25 mm chamber between 03 and 04. The core stays hanging on its long leads.
14. Check: the beads cover the kanthal right down to the splice, no bare kanthal; no slack loop: keep the leads short and pull the extra MG wire out underneath.
15. Core still hanging: stuff ceramic insulation fabric through 03's Ø72.5 centre hole down to the 04 floor (25.4 mm of room under 03), around the splices, the loose nuts, the Skutt insulators and the thermocouple cable, packed tight with the packing tool and flat with the 03 seat.
16. Slide the base disk in under the hanging core and down onto 03's seat (closes the hole). The beaded leads at r 53.5 clear the disk edge by 3.55 mm.
17. Lower the core onto the base disk, glass slots lined up. Pull the MG wires down from underneath as it comes down, so the beaded leads stay short and straight with NO slack loop (the splices sit in the 03-04 chamber); the thermocouple cable is pulled down from underneath as the core comes down.
18. Thermocouple underneath: trim the extra braided cable to just reach the controller box, then crimp the spare forks from the TC kit on, red on red, blue on blue. Then pack the insulation around the core:
19. Pack ceramic insulation fabric tight with a packing tool into the ring around the base disk and the bottom of the coil (base disk to the 01 wall, 14.6 mm), up to the base disk top, around the 2 beaded leads. 20. Right before the top cap: pack ceramic insulation fabric tight with the tool all around the coil and kanthal, up under the cap ring (14.6 mm gap, 9.6 mm at each top weld nut: pack around the nuts).
21. Top cap 05. 22. 5 top bolts into 01's weld nuts. 23. H1 + 2 M6x16.
24-37. Lid: 09 (7 weld nuts), 06 (5 weld nuts inside + 12 steel sleeves welded outside: lower 5 + 2 hinge, upper 5) over the 09 wall, 07 down over the welded sleeves (nothing loose to place), 5 lower lid bolts into the 09 weld nuts, 08, 5 upper lid bolts into the 06 weld nuts, handle (24-32). 33. Right before the lid disk: turn the lid over, stuff ceramic insulation fabric in through 09's Ø77.6 centre opening and pack it tight with the packing tool in layers, filling the whole lid cavity (08 underside down to the 09 pocket, out to the 09 / 06 wall, around the weld nuts and handle screws), flat with the pocket. 34. Turn the lid back over, glue the lid disk into the 09 pocket against the packed fabric. 35-37. H2 (2 × M6 x 18 into its 09 weld nuts), lid on the hinge + pin H3, close.
48. (last, after the wiring steps in the animation) Tray 14 (0.8 mm 430 pressed tray, black silicone U-channel trim already pushed onto its skirt edge, silicone grommet in its Ø16 centre hole): take the 3 leg nuts off, feed the sleeved cable (2 MG leads + thermocouple + ground) down through the grommet and out the 20 × 10 notch at the back of the skirt, set the 3 feet on the tray over its 3 holes (100 mm shelf to the side away from the hinge), then an M5 x 25 x 1.5 penny washer + M5 nut under the tray on each leg screw.

装配步骤（零件分开发货，全部在美国组装）：1. 01 放在台面上：内侧 7 颗焊接螺母（顶圈 5 + 合页 2），外侧焊好 17 个不锈钢隔套（Ø10 × 2.0，内孔 Ø7.0，304）；底圈孔没有螺母。2.（难点）03（5 颗焊接螺母）从 01 敞开的底部向上滑入，经过空的底圈孔，到座圈孔位置；下面垫 25 mm 垫块。3.（隔套已在工厂焊在 01 上，无需放置）4. 02 往下套过 17 个焊好的隔套（隔套角处间隙 0.8 mm，中间 1.0 mm），保持端正，孔对准隔套。5. 5 颗座圈螺栓穿过 02、隔套、01，拧进 03 的焊接螺母；03 固定，取出垫块。6.（底部隔套已在工厂焊在 01 上，无需放置）7. 底盖 04（2 个 Skutt 绝缘子已装，3 个不锈钢脚和 M5 腿螺钉已装好）：把 01+02+03 放进去。8. 5 颗底部螺栓从外面穿过底盖边、02、隔套、01；每颗配一个散装 M6 螺母，从上面穿过 03 的 Ø72.5 中心孔扶住（距孔边向外 19.4 mm、向下 22.8 mm；用指尖或尖嘴钳；A2 螺母磁性不够，不能用磁力吸取器）。9.（顶部隔套已在工厂焊在 01 上，无需放置）10. 从下往上穿：2 根 MG 高温线（KToyeang 14 AWG）分别从下面往上推，穿过 04 里各自的 Skutt 绝缘子（r 40，143° / 182.5°）和 03 的 Ø10 引线孔（r 53.5，145° / 173°），直到 03 上面多出约 150 mm（6 英寸）。03-04 空腔还是空的；热电偶以后从加热芯往下穿（第 12 步）。11. 在上面压接：把加热芯（康铝线圈已绕好）拿在炉子上方。对折拧紧、套好陶瓷珠（外径 7.4）的康铝引线很长，一直垂到 MG 线的线头；在敞开处用 Crimp Supply 耐高温对接压接管把每根引线和它的 MG 线压接在一起。12. 热电偶同样做法：加热芯还在上面时，把 K 型热电偶的螺纹头拧进加热芯测温孔（314.6°），再把编织线向下穿过 03 的 Ø6.4 孔（315°）和 04 的第 3 个 Skutt 绝缘子（r 40，314.6°）。这根线很长，多出来的从炉子下面出来，等加热芯放下以后再剪短（第 18 步）。13. 往下拉，加热芯还吊着：从下面轻轻拉每根 MG 线和热电偶线，同时加热芯降到 03 上方约 100 mm，让压接管被拉下去穿过 03 的引线孔，进到 03 和 04 之间空着的 25 mm 空腔。加热芯靠长引线继续吊在上面。14. 检查：陶瓷珠一直盖住康铝丝到压接管，没有裸露的康铝丝；不留余量弯：引线要短，多出来的 MG 线从下面拉出去。15. 加热芯还吊着：把陶瓷保温布从 03 的 Ø72.5 中心孔塞到 04 底板（03 下面 25.4 mm 空间），围住压接管、MG 线余量弯、散装螺母、Skutt 绝缘子和热电偶线，用填塞工具压紧，和 03 座面齐平。16. 把底座圆盘从吊着的加热芯下面滑进去，放到 03 座面上（封住中心孔）。r 53.5 处带珠的引线离圆盘边 3.55 mm。17. 把加热芯放到底盘上，玻璃槽对齐。一边放一边从下面拉 MG 线，带珠引线短而直，不留余量弯（压接管在 03-04 空腔里）；加热芯往下放时，从下面把热电偶线拉下去。18. 炉子下面的热电偶：把多余的编织线剪短到刚好够接到控制盒，再压上备用叉形端子，红对红、蓝对蓝。然后在加热芯周围塞保温：19. 用填塞工具把陶瓷保温布塞紧在底盘和线圈底部周围的环里（底盘到 01 内壁 14.6 mm），塞到和底盘顶面平，围住 2 根带珠引线。20. 装顶盖之前：用工具把陶瓷保温布塞紧在线圈和康铝丝周围，一直到顶盖环下面（间隙 14.6 mm，顶部焊接螺母处 9.6 mm，塞在螺母周围）。21. 顶盖 05。22. 5 颗顶部螺栓拧进 01 的焊接螺母。23. H1 + 2 颗 M6x16。24-37. 盖子：09（7 颗焊接螺母），06（内侧 5 颗焊接螺母，外侧焊好 12 个不锈钢隔套：下部 5 + 2 颗合页螺栓，上部 5）套在 09 墙外，07 套过焊好的隔套（没有散落隔套要放），5 颗盖子下圈螺栓拧进 09 的焊接螺母，08，5 颗盖子上圈螺栓拧进 06 的焊接螺母，把手（24-32）。33. 装盖盘之前：把盖子翻过来，把陶瓷保温布从 09 的 Ø77.6 中心开口塞进去，用填塞工具一层一层压紧，填满整个盖子空腔（08 顶盘下面到 09 槽位，往外到 09 / 06 立墙，围住焊接螺母和提手螺丝），和槽位齐平。34. 把盖子翻回来，把盖盘粘进 09 槽位，贴住保温布。35-37. H2（2 颗 M6 x 18 拧进 09 的焊接螺母），盖子装上合页 + 销 H3，合上。 48.（最后，在动画里的接线步骤之后）托盘 14（0.8 mm 430 冲压托盘，黑色硅胶 U 型包边条已套在裙边底边上，Ø16 中心孔里装好硅胶护线圈）：拧下 3 个脚螺母，把套管线（2 根 MG 引线 + 热电偶 + 地线）从护线圈穿下去，从裙边后面 20 × 10 缺口出来，把 3 个脚放到托盘的 3 个孔上（100 mm 的平台在远离合页的一侧），每个脚螺丝在托盘下面垫 M5 x 25 x 1.5 大垫片 + M5 螺母。

## Tight spots and build challenges (measured)

| # | Where | Measured | Status / recommended fix |
|---|---|---|---|
| 1 | 03 into 01 past the weld nuts | 4.75 mm radial overlap from the top (blocked); from the open bottom it passes (bottom row bare), radial clear to 01 0.20 | 03 slides UP into 01 from the bottom (above). Nothing to weld in a special order. |
| 2 | Skutt insulator lips (Ø22.3 on the 04 floor, holes Ø12 at r 40, 143°/182.5°) to the 01 bottom loose nuts | 4.56 mm to the loose nuts, 4.73 mm lip to lip, 4.50 mm to the leg screw heads | OK. Nut alone, no washer. Turn 01 so the holes line up before it drops; check against the real insulators. |
| 3 | 01 hinge weld nut pair (286.5° / 298.5°) | 1.74 mm between the two nuts | Fine for projection welding one at a time. If Alice's shop wants more room, H1 must get wider. |
| 4 | 03 heater lead holes to the nearest seat weld nut | 2.10 mm | OK, the beaded lead goes straight up. |
| 5 | M5 leg screw heads to the 01 bottom loose nuts | 113.5° and 257.5° nuts: 2.59 mm | OK. Also: the nuts are held through 03's hole, 25.4 mm of room under 03 (30.46 under the raised middle), nut corner 1.93 mm above the 04 floor, bolt tip 2.65 mm past the nut. |
| 6 | 09 weld nut top to the 09 wall top edge | 1.00 mm | OK: 09 nuts are flats up. |
| 7 | 03 weld nut top to the 03 wall top edge | 0.58 mm | OK; flats up would cut the lead-hole gap in item 4. |
| 8 | 06 weld nut top to the 08 plate underside / 01 bottom loose nut corner to the 04 floor | 1.23 / 1.93 mm | OK. |
| 9 | Weld nuts to the ceramics | core 9.65 (01 top), base disk 8.65 and core 8.65 (03 seat), lid disk 8.65 (09) | OK. The side insulation is 9.6 thick at each nut instead of 14.6: pack around the nuts. |
| 10 | Spacer sleeves in the 3 mm gap (welded on 01 / 06) | Ø10 OD / Ø7.0 ID × 2.0, 304; 29 per oven, spot-welded outside 01 (17: 5 bottom, 5 seat, 5 top + 2 hinge) and 06 (12: lower 5 + 2 hinge, upper 5) | OK. 02 / 07 over the welded sleeves: 0.80 mm at the corners, 1.00 at the centre. |
| 11 | 06 down over the 09 wall | 06 nuts stay 8.23 mm above the wall top | OK. |
| 12 | Tool access | every bolt head is outside; nearest: H2 wing 7.69 mm from the 257.5° lower lid bolt head, 9.99 from the 329.5° one; H1 22.0 / 24.3 mm from the top bolt heads | OK for a thin-wall 10 mm socket. |
| 13 | Lid opening on the hinge | 0.00 mm³ overlap at 15, 45, 90, 110, 135° | OK. |
| 14 | Bolts | every shank (at the M6 minor diameter) lines up with its holes and weld nut; no head touches a part | OK. |
| 15 | Bottom sleeves | 5 steel sleeves Ø10 × 2.0, one at each bottom bolt hole (z -24) | OK: bottom sleeves welded on 01, nothing hangs; Ø6 bolt clear in the Ø7.0 bore (0.5 a side). |
| 16 | Insulation packing | Side gap coil to 01 wall 14.6 mm, 9.6 mm at each top and hinge weld nut; ring around the base disk 14.6 mm wide | Pack ceramic insulation fabric tight with a tool, at 3 steps: under the base disk (through 03's centre hole down to the 04 floor) right before it goes on, around the base disk and the bottom of the coil once the core is in (around the 2 beaded leads), and around the coil and kanthal right before the top cap. Work it in around every weld nut so there are no voids. |
| 17 | Tray 14 (0.8 mm 430, pressed) under the feet | feet, leg screws, penny washers × tray 0.00 mm³; penny washer to the skirt 12.95 mm; screw tip 8.3 mm above the table; Skutt insulator bottoms 20.3 mm above the deck; Ø8 cable sleeve to the nearest penny washer 12.1, leg nut 15.5 | OK. The Ø25 penny washer spreads the clamp on the thin sheet; the 7 mm lip and the skirt stiffen the edges. |
