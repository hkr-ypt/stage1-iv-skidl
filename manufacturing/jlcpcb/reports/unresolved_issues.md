# Unresolved issues and residual risks

Ordered by how much they matter to the order. Second issue, 2026-12-02,
after the owner approved the three substitutions and the procurement,
installation and cleaning work was done.

## 0. Settled since the first issue

| Was open | Now |
|---|---|
| Approve the three substitutions (U3, D7, Y1)? | Approved by the owner. One BOM/CPL pair; the "strict" pair is removed |
| The J4-J7 jack chosen from a drawing | Hirschmann T&M BU 10 (930147000): fits the hole and pad unchanged, no washers (`procurement/procurement_validation.md` check 8). The front-panel arrangement is not settled: 1.9 |
| Can the customer-fitted exact parts be bought? | All seven were in stock at a listed distributor on 2026-12-02 (`procurement/parts_to_order.xlsx`). See 1.4 to 1.7 for the qualifications |
| Who fits the out-of-stock through-hole parts | The owner (`procurement/manual_installation_guide.md`) |
| The character limit of the Assembly remark | 500, from the page's code. The first issue's 1414-character text would have been cut off; replaced by a 492-character text plus an attached PDF |
| How JLCPCB cleans boards | Two named processes, dry ice and solvent, both without published process data; see 1.1 |
| Whether the confirmations wait for an answer | Not unless "Do not confirm automatically" is ticked in the dialog each opens; the guide says to tick it |

## 1. For the owner to decide or confirm before paying

| # | Issue | Options | Recommendation |
|---|---|---|---|
| 1.1 | **Board Cleaning (decision C1).** Neither of JLCPCB's processes is documented, and "Caution for Special Parts" almost certainly cannot be combined with "No" or with a method | "No"; or "Caution for Special Parts" with the dry-ice-only remark | "No" unless JLCPCB confirms five points in writing (pre-order message in `procurement/jlcpcb_support_messages.md`, questions 1-5). The owner's own clean is needed in every case |
| 1.2 | **Gold Thickness 2 U" with Standard assembly** could not be tried without operating the page; its price is not published | Click it and look | 2 U"; fall back to 1 U" with the handling rules of `order_configuration.md` §3 if the page refuses |
| 1.3 | **Flying Probe Test fee (decision F1)** is quoted only at JLCPCB's review; whether the choice is offered for a double-sided order and shows an upload control was not observed | Yes (Other Design) with the ODB++ file; or No | Yes; pay with "Review Before Payment" so the fee is seen first |
| 1.4 | **Prices and minimum quantities at Mouser** for R10, R30 and F1/F2 could not be read by script (stock was read from the makers' own stock-check pages; the minimum of 1 in the workbook is inferred and flagged) | Read them on Mouser's pages | If R30's order code is sold only as a 5000 reel, use the 1000-piece back-order of the exact code (Avnet, about USD 104, lead time not shown). If R10 has a larger minimum at Mouser, TTI and DigiKey also hold it; F1/F2 have no other stock (factory box of 3000 or reel of 2000) |
| 1.5 | **R30 is bought under the reel code PR02000201000FR500**, not the BOM's PR02000201000FA100 (out of stock everywhere; 1000-piece back-order). Same resistor per Vishay's ordering table: only the packaging field differs | Accept the reel code; or back-order 1000 pieces | Accept. It is recorded in the workbook, the sourcing report and the installation guide, and belongs in the build record |
| 1.6 | **Single source**: R30 and F1/F2 each have stock at one distributor only (Mouser: 2,535 and 3,733 on 2026-12-02) | Buy them first | Order these two lines before, or together with, the boards |
| 1.7 | **INA128P at ti.com**: ordering needs an account, and a purchase limit is shown only after log-in | TI; else DigiKey or Mouser (authorized, not machine-readable); else Rochester (25 minimum) | TI |
| 1.8 | PCBA quantity (2 to 5), build time, shipping (decisions Q1, Q2) | | 5, or 3; no engineering preference on the rest |
| 1.9 | **Front panel for the jacks.** The design carries the board's front edge on the panel-mounted jacks, but no enclosure is defined. With its two nuts a BU 10 clamps the board or a panel, not both | Per jack: a third M6 x 0.75 nut (8 mm across flats, not found as an orderable part) or a spacer; check that panel + spacer + board + nuts fit the 17.5 mm thread; with a metal panel, insulating bushings or the insulated BUG 10 | Decide before buying the jacks if a panel is planned. It does not affect the PCB order: the hole and pad suit any of these |

None of these needs a change to the order files. 1.1 to 1.3 are settled by
looking at the page or by JLCPCB's reply; 1.4 to 1.7 by opening the
distributors' pages; 1.9 by the enclosure design. Each hand-fitted part has
an authorized purchase path whatever 1.4 shows (the fallbacks are named),
so the open points decide cost and lead time, not whether the build can be
completed.

## 2. Cannot be verified from outside JLCPCB (does not block ordering)

| # | Issue | What was done about it |
|---|---|---|
| 2.1 | Every process parameter of JLCPCB's dry-ice and solvent cleaning, and what "Caution for Special Parts" changes | Default "No"; the questions are in the pre-order message; the owner's procedure assumes an uncleaned board |
| 2.2 | The labels and behaviour of options that are delivered when the page runs (the Board Cleaning list, which Flying Probe choice shows the upload control, greyed-out combinations) | The guide says what to look for on screen in each case and gives the fallback |
| 2.3 | The contents of the PCB "Advanced Options" block (collapsed in the capture) | Taken from the quote page's tooltip texts; every item has a recommendation; confirm on screen |
| 2.4 | What "Photo Confirmation" does | No official description found; treated as optional |
| 2.5 | Whether JLCPCB's placement program uses its library footprint's orientation exactly as published | Offsets are derived per part and simulated; JLCPCB's engineers also check against the silkscreen; "Confirm Parts Placement: Yes". Nine rows differ on purpose from what the Fabrication Toolkit plugin would write (C2, C29, C17, C18, C5-C8, U10) |
| 2.5a | **How JLCPCB reads the angle of a bottom-side part.** No JLCPCB page says. The CPL uses the rule of the KiCad plugins JLCPCB recommends (180 minus the KiCad angle). JLCPCB's guide also accepts KiCad's raw position file, which would give D7 and D9 the opposite angle. They are the only polarised bottom-side parts; reversed, D9 shorts the -15 V rail and D7 no longer acts as a 24 V zener | The remark states their polarity in words; the bottom silkscreen has the cathode bracket; pass criterion for the placement drawing: cathode on the pad nearer the jack edge; the checklist's §2 diode tests catch a reversal before power |
| 2.6 | Polarity of JLCPCB's library footprints for the tantalum and electrolytic capacitors: their pins are named only "1" and "2" | Established from each footprint's own polarity bar or chamfered corners (`cpl/cpl_validation.md`); check C1, C2, C5-C8, C17, C18, C29 on the placement drawing |
| 2.7 | Stock on the day of ordering | `scripts/validate.py --live` re-reads every JLCPCB part; `procurement/scripts/findchips.py` and `vishay_stock.py` the distributor parts. The thin JLCPCB stocks are listed in `component_sourcing/component_availability.md` |
| 2.8 | What the assembled-board flying-probe test covers on the 0.5 mm-pitch MCU | JLCPCB publishes accuracy (±0.02 mm) and the kinds of measurement, no coverage figure; asked in support message 3 |
| 2.9 | The ODB++ archive has the job folders at its top level, and shows the twelve owner-fitted positions as populated (only R14 is marked unfitted) | Stated to JLCPCB in the flying-probe note and message 3; re-pack inside one folder if asked |

## 3. Design facts that touch manufacturing (accepted, no action)

| # | Fact | Why accepted |
|---|---|---|
| 3.1 | J3 pin pads have a 0.15 mm annular ring; JLCPCB states 0.18 mm minimum for 2-layer boards | JLCPCB's own footprint for the part has less; PCB remark; production-file confirmation |
| 3.2 | Silkscreen outlines 0.12 mm, eight labels 0.8-0.9 mm high, under JLCPCB's stated legibility limits | Cosmetic; a board edit would be needed to change it |
| 3.3 | 51 reference designators are not on the silkscreen | Assembly drawings are provided |
| 3.4 | Tented vias are not sealed; 13 vias are too close to pads to be plugged | Bake after washing |
| 3.5 | No fiducials or tooling holes on the board | JLCPCB adds rails with its own |
| 3.6 | Ground pads connect to the pours without thermal relief | Stated in the assembly notes for the joints JLCPCB makes; in the installation guide for the owner's |
| 3.7 | Y2 (Abracon ABLS-8.000MHZ-B2-T) has ESR 80 Ω maximum, exactly the design's limit; ±20 ppm at 25 °C, ±50 ppm over -20 to +70 °C | Meets the stated specification; the design states no stability figure |
| 3.8 | The crystal pads are about 1 mm shorter at each outer end than Abracon's recommended land (toe about 0.15 mm at nominal lead span) | The joint still forms along the flat of the lead; inspect Y1 and Y2 on arrival; lengthen the pads on a future revision |
| 3.9 | JLCPCB's library footprint for the OPA547T has its lead rows 4.19 mm apart; the board's are 3.70 mm (TI's KVT pattern, checked in the design audit) | Hand-soldered into 1.2 mm holes; check the lead form on arrival as the checklist says |
| 3.10 | The jack contact is a clamped pressure contact on ENIG, on a ring 0.70 mm (top) and 0.95 mm (bottom) wide | The force path is Kelvin-sensed and carries 150 mA at most; the sense jacks feed 50 kΩ dividers. The first nut turns on the pad as it is tightened, which wipes the contact; checked to under 0.1 Ω after fitting |
| 3.12 | SW1 is specified by its maker for single-sided boards and 3 s of hand soldering; here its two ground pins sit in solid copper on plated holes | Spares are bought; the installation guide gives the two-attempt procedure |

## 4. The three approved substitutions, for the record

| Ref | Design part | Fitted | Difference | Risk |
|---|---|---|---|---|
| U3 | TI OPA2277UA (SOIC-8) | TI OPA2277U/2K5, C485984 | TI's tighter grade of the same device and package: offset ±25 µV max instead of ±50 µV, drift ±0.25 µV/°C max instead of ±1 (TI data sheet SBOS079) | None found |
| D7 | Vishay BZT52B24-E3-08 | MCC BZT52B24-TP, C507293 | Other maker, same type: 23.52-24.5 V (±2 %) at the same test current, SOD-123. Thermal resistances of about 430 K/W (MCC, ceramic board) and 420 K/W (Vishay, FR-4), so on this board the MCC part may run somewhat hotter than the audit's figure. MCC publishes no temperature coefficient of the zener voltage | Low: the checklist's first-power reading across R39 is the check on exactly this. MSL 3 |
| Y1 | 7.68 MHz, HC-49S SMD, load 12-18 pF, ESR ≤ 80 Ω | Huiyuan HY7680M49SSMDOB2R20, C5265772 | Load capacitance 20 pF (design window 12-18 pF); ESR 60 Ω; ±20 ppm. On the board's 11-14 pF it runs fast: an estimated 70-300 ppm. A part inside the design window would itself run an estimated 60-265 ppm fast here | Low: the checklist's ADC-clock check ("within a few hundred ppm") may read up to about +0.03 % |

Not proposed, and not to be fitted: INA128PA for INA128P (a lower grade);
other makers' 100 mA PTCs for 0ZRM0010FF1E (minimum resistance 2.5 Ω
against the 3.0 Ω the J7 fault analysis needs); the 5 % PR02 for R30
(forbidden by the design).

## 5. Open items inherited from the design documents (not caused by this order)

- `docs/bringup_checklist.md` §1 still says the jack is to be chosen and
  its mounting stack written "here". The choice and the board-face stack
  are in `procurement/manual_installation_guide.md` §5; the design
  documents were not edited by this work. The panel arrangement is 1.9.
- `docs/FAB_CONSTRAINTS.md` still says "No fabricator has been chosen yet".
  The board meets JLCPCB's limits as it stands (readiness report A.1), so
  nothing was regenerated.
