"""PRINT_SET_2026-11-28 (weld nuts printed as part of 01/03/06/09, hinge H1/H2/H3 at 292.5; was 2026-11-12): plastic fit/display print set (Matt 2026-11-08; 2026-11-12 = the 20.0 mm ring).
12 metal parts copied from FAB_PACKAGE_2026-11-12 (no 14 tray this round) + 6 ceramic solids drawn here
at the measured sizes (hnc_params + the viewer meshes). Fit check places each ceramic where the viewers put it.
R2: C1 core 90.4 tall and C2 base disk 4.9 thick (Matt's calipers on the real ceramic: stack 95.3), so on the print the
core top is flush with the 05 cap top. Writes README.txt (EN + 中文) and the zip.
Run: .venv-cad/bin/python Scripts/build_print_set.py"""
import os, sys, math, shutil, json
from build123d import *
sys.path.insert(0, os.path.dirname(__file__)); import hnc_params as P
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAG = "2026-11-28"
PKG = os.path.join(ROOT, "FAB_PACKAGE_" + TAG); OUT = os.path.join(ROOT, "PRINT_SET_" + TAG)
if os.path.isdir(OUT): shutil.rmtree(OUT)
for d in ("STL", "STEP"): os.makedirs(os.path.join(OUT, d), exist_ok=True)
METAL = ["01_Inner_Wall_Tube", "02_Outer_Perforated_Tube", "03_Support_Ring", "04_Bottom_Cap", "05_One_Piece_Top_Cap",
         "06_Lid_Inner_Tube", "07_Lid_Outer_Perforated_Tube", "08_Lid_Top_Disk", "09_Lid_Ceramic_Holder",
         "10_Lid_Handle", "H1_Hinge_Body_Leaf", "H2_Hinge_Lid_Leaf", "H3_Hinge_Pin"]
for n in METAL: shutil.copy(os.path.join(PKG, "STL", n + ".stl"), os.path.join(OUT, "STL", n + ".stl"))

def solid(x): return x if not isinstance(x, ShapeList) else Compound(children=list(x))
def cyl(r, h, z0=0): return Pos(0, 0, z0) * Cylinder(r, h, align=(Align.CENTER, Align.CENTER, Align.MIN))
def ring(ri, ro, z0, z1): return cyl(ro, z1 - z0, z0) - cyl(ri, z1 - z0, z0)
def radial(ang, r_mid, z, rad, length): return Rot(0, 0, ang) * Pos(r_mid, 0, z) * Rot(0, 90, 0) * Cylinder(rad, length)
RO, RI, H = P.ceramic_outer_r, P.ceramic_inner_r, P.ceramic_core_h_real    # 46.25 / 40.75 / 90.4 (R2: real core)
U = P.body_raise                                                              # 2.66
BOLT = P.ring_screw_angles                                                    # 41.5 + n*72 (5 per ring since 2026-11-12; 52.4 + n*60 before)

# C1 heater core: tube, 4 glass slots (10.5 wide, 23.5 deep, R5.25 round bottom) at the hnc_params angles,
# thermocouple hole Ø6.4 at 314.6 deg z 8.2, helical heater-wire groove (30 wraps z 15.5-66.5, 1.0 wide, 0.6 deep, as the viewer mesh)
core = ring(RI, RO, 0, H)
sb = H - P.slot_depth                                       # 66.9 slot bottom (23.5 from the top)
for a in P.slot_positions:
    sl = Pos(0, 0, sb + P.slot_width / 2) * Box(RO + 3, P.slot_width, H, align=(Align.MIN, Align.CENTER, Align.MIN))
    sl += Pos(0, 0, sb + P.slot_width / 2) * Rot(0, 90, 0) * Cylinder(P.slot_width / 2, RO + 3, align=(Align.CENTER, Align.CENTER, Align.MIN))
    core -= Rot(0, 0, a) * sl
core -= radial(P.hole_position_angle, (RI + RO) / 2, P.hole_center_height, P.hole_diameter / 2, 12)
GROOVE = os.environ.get("HNC_GROOVE", "1") == "1"
if GROOVE:
    pitch = (P.groove_start_height - P.groove_end_height) / P.num_wraps     # 1.7
    hx = Helix(pitch, P.groove_start_height - P.groove_end_height, RO + 0.2, center=(0, 0, P.groove_end_height))
    p0 = hx @ 0; t0 = hx % 0
    pl = Plane(origin=p0, z_dir=t0, x_dir=(p0.X, p0.Y, 0))
    with BuildSketch(pl) as sk: Rectangle(1.6, 1.0)        # radial 45.65 .. 47.25 (0.6 into the wall, helix at r 46.45)
    sw = sweep(sk.sketch, path=hx, is_frenet=True)
    core = core - sw
core = solid(core)

def disk(t=6.0):   # base / lid disk as modelled: Ø92.5 body + raised centre Ø77 x 1.0 with a 0.5 taper, t overall
    pts = [(0, 0), (38.5, 0), (38.5, 1.0), (46.25, 1.5), (46.25, t), (0, t)]
    with BuildPart() as bp:
        with BuildSketch(Plane.XZ): Polygon(*pts, align=None)
        revolve(axis=Axis.Z)
    return bp.part
SP_RI, SP_RO = P.housing_outer_r + 0.4, P.mesh_inner_r   # fill the air gap: ID 124.1 / OD 129.3 (136.1 / 144.1 before 2026-11-12)
def spacer(h, extra=(), zh=None):   # 5 radial Ø6.6 holes at mid height (zh: hole height from the bottom, the 12.7 bottom ring) on the bolt angles (+ the 2 hinge holes on the top / lower lid ring, 2026-11-28)
    ri, ro = SP_RI, SP_RO
    s = ring(ri, ro, 0, h)
    for a in list(BOLT) + list(extra): s -= radial(a, (ri + ro) / 2, h / 2 if zh is None else zh, 3.3, 8)
    return solid(s)
FOOT_H = 38.1     # 2026-12-01 Matt: legs 1.5 in, so the 22 mm Skutt insulators leave ~20 mm above the tray for the wires
def foot():      # C6, 2026-12-01 "make the perfect ceramic shape": Ø28 x 6 base, Ø20 post, 38.1 tall, Ø5.5 through hole (M5).
    # Ceramic-friendly: 0.8 chamfers on every outer edge and a 1.0 x 45 deg step where the post meets the base (no sharp
    # inside corner to crack from), 0.5 chamfer at both hole ends so the screw and washer don't chip the edge.
    r_h, H, Hb = P.leg_hole_d / 2, FOOT_H, 6.0
    pts = [(r_h + 0.5, 0), (13.2, 0), (14, 0.8), (14, Hb - 0.8), (13.2, Hb), (11.0, Hb), (10.0, Hb + 1.0),
           (10.0, H - 0.8), (9.2, H), (r_h + 0.5, H), (r_h, H - 0.5), (r_h, 0.5)]
    with BuildPart() as bp:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                Polyline(*pts, close=True)
            make_face()
        revolve(axis=Axis.Z)
    return solid(bp.part)
CER = {"C1_Ceramic_Heater_Core": core, "C2_Ceramic_Base_Disk": disk(P.base_disk_t_real), "C3_Ceramic_Lid_Disk": disk(),
       "C5_Spacer_Ring_10mm": spacer(10), "C5B_Spacer_Ring_Bottom_12_7mm": spacer(12.7, zh=7.7), "C5T_Spacer_Ring_Top_Hinge": spacer(10, [P.HINGE_ANGLE_DEG - 6.0, P.HINGE_ANGLE_DEG + 6.0]),
       "C5L_Spacer_Ring_Lower_Lid_Hinge": spacer(10, [P.HINGE_ANGLE_DEG - 18.4, P.HINGE_ANGLE_DEG + 18.4]), "C6_Ceramic_Foot": foot()}
info = {}
for n, s in CER.items():
    export_step(s, os.path.join(OUT, "STEP", n + ".step")); export_stl(s, os.path.join(OUT, "STL", n + ".stl"))
    bb = s.bounding_box(); info[n] = [round(bb.size.X, 1), round(bb.size.Y, 1), round(bb.size.Z, 1), len(s.solids()), round(s.volume, 1)]
    print("wrote", n, info[n])
json.dump(info, open("/tmp/print_info.json", "w"))

# ── fit check in the assembly frame (viewer positions) ─────────────────────────────────────────────────────────
if os.environ.get("HNC_FIT", "1") != "1": sys.exit(0)
metal = {n: solid(import_step(os.path.join(PKG, "STEP", n + ".step"))) for n in METAL + ["14_Steel_Tray"]}
CORE_Z = P.seat_z + P.base_disk_t_real                     # 4.46: core on the 4.9 base disk on the seat
placed = {"core": Pos(0, 0, CORE_Z) * core, "basedisk": Pos(0, 0, P.seat_z) * CER["C2_Ceramic_Base_Disk"],
          "liddisk": Pos(0, 0, 91.2 + U) * CER["C3_Ceramic_Lid_Disk"]}
# 2026-11-10 (Matt): one ring size, 10 mm x 5, each centred on its bolt line (body rings were 14 mm)
for k, z0 in (("sp_seat", -2.85), ("sp_high", 115.2 + U)): placed[k] = Pos(0, 0, z0) * CER["C5_Spacer_Ring_10mm"]
placed["sp_bot"] = Pos(0, 0, -31.7) * CER["C5B_Spacer_Ring_Bottom_12_7mm"]   # 2026-11-28: 12.7 tall, on the 04 floor, holes 7.7 up = z -24
placed["sp_top"] = Pos(0, 0, 54.0 + U) * CER["C5T_Spacer_Ring_Top_Hinge"]; placed["sp_low"] = Pos(0, 0, 95.2 + U) * CER["C5L_Spacer_Ring_Lower_Lid_Hinge"]
cap_top = metal["05_One_Piece_Top_Cap"].bounding_box().max.Z
print("FLUSH core top", round(CORE_Z + H, 3), "cap top", round(cap_top, 3), "diff", round(CORE_Z + H - cap_top, 3))
for i, a in enumerate(P.leg_angles):
    # on the tray top (-57.9 since the tray went down 1.2 on 2026-11-12), up to the 04 floor underside (-32.9); was -56.7, 1.2 into 04
    placed["foot%d" % i] = Pos(P.leg_r * math.cos(math.radians(a)), P.leg_r * math.sin(math.radians(a)), -56.7 - P.tray_drop) * CER["C6_Ceramic_Foot"]
for k, s in placed.items():
    bb = s.bounding_box()
    for n, m in metal.items():
        mb = m.bounding_box()
        if bb.max.Z < mb.min.Z or bb.min.Z > mb.max.Z: continue
        x = s & m; v = x.volume if x is not None else 0
        if v > 0.01: print("CLASH", k, n, round(v, 2), "mm3")
for i, a in enumerate(list(placed)):
    for b in list(placed)[i + 1:]:
        x = placed[a] & placed[b]; v = x.volume if x is not None else 0
        if v > 0.01: print("CLASH", a, b, round(v, 2), "mm3")
# bolt lines (M6 Ø6) through every spacer ring + both tubes: must hit no ceramic
zs = {"sp_bot": -24.0, "sp_seat": 2.15, "sp_top": 59.0 + U, "sp_low": 100.2 + U, "sp_high": 120.2 + U}
for k, zb in zs.items():
    for a in BOLT:
        rod = radial(a, (SP_RI + SP_RO) / 2, zb, 3.0, 14)
        x = rod & placed[k]; v = x.volume if x is not None else 0
        if v > 0.01: print("BOLT BLOCKED", k, a, round(v, 2))
for i, a in enumerate(P.leg_angles):
    rod = Pos(P.leg_r * math.cos(math.radians(a)), P.leg_r * math.sin(math.radians(a)), -70) * cyl(2.5, 44)   # M5 shank
    x = rod & placed["foot%d" % i]; v = x.volume if x is not None else 0
    if v > 0.01: print("LEG SCREW BLOCKED", i, round(v, 2))
print("fit check done")

# ── README (EN + 中文) from the files themselves, then the zip ─────────────────────────────────────────────────────
import trimesh
NAMES = {"01_Inner_Wall_Tube": ("Inner Wall Tube", "内壁管", 1), "02_Outer_Perforated_Tube": ("Outer Perforated Tube", "外冲孔管", 1),
         "03_Support_Ring": ("Support Ring", "支撑环", 1), "04_Bottom_Cap": ("Bottom Cap", "底盖", 1),
         "05_One_Piece_Top_Cap": ("One-Piece Top Cap", "一体顶盖", 1), "06_Lid_Inner_Tube": ("Lid Inner Tube", "盖子内管", 1),
         "07_Lid_Outer_Perforated_Tube": ("Lid Outer Perforated Tube", "盖子外冲孔管", 1), "08_Lid_Top_Disk": ("Lid Top Disk", "盖子顶盘", 1),
         "09_Lid_Ceramic_Holder": ("Lid Ceramic Holder", "盖子陶瓷托架", 1), "10_Lid_Handle": ("Lid Handle", "提手", 1),
         "H1_Hinge_Body_Leaf": ("Hinge Body Leaf (292.5 deg)", "合页本体页", 1), "H2_Hinge_Lid_Leaf": ("Hinge Lid Leaf", "合页盖子页", 1),
         "H3_Hinge_Pin": ("Hinge Pin 6 mm", "合页销 6mm", 1),
         "C1_Ceramic_Heater_Core": ("Ceramic Heater Core", "陶瓷加热芯", 1), "C2_Ceramic_Base_Disk": ("Ceramic Base Disk", "陶瓷底盘", 1),
         "C3_Ceramic_Lid_Disk": ("Ceramic Lid Disk", "陶瓷盖盘", 1),
         "C5_Spacer_Ring_10mm": ("Ceramic Spacer Ring 10 mm (seat, upper lid)", "陶瓷垫圈 10mm（座、盖上）", 2),
         "C5B_Spacer_Ring_Bottom_12_7mm": ("Ceramic Spacer Ring, bottom, 12.7 mm (stands on the cap floor)", "底部陶瓷垫圈 12.7mm（立在底盖上）", 1),
         "C5T_Spacer_Ring_Top_Hinge": ("Spacer Ring, top (+2 hinge holes)", "顶部垫圈（+2合页孔）", 1),
         "C5L_Spacer_Ring_Lower_Lid_Hinge": ("Spacer Ring, lower lid (+2 hinge holes)", "盖子下排垫圈（+2合页孔）", 1), "C6_Ceramic_Foot": ("Ceramic Foot", "陶瓷脚", 3)}
rows, big = [], (0, None)
for n, (en, zh, q) in NAMES.items():
    ext = trimesh.load(os.path.join(OUT, "STL", n + ".stl")).extents
    rows.append(f"{n + '.stl':<36}{en + ' ' + zh:<44}{q:>3}     {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f}")
    if ext.max() > big[0]: big = (ext.max(), ext, n)
pieces = sum(q for _, _, q in NAMES.values()); files = len(NAMES)
bd = P.base_disk_t_real
txt = f"""HEAT & CLEAN GLASS OVEN - PLASTIC PRINT SET {TAG}
加热清洁玻璃烤炉 - 塑料打印套件 {TAG}

PLASTIC FIT / DISPLAY MODEL ONLY, NOT HEAT RATED. Do not heat or use it as an oven.
仅用于塑料试装 / 展示模型，不耐热。请勿加热或当作烤炉使用。

2026-11-28 (replaces the 2026-11-12 print set): every M6 bolt goes into a weld nut welded inside its part (01 x7, 03 x5,
06 x5, 09 x7). In this print the nuts are printed as part of 01 / 03 / 06 / 09 with a 5.0 mm hole: an M6 bolt cuts its own
thread in plastic. The hinge is the real hinge H1 / H2 / H3, centred at 292.5 deg on its own 2 bolts per leaf, so the top
spacer (C5T) and the lower lid spacer (C5L) have 2 extra hinge holes. 01's bottom row of 5 holes has no nuts (those 5 bolts take loose M6
nuts). 03 slides up into 01 from the open bottom: it cannot pass the top nuts from above.
2026-11-28（替换 2026-11-12 打印套件）：每颗 M6 螺栓都拧进焊在零件里面的焊接螺母（01 x7、03 x5、06 x5、09 x7）。打印件里螺母和
01 / 03 / 06 / 09 打成一体，孔径 5.0 mm：M6 螺栓可以在塑料里自己攻丝。合页是真正的合页 H1 / H2 / H3，中心 292.5 度，每片有自己的 2 颗螺栓，
所以顶部垫圈（C5T）和盖子下排垫圈（C5L）多 2 个合页孔。01 底圈 5 个孔没有螺母（这 5 颗螺栓用散装 M6 螺母）。03 从 01 敞开的底部向上滑入：从上面过不去顶部螺母。

2026-11-12 (replaces the 2026-11-08 R2 print set): the top cap ring, ceramic edge to cap edge, is 20.0 mm (was 28.4) so
the smallest glass slurper (21 mm bowl to bend) fits: insulation 14.6 (was 20.6), air gap 3.0 (was 4.4), top cap edge 0.5
past the outer tube (was 1.5). Outer tube OD 131.7, bottom cap and lid top disk OD 134.7. Spacer rings C5 are now
ID {2*SP_RI:.1f} / OD {2*SP_RO:.1f}. Heights did not change: the C1 top is still flush with the 05 cap top.
2026-11-12（替换 2026-11-08 R2 打印套件）：顶盖圆环（陶瓷边到顶盖边）20.0 mm（原来 28.4），最小的玻璃 slurper（碗到弯头 21 mm）
可以放上去：保温层 14.6（原来 20.6），空气层 3.0（原来 4.4），顶盖边比外管多 0.5（原来 1.5）。外管外径 131.7，底盖和盖子顶盘外径 134.7。
垫圈环 C5 现在内径 {2*SP_RI:.1f} / 外径 {2*SP_RO:.1f}。高度不改：C1 顶面仍和 05 顶盖顶面齐平。
2026-11-12 (later): 5 bolts per ring (was 6), 72 deg apart between the glass slots, so the spacer rings C5 have 5 holes;
the 3 feet are evenly 120 deg apart at {', '.join('%g' % a for a in P.leg_angles)} deg (clear of the bolts) with M5 leg screws.
2026-11-12（更新）：每圈 5 颗螺栓（原来 6 颗），间隔 72 度，位于玻璃槽之间，所以垫圈 C5 有 5 个孔；3 个脚均布 120 度，在
{', '.join('%g' % a for a in P.leg_angles)} 度（避开螺栓），用 M5 脚螺丝。

All files in mm, true size (scale 100%). Metal parts are placed in their assembled position; the slicer can re-centre them.
所有文件单位为毫米，1:1 真实尺寸（100% 比例）。金属件按装配位置导出，切片软件可重新居中。
Metal parts copy the machining package FAB_PACKAGE_{TAG}. Sheet walls are 0.8 / 1.2 mm thick: print at true size, fine nozzle or resin.
金属件来自加工包 FAB_PACKAGE_{TAG}。板壁厚 0.8 / 1.2 mm：按真实尺寸打印，用细喷嘴或光固化。
Ceramic parts (C1-C6) are drawn at the measured ceramic sizes; STEP files for them are in STEP/.
陶瓷件（C1-C6）按实测陶瓷尺寸绘制，其 STEP 文件在 STEP/ 文件夹。

TOTAL: {pieces} pieces, {files} files.   合计：{pieces} 件，{files} 个文件。
Largest part {big[1][0]:.1f} x {big[1][1]:.1f} x {big[1][2]:.1f} mm ({big[2]}): every part fits a 256 x 256 x 256 mm bed.
最大零件 {big[1][0]:.1f} x {big[1][1]:.1f} x {big[1][2]:.1f} mm：全部零件可放入 256 x 256 x 256 mm 打印平台。

File                                Part / 零件                              Qty 数量  Size mm (x*y*z)
""" + "\n".join(rows) + f"""

Ceramic details / 陶瓷细节:
C1: OD 92.5 / ID 81.5, h {H}; 4 glass slots 10.5 wide x {P.slot_depth} deep, R5.25 round bottom, at 6.5 / 77.1 / 147.7 / 218.3 deg;
    thermocouple hole 6.4 at 314.6 deg, 8.2 high; heater-wire groove: helix, 30 turns from 15.5 to 66.5 high, 1.0 wide, 0.6 deep.
    外径 92.5 / 内径 81.5，高 {H}；4 个玻璃槽 宽 10.5 x 深 {P.slot_depth}，底部 R5.25 圆弧，角度 6.5 / 77.1 / 147.7 / 218.3 度；
    热电偶孔 6.4，314.6 度，高 8.2；加热丝螺旋槽：30 圈，高 15.5 至 66.5，宽 1.0，深 0.6。
C2: OD 92.5, {bd} overall: {bd - 1.5:.1f} body + raised centre 77.0 x 1.0 with a 0.5 taper. 外径 92.5，总厚 {bd}（{bd - 1.5:.1f} 主体 + 中间凸台 77.0 x 1.0，0.5 斜边）。
C3: OD 92.5, 6.0 overall: 4.5 body + raised centre 77.0 x 1.0 with a 0.5 taper. 外径 92.5，总厚 6.0（4.5 主体 + 中间凸台 77.0 x 1.0，0.5 斜边）。
C5 (4 rings 10 mm tall: seat, top, 2 lid; the bottom ring C5B is 12.7 tall, holes 7.7 up, so it stands on the 04 floor with its holes on the bolt line): ID {2*SP_RI:.1f} / OD {2*SP_RO:.1f}, {len(BOLT)} radial holes 6.6 at mid height (C5T / C5L: + 2 hinge holes), at {BOLT[0]:g} + n x {BOLT[1]-BOLT[0]:g} deg. C5（4 个垫圈高 10 mm：座、顶、盖子 2 个；底部垫圈 C5B 高 12.7，孔离底 7.7，立在 04 底盖上，孔正对螺栓线）：内径 {2*SP_RI:.1f} / 外径 {2*SP_RO:.1f}，{len(BOLT)} 个径向孔 6.6，位于中间高度，角度 {BOLT[0]:g} + n x {BOLT[1]-BOLT[0]:g} 度。
C6: Ø28 x 6 base, Ø20 post, 38.1 (1.5 in) tall, Ø5.5 hole through (M5 x 50); 0.8 chamfers on outer edges, 1 mm 45° step at the post, 0.5 chamfer at the hole ends. 底座 Ø28 x 6，立柱 Ø20，总高 38.1（1.5 英寸），通孔 Ø5.5（M5 x 50）；外边倒角 0.8，立柱根部 1 mm 45° 过渡，孔两端倒角 0.5。

FASTENERS NOT INCLUDED, BUY THEM: {5*len(BOLT)} M6 bolts for the rings + 2 M6 x 16 + 2 M6 x 18 for the hinge + 5 loose M6 nuts for 01's bottom row (every other nut is
part of its part), 2 M4 screws (handle), 3 leg screws M5 x 50 socket head + washers + nuts.
紧固件不包含，请购买：圈螺栓 {5*len(BOLT)} 颗 M6，合页 2 颗 M6 x 16 + 2 颗 M6 x 18 + 01 底圈 5 颗散装 M6 螺母（其余螺母是零件的一部分），2 个 M4 螺丝（提手），3 个 M5 x 40 内六角脚螺丝 + 垫片 + 螺母。

Part 14 Steel Tray is NOT in this round (it stays in the design).
14 号钢托盘本次不打印（仍保留在设计中）。

Hinge H1 + H2 + H3 is the real hinge (2026-11-18 thick hinge), at 292.5 deg since 2026-11-28.
H1 + H2 + H3 是真正的合页（2026-11-18 加厚版），2026-11-28 起在 292.5 度。
"""
open(os.path.join(OUT, "README.txt"), "w", encoding="utf-8").write(txt)
ZIP = os.path.join(os.environ.get("HNC_ZIPDIR", "/tmp"), f"Heat-N-Clean_Print_Set_{TAG}.zip")   # uploaded to the wholesale site, not committed
if os.path.exists(ZIP): os.remove(ZIP)
import zipfile
with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
    for dp, _, fs in os.walk(OUT):
        for f in sorted(fs): z.write(os.path.join(dp, f), os.path.relpath(os.path.join(dp, f), ROOT))
print("README + zip", ZIP, os.path.getsize(ZIP))
