"""15 Spacer Sleeve drawing (EN + ZH), 2026-12-07. usage: .venv-cad/bin/python Scripts/draw_spacer_sleeve.py FAB_PACKAGE_2026-11-28/15_Spacer_Sleeve.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle, Rectangle, Polygon
import sys
fp = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
fm.fontManager.addfont(fp); plt.rcParams["font.family"] = fm.FontProperties(fname=fp).get_name()
OUT = sys.argv[1]
fig = plt.figure(figsize=(11, 8.5), dpi=160)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 110); ax.set_ylim(0, 85); ax.axis("off")
ax.add_patch(Rectangle((1.5, 1.5), 107, 82, fill=False, lw=1.5))
ax.text(55, 79.5, "15  Spacer Sleeve  /  不锈钢隔套", ha="center", fontsize=22, weight="bold")
ax.text(55, 75.5, "Heat & Clean Glass Oven, 2026-12-07.  Replaces the C5 ceramic spacer ring (removed).  /  替代 C5 陶瓷垫圈（已取消）。", ha="center", fontsize=10.5)
S = 3.2  # drawing scale: 1 mm = 3.2 units
# end view
cx, cy = 26, 46
ax.add_patch(Circle((cx, cy), 5.0 * S, fc="#d7dbe0", ec="k", lw=1.6)); ax.add_patch(Circle((cx, cy), 3.2 * S, fc="white", ec="k", lw=1.6))
ax.plot([cx - 19, cx + 19], [cy, cy], "k-.", lw=0.6); ax.plot([cx, cx], [cy - 19, cy + 19], "k-.", lw=0.6)
ax.annotate("", xy=(cx - 5 * S, cy - 20), xytext=(cx + 5 * S, cy - 20), arrowprops=dict(arrowstyle="<->", lw=1))
ax.plot([cx - 5 * S] * 2, [cy - 21, cy - 1], "k-", lw=0.4); ax.plot([cx + 5 * S] * 2, [cy - 21, cy - 1], "k-", lw=0.4)
ax.text(cx, cy - 23.5, "OD Ø10.0 ±0.2  /  外径", ha="center", fontsize=11)
ax.annotate("ID Ø6.4 (6.3 - 6.6)\n内径", xy=(cx + 3.2 * S * 0.7, cy + 3.2 * S * 0.7), xytext=(cx + 12, cy + 22), fontsize=11, arrowprops=dict(arrowstyle="->", lw=1))
ax.text(cx, 72.5, "END VIEW  /  端视图", ha="center", fontsize=12, weight="bold")
# side section
sx, sy = 64, 46; L = 3.0 * S
for y0, y1 in ((3.2, 5.0), (-5.0, -3.2)):
    ax.add_patch(Rectangle((sx, sy + y0 * S), L, (y1 - y0) * S, fc="#d7dbe0", ec="k", lw=1.6, hatch="////"))
ax.plot([sx - 4, sx + L + 4], [sy, sy], "k-.", lw=0.6)
ax.plot([sx, sx + L], [sy + 3.2 * S] * 2, "k-", lw=1.2); ax.plot([sx, sx + L], [sy - 3.2 * S] * 2, "k-", lw=1.2)
ax.annotate("", xy=(sx, sy + 5 * S + 4.5), xytext=(sx + L, sy + 5 * S + 4.5), arrowprops=dict(arrowstyle="<->", lw=1))
ax.plot([sx] * 2, [sy + 5 * S + 1, sy + 5 * S + 6.5], "k-", lw=0.4); ax.plot([sx + L] * 2, [sy + 5 * S + 1, sy + 5 * S + 6.5], "k-", lw=0.4)
ax.text(sx + L / 2, sy + 5 * S + 7.0, "3.0  +0 / -0.1   长度", ha="center", fontsize=11)
ax.text(sx + L / 2, 72.5, "SECTION  /  剖面", ha="center", fontsize=12, weight="bold")
ax.text(sx + L + 6, sy, "Both ends flat, parallel,\ndeburred, no sharp edge.\n两端平整、平行，\n去毛刺，无锐边。", fontsize=10, va="center")
# where it goes (small sketch, not to scale)
px, py = 88, 12
ax.text(px + 1, py + 23.5, "WHERE IT GOES (not to scale)\n安装位置（示意）", ha="center", fontsize=10, weight="bold")
ax.add_patch(Rectangle((px - 6, py - 2), 2.0, 20, fc="#d9825a", ec="k")); ax.text(px - 5, py - 4.5, "01 / 06", ha="center", fontsize=8.5)
ax.add_patch(Rectangle((px + 4, py - 2), 3.0, 20, fc="#a9b4c2", ec="k")); ax.text(px + 5.5, py - 4.5, "02 / 07", ha="center", fontsize=8.5)
ax.add_patch(Rectangle((px - 4, py + 4), 8, 12, fc="#b8bec6", ec="k", hatch="////"))
ax.add_patch(Rectangle((px - 10, py + 7.2), 21.5, 5.6, fc="#2d3136", ec="k"))
ax.add_patch(Rectangle((px + 7, py + 5), 3.5, 10, fc="#2d3136", ec="k"))
ax.text(px + 13, py + 10, "M6 bolt\n螺栓", fontsize=8.5, va="center")
ax.annotate("3.0 gap / 间隙", xy=(px, py + 17), xytext=(px - 12, py + 19.5), fontsize=8.5, arrowprops=dict(arrowstyle="->", lw=0.8))
# notes
notes = [
 "Material: 304 stainless steel (round bar or tube, turned / cut).   材料：304 不锈钢（圆棒或管材，车削 / 切断）。",
 "Quantity: 29 per oven, 2,900 for 100 ovens.   数量：每台 29 个，100 台共 2,900 个。",
 "One sleeve on every M6 bolt that crosses the 3.0 mm gap between the inner tube (01 / 06) and the outer tube (02 / 07):",
 "bottom 5, seat 5, top 5 + 2 hinge, lower lid 5 + 2 hinge, upper lid 5.   每颗穿过内管和外管之间 3.0 mm 间隙的 M6 螺栓一个：",
 "底圈 5，座圈 5，顶圈 5 + 合页 2，盖子下圈 5 + 合页 2，盖子上圈 5。",
 "No metal part or bolt changes. Bolts and nuts are not on this order.   金属件和螺栓都不变。螺栓和螺母不在本订单里。",
 "STEP: STEP/15_Spacer_Sleeve.step   Units: mm   单位：毫米",
]
for i, t in enumerate(notes): ax.text(5, 14.5 - i * 1.95, t, fontsize=9.3)
fig.savefig(OUT); print("wrote", OUT)
