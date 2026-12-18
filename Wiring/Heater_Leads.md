# Heater Leads: Kanthal to MG Wire

How the two kanthal coil leads join the power wire, and why there is no screw joint in the oven.

**3D view:** [viewer-heater-leads.html](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-heater-leads.html)
shows this build on the real oven parts (C1 core with its grooves and temp hole, 01, 03, 04), with a
close-up of each connection part, and [viewer-oven.html#build](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build)
wires it into the whole oven. Rebuild the heater-leads page with `.venv-cad/bin/python Scripts/build_viewer_heater_leads.py`.

## Why no screw joint

![Burnt terminal block, screw side](burnt_block_2026-11-20_a.jpg)
![Burnt terminal block in the oven](burnt_block_2026-11-20_b.jpg)

On the 2026-11-20 prototype a 1-way porcelain terminal block inside the oven went black, its brass screw
oxidized, the porcelain cracked and the single-strand kanthal lead melted into a ball. The lead was the
same thin kanthal as the coil, so it ran as hot as the coil all the way to the screw; the oxide raised
the contact resistance and the joint heated itself. Every kiln maker (Skutt, Paragon, Olympic, Evenheat,
L&L) gets the hot kanthal out of the hot zone first, then makes the joint, and none of them clamp kanthal
under a brass screw against the core. So the oven has no terminal block inside it.

## The doubled "cold lead"

![How to double the kanthal lead](kanthal_cold_lead_2026-11-20.png)

The coil stays the same. Only the last ~70 mm of each lead, from where the coil stops, gets doubled:

1. **Clean wire only.** Snip off any melted ball and any dark, dull or crusty wire until the kanthal is bright.
2. **Make room.** If a lead is short, unwind one wrap at each end of the coil (one wrap around the core is
   about 29 cm, 11 in). Keep the last remaining wrap snug and not touching its neighbor.
3. **Fold it in half** and **twist the two strands tight** (drill or pliers), all the way from the coil to the fold.

Two strands share the current, so the lead runs far cooler than the coil.

## The build, per lead

| Part | Rated to |
|---|---|
| MG (mica/fiberglass) high-temp wire | 450 C |
| High-temp butt splice | ~650 C |
| Porcelain beads | ~1000 C |
| Steatite block with stainless hardware (controller box) | ~450 C |

1. **Lead:** the doubled, twisted kanthal, with 10-12 tapered porcelain beads over the twist (uxcell,
   measured 7.4 mm wide with a 3.2 mm bore, about 7 mm long), so the twist runs through the insulation and
   into the 25 mm space under 03 without touching anything.
2. **Through 03:** the beaded lead passes straight through the Ø10 lead hole in the 03 support ring
   (r 53.5, at 145 and 173 deg; 1.3 mm clear around the 7.4 mm beads). The beads keep the kanthal off the
   steel edge, the way kilns pass beaded leads through brick.
3. **The joint (Matt's method, 12/1):** a Crimp Supply 12-10 AWG high-temp butt splice (about Ø6 mm),
   kanthal in one end, 14 AWG MG wire in the other. No screw. Use an uninsulated-terminal crimper.
   Assembly, in this order (the doubled leads are made long, so the core can hang about 100 mm above 03
   with the splices already down in the chamber):
   1. **Feed up from below:** push each MG wire UP through its Skutt insulator in 04 (r 40, 143 / 182.5 deg)
      and through 03's Ø10 lead hole (r 53.5, 145 / 173 deg), with about 150 mm (6 in) of extra wire
      sticking up above 03. The 03-04 chamber is still empty.
   2. **Crimp up top:** with the core held above the oven, its long leads hanging down to the MG wire ends,
      crimp the butt splice joining the doubled, twisted, beaded kanthal lead (porcelain beads 7.4 OD) to
      the MG wire, in the open.
   3. **Thermocouple:** screw its tip into the core while the core is still up top and feed the cable down
      (below).
   4. **Pull it down, core still hanging:** gently pull the MG wires (and the thermocouple cable) from
      underneath while the core comes down to about 100 mm above 03, so the splices are drawn down through
      03's holes into the empty 25 mm chamber between 03 and 04 (the splice passes the Ø10 hole). Check:
      the beads cover the kanthal right down to the splice, no bare kanthal; no slack loop: keep the leads short
      and pull the extra MG wire out underneath.
   5. **Pack under, then the base disk:** with the core still hanging, pack the insulation fabric through
      03's centre hole around the splices, then slide the base disk in under the core onto 03 (the beaded
      leads at r 53.5 clear the disk edge by 3.55 mm).
   6. **Lower the core** onto the base disk: pull the MG wires down from underneath as it comes
      down, so the beaded leads stay short and straight, no slack loop.
   7. Then pack the insulation fabric around the core and coil (the packing steps).
4. **Out through 04:** a Skutt porcelain kiln insulator (ELPINS, measured body Ø11.3, bore Ø5.0, lip Ø22.3)
   sits in each Ø12 lead hole in the 04 bottom cap, at r 40, 143 and 182.5 deg, lip on the floor and body
   pointing down out of the oven. Each lead bends from its 03 hole down to its 04 insulator in the 25 mm
   chamber, and the MG wire runs down through the insulator. The lips are 4.7 mm apart, 4.6 mm from the
   loose bottom nuts and 4.5 mm from the leg screw heads; a clash check against 01, 02, 03, 04, the tray,
   feet, leg screws, sleeves and every bolt is clean. Matt measured the insulator at about 22 mm total (lip 3 + body 19), so about 17.8 mm hangs
   below 04; the 1.5 in (38.1 mm) feet leave about 20 mm above the tray for the wires to turn sideways.
   A **third** identical Skutt insulator sits in a third Ø12 hole in 04 at r 40, 314.6 deg, for the
   K-type thermocouple (6.9 mm to the nearest loose nut, 26.9 mm to a leg screw head, 50.8 mm to the lead
   insulators). The thermocouple is threaded (M6 tip) into the core temp hole; its thin braided cable runs
   down through 03's Ø6.4 hole (r 53.5, 315 deg) and out through that insulator. Same idea as the leads:
   snip off both fork terminals (red + blue), screw the tip into the core while the core is still up top,
   feed the cable down from the core temp hole through 03's TC hole and the third Skutt insulator, and
   pull it down from underneath with the leads and again as the core is lowered. The cable is very long:
   once the core is down, trim the extra so it just reaches the controller box, then crimp the spare forks
   from the TC kit on underneath, red on red, blue on blue.
5. **Strain relief:** a stainless P-clip on each MG wire just below its insulator, so the splice never carries load. Each clip is screwed under the 04 floor through its own Ø4.5 hole (r 22, at 143 and 182.5 deg, 18 mm inboard of the insulator, on the wire's way to the tray grommet) with an M4 x 8 A2 screw, head inside, nyloc nut on the clip.
5b. **Thermal fuse (~930 F):** on the inside face of 01 at 160 deg, body upright at z 19.5-32.5 by the bottom of the coil, held by a small stainless P-clip on an M3 screw (01 hole Ø3.4 at 154 deg). Its two leads (fibreglass sleeved) go out through 01's Ø4.5 hole at z 14 into the 01-02 air gap, down the gap, and back in through the Ø4.5 hole at z -16 into the 03-04 chamber, where the fuse is put in series in one heater lead: kanthal splice -> short MG -> fuse lead, fuse lead -> MG wire out (high-temp butt splices). Fit it at the coil step, before the packing.
5c. **Ground:** ring terminal on one leg screw, under its nut and penny washer below the tray (no extra hole).
6. **To the controller:** in the controller box, the MG wire lands on a steatite terminal block with
   stainless hardware, then regular wire runs to the SSR.

**MG wire size:** 14 AWG MG wire is fine for a heater under about 1500 W at 120 V (about 12.5 A). The
heater draws about 590 W (about 4.9 A): Kanthal A1, 0.81 mm (20 AWG), 0.86 ohm/ft (2.81 ohm/m); 30 turns on C1 = about 28.5 ft of wire, about 24.5 ohms, about 590 W / 4.9 A at 120 V.

**Build order:** follows the oven build in the 3D: the Skutt insulators (3: two for the leads, one for the thermocouple) go into 04 with the 3 feet before
01 + 02 + 03 are set into it, then steps 10-18 are the lead assembly above (10 MG wires fed up with ~150 mm spare,
11 crimp up top, 12 thermocouple fed down, 13 splices + thermocouple pulled down into the empty 03-04 chamber with
the core still hanging ~100 mm up, 14 check beads (no slack loop), 15 insulation packed under through 03's centre
hole, 16 base disk slid in under the core, 17 core lowered onto it, the MG wires pulled down underneath (no slack loop), 18 thermocouple trimmed + forks), and the insulation is packed around the core from step 19.

Avoid: brass or zinc-plated screws on kanthal, porcelain wire nuts (they loosen on kanthal), solder
(won't take on kanthal A1), and any screw joint inside the oven.

**Parts (bought 2026-11-21 unless marked):**

| Part | Source | Price |
|---|---|---|
| Porcelain beads, tapered, measured 7.4 mm OD, 3.2 mm bore | uxcell 200-pc, Amazon B07WLWXHWS | $9.99 |
| Skutt porcelain insulator (ELPINS), ×4 bought (3 used: 2 leads + thermocouple) | The Ceramic Shop, theceramicshop.com/product/7877/porcelain-insulator/ | $1.50 ea |
| High-temp butt splice, 12-10 AWG, about Ø6 mm | Crimp Supply 50-pack, Amazon B00NV6QXII | $13.81 |
| 14 AWG MG high-temp wire, 450 C, 16.4 ft | KToyeang, Amazon B0D8BB2XW6 | $12.98 |
| Steatite terminal block, stainless hardware (controller box) | Tempco EHD-108-101 (Zoro), not bought yet | $10-15 |
| Stainless P-clips (2) + M4 x 8 A2 screws + nyloc nuts, on 04's two Ø4.5 holes | any hardware supplier, not bought yet | a few $ |

Sources: Skutt element replacement guide (cdn.shopify.com/s/files/1/0272/1968/9606/files/elements.pdf),
L&L terminal hardware (theceramicshop.com/product/24201), Tempco ceramic accessories catalog (tempco.com),
Bev Howard kiln rewiring (bevhoward.com/kiln/KilnWire.htm), Crimp Supply high-temp butt splices
(crimpsupply.com, Amazon B00NV6QXII).
