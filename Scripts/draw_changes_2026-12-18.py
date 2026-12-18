"""2026-12-18 pictures: 04 with the 2 P-clip holes (plan, cut from the package STL) and 01 with the thermal fuse spot (wall
unrolled, inside view). usage: .venv-cad/bin/python Scripts/draw_changes_2026-12-18.py FAB_PACKAGE_2026-12-18"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle, Rectangle, Polygon
import trimesh
import hnc_params as HP
fp = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
fm.fontManager.addfont(fp); plt.rcParams["font.family"] = fm.FontProperties(fname=fp).get_name()
PKG = sys.argv[1]
P = lambda a, r: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
# ---- 04 plan (looking down from inside the oven) ----
m = trimesh.load(os.path.join(PKG, "STL", "04_Bottom_Cap.stl"))
import numpy as np
T_ = m.vertices[m.faces]; zc = -32.3; d_ = T_[:, :, 2] - zc
fig, ax = plt.subplots(figsize=(8, 8), dpi=120); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Circle((0, 0), HP.cap_outer_r, fc="#cfdcf2", ec="none"))
for tri, dd in zip(T_, d_):   # plain plane/triangle cut (no shapely / networkx in the env)
    if dd.min() >= 0 or dd.max() <= 0: continue
    pts = [tri[i] + (tri[j] - tri[i]) * dd[i] / (dd[i] - dd[j]) for i, j in ((0, 1), (1, 2), (2, 0)) if (dd[i] > 0) != (dd[j] > 0)]
    if len(pts) == 2: ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color="#2f6fd6", lw=1.2)
for a, r in HP.pclip_holes04: ax.add_patch(Circle(P(a, r), HP.pclip_hole_d / 2, fc="white", ec="none"))
for a in HP.lead_hole_angles04: ax.add_patch(Circle(P(a, HP.lead_hole_r04_new), 6.0, fc="white", ec="none"))
ax.add_patch(Circle(P(*HP.tc_hole_04), 6.0, fc="white", ec="none"))
for a in HP.leg_angles: ax.add_patch(Circle(P(a, 54), HP.leg_hole_d / 2, fc="white", ec="none"))
for a in HP.lead_hole_angles04: ax.add_patch(Circle(P(a, HP.lead_hole_r04_new), 11.15, fill=False, ls="--", ec="#b55", lw=1.2))
ax.add_patch(Circle(P(*HP.tc_hole_04), 11.15, fill=False, ls="--", ec="#b55", lw=1.2))
for a in HP.leg_angles:
    ax.add_patch(Circle(P(a, 54), 4.25, fill=False, ec="#333", lw=1)); ax.add_patch(Circle(P(a, 54), 14, fill=False, ls=":", ec="#666"))
for a, r in HP.pclip_holes04:
    x, y = P(a, r); ax.add_patch(Circle((x, y), 4.0, fill=False, ls="--", ec="#e07000", lw=1.2))
    ax.annotate(f"NEW Ø{HP.pclip_hole_d:g} P-clip hole\nr {r:g}, {a:g}°", xy=(x, y), xytext=(x + 12, y + 22) if a < 160 else (x - 55, y - 30),
                fontsize=10, color="#c05000", fontweight="normal", arrowprops=dict(arrowstyle="->", color="#c05000"))
for a in HP.lead_hole_angles04:
    x, y = P(a, HP.lead_hole_r04_new); ax.text(x + 2, y + 13, f"Skutt Ø12\n(lip Ø22.3)", fontsize=8, color="#933", ha="center")
ax.text(*P(HP.tc_hole_04[0], 40), "TC", fontsize=9, ha="center", va="center", color="#933")
ax.text(0, 80, "04 Bottom Cap, 2026-12-18: 2 NEW Ø4.5 holes for the P-clips\n04 底盖：新增 2 个 Ø4.5 孔（P 型线卡）", ha="center", fontsize=12, fontweight="normal")
ax.text(0, -84, "plan from inside, cut through the floor (from the package STL). Dashed red = Skutt lips, orange = M4 head Ø8, dotted = foot Ø28 (under)", ha="center", fontsize=8)
ax.set_xlim(-80, 80); ax.set_ylim(-90, 92)
fig.savefig(os.path.join(PKG, "04_PClip_Holes_2026-12-18.png"), bbox_inches="tight"); plt.close(fig)
# ---- 01 unrolled, seen from inside, 100..230 deg ----
R = HP.housing_inner_r
X = lambda a: R * math.radians(a)
fig, ax = plt.subplots(figsize=(11, 7), dpi=120); ax.set_aspect("equal")
a0, a1 = 100, 230
ax.add_patch(Rectangle((X(a0), -31.7), X(a1) - X(a0), 75, fc="#f3d9c9", ec="#d9825a"))
ax.add_patch(Rectangle((X(a0), -6.3), X(a1) - X(a0), 0.8, fc="#2fa84f", alpha=.8)); ax.add_patch(Rectangle((X(a0), -5.5), X(a1) - X(a0), 14.0, fc="#2fa84f", alpha=.25))
ax.text(X(a1) - 2, 1.5, "03 plate + bolt wall (inside)", ha="right", fontsize=8, color="#1d6b33")
ax.axhline(4.46, color="#888", ls=":", lw=.8); ax.text(X(a0) + 1, 5.2, "ceramic core bottom z 4.46 (coil just above)", fontsize=8, color="#666")
for a in HP.ring_screw_angles:
    if a0 <= a <= a1:
        for z in (-24.0, 2.15):
            ax.add_patch(Circle((X(a), z), 3.3, fc="white", ec="k")); ax.add_patch(Circle((X(a), z), 5.0, fill=False, ls="--", ec="#777"))
            ax.text(X(a), z - 7.5, f"M6 + sleeve\n{a:g}°", ha="center", fontsize=7.5)
for a in HP.lead_hole_angles: ax.add_patch(Rectangle((X(a) - 3.7 * R / 53.5, -5.5), 7.4 * R / 53.5, 30, fc="none", ec="#b55", ls="--")); 
for a in HP.lead_hole_angles: ax.text(X(a), 26, f"beaded lead\n{a:g}° (r 53.5)", ha="center", fontsize=7.5, color="#933")
fd, fl, fz = HP.fuse_body
ax.add_patch(Rectangle((X(HP.fuse_angle) - fd / 2, fz - fl / 2), fd, fl, fc="#ffd400", ec="k", lw=1.2))
ax.text(X(HP.fuse_angle) + 4, fz + 7, "thermal fuse ~930°F\n(inside face of 01)", fontsize=9, fontweight="normal")
for a, z, d in HP.fuse_holes01:
    ax.add_patch(Circle((X(a), z), d / 2, fc="#e07000", ec="k"))
lab = ["Ø3.4 M3 clip screw", "Ø4.5 leads out to the 01-02 gap", "Ø4.5 leads back in, 03-04 chamber"]
for (a, z, d), t in zip(HP.fuse_holes01, lab): ax.annotate(t, xy=(X(a), z), xytext=(X(a) - 38, z + (3 if z > 20 else -2)), fontsize=8.5, color="#c05000", arrowprops=dict(arrowstyle="->", color="#c05000"))
ax.plot([X(160) + 2.5, X(160) + 2.5], [14, -16], color="#c05000", ls=(0, (4, 2)), lw=1.5); ax.text(X(160) + 4, -1, "leads run down\nthe air gap\n(outside 01)", fontsize=7.5, color="#c05000")
ax.axhline(-31.7, color="#2f6fd6", lw=2); ax.text(X(a0) + 1, -30.5, "04 floor", fontsize=8, color="#2f6fd6")
ax.set_xticks([X(a) for a in range(a0, a1 + 1, 10)]); ax.set_xticklabels([f"{a}°" for a in range(a0, a1 + 1, 10)], fontsize=8)
ax.set_ylabel("z (mm)"); ax.set_xlim(X(a0), X(a1)); ax.set_ylim(-34, 44)
ax.set_title("01 Inner Wall Tube, 2026-12-18: thermal fuse spot + 3 NEW holes (wall unrolled, seen from inside)\n01 内壁管：温度保险丝位置 + 新增 3 个孔（展开图，从内侧看）", fontsize=11)
fig.savefig(os.path.join(PKG, "01_Thermal_Fuse_2026-12-18.png"), bbox_inches="tight"); plt.close(fig)
print("pictures ok")
