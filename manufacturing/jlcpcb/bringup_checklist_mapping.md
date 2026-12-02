# Bring-up checklist mapped to manufacturing

Every checkbox item of `docs/bringup_checklist.md`, its four rules, its
Preparation paragraph and §9, in order, with who does it once the board is
ordered as `order_configuration.md` describes.

**Who**: *JLC fab* = done by PCB fabrication; *JLC PCBA* = done by JLCPCB's
assembly as ordered; *JLC (requested)* = asked for in the Assembly remark,
not guaranteed; *You* = after delivery. JLCPCB is not asked to run any
electrical test that needs the firmware, the bench supplies or knowledge of
the expected readings.

## Rules and preparation

| Checklist item | Who | Manufacturing action | Notes |
|---|---|---|---|
| Rule 1: never connect a source to an unpowered board; nothing above ±15 V | You | none | Operating rule |
| Rule 2: nothing capacitive on VO_RAW / TP2 | You | none | Probing rule |
| Rule 3: touch AGND before the FORCE− lead | You | none | Handling rule |
| Rule 4: leave current limit by `SRC V=0` with inductive loads | You | none | Operating rule |
| Preparation: wire stubs on TP1-TP8, R38 pad 1, C48 pad 2 | You | ENIG finish keeps the bare test pads solderable after the wash | JLCPCB cannot fit loose wires |
| Preparation: clip across SW1 to hold reset | You | SW1 is left for you to fit; clip its pads or J2 pins as the checklist says | |
| Preparation: insulated thermocouples (U5 tab at −15 V) | You | none | |
| Preparation: do not bridge J2 pins 5 and 3 with a shunt (pin 4 is the 3.3 V rail) | You | none | J2 is fitted by JLCPCB as a plain 1x5 header |
| Preparation: easier probe points (CS_DAC on R34 pad 2, RESET_ADC on R20 pad 2, DRDY on R19 pad 2, PC5 on R36) | You | none | All four resistors are fitted by JLCPCB |
| Test-point table; DAC_ARM and DAC_VREF probed with a 10 MΩ probe at C48 / R37 / R35 | You | Test pads are bare ENIG on the bottom | |
| Test firmware needed from §6 on | You | none | JLCPCB is not asked to program the board |

## 1. Assembly

| Checklist item | Who | Manufacturing action | Notes |
|---|---|---|---|
| Fit / DNP: R14 unfitted, everything else fitted, R38 = 100 Ω, C49 = 10 nF C0G | JLC PCBA | R14 is in neither BOM nor CPL and its solder paste is removed from the Gerbers; remark item 2. R38 = C844813 (100 Ω 0.5 W), C49 = C97905 (10 nF 50 V C0G) | Verified by `scripts/validate.py` |
| Parts by exact code: U5 OPA547T | JLC PCBA | C138711, hand-soldered | In stock (30) |
| Parts by exact code: R30 PR02000201000FA100 | You | buy and fit | Not in JLCPCB's library |
| Parts by exact code: D7 BZT52B24 ±2 % | JLC PCBA if D1 approved, else You | MCC BZT52B24-TP (C507293) proposed; Vishay part has zero stock | Decision D1 |
| Parts by exact code: C17/C18 TCJB106M035R0200E | JLC PCBA | C6880185 (maker: the part number without the E is the identical product) | |
| Y1, Y2 fundamental, ESR ≤ 80 Ω, 12-18 pF | Y2: JLC PCBA. Y1: JLC PCBA if D1 approved, else You | Y2 = Abracon ABLS-8.000MHZ-B2-T (18 pF, 80 Ω). Y1 proposal is a 20 pF, 60 Ω part | Decision D1 |
| C0G for C19, C24-C27, C32, C33, C49 | JLC PCBA | All six part numbers are C0G | `component_availability.md` |
| ±10 % X7R for C47, C48 | JLC PCBA | C14663 (100 nF 50 V X7R 10 %), C1623 (470 nF 25 V X7R 10 %) | |
| ≤ 25 ppm/°C for the 0.1 % resistors | JLC PCBA | One thin-film series for all five values (Yageo RT0603BRD07) | Ratio pairs "from one reel" cannot be specified; one part number per value is the most JLCPCB offers |
| LED1 yellow-green, V_F ≈ 2 V | JLC PCBA | Lite-On LTST-C170KGKT, 571 nm, 2.0 V, AlInGaP | |
| R8 a 0.1 W 0603 | JLC PCBA | ROHM ESR03EZPF1002, 0.25 W 0603 (more margin than asked) | Bring-up still measures the voltage across R8 |
| R9 a 0.5 W 1206 | JLC PCBA | Vishay CRCW120610R0FKEAHP, 0.75 W | |
| Unmarked ceramics X7R ≥ 16 V (C42 25 V) | JLC PCBA | 50 V X7R for every 100 nF; X5R only on logic rails (C39, C40, C43) as the audit allows | |
| Jacks with an M6 thread, chosen from a drawing **before the board is ordered** | You | none: the 6.1 mm plated hole and 10.16 mm pad are fixed by this order | **Still open.** Required by the checklist before ordering (`order_configuration.md` §0, open point 2) |
| Jack hardware J4-J7 (≤ 10 mm bearing metal, insulating washers) | You | ENIG on the 10.16 mm pads gives a clean contact surface | |
| Order of assembly: bottom SMD first, then top, then through-hole; trim U5 leads with care | JLC PCBA + JLC (requested) | Reflow of both sides precedes hand soldering by process; remark item 5 names C19, R8, R9, C16 | Inspect on arrival |
| C17/C18: no iron, reflow ≤ 260 °C, MSL 3, no hot bake | JLC PCBA + JLC (requested) | Reflowed by machine with standard lead-free paste; "Bake Components: No"; remark item 4 | |
| C17/C18 fallback if only an iron is available (4.7 µF / 35 V MnO2) | not needed | JLCPCB reflows the specified part | |
| C17 + on +15VA, C18 + on AGND | JLC PCBA | CPL rotation verified against JLCPCB's library footprint; remark item 3; Confirm Parts Placement | Check on the placement drawing |
| R30 body 3 mm above the board, leaning away from U12, 1 % copper-lead part | You | none | JLCPCB offers standoff mounting as a paid extra, but does not stock the part |
| R10 flat, 1 mm up, both leads formed identically | You | none | Not in JLCPCB's library |
| F2 0ZRM0010FF1E next to J7 (and F1) | You | none | Zero JLCPCB stock; lead dress into 1.0 mm holes |
| U12 TLP176AM, pin 1 to the mark | JLC PCBA | C5370540; rotation verified pad by pad | Check on the placement drawing |
| U5 OPA547T (KVT, stagger-formed), not OPA548T, not T-1, not F | JLC PCBA | C138711 is "OPA547T", TO-220-7; JLCPCB's footprint for it is the staggered seven-pin pattern (its lead rows drawn 4.19 mm apart; the board's are 3.70 mm, TI's KVT pattern) | Look at the lead form on arrival |
| U5 tab at −15 V, no heat sink | You | none | Enclosure rule |
| Ground pins in the pours (J1.4, J2.3, SW1, R10.2, U6.2, J3 shell) need more heat | JLC (requested) for J2, J3; You for J1, SW1, R10, U6 | Remark item 6 | Inspect hole fill on arrival |
| Orientation: C5-C8, C1, C2, C17, C18, C29, D1-D4, D6, LED1, D8, D9, D7, U12 | JLC PCBA | Per-part rotation derived from JLCPCB's library and simulated (`cpl/cpl_validation.md`); silkscreen carries every mark; Confirm Parts Placement and Photo Confirmation | Then check each on the board before power, as §2 does electrically |
| Before the wash: SW1 not sealed; J1, J3, jacks trap liquid; fit SW1, J1 and the jacks after the wash | As the checklist says | SW1, J1 and the jacks are left off the JLCPCB order and fitted by you after the wash. J3 is soldered by JLCPCB (the checklist also fits it before the wash; its 20 fine-pitch joints are the hardest on the board); the remark asks for full drying | Flush J3 with IPA and bake if any residue is visible |
| Flux removal (required), then bake 1 h at 60-70 °C | JLC (requested) first, then You | "Board Cleaning: Yes" and remark item 1 (wash, rinse, dry, no ultrasonic). You repeat the clean and bake after fitting your parts | JLCPCB does not publish its method or a cleanliness level |
| High-impedance nodes: U7 inputs and divider; U6/U7 RG pins and empty R14 pads; U5 ILIM; DAC_VREF, DAC_ARM; VREF_2V5, U3 summing nodes | JLC (requested), then You | Named in remark item 1; no paste on R14 | The U6/U7 pins are soldered by you, so the last clean there is yours |
| Mechanical: three isolated M3 holes, no fourth | JLC fab | Drilled non-plated (separate NPTH file, stated in the PCB remark) | |

## 2. Unpowered checks

All of these are measurements with a meter on the finished board: **You**.
JLCPCB's bare-board flying-probe test (included) and, if ordered, its
assembled-board flying-probe test cover opens and shorts only.

| Checklist item | Who | Manufacturing action | Notes |
|---|---|---|---|
| J1 silkscreen reads +15V, −15V, +5V, GND | JLC fab | Silkscreen plotted as designed (0.9 mm text: legible but small) | Read it on arrival |
| Measure the harness before it touches the board | You | none | |
| Resistance from each J1 pin to GND | You | none | |
| AGND to DGND ≈ 0 Ω (R31) | You | R31 = 0 Ω jumper C17477 | |
| Dead-rail clamps D8/D9, diode test | You | none | Catches a reversed D8/D9 |
| FORCE+ open with the board unpowered | You | none | |
| VO_SENSE to R30 pad 1 = F1; R30 ≈ 100 Ω | You | none | After you fit F1 and R30 |
| J7 to TP3 = F2; TP3 to AGND ≈ 10 Ω | You | none | After you fit F2 and R10 |
| Jacks to AGND after the hardware is tightened | You | none | |
| Sense clamps D1-D4, four readings | You | none | |
| D7 diode test | You | none | Catches a reversed D7 |
| R18: inspect, +15VA to each pad | JLC (requested) + You | Remark item 7 | |
| DAC_ARM to DGND ≈ 100 kΩ; DAC_VREF to AGND 0.3-1 MΩ | You | none | Also the check that the wash worked |
| U5 tab to −15VA ≈ 0 Ω | You | none | |

## 3 to 9. Powered bring-up, firmware, calibration, records

None of these can be done by JLCPCB: each needs the bench supplies, the
firmware or an expected reading. Listed so that nothing is missed.

| Checklist item | Who | Notes |
|---|---|---|
| §3 Supply currents at power-up | You | |
| §3 U12 LED string: voltage across R39 | You | Also the check on D7 (matters if the MCC part is used) |
| §3 R8 voltage | You | R8 is a 0.25 W part as supplied |
| §3 U12 closed: J4 follows R30 pad 2 | You | |
| §3 ADC clock: DRDY 30.000 kHz | You | Expect it high by an estimated 70-300 ppm with the proposed 20 pF Y1 (60-265 ppm with an 18 pF part): up to about +0.03 %, at the edge of "a few hundred ppm" |
| §3 Rails, VREF_2V5 | You | U2 is REF5025AIDGKT as specified |
| §3 Safe state with MCU not running | You | |
| §3 CS_DAC high in reset; RESET_ADC high | You | |
| §4 Program over SWD on J2 | You | J2 is fitted by JLCPCB |
| §4 LED lights when PC13 is low | You | |
| §5 +15 V only; −15 V only; USB only | You | |
| §5 U12 thresholds | You | |
| §5 Transients | You | |
| §6 Arm at 2 kHz, 1 kHz, 500 Hz; arm time; DAC_VREF | You | |
| §6 Arming/disarming transients; single edge | You | |
| §6 Disarm tests (orderly, stopped heartbeat, SW1, debugger, crashes, +5 V removed) | You | |
| §6 /SYNC during reset; no re-arm after reset; positive-bound contract | You | |
| §7 Raise current limits; set `i_compliance` | You | |
| §7 Sweep into 1 kΩ; sweep span | You | |
| §7 U5 stability margin | You | |
| §7 Current-limit plateau; plateau at two commands; entry into the limit | You | Depends on R7 = 348 kΩ 1 % (C247288) and a clean ILIM node |
| §7 Thermal soak on the plateau | You | |
| §7 Stability on the plateau with each load | You | |
| §7 Leaving the negative limit fast with an inductive load | You | |
| §7 Rail-fault envelope (spare board only) | You | A reason to assemble more than two boards (D2) |
| §7 FORCE− external source | You | |
| §8 ADS1256 settings by logic analyser | You | |
| §8 Zero; Kelvin common-mode term; R10 thermal EMF | You | |
| §8 Gain; open-Kelvin detection; U12 open state; hysteresis sweep | You | |
| §9 Records to keep | You | Add: which BOM variant was ordered and the JLCPCB order number |
