# REX-C100 Controller Setup Guide — Heat-N-Clean Glass Oven

## Overview

Each unit ships with a REX-C100 PID controller locked to 100–870°F.
Customer can ONLY change the target temperature. All other settings are locked.

---

## Parts List (Controller Box)

| Part | Purpose | Cost |
|------|---------|------|
| REX-C100 (K-type, SSR output) | Temperature control | ~$10 |
| DH48S-2Z timer relay | 6-hour auto-shutoff | ~$10 |
| SSR (40A solid state relay) | Switches Kanthal coil | ~$5 |
| On/Off switch | Master power | ~$2 |
| Inline fuse | Surge protection | ~$0.50 |
| Safety relay / contactor (~5 A heater, 10 A contacts my read) | Backup cut-out in the controller box: coil on the REX-C100 AL1 alarm relay output, contacts in series with the SSR (replaces the thermal fuse, 12/18) | ~$10-15 |
| Steatite terminal block, stainless hardware (Tempco EHD-108-101), not bought yet | Where the 2 MG heater wires land in the box (see [Wiring/Heater_Leads.md](Wiring/Heater_Leads.md)) | $10-15 |

**Total controller cost: ~$28-30 per unit** (before the steatite block above and the heater lead parts: beads, Skutt insulators, butt splices and MG wire, about $43 for both leads with spares, listed in [Wiring/Heater_Leads.md](Wiring/Heater_Leads.md))

---

## Wiring Order

```
Wall Power (120V AC) → On/Off Switch → DH48S Timer → REX-C100 Power
                                                        ↓
                                              REX-C100 SSR Output → SSR → steatite terminal block → MG wire → high-temp butt splice → doubled kanthal lead → Kanthal Coil
                                                        ↓
                                              K-Type Thermocouple ← Oven Chamber
```

### Heater lead connection

Each kanthal coil lead connects like this (full build, parts and sources: [Wiring/Heater_Leads.md](Wiring/Heater_Leads.md); 3D: [viewer-heater-leads.html](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-heater-leads.html), and wired into the whole oven: [viewer-oven.html#build](https://nicedreamzapp.github.io/Heat-N-Clean-Glass-Oven/viewer-oven.html#build)):

1. **Doubled cold lead:** the last ~70 mm of the lead is the same kanthal folded in half and twisted, with 10-12 porcelain beads (7.4 mm wide, 3.2 mm bore) over it, through the Ø10 lead hole in 03.
2. **High-temp butt splice:** a Crimp Supply 12-10 AWG high-temp butt splice (about Ø6 mm), crimped on the bench, joins the kanthal to 14 AWG MG wire (KToyeang, 450 °C; fine under about 1500 W at 120 V; the heater draws about 590 W / 4.9 A). No screw. The splice sits in the 25 mm chamber between 03 and 04.
3. **Out through 04:** the MG wire runs down through a Skutt porcelain insulator (body Ø11.3, lip Ø22.3) in each Ø12 lead hole in 04 (r 40, at 143 and 182.5 deg), with a stainless P-clip as strain relief past the joint. A third Skutt insulator in 04 (Ø12, r 40, 314.6 deg) carries the K-type thermocouple cable out: snip both fork terminals (red + blue), feed the cable down through 03's Ø6.4 hole (315 deg) and that insulator, then crimp the spare forks from the TC kit back on, same colour on the same wire.
4. **Controller box:** the MG wire lands on a steatite terminal block with stainless hardware (Tempco EHD-108-101); regular wire runs on to the SSR.

**No terminal block inside the oven.** On the 2026-11-20 prototype a porcelain terminal block in the oven went black, its brass screw oxidized, the porcelain cracked and the single-strand kanthal lead melted into a ball: the lead ran as hot as the coil all the way to the screw, the oxide raised the contact resistance and the joint heated itself. Photos: [burnt block, screw side](Wiring/burnt_block_2026-11-20_a.jpg), [burnt block in the oven](Wiring/burnt_block_2026-11-20_b.jpg); the full write-up is in [Wiring/Heater_Leads.md](Wiring/Heater_Leads.md).

---

## Programming Each Unit (5 minutes)

### Step 1 — Initial Settings

Hold **SET + DOWN arrow together for 3 seconds** to enter Initial Settings menu.

| Parameter | Set to | Purpose |
|-----------|--------|---------|
| SL1 | `K` | K-type thermocouple input |
| SL2 | `0001` | Fahrenheit, heating only |
| SL4 | `0011` | Process high alarm (overheat safety) |
| SL5 | `0000` | Alarm 2 disabled |
| SLH | `870` | Max temperature customer can set |
| SLL | `100` | Min temperature customer can set |
| oH | `2` | 2°F hysteresis for ON/OFF |
| AH1 | `2` | Alarm hysteresis |

Press SET to confirm each, then hold SET to exit back to normal display.

### Step 2 — PID and Alarm Settings

Hold **SET alone for 3 seconds** to enter Parameter menu.

| Parameter | Set to | Purpose |
|-----------|--------|---------|
| AL1 | `900` | Overheat alarm — kills output at 900°F |
| ATU | `1` | Start auto-tune (run at typical operating temp ~500°F) |

Wait 10-20 minutes for auto-tune to complete (display flashes "AT" then stops).
Auto-tune sets P, I, D values automatically. Do NOT change them after.

| Parameter | Set to | Purpose |
|-----------|--------|---------|
| Ar | `50` | Anti-reset windup |
| T | `2` | Output cycle time (2 sec for SSR) |

### Step 3 — Engineering Menu

Hold SET, scroll to **COD**, enter `0001`.

| Parameter | Set to | Purpose |
|-----------|--------|---------|
| dF | `0` | Disable digital filter (causes false readings if enabled) |

### Step 4 — Lock It Down

Hold SET for 3 seconds, scroll to **LCK**, set to `0110`.

**Customer can now ONLY change target temperature between 100–870°F.**
All menus, PID settings, alarms, and limits are invisible and locked.

### Step 5 — Set DH48S Timer

Set DH48S-2Z timer to 6 hours. When customer turns unit on, timer counts down
and cuts power at 6 hours automatically.

---

## What The Customer Experiences

- Plug in, flip On/Off switch
- Display shows current temperature (top, red) and target temperature (bottom, green)
- Press SET briefly to change target temp (100–870°F only)
- Use arrow buttons to adjust
- Oven heats to target and holds it
- Auto-shutoff at 6 hours
- Turn off when done

That's it. No menus. No confusion. No manual needed.

---

## Security — What Customers CANNOT Do

| Action | Result |
|--------|--------|
| Set temp above 870°F | Blocked by SLH |
| Set temp below 100°F | Blocked by SLL |
| Access PID settings | Blocked by LCK |
| Access initial settings menu | Blocked by LCK |
| Reset to defaults | No such feature exists |
| Accidentally change settings | Impossible |

Settings survive power outages (stored in EEPROM / non-volatile memory).
No reset button. No backdoor. Locked is locked.

---

## Three-Layer Safety System

1. **REX-C100** — Max setpoint locked at 870°F (software limit)
2. **AL1 alarm at 900°F** — Controller kills output if temp exceeds 900°F
3. **Safety relay in the controller box, opened by the AL1 alarm (900°F)** — in series with the SSR, so a stuck-on SSR is still cut. (my read) This needs the REX-C100 version with the AL1 alarm relay output; Matt checks his unit.

---

## Reliability

- REX-C100: solid state, no moving parts, 10+ year lifespan
- Settings: EEPROM, survives unlimited power cycles
- SSR: most likely part to wear out first (replace every few years if needed)

### Protect Against

| Risk | Solution |
|------|----------|
| Power surge | Inline fuse ($0.50) |
| Thermocouple breaks | AL1 alarm triggers on open circuit |
| SSR fails stuck-on | AL1 alarm opens the safety relay |
| Liquid ingress | Seal controller box enclosure |

---

## REX-C100 Menu Reference

**Two different menus accessed by different button combos:**

| How to enter | Menu | Contains |
|-------------|------|----------|
| Hold SET (3 sec) | Parameter menu | P, I, D, AT, AL1, AL2, Ar, T, LCK |
| Hold SET + DOWN (3 sec) | Initial Settings | SL1, SL2, SL4, SL5, SLH, SLL, oH, AH1, AH2, Pb |

**LCK (Lock) codes:**

| Code | Effect |
|------|--------|
| 0100 | Everything unlocked (for your setup) |
| 0110 | Only target temp changeable (for customers) |
| 0101 | Everything locked |
| 0111 | Total lockout |

**SL2 (Temperature unit) codes:**

| Code | Effect |
|------|--------|
| 0000 | Celsius, heating only |
| 0001 | Fahrenheit, heating only |
| 0010 | Celsius, heating + cooling |
| 0011 | Fahrenheit, heating + cooling |

---

## Future Scaling

At 100+ units, consider sourcing a custom OEM controller from Alibaba:
- Single knob for temp, built-in timer, no menus
- Search: "oven temperature controller with timer OEM"
- Send spec: K-type input, SSR output, 100–870°F, 6hr timer, custom logo
- Expected cost: $12-22/unit at 100 pcs, $6-12/unit at 1000 pcs
- Ask for UL/ETL certification if selling retail in US

## Single eNail controller option (12/3)

![Oven on tray 14 plugged into the single eNail controller](Renders/tray_controller_2026-12-03/hero_tray14_controller.jpg)

The plan being looked at: run the oven from our own single eNail controller box (the rectangular black one) through the same 5-pin plug every Divine Tribe eNail coil uses. The controller box is still a concept; tray D became the real tray 14 on 12/3.

**The controller**
- Manual: https://ineedhemp.com/wp-content/uploads/2026/08/pid-controller-manual.pdf
- 48 x 24 PID, K-type thermocouple input by default, 85 to 260 V supply.
- Relay output on terminals 4 and 5, load capacity 250 W.
- Box size in the renders (about 88 x 38 x 120 mm) is estimated from the product photos, not measured.

**Why it needs a change before it can run the oven**
- The oven heater is about 590 W, 4.9 A at 120 V (Kanthal A1 0.81 mm, about 28.5 ft, about 24.5 ohm). The eNail coils are 150 W.
- So the PID's relay output must switch an SSR (25 A or bigger) that carries the heater, not the heater directly.
- The fuse and the 5-pin plug and jack contacts must be good for about 5 A.
- Matt will open a box to see whether an SSR is already inside.
- Run the PID self-tune once on the oven: long-press the > key until the AT light flashes (hold > for 3 seconds to stop it early).

**5-pin connector, by wire colour** (the pin layout page gives colours, not pin numbers)

| Wire | Goes to |
|---|---|
| Blue | Heater lead 1 (power, not polarized) |
| Blue | Heater lead 2 (power) |
| Red | Thermocouple + |
| Black | Thermocouple - |
| Green | Ground |

Ground (2026-12-18, no new hole): the green ground wire ends in a stainless ring terminal (M5) clamped under the M5 nut + penny washer of one leg screw, under the tray; that grounds 04, and through the bolts the whole metal body. Star washer between terminal and penny washer (my read).

**Tray 14 (tray D, made real 12/3)**
- 0.8 mm 430 stainless, plain mill finish, 270 x 170 mm, R35 corners, oven 85 mm from one end so there is a 100 mm shelf.
- 7 mm lip turned up with a rolled edge, about 14 mm skirt turned down, black silicone U-channel edge trim (stock colour) on the bottom ridge.
- Wires go down through a Ø16 hole with a silicone grommet for about 1 mm panel, then out a 20 x 10 mm notch in the back of the skirt, in one braided fiberglass sleeve about 370 mm long to the plug.
- M5 x 25 penny washers under the tray at each foot to spread the clamp on the thin sheet.
- Part 14 in `FAB_PACKAGE_2026-12-18/` (built by `Scripts/build_current_package.py`, sizes in `Scripts/hnc_params.py` tray_*). The options it was picked from: `Tray_Options_2026-12-03/`.
