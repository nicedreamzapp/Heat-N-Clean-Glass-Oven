# Nice Dreamz Heat & Clean Glass Oven

**The perfect heat, every time. Drop in your terp slurper, banger, or ball vape -- the oven heats the entire barrel evenly to your exact target temperature. When you're done, crank it up and burn off all the char and resin too.**

**In one sentence:** an open-hardware design for a bolt-together stainless and ceramic oven that heats glass dab pieces to a set temperature with a PID controller, then runs hotter to burn them clean.

**Status:** design complete, 14-part metal fab package ([FAB_PACKAGE_2026-11-28](FAB_PACKAGE_2026-11-28/): stainless weld nuts in 24 bolt positions (01's bottom row takes 5 loose nuts), real hinge centred at 292.5°, [build plan old vs new](FAB_PACKAGE_2026-11-28/BUILD_PLAN.md)) generated from Python CAD, every STEP checked as one solid and re-measured from the file. **October 2026: the first full plastic test print came back from Alice's shop and was test-fit on the real ceramic core** (photos below). Stainless samples are next.

![Heat & Clean Glass Oven on its steel tray with the controller box, lid open](Renders/product_2026-11-29/hero_tray_lid_open_2026-11-29.png)
![Heat & Clean Glass Oven on its steel tray with the controller box, lid closed](Renders/product_2026-11-29/hero_tray_lid_closed_2026-11-29.png)

*With tray and controller (controller box is a concept)*

![Heat & Clean Glass Oven, 2026-11-29, lid open](Renders/product_2026-11-29/oven_lid_open_2026-11-29.png)

**Watch it build itself (2026-11-28, orange = weld nuts welded in their part):** https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build

**Complete with wiring and insulation (2026-11-30), same link:** insulation packed under the base, then the base disk, then the core with its kanthal coil wound on it, then insulation packed around it. The twisted kanthal leads with their porcelain beads, the crimps, the 2 heater wires and the K-type thermocouple (threaded tip screwed into the core, soft wire down between the core and 01, through 03's Ø6.4 hole and out 04) show through every part on every tab, and 3 wires come out the bottom. Then the wiring out to the controller box.

**Parts sheet (every part on one letter-size page):** https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-parts-sheet.html

![Top-down: every wall layer with its measurement](Renders/top_down_simple_2026-11-29.png)

## Latest: plastic test print on the real ceramic (October 2026)

Before cutting steel, Alice's shop printed every part in plastic from the fab package and assembled it around the real ceramic heater core. These are their photos.

| | | |
|---|---|---|
| ![Ceramic core seated in the top cap](Prototype%20Photos/2026-10%20plastic%20test%20print/01_ceramic_core_seated.jpg) | ![Top cap over the core](Prototype%20Photos/2026-10%20plastic%20test%20print/02_top_cap_over_core.jpg) | ![Ceramic lid disk and lid](Prototype%20Photos/2026-10%20plastic%20test%20print/03_ceramic_lid_disk_and_lid.jpg) |
| ![Full body with the lid off and the hinge](Prototype%20Photos/2026-10%20plastic%20test%20print/04_full_body_lid_off_with_hinge.jpg) | ![Assembled with the ceramic lid disk in place](Prototype%20Photos/2026-10%20plastic%20test%20print/05_assembled_with_lid_disk.jpg) | [Video: ceramic fit check (9 s)](Prototype%20Photos/2026-10%20plastic%20test%20print/06_ceramic_fit_check.mp4) |

<a id="oven"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-banner.svg" width="100%" alt="01. The oven. An open-hardware oven for glass dab pieces"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-r1.svg" width="100%" alt="14 metal parts per kit. 24 weld nuts, welded in their parts. 14 STEP files in the fab package."></picture>

Heat & Clean is a precision ceramic oven that heats your glass pieces to the perfect dabbing or vaping temperature -- no torch, no guessing, no hot spots. Set your temp, drop in your piece, and get a perfect session every time. And when your glass gets gunked up? Same oven, higher temp, walk away. Comes back looking brand new.

**Spin every part in your browser — no CAD software needed:** https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html
One page: tabs for the build animation, the whole oven, the base and the lid; **Cut in half** works on every tab and every part is labelled.

**Whole oven in 3D:** https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#whole · **Every part on one sheet:** [Oven_All_Parts_2026-11-28.png](Oven_All_Parts_2026-11-28.png)
**Full parts list:** [PARTS_LIST.md](PARTS_LIST.md) · **Current fab package:** [FAB_PACKAGE_2026-11-28/](FAB_PACKAGE_2026-11-28/) — 14 STEP + STL files, bilingual README, [BUILD_PLAN.md](FAB_PACKAGE_2026-11-28/BUILD_PLAN.md) · **What changed (2026-11-12):** https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/change-sheets-2026-11-12.html

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-rule.svg" width="100%" alt="">


<a id="problem"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-banner.svg" width="100%" alt="02. The problem and the solution. Even heat all the way around the barrel"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-r1.svg" width="100%" alt="Torches guess. You are guessing at temperature every time. Coils miss half. Even a 10-wrap coil only covers half the barrel. Whole piece, evenly. The 91mm ceramic chamber heats the entire barrel."></picture>

Torches and coil heaters can't evenly heat modern glass pieces.

| | |
|---|---|
| ![Torch only heats the bottom](Reference%20Photos/ref_torch_problem.png) | ![Coil wraps only cover half the barrel](Reference%20Photos/ref_coil_problem.png) |

**With a torch**, only the bottom dish and a small portion of the barrel gets heated. You're guessing at temperature every single time -- too hot and you scorch it, too cool and you waste product.

**With a coil heater**, even a 10-wrap coil only covers half the barrel. The top half never reaches temp. Uneven heat means uneven flavor.


### The Solution

The Heat & Clean oven surrounds the **entire piece** in even, controlled heat.

| | |
|---|---|
| ![Full barrel heating](Reference%20Photos/ref_full_barrel_heating.png) | ![Terp slurper dimensions](Reference%20Photos/ref_slurper_dimensions.png) |

The 90mm tall ceramic chamber heats the **whole barrel** -- top to bottom, all the way around. Tower-style terp slurpers with 80mm barrels fit completely inside. Set your exact target temperature and hit it every time. Lower temps, better flavor, zero waste.

### Two Modes, One Device

### Heating Mode
Drop in your terp slurper, banger, or ball vape heater. Set your preferred dabbing or vaping temperature -- most sessions run in the 500-600 F sweet spot. The PID controller brings it to temp and holds it perfectly. Pull it out, attach it, and enjoy a perfect session every time.

### Cleaning Mode
Crank the temperature up. Walk away. The oven burns off all char, resin, and buildup. Come back to glass that looks brand new. No chemicals, no scrubbing, no soaking. The 6-hour auto-shutoff timer means you can set it and forget it.

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-rule.svg" width="100%" alt="">


<a id="specs"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-banner.svg" width="100%" alt="03. Features and specs. Controller, safety, materials and fit"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-r1.svg" width="100%" alt="870 F software limit. 6 hours auto-shutoff. 81.5 mm chamber ID."></picture>

- **Precision PID temperature control** -- REX-C100 controller holds your target temp within a few degrees
- **Locked-down interface** -- just set your temp and go, no confusing menus
- **Triple safety system** -- software limit (870 F) + overheat alarm (900 F) + thermal fuse (930 F)
- **6-hour auto-shutoff** -- DH48S timer relay cuts power automatically
- **Insulated dual-wall construction** -- 31mm ceramic-to-outer-wall gap keeps exterior cool to the touch
- **Perforated mesh exterior** -- full airflow ventilation with clean stainless steel look
- **Ceramic feet** -- heat-insulating legs keep the steel tray cool
- **Stainless hinge at 292.5°** -- centred in the arc with no glass slot, on its own bolts; lid swings open past vertical for easy loading; flush ceramic disk seals the chamber
- **Clamp-fit hold-down ring** -- keeps the ceramic core centered and seated with no fasteners of its own

![Heat & Clean Glass Oven, 2026-11-29, closed](Renders/product_2026-11-29/oven_lid_closed_2026-11-29.png)

| Component | Material |
|-----------|----------|
| Heating chamber | High-alumina ceramic cylinder (92.5mm OD) |
| Heating element | Kanthal wire coil (30 wraps) |
| Inner housing | 0.8mm 304 or 430 SS / aluminized steel (see metal spec above) |
| Outer mesh | 1.2mm perforated 304 stainless steel |
| Insulation gap | 14.6mm between ceramic and inner tube (20.6mm before 2026-11-12, 24.6mm before 2026-11-08) |
| Spacer rings | 5x ceramic, ID 124.1 / OD 129.3 (fill the 3.0mm air gap): 4 x 10mm, the bottom ring 12.7mm (stands on the bottom cap floor, holes on the bolt line) |
| Controller | REX-C100 PID + SSR + DH48S timer |
| Legs | 3x ceramic feet, 120° apart, M5 leg screws |


### Specifications

| Spec | Value |
|------|-------|
| Chamber ID | 81.5 mm (3.2 in) |
| Chamber height | 90.4 mm (3.6 in), the real ceramic core, measured |
| Outer diameter | 131.7 mm outer tube, 132.5 mm top cap ring, 134.7 mm (5.3 in) over the bottom cap and lid |
| Temperature range | 100 - 870 F |
| Power | 120V AC |
| Auto-shutoff | 6 hours |
| Wall thickness | 19.6 mm ceramic to outer mesh (14.6 insulation + 0.8 inner wall + 3.0 air gap + 1.2 outer mesh) |
| Body material | 304 stainless steel, brushed finish |


### Works With

- Tower-style terp slurpers (up to 80mm barrel)
- Standard bangers
- Ball vape heaters
- Any glass piece that fits the 81.5mm chamber

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-rule.svg" width="100%" alt="">


<a id="build"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-banner.svg" width="100%" alt="04. Built to be built. Weld nuts, all bolts, and the design journey"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-r1.svg" width="100%" alt="M6 bolts into weld nuts. 3 fastener types total. Bolted hinge H1/H2/H3. On its own weld nuts at 292.5°. Measured, not copied. Thickness was measured from the STEP files."></picture>

The entire oven assembles with **M6 bolts** that thread into **stainless M6 projection weld nuts** (DIN 929, A2) welded
inside 01, 03, 06 and 09 by the metal shop that makes the parts (24 in all, since 2026-11-28; 01's bottom row of 5 bolts takes 5 loose ISO 4032 M6 nuts instead), plus **M5 leg screws** and **M4 handle screws**.
Every bolt goes in from outside and comes back out for service. Besides the tube seams, the weld nuts are
the only welds. 14 metal parts plus the ceramics and the M6 / M5 / M4 hardware (see [PARTS_LIST.md](PARTS_LIST.md)).

- **One-piece top cap (05)** -- flat ring on the tube tops, open over the ceramic, 5 tabs (72° apart) that bolt
  through the top bolt line, 4 metal grooves the exact shape of the ceramic glass slots, 48 vent holes.
- **Lid ceramic holder (09)** -- holds the ceramic lid disk flush with the lid bottom; its 48 vent holes
  line up with the top cap vents so air goes straight through when the lid is closed.
- **Hinge (H1 / H2 / H3)** -- the thick stainless hinge, centred at 292.5° (the middle of the arc with no glass slot), each leaf on its own 2 M6 bolts into weld nuts (2026-11-28; it sat on the 257.5° lid bolt before).
- **Handle** -- screws on with 2 M4 screws from inside the lid.
- **2026-11-08 size** -- insulation 20.6 mm so a glass slurper (31 mm gap) sits across the 28.4 mm top cap ring.
- **2026-11-08 R2** -- body 2.66 mm taller above the ceramic seat, so the real ceramic (core 90.4 + base plate 4.9 = 95.3 mm, measured with calipers) ends flush with the top cap and the lid closes.
- **2026-11-12** -- top cap ring 20.0 mm (was 28.4) so the smallest glass slurper (21 mm bowl to bend) fits: insulation 14.6 mm, air gap 3.0 mm, top cap edge 0.4 mm past the outer tube.
- **2026-11-28** -- weld nuts at every bolt (no nut is ever held by hand; the top row used to be impossible to reach), hinge moved to 292.5° on its own holes. Old way vs new way: [BUILD_PLAN.md](FAB_PACKAGE_2026-11-28/BUILD_PLAN.md).

### The design journey (June 2026, history: the current design is above and in [CURRENT.md](CURRENT.md))

This repo went through a full manufacturability redesign, live, with every
decision reviewed against 3D renders before any shop quotes:

1. The original one-piece top cap had four concentric walls hanging under it
   -- unmakeable from sheet, ~$500+ machined from billet. It became two cheap
   parts (shell + clamp ring).
2. Welded mounting bosses became drop fingers that reuse the spacer-ring
   bolts. The welded plate hinge became the bolted strap hinge.
3. Design review by eye caught and fixed, in order: a missing bolt hole in
   the strap, a strap too small for M6 hardware, a bolt-head/knuckle
   collision (fixed by sliding the knuckles sideways), painted-on holes that
   weren't really cut (now real boolean-cut holes), and a recessed ceramic
   lid face (now flush). The commit log tells the whole story.
4. The hinge strap stiffness question from June is settled differently: since
   2026-09-28 Alice's shop fits its own stock butt hinge, and the strap (11) and
   pin (13) in the package are placeholders.

### Current metal spec (2026-11-28)

| | Parts | Sheet | Material |
|---|---|---|---|
| **Outside** — seen, structural | 02 outer tube · 04 bottom cap · 05 top cap · 07 lid outer tube · 08 lid top disk | **1.2 mm** | 304SS, #4 brushed |
| **Inside** — hidden, no load | 01 inner wall · 03 support ring · 06 lid inner tube · 09 lid ceramic holder | **0.8 mm** | 304 **or** 430 SS / aluminized steel — anything rated 870 °F continuous |
| Tray | 14 steel tray | 3 mm | 304 or mild steel |
| Rod | 10 handle (Ø8) · H3 hinge pin (Ø6) | — | 304SS rod |
| Hinge | H1 body leaf · H2 lid leaf | 4 / 5.4 mm | 304SS |
| Weld nuts | 24 × M6 projection weld nut, DIN 929 (in 01 ×7, 03 ×5, 06 ×5, 09 ×7) | — | A2 (304) stainless |
| Loose nuts | 5 × M6 hex nut, ISO 4032, no washers (01's bottom row) | 10 AF × 5.2 | A2 stainless |

2026-11-08: the insulation is 20.6 mm (was 24.6) so a glass slurper (31 mm bowl-to-joint gap) sits across the top cap
ring; every body and lid diameter is 8 mm smaller: inner wall ID 133.7, outer tube 144.1 / 146.5, caps Ø149.5.
2026-11-08 R2: the body is 2.66 mm taller above the ceramic seat (inner and outer tube 125.36 tall), so the real ceramic
stack (95.3 mm with its base plate) ends flush with the top cap; the cap and the lid are the same parts, 2.66 mm higher.
2026-11-12: top cap ring 28.4 -> 20.0 mm for the smallest slurper: insulation 14.6, air gap 3.0, top cap edge 0.4 past the
outer tube: inner wall ID 121.7, outer tube 129.3 / 131.7, top cap ring Ø132.5, bottom cap and lid top disk Ø134.7.
2026-11-28: stainless weld nuts welded inside 01 (7), 03, 06, 09 (24 in all; 01's bottom row has 5 loose nuts, later the same day); the hinge is centred at 292.5° on its own holes.
Every size is re-measured from the STEP files themselves
(`Scripts/measure_package.py`), not copied from a spec sheet.

### What I built (Matt Macosko)

- **Parametric CAD**, all geometry in code: shared dimensions in [Scripts/hnc_params.py](Scripts/hnc_params.py), every part built by [Scripts/build_current_package.py](Scripts/build_current_package.py)
- **Fab package builder**: [Scripts/build_current_package.py](Scripts/build_current_package.py) -> [FAB_PACKAGE_2026-11-28/](FAB_PACKAGE_2026-11-28/) (14 STEP + STL, bilingual README, build plan), checked by [Scripts/verify_steps.py](Scripts/verify_steps.py) and [Scripts/check_weld_nuts_2026-11-28.py](Scripts/check_weld_nuts_2026-11-28.py)
- **Verification**: [Scripts/verify_steps.py](Scripts/verify_steps.py) (one solid per STEP) and [Scripts/measure_package.py](Scripts/measure_package.py) (fresh-import sizes, overlaps, every bolt / leg / wire line clear)
- **Change sheets** (EN/中文, old vs new, one per part): [Scripts/render_change_sheets.py](Scripts/render_change_sheets.py) -> [change-sheets-2026-11-12.html](change-sheets-2026-11-12.html)
- **Browser 3D viewers**: [viewer-oven.html](viewer-oven.html) (one page: build animation, whole oven, base, lid), the build animation at [viewer-oven.html#build](viewer-oven.html#build) and the other `viewer-*.html` pages
- **Controller configuration** for the upstream REX-C100 PID and DH48S timer: [Controller_Setup_Guide.md](Controller_Setup_Guide.md)
- **Parts list** (14 metal parts, current sizes): [PARTS_LIST.md](PARTS_LIST.md)

Upstream tools used, not written here: [build123d](https://github.com/gumyr/build123d) (STEP I/O), [trimesh](https://github.com/mikedh/trimesh), NumPy, [three.js](https://threejs.org/) (viewers), Blender (product renders). The REX-C100, DH48S and ceramic heater are off-the-shelf parts.

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-rule.svg" width="100%" alt="">


<a id="start"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-banner.svg" width="100%" alt="05. Limits, quick start and license. What is not here yet and how to run it"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-r1.svg" width="100%" alt="No prototype results. Design only so far; first articles pending. Open hardware. CERN-OHL-S-2.0, GPL-3.0-or-later, CC-BY-SA-4.0."></picture>

- The only physical article so far is the October 2026 plastic test print (see [the photos](#latest-plastic-test-print-on-the-real-ceramic-october-2026)); no heated stainless prototype results are in this repo yet. Temperatures and safety limits are the controller settings in [Controller_Setup_Guide.md](Controller_Setup_Guide.md), not logged test data.
- Hinge: since 2026-11-28 the real hinge H1 / H2 / H3 is in the package (centred at 292.5°); the placeholder strap 11 and pin 13 are gone.
- The package rebuilds from this repo alone: `cad-source/` holds the Sept 9 solids the builder still starts from (10, 14; 11 and 13 only for the 11-12 rebuild).
- There is no `requirements.txt`. The scripts expect a local venv (`.venv-cad`) with build123d, trimesh and numpy.


### Quick start

```bash
# View the parts in a browser (the viewers load files by relative path)
python3 -m http.server        # then open http://localhost:8000/viewer-oven.html

# Rebuild the machining package and the viewer meshes, then check them
python3 -m venv .venv-cad && .venv-cad/bin/pip install build123d trimesh numpy matplotlib
.venv-cad/bin/python Scripts/build_current_package.py
.venv-cad/bin/python Scripts/verify_steps.py FAB_PACKAGE_2026-11-28
.venv-cad/bin/python Scripts/check_weld_nuts_2026-11-28.py FAB_PACKAGE_2026-11-28
```


### License

Open hardware, copyleft: CERN-OHL-S-2.0 for the hardware and CAD, GPL-3.0-or-later for code, CC-BY-SA-4.0 for docs and images. See [LICENSE](LICENSE) for which applies to what.

<details>
<summary><b>Project structure</b></summary>

```
CURRENT.md                      -- the only files to build from, and every dated change
PARTS_LIST.md                   -- the 14 metal parts at the current size, plus ceramics and hardware
FAB_PACKAGE_2026-11-28/         -- current machining files: 14 STEP + STL (weld nuts part of 01/03/06/09), bilingual README, BUILD_PLAN.md
Scripts/
  hnc_params.py                 -- shared dimensions (insulation 14.6, air gap 3.0, outer 1.2 mm, inner 0.8 mm)
  build_current_package.py      -- builds FAB_PACKAGE_2026-11-28 and refreshes the viewer meshes
  check_weld_nuts_2026-11-28.py -- fit + build check: overlaps, bolts, weld nut clearances, slide-in, lid swing
  verify_steps.py               -- every STEP must be one solid
  measure_package.py            -- fresh-import sizes, part overlaps, bolt / leg / wire lines
  render_change_sheets.py       -- before/after section + change sheets (Renders/)
  build_print_set.py            -- plastic print set (PRINT_SET_2026-11-28/)
  make_parts_list.py            -- PARTS_LIST.md from the package
  render_product_2026-11-29.py  -- photoreal product stills (Blender, Renders/product_2026-11-29/)
  render_hero_tray_2026-11-29.py -- hero stills on the tray with the controller box (concept box, no CAD)
  draw_top_down_simple.py       -- top-down wall layers drawing (Renders/top_down_simple_2026-11-29.png)
cad-source/                     -- Sept 9 solids still used for 10, 11, 13, 14

viewer-*.html                   -- interactive 3D viewers (GitHub Pages)
  viewer-oven.html              -- ONE page: build animation / whole oven / base / lid tabs, cut in half on every tab
  viewer-complete.html          -- whole oven, lid open on its hinge, cut in half / separated
  viewer-base-full.html         -- base, every part, cut in half, measurements
  viewer-base-assembly.html     -- base, step-by-step build
  viewer-lid-full.html          -- lid, every part, cut in half
  viewer-lid-assembly.html      -- lid, step-by-step build
  viewer-lid-holder.html        -- lid ceramic holder + ceramic lid disk on the core
  wiring-diagram.html           -- wiring diagram + parts used (from Controller_Setup_Guide.md + Wiring/Heater_Leads.md), ?step=N lights a build step
  viewer-parts-sheet.html       -- the letter-size parts sheet (Oven_All_Parts_2026-11-28.png)
change-sheets-2026-11-12.html   -- what changed on 2026-11-12, one sheet per changed part, EN + 中文
viewer-full/ · viewer-lid-full/ -- the meshes the viewers load
```

</details>

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-rule.svg" width="100%" alt="">

