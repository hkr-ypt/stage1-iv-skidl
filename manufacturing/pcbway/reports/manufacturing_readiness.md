# Manufacturing readiness: stage1-iv at PCBWay

Board of record: `stage1_iv.kicad_pcb` (unchanged by this work). Audit
date 2026-12-11. PCBWay limits were read from pcbway.com (capabilities
page, quote page, help centre) on that date; URLs in `../sources.md`.

## Verdict

**The files are ready to order** as 5 PCBs plus PCBWay Turnkey assembly of
1-5 boards (quoted for 1), with all 123 parts fitted by PCBWay. No fabrication rule blocks
the order. Four points will probably come back as PCBWay engineering
questions, and each is answered in advance in the order texts: J3's
maker-defined pad stack (0.40 mm holes, 0.15 mm ring, 0.45 mm hole spacing),
the four 6.10 mm jack holes (just over PCBWay's 6.0 mm drill limit; milled,
possibly a small surcharge), the missing solder-mask dams at the 0.15 mm
pad gaps of U2, U4 and J3, and rails or fiducials for assembly (rails are
likely: copper runs to 0.5-0.8 mm from the edge and C5's body to about
2.3 mm).

**Sourcing risk.** Three lines have a thin or single source on 2026-12-11:
Y1 (Huiyuan, listed only by LCSC), F1/F2 (Bel 0ZRM0010FF1E, sold in boxes
of 3000, no distributor stock found) and J2 (listed only by LCSC). The BOM
tells PCBWay to ask rather than substitute; `unresolved_issues.md` §0 and
§1.2. PCBWay's quotation of 2026-12-14 priced F1/F2 and J2 and reported
Y1 out of stock; the reply (message 6) approves ECS-76.8-18-5PXEN-TR, or
JSCJ CJ03-076802020B20 (`../quote_reply/README.md`).

**Before paying**, the owner sends message 1 (`../pcbway_support_messages.md`)
and message 6 (the reply to the quotation),
and checks PCBWay's e-mailed component quotation against the BOM, line by
line, including minimum order quantities. The
cleaning sequence (decision C1) needs PCBWay's answer, but the order texts
already define what PCBWay does in either case, and message 6 asks PCBWay
to replace the order's assembly text, which still carries the withdrawn
"ship loose" and "return unused parts".

## What was run

| Step | Result |
|---|---|
| `scripts/export_pcbway.sh` (KiCad 10.0.8): DNP paste removal, zone refill, DRC with schematic parity on a copy | 0 errors, 0 unconnected, 0 parity issues; ODB++ .tgz, IPC-D-356, assembly drawings, position file written |
| KiCad DRC with a 6 mil (0.1524 mm) clearance and track rule added (scratch copy) | Only the 0.150 mm pad gaps inside U2, U4 and J3 fall below it; no track below 0.20 mm |
| KiCad DRC with PCBWay's published KiCad rules file (2-layer, 1 oz; scratch copy, by the research step) | Errors only at J3 (16 holes under 0.5 mm, 20 rings under 0.25 mm); warnings at J3 (14 hole pairs at 0.45 mm), 19 silkscreen-to-pad clearances under 0.15 mm, 2 silkscreen-on-edge. PCBWay labels those rules "without guarantee" |
| `scripts/check_pcbway.py` | Checks 0-17, all PASS (`pcbway_file_checks.md`) |

## A. The board against PCBWay's limits (standard PCB, 2 layers, 1 oz)

| Feature | Board | PCBWay | Result |
|---|---|---|---|
| Layers, size, thickness | 2, 107.25 x 62.25 mm, 1.6 mm | standard; thickness ±10 % | OK |
| Track width | 0.20 mm minimum | 4 mil (0.10 mm) minimum; ≥ 6 mil recommended "to save cost" | OK |
| Spacing | ≥ 0.1524 mm everywhere except 0.150 mm between pads inside U2, U4, J3 | 4 mil minimum; IC pad spacing "should not be less than 0.15mm" (else pads are trimmed) | OK, at the pad limit. Option 6/6 mil, stated in the special request |
| Vias | 0.30/0.60, 0.35/0.70, 0.40/0.80 mm | drill ≥ 0.15 mm (extra charge under 0.2 mm); via ring ≥ 0.15 mm | OK (ring exactly 0.15 mm) |
| Component holes | 0.40 (J3), 0.80-1.40 mm, 6.10 mm (jacks) | drill to 6.0 mm, larger holes milled and possibly charged; PTH tolerance ±0.08 mm | 6.10 mm: **marginal** (cost only) |
| Annular ring, component holes | 0.15 mm at J3; ≥ 0.40 mm elsewhere | component-hole ring ≥ 10 mil normal, 8 mil medium, under 8 mil "non-standard" | J3: **marginal**, maker's footprint; special request says keep it |
| Hole to hole, different nets | 0.45 mm at J3 | 0.45 mm (PTH), 0.30 mm (vias) | OK, at the limit |
| Plated slots | 0.6 mm wide, 1.4 and 2.1 mm long (J3) | ≥ 0.5 mm wide; length/width ≥ 2 normal | OK |
| NPTH | 3 x 3.2 mm | ≥ 0.45 mm; ±0.05 mm | OK |
| Copper to edge | ≥ 0.5 mm | trace ≥ 0.20 mm from outline; hole ≥ 0.5 mm | OK |
| Solder-mask dam | 0.15 mm (U2, U4, J3), 0.20 mm (U9) | 0.19 mm in green (0.22 mm other colours); smaller gaps get a full opening | U9 keeps its dams in green; **no dam** at U2, U4, J3 (accepted, stated in the request) |
| Mask openings | 1:1 with pads | 2-4 mil clearance suggested | OK; PCBWay may add its own clearance |
| Silkscreen text | 0.8-1.0 mm high, 0.15 mm stroke | ≥ 0.8 mm high, ≥ 0.15 mm wide | OK, at the limit |
| Silkscreen lines | 0.12 mm | no figure published | May print faint (cosmetic) |
| Silkscreen to openings | 19 spots under 0.15 mm (U5 outline, TP1-TP8 circles, C44 reference) | legend ≥ 0.15 mm from openings, otherwise clipped | Cosmetic; stated in the request |
| Bare-board electrical test | | "Fly Probe Testing (Free)", every board, against the board data | Included |
| Product number | | added unless removed (+USD 1.50) or placed by a "WayWayWay" marker | Remove (decision P1) |

## B. Surface finish

ENIG with 2U" gold (`../order_configuration.md` §3). HASL, the page
default, is "not good for fine pitch" at PCBWay itself; the 1U" ENIG
default is below the IPC-4552 range that PCBWay's own article quotes
(2-5 µ"). Price difference not published: compare on the page (G1).

## C. Assembly

| Topic | Finding | Handling |
|---|---|---|
| Parts | 65 part numbers, 108 SMD + 15 through-hole (4 of them mechanical) per board; finest pitch 0.5 mm (U9); no BGA/QFN | Turnkey; "Other Parameters" filled from `bom/assembly_counts.json` |
| Sourcing | PCBWay buys locally first, else from Digi-Key, Mouser, Farnell, Arrow, Avnet; imports 5-10 working days; no substitute without approval. Y1 and J2 listed only by LCSC; F1/F2 no stock found, box of 3000 | BOM with exact MPNs, Substitutes = No (only same-device packaging variants named in the notes), China-alternatives switch No; "ask me" on Y1, F1/F2, J2 |
| Placement data | PCBWay's help suggests one file per side; the owner asked for one file. mm, designators matching the BOM; its KiCad guide puts the origin at the board's lower-left corner; its KiCad plugin writes KiCad's rotation, bottom X not mirrored | One file `pcbway_centroid.csv` with a Layer column (top rows first); otherwise as PCBWay's plugin, with pin-1 positions so bottom-side polarity can be checked without a rotation convention |
| Edge clearance, rails, fiducials | SMD pads ≥ 5.8 mm from the long edges, ≥ 4.3 mm from the short ones; copper to 0.5 mm; no fiducials. PCBWay's rules ask for rails when copper is within 3.5 mm and for fiducials | Rails likely; PCBWay's call; asked in message 1; if it adds rails, they are removed before delivery |
| Through-hole parts | Bottom side carries 23 SMD parts | Through-hole by hand, not wave (PCBWay usually hand-solders prototypes) |
| R10, R30 | Standoff heights and lead forms from the design | BOM notes, notes PDF with drawings; checked on the sample photos and on receipt |
| J4-J7 | Mechanical, nuts, 0.6 N·m, no washers | Notes PDF; last step |
| C17, C18 | MSL 3, reflow only, dry at 40 °C only | "Pay attention" text |
| U2 (REF5025) | TI: solder in the last reflow pass | Bottom side first |
| Cleaning | PCBWay's process has a washing step; agent and ultrasonic use not published | Alcohol, no ultrasonic, before F1, F2, SW1, J1 and the jacks; else everything fitted, no cleaning by PCBWay, and the owner cleans; PCBWay does not ship parts loose (`../cleaning_and_setup/`) |
| Tests | Bare-board flying probe free; AOI; assembled-board flying probe optional (ODB++ .tgz) | Decision F1 |
| Quality standard | IPC-A-610 Class 2 | Accepted |

## D. What the owner still checks

`unresolved_issues.md` §1.
