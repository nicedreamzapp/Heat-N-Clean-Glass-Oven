<div align="center">

# Watch the oven build itself in 3D

## Every part, bolt, weld nut and wire going in, step by step.

<a href="https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build"><img src="assets/readme/oven-builds-itself.gif" width="900" alt="The Heat and Clean oven builds itself in 3D, part by part, from the bottom cap to the finished oven on its tray. Click to open the live build animation"></a>

### [▶ Open the build animation](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build)

**Works on a computer or a phone. Nothing to install.**

</div>

# Nice Dreamz Heat & Clean Glass Oven

**The perfect heat, every time.** Drop in your terp slurper, banger or ball vape, and the oven heats the whole barrel evenly to your exact temperature. When you're done, crank it up and it burns the glass clean.

[![The oven on tray 14, plugged into the single eNail controller. Click to watch the oven build itself in 3D](Renders/tray_controller_2026-12-03/hero_tray14_controller.jpg)](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build)

*Tray D is now the real tray 14: 0.8 mm 430 stainless, black silicone trim. Single eNail controller via the standard 5-pin plug (the box is a concept drawing).*

| 🎬 [**Build animation**](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build) | 🔍 [**Whole oven in 3D**](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#whole) | ⚡ [**Wiring diagram**](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/wiring-diagram.html) |
|:---:|:---:|:---:|
| Every part, bolt, weld nut, insulation layer and wire going in, step by step | Spin it, cut it in half, see every part labelled | Heater, thermocouple and controller, wire by wire |

No CAD software needed, it all runs in your browser and on your phone.

<a id="oven"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-banner.svg" width="100%" alt="01. The oven. An open-hardware oven for glass dab pieces"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-r1.svg" width="100%" alt="14 metal parts per kit. 24 weld nuts, welded in their parts. 14 STEP files in the fab package."></picture>

An open-hardware, bolt-together stainless and ceramic oven. A PID controller heats your glass to a set temperature, then runs hotter to burn it clean.

![Heat & Clean Glass Oven, lid closed, on tray 14 (0.8 mm 430 stainless, black silicone trim)](Renders/tray_controller_2026-12-03/tray14_lid_closed.jpg)

### Plastic test print on the real ceramic

Every part printed in plastic and assembled around the real ceramic heater core, before any steel is cut.

| | | |
|---|---|---|
| ![Ceramic core seated in the top cap](Prototype%20Photos/2026-10%20plastic%20test%20print/01_ceramic_core_seated.jpg) | ![Top cap over the core](Prototype%20Photos/2026-10%20plastic%20test%20print/02_top_cap_over_core.jpg) | ![Ceramic lid disk and lid](Prototype%20Photos/2026-10%20plastic%20test%20print/03_ceramic_lid_disk_and_lid.jpg) |
| ![Full body with the lid off and the hinge](Prototype%20Photos/2026-10%20plastic%20test%20print/04_full_body_lid_off_with_hinge.jpg) | ![Assembled with the ceramic lid disk in place](Prototype%20Photos/2026-10%20plastic%20test%20print/05_assembled_with_lid_disk.jpg) | |

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s01-rule.svg" width="100%" alt="">

<a id="problem"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-banner.svg" width="100%" alt="02. The problem and the solution. Even heat all the way around the barrel"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-r1.svg" width="100%" alt="Torches guess. You are guessing at temperature every time. Coils miss half. Even a 10-wrap coil only covers half the barrel. Whole piece, evenly. The 91mm ceramic chamber heats the entire barrel."></picture>

Torches and coil heaters can't evenly heat modern glass pieces.

| | |
|---|---|
| ![Torch only heats the bottom](Reference%20Photos/ref_torch_problem.png) | ![Coil wraps only cover half the barrel](Reference%20Photos/ref_coil_problem.png) |

**With a torch**, only the bottom dish and a small part of the barrel get hot, and you're guessing at temperature every time. **With a coil heater**, even a 10-wrap coil only covers half the barrel.

### The solution

The oven surrounds the **entire piece** in even, controlled heat.

| | |
|---|---|
| ![Full barrel heating](Reference%20Photos/ref_full_barrel_heating.png) | ![Terp slurper dimensions](Reference%20Photos/ref_slurper_dimensions.png) |

The 90 mm tall ceramic chamber heats the whole barrel, top to bottom, all the way around. Tower-style terp slurpers with 80 mm barrels fit completely inside.

**Heating mode:** set your dabbing or vaping temperature (most sessions run 500-600 °F), and the PID controller brings it to temp and holds it.
**Cleaning mode:** crank it up and walk away. Char and resin burn off, no chemicals, no scrubbing. The 6-hour auto-shutoff covers you.

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s02-rule.svg" width="100%" alt="">

<a id="specs"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-banner.svg" width="100%" alt="03. Features and specs. Controller, safety, materials and fit"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-r1.svg" width="100%" alt="870 F software limit. 6 hours auto-shutoff. 81.5 mm chamber ID."></picture>

- **Precision PID control**, REX-C100 holds your target within a few degrees
- **Triple safety**: software limit 870 °F, overheat alarm 900 °F, and the alarm opens a safety relay in series with the SSR
- **6-hour auto-shutoff** with a DH48S timer relay
- **Insulated double wall**, ceramic fiber packed around the core keeps the outside cool
- **Perforated stainless mesh** outside, **stainless feet** (38.1 mm) lift it off the tray
- **Stainless hinge**, lid swings past vertical, a flush ceramic disk seals the chamber

| Spec | Value |
|------|-------|
| Chamber | 81.5 mm ID × 90.4 mm tall (3.2 × 3.6 in) |
| Outside | 134.7 mm (5.3 in) across |
| Temperature | 100 - 870 °F |
| Power | 120 V AC |
| Heater | Kanthal A1 0.81 mm (20 AWG) coil, 30 turns (about 28.5 ft, about 24.5 ohms, about 590 W at 120 V) on a high-alumina ceramic core |
| Body | 304 stainless, brushed |

**Works with:** tower terp slurpers (up to 80 mm barrel), bangers, ball vape heaters, anything that fits the 81.5 mm chamber.

![Every wall layer, top down, with its measurement](Renders/top_down_simple_2026-11-29.png)

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s03-rule.svg" width="100%" alt="">

<a id="build"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-banner.svg" width="100%" alt="04. Built to be built. Weld nuts, all bolts, and the build files"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-r1.svg" width="100%" alt="M6 bolts into weld nuts. 3 fastener types total. Bolted hinge H1/H2/H3. On its own weld nuts at 292.5°. Measured, not copied. Thickness was measured from the STEP files."></picture>

The oven bolts together: **M6 bolts** thread into **stainless weld nuts** welded inside the parts, plus **M5 leg screws** and **M4 handle screws**. Every bolt goes in from outside and comes back out for service. 14 metal parts plus the ceramics and hardware.

| Build from | What it is |
|---|---|
| [FAB_PACKAGE_2026-12-18/](FAB_PACKAGE_2026-12-18/) | Machining files: 14 STEP + STL, bilingual README, [build plan](FAB_PACKAGE_2026-12-18/BUILD_PLAN.md) |
| [PARTS_LIST.md](PARTS_LIST.md) | Every part, ceramic and bolt |
| [Parts sheet](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-parts-sheet.html) | Every part on one page |
| [Controller_Setup_Guide.md](Controller_Setup_Guide.md) | PID and timer setup |

| | Parts | Sheet | Material |
|---|---|---|---|
| **Outside** | 02 outer tube · 04 bottom cap · 05 top cap · 07 lid outer tube · 08 lid top disk | 1.2 mm | 304SS (quoting plain 2B and #4 brushed) |
| **Inside** | 01 inner wall · 03 support ring · 06 lid inner tube · 09 lid ceramic holder | 0.8 mm | 430 SS or aluminized steel, whichever is cheaper, rated 870 °F |
| Tray | 14 tray: pressed 270 × 170, 7 mm rolled lip, skirt with black silicone U-channel trim | 0.8 mm | 430 SS, plain mill finish |
| Rod | 10 handle (Ø8) · H3 hinge pin (Ø6) | | 304SS rod |
| Hinge | H1 body leaf · H2 lid leaf | 4 / 5.4 mm | 304SS |
| Weld nuts | 24 × M6 DIN 929 (01 ×7, 03 ×5, 06 ×5, 09 ×7) | | A2 stainless |
| Loose nuts | 5 × M6 ISO 4032 (01's bottom row) | | A2 stainless |

All geometry is code: dimensions in [Scripts/hnc_params.py](Scripts/hnc_params.py), every part built by [Scripts/build_current_package.py](Scripts/build_current_package.py), checked by [Scripts/verify_steps.py](Scripts/verify_steps.py) and [Scripts/measure_package.py](Scripts/measure_package.py).

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s04-rule.svg" width="100%" alt="">

<a id="start"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-banner.svg" width="100%" alt="05. Limits, quick start and license. What is not here yet and how to run it"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-r1.svg" width="100%" alt="No prototype results. Design only so far; first articles pending. Open hardware. CERN-OHL-S-2.0, GPL-3.0-or-later, CC-BY-SA-4.0."></picture>

```bash
# View the oven locally
python3 -m http.server        # then open http://localhost:8000/viewer-oven.html#build

# Rebuild the machining package and check it
python3 -m venv .venv-cad && .venv-cad/bin/pip install build123d trimesh numpy matplotlib
.venv-cad/bin/python Scripts/build_current_package.py
.venv-cad/bin/python Scripts/verify_steps.py FAB_PACKAGE_2026-12-18
```

Built with [build123d](https://github.com/gumyr/build123d), [trimesh](https://github.com/mikedh/trimesh), NumPy, [three.js](https://threejs.org/) and Blender. Designed by Matt Macosko.

**License:** open hardware, CERN-OHL-S-2.0 for the hardware and CAD, GPL-3.0-or-later for code, CC-BY-SA-4.0 for docs and images. See [LICENSE](LICENSE).

<img src="https://raw.githubusercontent.com/nicedreamzapp/Heat-N-Clean-Glass-Oven/main/assets/readme/s05-rule.svg" width="100%" alt="">
