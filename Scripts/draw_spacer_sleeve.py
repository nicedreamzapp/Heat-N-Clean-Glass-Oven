"""15 Spacer Sleeve drawing (EN + ZH), 2026-12-07, updated 2026-12-18 (L 2.0, ID 7.0, spot welds drawn as spot welds). usage: .venv-cad/bin/python Scripts/draw_spacer_sleeve.py FAB_PACKAGE_2026-12-18/15_Spacer_Sleeve.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle, Rectangle, Polygon
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hnc_params as HP
L_, ID_ = HP.sleeve_len, HP.sleeve_id
fp = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
fm.fontManager.addfont(fp); plt.rcParams["font.family"] = fm.FontProperties(fname=fp).get_name()
OUT = sys.argv[1]
fig = plt.figure(figsize=(11, 8.5), dpi=160)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 110); ax.set_ylim(0, 85); ax.axis("off")
ax.add_patch(Rectangle((1.5, 1.5), 107, 82, fill=False, lw=1.5))
ax.text(55, 79.5, "15  Spacer Sleeve  /  不锈钢隔套", ha="center", fontsize=22, weight="bold")
ax.text(55, 75.5, "Heat & Clean Glass Oven, 2026-12-18 (CHANGED: length 2.5 -> 2.0, ID 6.4 -> 7.0).  /  2026-12-18 修改：长度 2.5 -> 2.0，内径 6.4 -> 7.0。", ha="center", fontsize=10.5)
S = 3.2  # drawing scale: 1 mm = 3.2 units
# end view
cx, cy = 26, 46
ax.add_patch(Circle((cx, cy), 5.0 * S, fc="#d7dbe0", ec="k", lw=1.6)); ax.add_patch(Circle((cx, cy), ID_ / 2 * S, fc="white", ec="k", lw=1.6))
ax.plot([cx - 19, cx + 19], [cy, cy], "k-.", lw=0.6); ax.plot([cx, cx], [cy - 19, cy + 19], "k-.", lw=0.6)
ax.annotate("", xy=(cx - 5 * S, cy - 20), xytext=(cx + 5 * S, cy - 20), arrowprops=dict(arrowstyle="<->", lw=1))
ax.plot([cx - 5 * S] * 2, [cy - 21, cy - 1], "k-", lw=0.4); ax.plot([cx + 5 * S] * 2, [cy - 21, cy - 1], "k-", lw=0.4)
ax.text(cx, cy - 23.5, "OD Ø10.0 ±0.2  /  外径", ha="center", fontsize=11)
ax.annotate("ID Ø7.0 (6.9 - 7.2)\n内径", xy=(cx + ID_ / 2 * S * 0.7, cy + ID_ / 2 * S * 0.7), xytext=(cx + 12, cy + 22), fontsize=11, arrowprops=dict(arrowstyle="->", lw=1))
ax.text(cx, 72.5, "END VIEW  /  端视图", ha="center", fontsize=12, weight="bold")
# side section
sx, sy = 64, 46; L = L_ * S; RI = ID_ / 2
for y0, y1 in ((RI, 5.0), (-5.0, -RI)):
    ax.add_patch(Rectangle((sx, sy + y0 * S), L, (y1 - y0) * S, fc="#d7dbe0", ec="k", lw=1.6, hatch="////"))
ax.plot([sx - 4, sx + L + 4], [sy, sy], "k-.", lw=0.6)
ax.plot([sx, sx + L], [sy + RI * S] * 2, "k-", lw=1.2); ax.plot([sx, sx + L], [sy - RI * S] * 2, "k-", lw=1.2)
ax.annotate("", xy=(sx, sy + 5 * S + 4.5), xytext=(sx + L, sy + 5 * S + 4.5), arrowprops=dict(arrowstyle="<->", lw=1))
ax.plot([sx] * 2, [sy + 5 * S + 1, sy + 5 * S + 6.5], "k-", lw=0.4); ax.plot([sx + L] * 2, [sy + 5 * S + 1, sy + 5 * S + 6.5], "k-", lw=0.4)
ax.text(sx + L / 2, sy + 5 * S + 7.0, "2.0  +0 / -0.1   长度", ha="center", fontsize=11)
ax.text(sx + L / 2, 72.5, "SECTION  /  剖面", ha="center", fontsize=12, weight="bold")
for yy in (sy + 4.1 * S, sy - 4.1 * S): ax.add_patch(Circle((sx, yy), 0.9, fc="#333", ec="k", lw=0.5))
ax.annotate("spot weld to 01 / 06 / 点焊", xy=(sx - 0.3, sy - 4.1 * S), xytext=(sx - 16, sy - 26), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.text(sx - 4, 24, "Both ends flat, parallel,\ndeburred, no sharp edge.\n两端平整、平行，\n去毛刺，无锐边。", fontsize=10, va="center")
# where it goes (small sketch, not to scale)
px, py = 90, 40
ax.text(px + 1, py + 23.5, "WHERE IT GOES (not to scale)\n安装位置（示意）", ha="center", fontsize=10, weight="bold")
ax.add_patch(Rectangle((px - 6, py - 2), 2.0, 20, fc="#d9825a", ec="k")); ax.text(px - 5, py - 4.5, "01 / 06", ha="center", fontsize=8.5)
ax.add_patch(Rectangle((px + 4, py - 2), 3.0, 20, fc="#a9b4c2", ec="k")); ax.text(px + 5.5, py - 4.5, "02 / 07", ha="center", fontsize=8.5)
ax.add_patch(Rectangle((px - 4, py + 4), 5.3, 12, fc="#b8bec6", ec="k", hatch="////"))   # sleeve 2.0 long (sketch, not to scale)
from matplotlib.patches import Ellipse
for yy in (py + 5.2, py + 14.8):   # SPOT WELDS: small round nuggets where the sleeve end touches 01 / 06 (no fillet, no seam)
    ax.add_patch(Ellipse((px - 4, yy), 1.6, 1.6, fc="#333", ec="k", lw=0.6))
ax.annotate("spot weld (2-3 spots,\nno fillet) / 点焊（2-3 点，\n不要角焊）", xy=(px - 4.3, py + 5.2), xytext=(px - 19, py - 1.5), fontsize=8.0, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.annotate("1.0 gap (0.8 at corners) / 间隙", xy=(px + 2.6, py + 3.5), xytext=(px - 8, py - 8.5), fontsize=8.5, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.add_patch(Rectangle((px - 10, py + 7.2), 21.5, 5.6, fc="#2d3136", ec="k"))
ax.add_patch(Rectangle((px + 7, py + 5), 3.5, 10, fc="#2d3136", ec="k"))
ax.text(px + 13, py + 10, "M6 bolt\n螺栓", fontsize=8.5, va="center")
# notes
notes = [
 "Material: 304 stainless steel (round bar or tube, turned / cut).   材料：304 不锈钢（圆棒或管材，车削 / 切断）。",
 "Quantity: 29 per oven, 2,900 for 100 ovens, supplied welded on.   数量：每台 29 个，100 台共 2,900 个，焊好交货。",
 "SPOT-WELDED (2-3 spots, NO fillet / seam weld) to the outside of 01 / 06, centred on each hole, hole clear.",
 "点焊（2-3 个焊点，不要角焊 / 满焊）在 01 / 06 外侧，对准孔中心，孔保持畅通。",
 "01 carries 17, 06 carries 12: one at every M6 bolt that crosses the 3.0 mm gap to the outer tube (02 / 07):",
 "bottom 5, seat 5, top 5 + 2 hinge, lower lid 5 + 2 hinge, upper lid 5.   01 上 17 个，06 上 12 个，每颗穿过 3.0 mm 间隙的螺栓一个：",
 "底圈 5，座圈 5，顶圈 5 + 合页 2，盖子下圈 5 + 合页 2，盖子上圈 5。",
 "Bolts: M6 x 16 A2 (we buy, not on this order). 02 / 07 slide over with 1.0 mm (0.8 at corners).   螺栓 M6 x 16（我们自己买）。02 / 07 套上时间隙 1.0 mm（角处 0.8）。",
 "STEP: STEP/15_Spacer_Sleeve.step (also welded into 01 / 06 STEP)   Units: mm   单位：毫米",
]
for i, t in enumerate(notes): ax.text(5, 17.4 - i * 1.85, t, fontsize=9.1)
fig.savefig(OUT); print("wrote", OUT)
