"""Build viewer-heater-leads.html: the heater coil + lead connection drawn on the real
11-28 oven parts (weld nuts in 01 + 03, spacer sleeves welded on 01) (viewer-full/*.glb, embedded so the page opens from file:// too)."""
import base64, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PARTS = ["feet", "legscrews", "tray", "04", "bolts_bot", "03", "bolts_seat", "basedisk", "core", "01", "02"]

models = {p: "data:model/gltf-binary;base64," + base64.b64encode((ROOT / "viewer-full" / f"{p}.glb").read_bytes()).decode() for p in PARTS}
models["c1"] = "data:application/octet-stream;base64," + base64.b64encode((ROOT / "PRINT_SET_2026-11-28" / "STL" / "C1_Ceramic_Heater_Core.stl").read_bytes()).decode()
tpl = (ROOT / "Scripts" / "viewer_heater_leads_template.html").read_text()
(ROOT / "viewer-heater-leads.html").write_text(tpl.replace("__MODELS__", json.dumps(models)))
print("wrote viewer-heater-leads.html")

# 2026-11-29: a stray apostrophe in a step string once left the live page stuck on "Loading"; refuse to ship a page whose script does not parse.
import re, subprocess, tempfile, shutil
if shutil.which("node"):
    src = re.search(r'<script type="module">(.*?)</script>', tpl, re.S).group(1)
    with tempfile.NamedTemporaryFile("w", suffix=".mjs", delete=False) as fh:
        fh.write(src)
    r = subprocess.run(["node", "--check", fh.name], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("viewer_heater_leads_template.html script does not parse:\n" + r.stderr)
    print("script parses (node --check)")
