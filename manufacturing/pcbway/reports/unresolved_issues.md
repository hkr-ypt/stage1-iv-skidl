# Unresolved issues and residual risks: PCBWay order

Ordered by how much they matter. Issue of 2026-12-11. The JLCPCB package's
list (`../../jlcpcb/reports/unresolved_issues.md`) still holds for the
design facts (its §3 and §5); this list covers what is open for PCBWay.

## 0. Settled by this package

| Was open | Now |
|---|---|
| Which parts PCBWay buys | All 65 part numbers, 123 parts per board (Turnkey); the twelve positions you would have fitted for JLCPCB are in the BOM |
| Which variant of the three substitutions | The approved ones only (U3 OPA2277U/2K5, D7 MCC BZT52B24-TP, Y1 Huiyuan HY7680M49SSMDOB2R20). The only alternatives named in the BOM notes are the same devices in other packaging: U2 REF5025AIDGKR, U3 OPA2277U (tube; not the OPA2277UA grade), U4 DAC8552IDGKT, U8 ADS1256IDBT, U9 STM32F411RET6TR, TMUX1101DBVRG4, U6/U7 INA128PG4 or INA128P.A, R30 PR02000201000FR500. Nothing else; Substitutes = No on every line. For Y1 superseded by 1.2: once message 6 is sent, ECS-76.8-18-5PXEN-TR (or JSCJ CJ03-076802020B20) replaces the out-of-stock Huiyuan part |
| PCBWay's file formats | BOM in PCBWay's template; centroid as one file for both sides (your request; Layer column, top rows first), mm, lower-left origin; ODB++ as .tgz; Gerbers unchanged |
| Text-box limits | 600 (PCB request), 500 (sensitive parts), 600 (assembly detail), from the page's code |
| F1/F2 and J2 availability | PCBWay's quotation of 2026-12-14 prices both (F1/F2 in 7-10 working days) |
| Loose parts and returned parts | PCBWay ships neither: sales reply of 2026-12-14 (its Terms of Service, effective 2026-12-08, also rule out standalone component sales; older undated FAQ pages offer returns on request, and the rep's e-mail is the newer statement); the instructions were changed accordingly (`../quote_reply/README.md` §4) |
| How the cleaning is arranged | Alcohol brushing by PCBWay before the non-washable parts, or everything fitted without any cleaning (PCBWay does not ship parts loose); owner's procedure for both outcomes |

## 1. For the owner to decide or confirm before paying

| # | Issue | Options | Recommendation |
|---|---|---|---|
| 1.1 | **Cleaning sequence (C1).** PCBWay names ultrasonic cleaning and alcohol brushing as its main methods but does not publish which an order gets, and hand-soldering after cleaning is not a published service | W: alcohol brushing, no ultrasonic, then F1, F2, SW1, J1, then the jacks; N: everything fitted, no cleaning at all (PCBWay does not ship parts loose) | Ask (message 1, questions 1-3, or the quotation reply, message 6). The order text already covers both answers **Answered 2026-12-16: PCBWay will clean as requested (variant W).** |
| 1.2 | **Y1 out of stock; prices and sourcing (PCBWay quotation T-2Y4W1214178A, 2026-12-14).** PCBWay priced every line except Y1 (Huiyuan HY7680M49SSMDOB2R20, 0 stock at LCSC, its only seller), including F1/F2 and J2, the other two flagged risks. Its prices put J4-J7 at about 25x and INA128P at 2.1x the distributor price, and U3, U4, U5 and U8 below Digi-Key's price (U4 and U8 also below TI.com's own), in line with the LCSC references the BOM itself gave | Approve a Y1 replacement or supply Y1; accept or query the prices | Send message 6 with the reply file: Y1 = ECS-76.8-18-5PXEN-TR (or JSCJ CJ03-076802020B20), a new substitution that sending approves; LCSC references withdrawn and TI-authorised channels asked for U2, U3, U4, U5, U8; jack price re-check (`../quote_reply/README.md`) |
| 1.3 | **Rails and fiducials.** PCBWay's rules ask for fiducials on single boards and rails when copper is within 3.5 mm of the edge; this board has no fiducials, and copper runs to 0.5-0.8 mm from the edge (SMD pads ≥ 4.3 mm; C5's body about 2.3 mm). Rails are **likely** | Single pieces as ordered; or rails added by PCBWay and removed before delivery | Accept rails if PCBWay asks, at its stated cost, without any change to the board; removed before delivery (assembly text item 9) |
| 1.4 | **Component quotation.** The online price excludes components; PCBWay e-mails the full quotation after review | Check every line | Part numbers exact, quantities = per board x boards, no substitute |
| 1.5 | **2U" gold price** not published | 2U"; 1U" if out of proportion | 2U" (inside the IPC-4552 range PCBWay quotes) |
| 1.6 | **Flying Probe Testing price and stage** not published | No; Yes | No by default (PCBWay's standard SPI, AOI and first-sample RC check, plus the bring-up diode checks) |
| 1.7 | **Jack fitting torque.** PCBWay publishes no torque-controlled fastening | PCBWay fits them with a torque tool, or finger-tight | Either; the order text asks for 0.6 N·m max, finger-tight without a torque tool; you torque them on arrival **Answered 2026-12-17: the factory has a torque tool set to 0.6 N·m or less and uses it (message 10); on arrival you only check the nuts (receipt document §1.3).** |
| 1.8 | Boards to assemble (1-5; quoted for 1), build time, shipping (Q1, Q2) | | Your choice; components USD 326.78 for 1 board as first quoted (about USD 114-125 less if PCBWay accepts the reply in full; `../quote_reply/README.md` §2) |
| 1.9 | **Front panel for the jacks** (inherited): no enclosure is defined; with two nuts a BU 10 clamps the board or a panel, not both | | Decide before an enclosure is designed; no effect on this order |

## 2. Cannot be verified from outside PCBWay (does not block ordering)

| # | Issue | What was done |
|---|---|---|
| 2.1 | Whether PCBWay reads the bottom-side centroid rotation as KiCad writes it, and accepts one centroid file for both sides | No PCBWay page says (its help suggests one file per side; the Layer column separates them, and message 1 asks). The centroid uses KiCad's convention (also that of PCBWay's own KiCad plugin) and adds each part's pin-1 position, which fixes polarity without any rotation convention; D7 and D9 (the only polarised bottom parts) are also described in words; sample photos and the receipt inspection check them |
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
| 3.1 | The receipt leakage check of U6/U7's empty gain holes is no longer possible | Visual inspection of the R14 pads and the gain pins; the bring-up gain checks (`../cleaning_and_setup/receipt_cleaning_and_setup.md` §1.4: a leak R_L across U7's R14 pads makes G = 1 + 50 kΩ/R_L). The calibration absorbs a steady leak, so only a gain that moves with humidity reveals one: record g_v and repeat in different humidity |
| 3.2 | The most sensitive joints (U6, U7, R10, R30) are made with PCBWay's flux before delivery | PCBWay asked to remove flux there by alcohol brushing; receipt inspection; touch-up |
| 3.3 | SW1 (not washable), F1/F2 (no solvents), J1 (traps liquid) are on the board when it arrives (both variants) | The owner does not wash the whole board again; swab method only near them; in variant N the owner cleans round them with the jacks removed (receipt document Part N) |
| 3.4 | The solder-mask dams at U2, U4 and J3 are opened by PCBWay (0.15 mm gaps under its 0.19 mm minimum) | Accepted; AOI checks for bridges; inspect U2 and U4 at 10x on arrival |

## 4. The approved substitutions and design facts

Unchanged from the JLCPCB package: `../../jlcpcb/reports/unresolved_issues.md`
§3 (design facts that touch manufacturing) and §4 (the three substitutions,
with their differences and risks).
