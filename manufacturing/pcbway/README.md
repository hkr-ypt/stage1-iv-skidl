# PCBWay package: stage1-iv PCB + Turnkey assembly

Everything needed to order the stage1-iv board from **PCBWay** as 5 PCBs
with **Turnkey** assembly of 1 to 5 of them (PCBWay's component quotation of
2026-12-14 is for 1), built from the board of record
(`stage1_iv.kicad_pcb`, unchanged) and the parts approved for the JLCPCB
order (`../jlcpcb/`), including the three approved substitutions. Nothing
has been ordered or paid. The BOM was uploaded and PCBWay quoted it on
2026-12-14; the reply (message 6) is not sent by this package.

**PCBWay buys and fits all 123 parts**, including the twelve positions
JLCPCB could not or would not fit (U6, U7, F1, F2, R10, R30, SW1, J1, J4-J7).
R14 stays empty by design.

## Start here

| You want to | Open |
|---|---|
| Fill in PCBWay's quote page, field by field | [`order_configuration.md`](order_configuration.md) |
| Upload | [`upload/`](upload/): `pcbway_bom.xlsx`, `pcbway_centroid.csv` (one file, both sides), `stage1_iv_pcbway_assembly_notes.pdf`, `stage1_iv_gerbers.zip` (already uploaded), `stage1_iv_odb.tgz` (only for Flying Probe Testing). All together: `stage1_iv_pcbway_upload.zip` |
| See the parts and quantities | [`parts/parts_to_order.xlsx`](parts/parts_to_order.xlsx) (set the number of boards; PCBWay buys everything, so the "You buy" sheet lists only tools and supplies) |
| Write to PCBWay | [`pcbway_support_messages.md`](pcbway_support_messages.md) |
| Answer PCBWay's component quotation T-2Y4W1214178A | [`quote_reply/README.md`](quote_reply/README.md) and message 6 of `pcbway_support_messages.md` |
| Receive, clean and prepare the boards | [`cleaning_and_setup/receipt_cleaning_and_setup.md`](cleaning_and_setup/receipt_cleaning_and_setup.md) |
| Why the cleaning is arranged as it is | [`cleaning_and_setup/cleaning_method_assessment.md`](cleaning_and_setup/cleaning_method_assessment.md) |
| Board against PCBWay's limits; open points | [`reports/manufacturing_readiness.md`](reports/manufacturing_readiness.md), [`reports/unresolved_issues.md`](reports/unresolved_issues.md) |
| What was checked by script | [`reports/pcbway_file_checks.md`](reports/pcbway_file_checks.md) |
| Every PCBWay page used | [`sources.md`](sources.md) |

## Files

| Path | What it is | Made by |
|---|---|---|
| `upload/pcbway_bom.xlsx`, `bom/pcbway_bom.csv` | BOM in PCBWay's template (Item #, *Designator, *Qty, Manufacturer, *Mfg Part #, Description / Value, *Package/Footprint, Type, Your Instructions / Notes) plus Substitutes (No) and a reference supplier with link. 65 part numbers + R14 as DNS | `scripts/gen_pcbway_files.py` from `scripts/pcbway_parts.py` and the JLCPCB sourcing table |
| `upload/pcbway_centroid.csv` (= `centroid/pcbway_centroid.csv`) | Placement of all 123 fitted parts in one file (top rows first, then bottom; Layer column), in the column layout of PCBWay's sample: mm, origin at the board's lower-left corner, Y up, both sides viewed from the top, KiCad rotation, pin-1 position | the same |
| `bom/assembly_counts.json` | The numbers for the quote page's "Other Parameters" | the same |
| `upload/stage1_iv_pcbway_assembly_notes.pdf` | Instructions for PCBWay's engineers: order of work, parts that need care, R10/R30 and jack drawings, assembly drawings top and bottom | `scripts/write_pcbway_docs.py` from `scripts/order_texts.py` |
| `upload/stage1_iv_gerbers.zip` | Gerbers and drill files: the JLCPCB package's file, byte-identical | `../jlcpcb/scripts/export_fab.sh` |
| `upload/stage1_iv_odb.tgz` | ODB++ for the optional assembled-board flying-probe test | `scripts/export_pcbway.sh` (KiCad 10) |
| `upload/stage1_iv_ipc356.ipc` | IPC-D-356 netlist (PCBWay derives its bare-board test from the Gerbers; this is a spare reference, not uploaded) | the same |
| `assembly_drawings/` | KiCad fabrication-layer drawings, top and bottom (bottom mirrored), pad numbers shown, R14 crossed out | the same |
| `centroid/kicad_pos_reference.csv` | KiCad's own position file, used only to cross-check the centroid | the same |
| `pcbway_support_messages.md` | Messages to PCBWay, ready to paste | `scripts/write_pcbway_docs.py` |
| `parts/parts_to_order.xlsx`, `.csv` | Parts per board and per order (formulas), tools and supplies, checklist | `scripts/build_parts_workbook.py` |
| `scripts/order_texts.py` | Every text for PCBWay's boxes and messages, with its limit | edited by hand |
| `scripts/make_overview.py` | `images/overview_pcbway.png`: the through-hole groups for the notes PDF | |
| `quote_reply/` | PCBWay's quotation as received, the reply file (Customer Reply column), the review and the research record | `scripts/make_quote_reply.py` (needs LibreOffice and xlrd) from `order_texts.QUOTE_REPLIES` |
| `scripts/check_pcbway.py` | Checks 0-17 of the upload set and the reply file against the board and the texts | |

## Rebuilding

```bash
manufacturing/pcbway/scripts/build_all.sh
```

Needs KiCad 10 (kicad-cli and the pcbnew Python module) for the ODB++,
netlist and drawings; `SKIP_FAB=1` skips that part. Python needs openpyxl,
reportlab and pypdf. Open `parts/parts_to_order.xlsx` once in Excel or
LibreOffice and save it, or pass `RECALC=<recalculation script>`, so that
its formulas store values. `python3 scripts/check_pcbway.py` re-runs the
checks alone. `python3 scripts/make_quote_reply.py` rewrites the quotation
reply file (LibreOffice needed; `--check` only compares).

## What is different from the JLCPCB package

`order_configuration.md` §15 has the full table. In short: PCBWay fits the
twelve positions you would have fitted; the BOM is by manufacturer part
number in PCBWay's template; the placement file is one file for both
sides, measured from the board corner; the cleaning is done by PCBWay with
alcohol before the non-washable parts go on (or, if it cannot, it fits
everything without cleaning and you clean; PCBWay does not ship parts loose);
the U6/U7 hole leakage check on receipt is no longer possible and is
replaced by inspection and the bring-up gain checks.
