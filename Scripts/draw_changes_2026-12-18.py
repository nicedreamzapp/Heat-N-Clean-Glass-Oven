"""2026-12-18 pictures: 04 with the 2 P-clip holes (plan, cut from the package STL) (the 01 fuse picture was dropped: no fuse on the oven). usage: .venv-cad/bin/python Scripts/draw_changes_2026-12-18.py FAB_PACKAGE_2026-12-18"""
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
print("pictures ok")
