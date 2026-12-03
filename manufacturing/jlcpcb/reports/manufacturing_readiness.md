# Manufacturing-readiness report

Board of record: `stage1_iv.kicad_pcb` at commit `49aafd5` (unchanged by this
work). Audit date 2026-12-02. JLCPCB limits quoted below were read from
jlcpcb.com/capabilities and the help centre on that date.

## Verdict

**The files are ready to order** as a PCB plus partial assembly: JLCPCB
fabricates the board and fits 111 of the 123 components. It is **not** a
board that arrives complete: 12 positions are fitted by the customer,
because their exact parts are out of stock at JLCPCB, are not in its
library, or are fitted after the wash. No fabrication rule blocks the
order. Two items are marginal against JLCPCB's stated limits and are
accepted with a mitigation (A.2).

**Before paying**, the owner still has to make the checks no script could
make (`order_configuration.md` §0 "Before you pay"): the price and minimum
quantity of R30, R10 and F1/F2 at Mouser, and two options on the quote
page (Gold Thickness 2 U" with assembly; the Board Cleaning list). Every
hand-fitted part has an authorized purchase path whatever those checks
show: if Mouser sells R30 only by the 5000 reel, the fallback is a
1000-piece back-order of the exact code (about USD 104, lead time not
shown), which would delay the build but not change the order.

Status of what the design documents made a condition of ordering
(update of 2026-12-02, second pass):

| Condition | Status |
|---|---|
| The three substitutions (U3, D7, Y1) | Approved by the owner; there is one BOM/CPL pair |
| The J4-J7 jack chosen from a drawing | **Met for the board**: Hirschmann T&M BU 10 (930147000), read from the maker's drawing and instruction; fits the 6.1 mm hole and the 10.16 mm pad with no washers and no change to the board (`procurement/component_sourcing_report.md`, `procurement/procurement_validation.md` check 8). **Open, and not part of this order:** how the jacks also hold a front panel; no enclosure is defined in the design (`unresolved_issues.md` 1.9) |
| The customer-fitted parts confirmed purchasable | **Met for stock, open for three prices and three minimum quantities**: all seven parts were in stock at a listed distributor on 2026-12-02 (only the TI line was read from the supplier's own page; the others from the FindChips aggregator or the makers' stock-check feeds). R30 is in stock only under its reel packaging code (same resistor). Mouser's prices and minimum quantities for R10, R30 and F1/F2 could not be read; for R30 the minimum decides between about nine pieces and a 1000-piece back-order. Check before paying (`order_configuration.md` §0) |

What the owner still decides or confirms before paying is listed in
`order_configuration.md` §0 and `unresolved_issues.md` §1.

## What was run

| Step | Result |
|---|---|
| `python3 main.py` (project build, pinned KiCad libraries 9.0.9.1, KiCad 10.0.8) | PASS: SKiDL ERC 0 errors / 0 warnings, 18/18 connectivity assertions, measurement range PASS, board checks 16/16, "Update PCB from Schematic would change nothing" |
| CI sequence (`author_project_symbols --check`, `gen_project_config --check`, `vendor_footprints --check`, `check_kicad_loads`, `footprint_check`, `erc`, `measurement_range`, `schematic_check`, `kicad_erc_power`, `kicad_roundtrip`, `update_pcb_noop` and its self-test, `routed_board_check`, `reproduce_reference`, `check_no_abs_paths`) | every step exit 0 |
| `kicad-cli sch erc --exit-code-violations` | 0 errors, 0 warnings on all nine sheets |
| `kicad-cli pcb drc --refill-zones --schematic-parity --all-track-errors` on the board | 0 errors, 0 unconnected, 0 parity issues; 2 warnings, both `silk_edge_clearance` at J3 (pre-existing, explained in A.2) |
| Same DRC on the fabrication copy (`scripts/export_fab.sh`) | same, plus 1 expected `lib_footprint_mismatch` on R14, whose solder paste the script removes |
| Working tree after the build | clean except `stage1_iv.net`, whose only change is its date stamp (restored) |
| `scripts/validate.py --live` | all 24 checks PASS (`bom/bom_validation.md`, `cpl/cpl_validation.md`) |

Not run: the `--autoplace` bootstrap and the fault-injection script
(`tools/test_guard_fails.sh`), which test the generators, not the board.

## A. PCB fabrication

### A.1 The board against JLCPCB's limits (2-layer, 1 oz)

| Feature | Board (measured from the PCB) | JLCPCB limit | Result |
|---|---|---|---|
| Layers, size, thickness | 2, 107.25 x 62.25 mm rectangle, 1.6 mm | well inside | OK |
| Track width | 0.20 mm minimum (774 of 897 segments); others 0.25-0.50 | 0.15 mm under solder mask | OK |
| Copper spacing | 0.20-0.30 mm by net class; pours 0.30 mm; 0.15 mm between pads inside U2, U4 (VSSOP-8) and J3 | 0.15 mm tracks; 0.15 mm SMD pad to pad | OK, at the limit inside three footprints |
| Vias | 110 x 0.30/0.60 mm, 1 x 0.35/0.70, 2 x 0.40/0.80 | 0.30 mm hole needs a via diameter of 0.40-0.45 mm or more (the default option) | OK |
| Plated holes | 0.40 (J3 pins), 0.80, 1.00, 1.01, 1.10, 1.20, 1.30, 1.40, 6.10 mm | tolerance +0.13 / −0.08 mm | OK |
| Annular ring, component holes | 0.15 mm on J3's sixteen pin pads (0.70 mm pad, 0.40 mm hole); 0.40 mm or more elsewhere | "recommended 0.25 mm, absolute minimum 0.18 mm" on 2-layer boards | **Marginal** (A.2) |
| Hole to hole, component holes | 0.45 mm edge to edge at J3 | 0.45 mm | OK, at the limit |
| Plated slots | four at J3, 0.6 mm wide, 1.4 and 2.1 mm long | 0.5 mm wide, length at least twice the width | OK |
| Non-plated holes | three 3.2 mm (H1-H3), no copper, in their own drill file | 0.5 mm minimum | OK |
| Copper to board edge | 0.5 mm design rule | 0.2 mm | OK |
| Solder mask | openings 1:1 with pads; smallest web 0.15 mm | 0.10 mm web for green | OK (choose green) |
| Silkscreen | text 0.8-1.0 mm high, 0.15 mm stroke; outlines 0.12 mm wide | 0.15 mm line, 1.0 mm height "or unidentifiable" | **Marginal** (A.2) |
| Vias in pads | none | n/a | OK |
| Fiducials, tooling holes | none on the board | required for Standard PCBA; JLCPCB adds them on its rails | OK with "Added by JLCPCB" |
| Parts near edges | pads 0.9 mm (J3), 2.0 mm (F1), 2.7-3.5 mm (R10, J2, jacks) from an edge | rails needed | OK with rails |

### A.2 Items to know about

1. **J3 annular ring 0.15 mm.** Under JLCPCB's stated 2-layer minimum by
   0.03 mm. The pattern is the connector maker's; JLCPCB's own library
   footprint for this exact part (USB4085-GF-A, C7095263) uses 0.65 mm pads
   on 0.40 mm holes, a smaller ring still, and JLCPCB assembles that part.
   Accepted. Mitigation: the PCB remark forbids reducing the holes, and
   "Confirm Production file: Yes" shows what the CAM step did.
2. **Silkscreen below the stated legibility limits.** 0.12 mm outlines and
   eight labels of 0.8-0.9 mm (`+15V`, `-15V`, `+5V`, `GND` at J1 and the
   four jack labels). They will print; they may be faint. Not corrected:
   changing them is a board edit. Mitigation: high-definition silkscreen if
   offered; the J1 pin order is also in the design documents.
3. **51 reference designators are on the Fab layer, not the silkscreen**
   (no room on the board). JLCPCB places from the CPL, so this does not
   affect assembly; for your own work use
   `assembly_drawings/assembly_top.pdf` and `assembly_bottom_mirrored.pdf`.
4. **J3 silkscreen crosses the board edge** (the two DRC warnings). It is
   clipped at the edge. Harmless.
5. **Unfilled pours in the repository board.** A plain plot gives copper
   layers with no ground pour. `scripts/export_fab.sh` refills and then
   checks the Gerbers for the filled regions (18 on F.Cu, 7 on B.Cu). Both
   layers were also looked at as rendered Gerbers: the AGND and DGND pours
   and the gap between them are present.
6. **R14 (DNP) had solder-paste apertures.** KiCad plots paste for DNP
   footprints. On the stencil that would put solder and flux across the
   empty pads on U7's gain pins, which the design document singles out as
   leakage-sensitive. The export script removes them in the fabrication copy
   only, and proves it (no aperture attributed to R14 in the paste files).

## B. Surface finish

| Finish | For this board |
|---|---|
| OSP | Flat and cheap, but JLCPCB warns it needs prompt soldering and immediate second-side reflow. Here pads stay bare for weeks: customer-fitted parts, eight test pads, the empty R14 pads, four jack pads that may be pressure contacts. Rejected |
| HASL (with lead) | JLCPCB: unsuitable for fine pitch; leaded, and "if pcb Surface Finish with lead, SMT will be with lead". Rejected |
| LeadFree HASL | Uneven on 0.5 mm-pitch and 0.65 mm-pitch pads; JLCPCB itself steers users away from it. Rejected |
| **ENIG** | Flat, solderable after storage, washing and baking, inert on bare pads and contact surfaces, no HASL flux on the bare board. **Selected** |

**Gold thickness.** JLCPCB's ENIG is nickel of about 3-6 µm under immersion
gold of 1 or 2 microinches (0.025 or 0.05 µm); the page pre-selects 1 U".
**2 U" is recommended**: 1 U" is below the minimum of every edition of
IPC-4552 (0.05 µm, later 0.04 µm) and thinner than anything in the plating
supplier's study that found thin gold porous; on this board about a dozen
pad groups pass two reflow cycles bare and are soldered or clamped by hand
after storage, which is the case gold thickness exists for. Neither penalty
of thicker gold applies at 2 U" (half of IPC's 0.10 µm ceiling against
nickel corrosion; 0.2-0.7 % gold by weight in the joints against the 3 %
embrittlement threshold). Its price is not published, and that the page
accepts it together with Standard assembly could not be tried; the ordering
guide (§3) gives the comparison in full and the fallback.

## C. Cleaning and contamination

**Sensitive nodes** (from the design documents and the netlist): U7's inputs
behind the 40.2 k / 10 k dividers (about 8 kΩ source); the gain-resistor
pins of U6 and U7, including the empty R14 pads; U5's current-limit node
(R7 348 kΩ, C14), where 1 µA is 4.6 mA of limit; DAC_VREF (R35 1 MΩ);
DAC_ARM (R37 100 kΩ, C48); VREF_2V5; U3's summing nodes. The bring-up
checklist makes flux removal and a dry bake mandatory.

**What JLCPCB offers** (official statements; second pass of 2026-12-02):

| Service | Status |
|---|---|
| Default process | No-clean paste; "by default we do not wash the boards"; after wave soldering "a small amount of transparent, slightly tacky flux residue may remain" (JLCPCB); similar residue is expected at the joints JLCPCB solders by hand (U5, J2, J3) |
| Board Cleaning | Three choices: "Dry-ice cleaning" (about USD 0.16 per piece), "Solvent-based cleaning" (about USD 0.25 per piece), "Caution for Special Parts" (with a remark box); one more day. Described by JLCPCB as a service for boards with "strict appearance requirements" |
| Method parameters, solvent, rinse, drying, ESD control, cleanliness level | **Not published** for either process |
| Whether the three choices combine | Almost certainly not: the quote page draws every advanced option as one single-choice list |
| Cleaning inside "Conformal Coating" | Same cleaning, followed by coating: not wanted here |
| Ionic-contamination test or cleanliness certificate | None found |

**Compatibility of the parts with cleaning** (makers' documents; detail and
sources in `procurement/cleaning_method_assessment.md` and
`procurement/post_pcba_cleaning_sop.md`):

| Part | Finding | Consequence |
|---|---|---|
| SW1 Omron B3F-1000 | "Standard Switches are not sealed, and cannot be washed" | Not fitted by JLCPCB; you fit it after the wash |
| Y1, Y2 HC-49S crystals | Hermetic. Neither maker's data sheet has a cleaning rule; the general rule for quartz crystals is no ultrasonic cleaning and no shock | No ultrasonic, by anyone; the dry-ice jet kept off them |
| J1 screw terminal | Open cavities hold liquid; the checklist fits it after the wash | Not fitted by JLCPCB |
| J3 USB-C | Open shell, no sealing stated; fitted by JLCPCB | No liquid cleaning at JLCPCB; kept dry in your wash |
| C5-C8 aluminium electrolytics, LED1 | Nichicon (C7) recommends only isopropyl alcohol and a few named water-based cleaners, 5 min in total, cleaner at 60 °C or below, and says to consult it before using anything else; halides that get into the capacitor corrode it from inside. Rubycon (C5, C6) and Honor (C8) cleaning texts could not be obtained, so Nichicon's rule is applied to all four. Lite-On (LED1): alcohol only (ethyl or isopropyl), room temperature, under one minute | No unnamed solvent; your wash uses isopropyl alcohol, under five minutes |
| C17/C18 polymer tantalum | "compatible with most PCB board cleaning systems". MSL 3: unsoldered parts are dried at 40 °C only. Soldered, the part is rated for 125 °C | No restriction on cleaning or on drying the finished board. The 40 °C figure binds JLCPCB before reflow only. (The first issue of this report read it as a limit on the bake: corrected) |
| F1, F2 | "Avoid contact of PTC device with chemical solvent" (Bel) | Fitted after your wash |
| R30 | Lacquer "not resistant to aggressive fluxes and cleaning solvents"; tested with isopropyl alcohol | Rosin flux and alcohol only |
| U6, U7, R10 | No restriction found (R10: no statement) | Fitted before your wash |

**Recommendation** (decision C1 of the ordering guide). The clean that
matters is the owner's: U6, U7, R10 and R30, at the highest-impedance
nodes, are soldered after delivery. JLCPCB's cleaning is undocumented, so
the default is **Board Cleaning: No**, with the Assembly remark saying so;
**"Caution for Special Parts"**, restricted by its remark to dry ice and
naming Y1 and Y2, only after JLCPCB has confirmed four points in writing.
Never the solvent option. The owner's procedure (inspection, alcohol wash
of the analog section, 65 °C for an hour, local cleaning after the last
parts, resistance checks) is `procurement/post_pcba_cleaning_sop.md`.

## D. Soldering and component-specific assembly

| Part(s) | Concern | JLCPCB can assemble? | Outcome |
|---|---|---|---|
| U9 LQFP-64, 0.5 mm pitch | bridges | Yes, standard SMT | JLCPCB; AOI; optional flying probe |
| U2, U4 VSSOP-8, U8 SSOP-28, 0.65 mm | bridges | Yes | JLCPCB |
| C17, C18 polymer tantalum | reflow only, MSL 3, 260 °C max | Yes (machine-placed, MSL 3 in JLCPCB's data) | JLCPCB; remark item 3; standard paste |
| C5-C8 SMD electrolytics, C1, C2, C29 tantalum | polarity | Yes | JLCPCB; rotation per part from JLCPCB's library, polarity confirmed from the library's own polarity marks |
| D1-D9, LED1 | polarity; D7 and D9 on the bottom | Yes | JLCPCB; pin names in JLCPCB's library identify the cathode; simulated |
| U12 photorelay, 4-lead SO6 | pin 1 | Yes | JLCPCB |
| Bottom side: 21 chip passives and two diodes (23 parts) | second reflow | Yes (Standard PCBA) | JLCPCB |
| U5 OPA547T TO-220-7 | through-hole between bottom SMD parts; stock 30 | Yes, hand soldering ("manualWeld") | JLCPCB; remark item 4 and the attached notes |
| J2, J3 | through-hole; ground pins in solid copper; J3 0.85 mm pitch | Yes, hand soldering | JLCPCB; the attached notes (ground joints) |
| SW1, J1 | SW1 not washable; J1 traps liquid | Yes, but they would be washed | Customer, after cleaning, as the checklist says |
| Y1, Y2 crystals | the board's pads are about 1 mm shorter at each outer end than the land Abracon recommends for its HC-49S SMD part (toe about 0.15 mm) | Yes | JLCPCB; look at both joints on arrival. The footprint was never compared with a maker's drawing (`docs/final_audit.md` §6) |
| U6, U7 INA128P | exact part out of stock | Only with pre-ordered parts | Customer |
| F1, F2 | exact part out of stock; substitutes have a lower minimum resistance than the fault analysis allows | Only with pre-ordered parts | Customer |
| R10, R30 | not in the library; flat mounting / 3 mm standoff, formed leads | JLCPCB lists standoff and bent-lead mounting as paid extras, but has no stock of either part | Customer |
| J4-J7 | clamped hardware (Hirschmann BU 10) | No | Customer |
| R14 | DNP | n/a | Left empty, no paste |

No part needs a special stencil, a step stencil, nitrogen or a non-standard
paste. There are no BGA, QFN or other hidden-joint packages.

## E. Inspection and testing

| Option | Verdict |
|---|---|
| Bare-board flying-probe test | Included; keep |
| SPI and AOI | Part of JLCPCB's process (solder paste inspection before placement, AOI after SMT and after through-hole) |
| X-ray | JLCPCB applies it to BGA/QFN/leadless parts. This board has none: nothing to gain |
| Confirm Production file | Recommended, with "Do not confirm automatically" ticked: see the CAM result for J3, the mask bridges and the pours |
| Confirm Parts Placement | Recommended, with "Do not confirm automatically" ticked: the check on rotation and polarity before soldering, D7 and D9 above all |
| Photo Confirmation | Optional: no official description of it was found |
| PCBA flying-probe test | The one add-on with real coverage here (opens, shorts, values, diode polarity, before through-hole assembly). "Yes (Other Design)" with the ODB++ file; selected by default, fee shown at review (decision F1) |
| Function test | Not feasible: needs supplies, firmware and judgement |
| 4-wire Kelvin test, inspection report | Not justified |

On arrival, JLCPCB's after-sales process expects complaints with photographs
soon after delivery; inspect before fitting anything.
