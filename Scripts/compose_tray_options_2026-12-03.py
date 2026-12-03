"""Side-by-side A | B | C for the tray options (2026-12-03). Usage: compose.py <dir with {view}_{A,B,C}.png> <out dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
LBL = {"Dblack": "D  270 x 170, black silicone", "Dgreen": "D  270 x 170, green silicone", "A": "A  Round Ø170", "B": "B  Rounded square 170", "C": "C  Round Ø200 + drip lip"}
try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 44)
except Exception:
    font = ImageFont.load_default()
KEYS = sys.argv[3].split(",") if len(sys.argv) > 3 else list("ABC")
TAG = sys.argv[4] if len(sys.argv) > 4 else ""
for view in ("top", "under"):
    ims = [Image.open(os.path.join(src, f"{view}_{k}.png")).convert("RGB") for k in KEYS]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * len(KEYS) + 10 * (len(KEYS) - 1), h), (8, 8, 9))
    d = ImageDraw.Draw(sheet)
    for i, (k, im) in enumerate(zip(KEYS, ims)):
        sheet.paste(im, (i * (w + 10), 0))
        d.text((i * (w + 10) + 30, 24), LBL[k], fill=(235, 235, 235), font=font)
    sheet.save(os.path.join(out, f"tray_options{TAG}_{view}.jpg"), quality=88)
    for k, im in zip(KEYS, ims):
        im.save(os.path.join(out, f"{view}_{k}.jpg"), quality=88)
print("ok")
