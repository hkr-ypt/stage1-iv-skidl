# Unresolved issues and residual risks

Ordered by how much they matter to the order. "Blocks ordering" means the
order should not be placed until it is settled.

## 1. Needs the owner's decision (blocks ordering until chosen)

| # | Issue | Options | Recommendation |
|---|---|---|---|
| 1.1 | **Three exact parts are out of stock at JLCPCB** and have a proposed substitute: U3 OPA2277UA, D7 Vishay BZT52B24-E3-08, Y1 (no 7.68 MHz HC-49S SMD crystal with a load of 18 pF or less is stocked) | (a) approve the substitutes and upload the `_with_substitutions` files; (b) refuse, upload the strict files and fit the exact parts yourself; (c) have JLCPCB pre-order the exact parts and wait | (a). See the table below |
| 1.2 | PCBA quantity (2 to 5) | | 5, or 3 |
| 1.3 | PCB build time, shipping method | | no engineering preference |
| 1.4 | PCBA flying-probe test (fee unknown until JLCPCB reviews) | | yes if the fee is acceptable |
| 1.5 | Who fits the out-of-stock through-hole parts (U6, U7, F1, F2) | yourself, or JLCPCB after a parts pre-order | yourself |
| 1.6 | **Conditions the design documents attach to ordering the board, not yet met**: the J4-J7 jack chosen from its drawing (`docs/bringup_checklist.md` §1); distributor stock confirmed for the customer-fitted exact parts, in particular PR02000201000FA100, found only as a 1000-piece pack (`docs/final_audit.md` §6) | settle before paying | the jack must have a stud of 6 mm or less and bearing metal of 10 mm or less |

Proposed substitutions in detail:

| Ref | Design part | Proposed | Difference | Risk |
|---|---|---|---|---|
| U3 | TI OPA2277UA (SOIC-8) | TI OPA2277U/2K5, C485984 | TI's tighter grade of the same device and package: offset ±25 µV max instead of ±50 µV, drift ±0.25 µV/°C max instead of ±1 (TI data sheet SBOS079) | None found. Stock 988 |
| D7 | Vishay BZT52B24-E3-08 | MCC BZT52B24-TP, C507293 | Other maker, same type: 23.52-24.5 V (±2 %) at the same test current, SOD-123. The power figures in the listings (410 mW MCC, 300 mW Vishay) are on different substrates and say nothing about which runs cooler; an independent reading of both data sheets found thermal resistances of about 430 K/W (MCC, ceramic board) and 420 K/W (Vishay, FR-4), so on this board the MCC part may run somewhat hotter than the audit's figure. MCC publishes no temperature coefficient of the zener voltage, so the audit's hot-junction LED-current figures cannot be redone for it | Low: the checklist's first-power reading across R39 is the check on exactly this. MSL 3 |
| Y1 | 7.68 MHz, HC-49S SMD, load 12-18 pF, ESR ≤ 80 Ω. JLCPCB lists such parts (C518086, C1986495, C5729136), all at zero stock | Huiyuan HY7680M49SSMDOB2R20, C5265772 | Load capacitance 20 pF (design window 12-18 pF); ESR 60 Ω; ±20 ppm. On the board's 11-14 pF it runs fast: an estimated 70-300 ppm (the crystal's motional capacitance is not published). A part inside the design window would itself run an estimated 60-265 ppm fast here, so the substitute adds some tens of ppm | Low: the checklist's ADC-clock check ("within a few hundred ppm") may read up to about +0.03 %; a lighter load helps start-up |

Not proposed: INA128PA for INA128P (a lower grade: wider offset, gain error
and CMRR limits); other makers' 100 mA PTCs for 0ZRM0010FF1E (minimum
resistance 2.5 Ω against the 3.0 Ω the J7 fault analysis needs); the 5 %
PR02 for R30 (forbidden by the design).

## 2. Cannot be verified from outside JLCPCB (does not block ordering)

| # | Issue | What was done about it |
|---|---|---|
| 2.1 | **How JLCPCB cleans boards** (method, chemistry, drying, result) is not published, and the drop-down's choices are not visible in the page capture | "Board Cleaning: Yes", explicit remark, no ultrasonic. The final clean, bake and resistance checks stay with the owner |
| 2.2 | The character limit of the Assembly remark box | A 1184-character text and a 405-character fallback are provided |
| 2.3 | The contents of the PCB "Advanced Options" block (collapsed in the capture) | Taken from the quote page's tooltip texts; every item has a recommendation; confirm on screen |
| 2.4 | The exact choices behind the PCBA drop-downs (Bake Components, Packaging, Depanel, Photo Confirmation, Special stencil) | Recommendations are given as yes/no/default; nothing depends on a hidden choice |
| 2.5 | Whether JLCPCB's placement program uses its library footprint's orientation exactly as published | Offsets are derived per part and simulated; JLCPCB's engineers also check against the silkscreen; "Confirm Parts Placement: Yes". Nine rows differ on purpose from what the Fabrication Toolkit plugin would write (C2, C29, C17, C18, C5-C8, U10) |
| 2.5a | **How JLCPCB reads the angle of a bottom-side part.** No JLCPCB page says. The CPL uses the rule of the KiCad plugins JLCPCB recommends (180 minus the KiCad angle). JLCPCB's guide also accepts KiCad's raw position file, which would give D7 and D9 the opposite angle. They are the only polarised bottom-side parts; reversed, D9 shorts the -15 V rail and D7 no longer acts as a 24 V zener | The remark states their polarity in words; the bottom silkscreen has the cathode bracket; pass criterion for the placement drawing: cathode on the pad nearer the jack edge; the checklist's §2 diode tests catch a reversal before power |
| 2.5b | Whether the confirmation requests wait for an answer | They do not by default: both approve themselves after a stated number of hours unless "Do not confirm automatically" is ticked (the quote page's own texts) | 
| 2.5c | What "Photo Confirmation" does | No official description found; treated as optional |
| 2.6 | Polarity of JLCPCB's library footprints for the tantalum and electrolytic capacitors: their pins are named only "1" and "2" | Established from each footprint's own polarity bar or chamfered corners (`cpl/cpl_validation.md`); check C1, C2, C5-C8, C17, C18, C29 on the placement drawing |
| 2.7 | Stock on the day of ordering | `scripts/validate.py --live` re-reads every part; the lowest stocks are listed in `component_sourcing/component_availability.md` (U5, U2, the MCC D7 and U11 are the thin ones) |

## 3. Design facts that touch manufacturing (accepted, no action)

| # | Fact | Why accepted |
|---|---|---|
| 3.1 | J3 pin pads have a 0.15 mm annular ring; JLCPCB states 0.18 mm minimum for 2-layer boards | JLCPCB's own footprint for the part has less; PCB remark; production-file confirmation |
| 3.2 | Silkscreen outlines 0.12 mm, eight labels 0.8-0.9 mm high, under JLCPCB's stated legibility limits | Cosmetic; a board edit would be needed to change it |
| 3.3 | 51 reference designators are not on the silkscreen | Assembly drawings are provided |
| 3.4 | Tented vias are not sealed; 13 vias are too close to pads to be plugged | Bake after washing |
| 3.5 | No fiducials or tooling holes on the board | JLCPCB adds rails with its own |
| 3.6 | Ground pads connect to the pours without thermal relief | Stated in the remark for the joints JLCPCB makes |
| 3.7 | Y2 (Abracon ABLS-8.000MHZ-B2-T) has ESR 80 Ω maximum, exactly the design's limit; ±20 ppm at 25 °C, ±50 ppm over -20 to +70 °C | Meets the stated specification; the design states no stability figure |
| 3.8 | The crystal pads are about 1 mm shorter at each outer end than Abracon's recommended land (toe about 0.15 mm at nominal lead span) | The joint still forms along the flat of the lead; inspect Y1 and Y2 on arrival; lengthen the pads on a future revision |
| 3.9 | JLCPCB's library footprint for the OPA547T has its lead rows 4.19 mm apart; the board's are 3.70 mm (TI's KVT pattern, checked in the design audit) | Hand-soldered into 1.2 mm holes; check the lead form on arrival as the checklist says |

## 4. Open items inherited from the design documents (not caused by this order)

- The 4 mm jacks: see 1.6.
- Distributor stock of the customer-fitted exact parts: see 1.6.
- `docs/FAB_CONSTRAINTS.md` still says "No fabricator has been chosen yet".
  The board meets JLCPCB's limits as it stands (readiness report A.1), so
  nothing was regenerated.
