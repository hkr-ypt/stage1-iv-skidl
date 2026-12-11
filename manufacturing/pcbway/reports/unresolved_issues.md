# Unresolved issues and residual risks: PCBWay order

Ordered by how much they matter. Issue of 2026-12-11. The JLCPCB package's
list (`../../jlcpcb/reports/unresolved_issues.md`) still holds for the
design facts (its §3 and §5); this list covers what is open for PCBWay.

## 0. Settled by this package

| Was open | Now |
|---|---|
| Which parts PCBWay buys | All 65 part numbers, 123 parts per board (Turnkey); the twelve positions you would have fitted for JLCPCB are in the BOM |
| Which variant of the three substitutions | The approved ones (U3 OPA2277U/2K5, D7 MCC BZT52B24-TP, Y1 Huiyuan HY7680M49SSMDOB2R20). The design's own originals for U3 and D7 (OPA2277UA, Vishay BZT52B24-E3-08) are named in the BOM notes as equally acceptable; same-device packaging variants (U3 tube, U2 larger reel, R30 reel code) likewise. Nothing else |
| PCBWay's file formats | BOM in PCBWay's template; centroid one file per side, mm, lower-left origin; ODB++ as .tgz; Gerbers unchanged |
| Text-box limits | 600 (PCB request), 500 (sensitive parts), 600 (assembly detail), from the page's code |
| How the cleaning is arranged | Alcohol brushing by PCBWay before the non-washable parts, or those parts shipped loose; owner's procedure for both outcomes |

## 1. For the owner to decide or confirm before paying

| # | Issue | Options | Recommendation |
|---|---|---|---|
| 1.1 | **Cleaning sequence (C1).** PCBWay names ultrasonic cleaning and alcohol brushing as its main methods but does not publish which an order gets, and hand-soldering after cleaning is not a published service | W: alcohol brushing, no ultrasonic, then F1, F2, SW1, J1, then the jacks; L: those eight parts shipped loose | Ask (message 1, questions 1-3). The order text already covers both answers |
| 1.2 | **Rails and fiducials.** PCBWay's rules ask for fiducials on single boards and rails when copper is within 3.5 mm of the edge; this board has neither (all SMD pads are ≥ 4.3 mm from the edges) | Single pieces as ordered; or rails added by PCBWay and removed before delivery | Single pieces; accept rails if PCBWay asks, at its stated cost, without any change to the board |
| 1.3 | **Component quotation.** The online price excludes components; PCBWay e-mails the full quotation after review | Check every line | Part numbers exact, quantities = per board x boards, no substitute |
| 1.4 | **2U" gold price** not published | 2U"; 1U" if out of proportion | 2U" (inside the IPC-4552 range PCBWay quotes) |
| 1.5 | **Flying Probe Testing price and stage** not published | No; Yes | No by default (PCBWay's standard SPI, AOI and first-sample RC check, plus the bring-up diode checks) |
| 1.6 | **Jack fitting torque.** PCBWay publishes no torque-controlled fastening | PCBWay fits them (W) or ships them loose | Either; the order text asks for 0.6 N·m max or loose |
| 1.7 | Boards to assemble (2-5), build time, shipping (Q1, Q2) | | 5 if the quotation is acceptable |
| 1.8 | **Front panel for the jacks** (inherited): no enclosure is defined; with two nuts a BU 10 clamps the board or a panel, not both | | Decide before an enclosure is designed; no effect on this order |

## 2. Cannot be verified from outside PCBWay (does not block ordering)

| # | Issue | What was done |
|---|---|---|
| 2.1 | Whether PCBWay reads the bottom-side centroid rotation as KiCad writes it | No PCBWay page says. The centroid uses KiCad's convention (also that of PCBWay's own KiCad plugin) and adds each part's pin-1 position, which fixes polarity without any rotation convention; D7 and D9 (the only polarised bottom parts) are also described in words; sample photos and the receipt inspection check them |
| 2.2 | Whether PCBWay holds R10 and R30 at exactly 1 mm and 3 mm | "Leave some gap between components and PCB surface" is a PCBWay BOM instruction; the heights and drawings are in the BOM notes and the notes PDF; the sample photos show the through-hole parts before soldering |
| 2.3 | The quality of PCBWay's flux removal at the high-impedance nodes | Receipt inspection and touch-up; electrical checks; bring-up measurements. No ionic-contamination test is offered for assembled boards |
| 2.4 | Whether the 6.10 mm jack holes carry a surcharge (over PCBWay's 6.0 mm drill limit, milled) | Stated in the PCB request; accept a small surcharge |
| 2.5 | Whether 6/6 mil is accepted with 0.150 mm pad gaps inside U2, U4 and J3 | Stated in the request; accept 5/5 mil if PCBWay asks |
| 2.6 | J3's pad stack (0.40 mm holes, 0.15 mm ring, 0.45 mm spacing) against PCBWay's component-hole rules | Maker's footprint; request says keep as drawn; expect an engineering question |
| 2.7 | Which solder paste PCBWay uses (Senju M705 or Alpha OM-340 are its published materials) | Lead-free requested; no paste-specific limit applies to any part |
| 2.8 | Whether the "Extra KiCad Discount" (3 % via PCBWay's KiCad plugin) is active | Not used: the plugin re-plots the Gerbers with its own settings; the package keeps its verified files |

## 3. Consequences of moving all parts to PCBWay

| # | Fact | Handling |
|---|---|---|
| 3.1 | The receipt leakage check of U6/U7's empty gain holes is no longer possible | Visual inspection of the R14 pads and the gain pins; the bring-up gain checks (`../cleaning_and_setup/receipt_cleaning_and_setup.md` §1.4: a leak R_L across U7's R14 pads makes G = 1 + 50 kΩ/R_L) |
| 3.2 | The most sensitive joints (U6, U7, R10, R30) are made with PCBWay's flux before delivery | PCBWay asked to remove flux there by alcohol brushing; receipt inspection; touch-up |
| 3.3 | SW1 (not washable), F1/F2 (no solvents), J1 (traps liquid) are on the board when it arrives (variant W) | The owner does not wash the whole board again; swab method only near them |
| 3.4 | The solder-mask dams at U2, U4 and J3 are opened by PCBWay (0.15 mm gaps under its 0.19 mm minimum) | Accepted; AOI checks for bridges; inspect U2 and U4 at 10x on arrival |

## 4. The approved substitutions and design facts

Unchanged from the JLCPCB package: `../../jlcpcb/reports/unresolved_issues.md`
§3 (design facts that touch manufacturing) and §4 (the three substitutions,
with their differences and risks).
