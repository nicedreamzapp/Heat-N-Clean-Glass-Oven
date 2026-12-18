Heat & Clean Glass Oven: machining files
14 metal parts: 01-10, 14, and the hinge H1 / H2 / H3, plus 15 Spacer Sleeve (small 304 SS turned part, 29 per oven, you weld them onto 01 and 06).
CHANGED 2026-12-07: the C5 ceramic spacer ring is REMOVED (no ceramic rings at all). Each bolt that crosses the 3.0 mm gap between the inner tube (01 / 06) and the outer tube (02 / 07) gets one 304 SS spacer sleeve (part 15) instead, SPOT-WELDED by your shop to the OUTSIDE of 01 (17) and 06 (12), centred on each hole, hole clear, like the weld nuts. Drawing: 15_Spacer_Sleeve.png.
CHANGED 2026-12-18: 15 sleeve length 2.0 and bore Ø7.0; 03 OD 120.3; 05 bolt holes to 01 and H1's 2 holes are 2 mm vertical slots; 04 has 2 new Ø4.5 P-clip holes; 01 has 3 new holes for the thermal fuse (Ø3.4 + 2 x Ø4.5); feet are stainless commercial feet. Pictures: 15_Spacer_Sleeve.png, 04_PClip_Holes_2026-12-18.png, 01_Thermal_Fuse_2026-12-18.png.
Feet to quote: 3 stainless commercial feet per oven (NOT ceramic): height 38.1 ±0.3, through hole 5.5-5.8; 300 for 100 ovens. No ceramics on this order (the 100 heater cores, base disks and lid disks you already made).
Full parts list with sizes: PARTS_LIST.md in the repo. Build steps and measured tight spots: BUILD_PLAN.md in this folder.

Look at the 3D first (every part, every bolt, the whole build step by step):
  https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build

PARTS
  01 Inner Wall Tube            0.8 mm inside steel 7 weld nuts inside (top ring 5 + hinge 2); bottom ring holes bare inside;
                                17 spacer sleeves (15) spot-welded OUTSIDE: bottom 5, seat 5, top 5 + hinge 2;
                                3 small holes for the thermal fuse at 154-160 deg (Ø3.4 at z 26, Ø4.5 at z 14 and z -16)
  02 Outer Perforated Tube      1.2 mm 304 SS
  03 Support Ring               0.8 mm inside steel 5 weld nuts inside the bolt wall (seat ring); OD 120.3
  04 Bottom Cap                 1.2 mm 304 SS       3 Skutt insulator holes Ø12 at r 40 (143 / 182.5 deg leads, 314.6 deg thermocouple);
                                2 P-clip holes Ø4.5 at r 22 (143 / 182.5 deg)
  05 One-Piece Top Cap          1.2 mm 304 SS       5 bolt tabs + hinge pad at 292.5 deg; the 7 bolt holes are vertical slots Ø6.6 x 8.6 (2 mm longer downward)
  06 Lid Inner Tube             0.8 mm inside steel 5 weld nuts inside (upper lid ring);
                                12 spacer sleeves (15) spot-welded OUTSIDE: lower lid 5 + hinge 2, upper lid 5
  07 Lid Outer Perforated Tube  1.2 mm 304 SS
  08 Lid Top Disk               1.2 mm 304 SS
  09 Lid Ceramic Holder         0.8 mm inside steel 7 weld nuts inside the bolt wall (lower lid ring 5 + hinge 2)
  10 Lid Handle                 Ø8 304 SS rod, 2 posts, M4 tapped 10 deep
  H1 Hinge Body Leaf            304 SS, 2 x M6 x 16 at 286.5 / 298.5 deg into 01's hinge weld nuts;
                                its 2 holes + Ø13 spot faces are vertical slots, 2 mm longer downward (rides up with 05)
  H2 Hinge Lid Leaf             304 SS, 2 x M6 x 18 at 274.1 / 310.9 deg into 09's hinge weld nuts
  H3 Hinge Pin                  Ø6 x 29 304 SS rod with a Ø10 x 1.5 head
  15 Spacer Sleeve              304 SS, OD 10.0 (±0.2), ID 7.0 (6.9-7.2), length 2.0 (+0 / -0.1), ends flat and deburred.
                                29 per oven, spot-welded to the outside of 01 (17) and 06 (12), centred on each hole,
                                hole stays clear, 2-3 SPOT welds (no fillet). 2.0 long in the 3.0 gap so 02 / 07 slide over them (0.8 mm clear).
  14 Tray                       0.8 mm 430 SS, plain mill finish. Pressed tray 270 x 170, R35 corners, 7 mm lip turned
                                up with a rolled edge, 14.2 mm skirt turned down (set in 5 mm), 3 leg holes Ø5.5, Ø16 hole
                                in the centre for a grommet, 20 x 10 notch in the back of the skirt for the cable

MATERIAL (please quote these)
  Outside parts (02, 04, 05, 07, 08, 10, H1, H2, H3) and the 15 sleeves: 304 SS. Please quote BOTH plain 2B finish AND brushed.
  Inside parts (01, 03, 06, 09): 430 SS or aluminized steel, whichever is cheaper (rated 870 F continuous).
  Tray 14: 430 SS, plain mill finish (it does not need to match the oven).

ORDER FOR 100 OVENS
  Metal, new: 100 each of 01-10, 14, H1, H2, H3 = 1,400 parts, with 2,400 M6 weld nuts welded in (24 per oven).
  Spacer sleeves, new: 2,900 of part 15 (29 per oven), 304 SS, supplied welded onto 01 and 06 by your shop.
  Feet, new: 300 stainless commercial feet (38.1 ±0.3 tall, hole 5.5-5.8). No ceramics.
  Already made and in stock with Tianrun: 100 C1 heater cores, 100 C2 base disks, 100 C3 lid disks.

WELD NUTS (your shop welds them in)
  M6 hex projection weld nut, DIN 929, A2 (304) stainless, 10 across flats, 5 thick, centred on the bolt hole, face on the
  inside face of the wall, one corner straight up (on 09: flats up). 24 in all: 01 x7, 03 x5, 06 x5, 09 x7. In the STEP / STL
  each nut is part of its part (one solid). The 29 spacer sleeves are welded the same way, on the OUTSIDE face of 01 / 06,
  and are part of those two STEP / STL files too. The files show the Ø6.6 clearance hole; if your weld nut has a pilot, open the
  hole in that one wall to the pilot diameter.

BOLTS AND LEGS
  Every bolt ring (top, bottom, seat, lower lid, upper lid) has 5 M6 bolts at 41.5 / 113.5 / 185.5 / 257.5 / 329.5 deg.
  Bolts and loose nuts are NOT on this order: we buy them (unchanged). Ring bolts are M6 x 16.
  01's bottom row takes 5 loose ISO 4032 M6 nuts (we hold them during assembly). Legs: 3 stainless feet at 5.5 / 125.5 /
  245.5 deg on Ø108, each 38.1 ±0.3 mm (1.5 in) tall, Ø5.5-5.8 hole (commercial stainless feet), M5 x 50 leg screws through the
  tray, with an M5 x 25 x 1.5 penny washer + M5 nut under the tray. We fit the black silicone U-channel trim on the tray's
  bottom edge and the silicone grommet in its centre hole. Hinge centred at 292.5 deg, opposite the handle.

ASSEMBLY
  Every part ships separate; all assembly happens here in the US. Weld the nuts into each part, nothing needs a special
  welding order. Checked in CAD: every STEP is one solid, no part touches another, every bolt lines up with its holes and
  weld nut, and the lid opens 15 to 135 deg with nothing touching.


加热清洁玻璃炉：加工文件
14 个金属件：01-10、14，以及合页 H1 / H2 / H3，另加 15 不锈钢隔套（304 车削小件，每台 29 个，由贵厂焊在 01 和 06 上）。
2026-12-07 修改：C5 陶瓷垫圈取消（不再有任何陶瓷垫圈）。每颗穿过内管（01 / 06）和外管（02 / 07）之间 3.0 mm 间隙的螺栓，改用一个 304 不锈钢隔套（零件 15），由贵厂点焊在 01（17 个）和 06（12 个）的外侧，对准孔中心，孔保持畅通，和焊接螺母一样。图纸：15_Spacer_Sleeve.png。
2026-12-18 修改：15 隔套长度 2.0，内孔 Ø7.0；03 外径 120.3；05 到 01 的螺栓孔和 H1 的 2 个孔改为竖直长孔（加长 2 mm）；04 新增 2 个 Ø4.5 线卡孔；01 新增 3 个温度保险丝孔（Ø3.4 + 2 x Ø4.5）；脚改为不锈钢标准脚。
脚也请报价：每台 3 个不锈钢标准脚（不是陶瓷）：高 38.1 ±0.3，通孔 5.5-5.8；100 台共 300 个。本订单没有陶瓷件。
零件尺寸见仓库里的 PARTS_LIST.md。装配步骤和实测的紧位置：本文件夹里的 BUILD_PLAN.md。

请先看3D（每个零件、每颗螺栓、整个装配过程）：
  https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build

零件
  01 内壁管          0.8 mm 内部用钢         内侧 7 颗焊接螺母（顶圈 5 + 合页 2）；底圈孔内侧不焊螺母；
                                             外侧点焊 17 个隔套（15）：底圈 5，座圈 5，顶圈 5 + 合页 2；
                                             温度保险丝 3 个小孔，154-160 度（z 26 Ø3.4，z 14 和 z -16 Ø4.5）
  02 外冲孔管        1.2 mm 304 不锈钢
  03 支撑环          0.8 mm 内部用钢         螺栓墙内侧 5 颗焊接螺母（座圈）；外径 120.3
  04 底盖            1.2 mm 304 不锈钢       3 个 Skutt 绝缘子孔 Ø12，r 40（143 / 182.5 度加热引线，314.6 度热电偶）；
                                             2 个 P 型线卡孔 Ø4.5，r 22（143 / 182.5 度）
  05 一体顶盖        1.2 mm 304 不锈钢       5 个螺栓耳 + 292.5 度合页座；7 个螺栓孔改为竖直长孔 Ø6.6 x 8.6（向下加长 2 mm）
  06 盖子内管        0.8 mm 内部用钢         内侧 5 颗焊接螺母（盖子上圈）；
                                             外侧点焊 12 个隔套（15）：盖子下圈 5 + 合页 2，盖子上圈 5
  07 盖子外冲孔管    1.2 mm 304 不锈钢
  08 盖子顶盘        1.2 mm 304 不锈钢
  09 盖子陶瓷托架    0.8 mm 内部用钢         螺栓墙内侧 7 颗焊接螺母（盖子下圈 5 + 合页 2）
  10 提手            Ø8 304 不锈钢棒，2 个柱，M4 螺纹深 10
  H1 合页本体页      304 不锈钢，2 颗 M6 x 16（286.5 / 298.5 度）拧进 01 的合页焊接螺母；2 个孔和 Ø13 沉台改为竖直长孔，向下加长 2 mm
  H2 合页盖子页      304 不锈钢，2 颗 M6 x 18（274.1 / 310.9 度）拧进 09 的合页焊接螺母
  H3 合页销          Ø6 x 29 304 不锈钢棒，Ø10 x 1.5 头
  15 不锈钢隔套      304 不锈钢，外径 10.0（±0.2），内径 7.0（6.9-7.2），长 2.0（+0 / -0.1），两端平整去毛刺，点焊 2-3 点（不要角焊）。
                     每台 29 个，点焊在 01（17 个）和 06（12 个）的外侧，对准孔中心，孔保持畅通。
                     在 3.0 间隙里只有 2.0 长，所以 02 / 07 可以套过去（间隙 0.8 mm）。
  14 托盘            0.8 mm 430 不锈钢，普通原色表面。冲压托盘 270 x 170，R35 圆角，四周 7 mm 向上翻边（卷边），
                     14.2 mm 向下裙边（向内缩 5 mm），3 个脚孔 Ø5.5，中心 Ø16 孔装护线圈，裙边后面 20 x 10 缺口走线

材料（请按以下报价）
  外部零件（02、04、05、07、08、10、H1、H2、H3）：304 不锈钢。请同时报 普通 2B 表面 和 拉丝 两种价格。
  内部零件（01、03、06、09）：430 不锈钢或镀铝钢，哪个便宜用哪个（能长期耐 870 F）。
  托盘 14：430 不锈钢，普通原色表面（不需要和炉子一样）。

100 台炉子的订单
  金属件（新做）：01-10、14、H1、H2、H3 各 100 件 = 1,400 件，焊好 2,400 颗 M6 焊接螺母（每台 24 颗）。
  不锈钢隔套（新做）：零件 15 共 2,900 个（每台 29 个），304 不锈钢，由贵厂焊在 01 和 06 上交货。
  脚（新做）：300 个不锈钢标准脚（高 38.1 ±0.3，孔 5.5-5.8）。没有陶瓷件。
  天润已做好有库存：100 个 C1 加热芯，100 个 C2 底盘，100 个 C3 盖盘。

焊接螺母（贵厂焊接）
  M6 六角凸焊螺母，DIN 929，A2（304）不锈钢，对边 10，厚 5，对准螺栓孔中心，贴在墙的内侧面，一个角朝正上方（09 上平边朝上）。
  共 24 颗：01 x7、03 x5、06 x5、09 x7。STEP / STL 里螺母和零件是一个实体。29 个隔套也一样焊在 01 / 06 的外侧，也在这两个 STEP / STL 里。文件里是 Ø6.6 通孔；如果焊接螺母带定位凸台，
  请把该处孔开到凸台直径。

螺栓和脚
  每圈螺栓（顶圈、底圈、座圈、盖子下圈、盖子上圈）5 颗 M6，在 41.5 / 113.5 / 185.5 / 257.5 / 329.5 度。
  螺栓和散装螺母不在这个订单里：由我们自己买（不变）。圈螺栓为 M6 x 16。
  01 底圈用 5 颗散装 ISO 4032 M6 螺母（组装时我们扶住）。3 个不锈钢标准脚在 Ø108 圆上 5.5 / 125.5 / 245.5 度，每个高 38.1 mm（1.5 英寸）（高 38.1 ±0.3，孔 Ø5.5-5.8），M5 x 50 脚螺丝穿过托盘，
  托盘下面垫 M5 x 25 x 1.5 大垫片 + M5 螺母。托盘底边的黑色硅胶 U 型包边条和中心孔的硅胶护线圈由我们安装。
  合页中心在 292.5 度，正对提手。

组装
  零件分开发货，全部在美国组装。每个零件焊好螺母即可，不需要特别的焊接顺序。CAD 已检查：每个 STEP 是一个实体，零件之间
  没有接触，每颗螺栓和孔、焊接螺母对齐，盖子 15 到 135 度打开都不碰。
