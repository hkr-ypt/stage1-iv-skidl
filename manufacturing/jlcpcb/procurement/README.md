# Procurement, hand assembly and cleaning: stage1-iv

What you need after the JLCPCB order is configured
([`../order_configuration.md`](../order_configuration.md)): the parts JLCPCB
does not fit, how to fit them, and how to get the board clean enough for
precision analog measurements. Nothing here has been ordered or sent to
anyone.

## Start here

| You want to | Open |
|---|---|
| Buy the parts | [`parts_to_order.xlsx`](parts_to_order.xlsx): Shopping List (links, quantities, cost), Supplier Comparison, Quantity Planner (set the number of boards, 2 to 5), Installation Map, Ordering Checklist |
| See why each source was chosen, and what could not be verified | [`component_sourcing_report.md`](component_sourcing_report.md) |
| Fit the parts | [`manual_installation_guide.md`](manual_installation_guide.md) |
| Clean, dry and check the board | [`post_pcba_cleaning_sop.md`](post_pcba_cleaning_sop.md) |
| Decide the Board Cleaning option of the order | [`cleaning_method_assessment.md`](cleaning_method_assessment.md) |
| Write to JLCPCB | [`jlcpcb_support_messages.md`](jlcpcb_support_messages.md) |
| See what was checked, and how | [`procurement_validation.md`](procurement_validation.md) |

## The parts in one table

Twelve positions per board, seven different parts:

| Designators | Part | Order code | Recommended source |
|---|---|---|---|
| U6, U7 | Instrumentation amplifier, PDIP-8 | Texas Instruments **INA128P** | ti.com |
| F1, F2 | PTC resettable fuse 100 mA | Bel Fuse **0ZRM0010FF1E** | Mouser |
| R10 | 10.00 Ω 0.1 % 3 W wirewound | Vishay Dale **RS02B10R00BE12** | Mouser |
| R30 | 100 Ω 1 % 2 W, copper leads | Vishay **PR02000201000FA100**, bought as **PR02000201000FR500** (same resistor, reel code; check that Mouser sells it in pieces) | Mouser |
| J1 | 4-way screw terminal block | Phoenix Contact **1715747** | Sager |
| SW1 | 6 x 6 mm tactile switch | Omron (Aratas) **B3F-1000** | Sager |
| J4-J7 | 4 mm socket, M6 x 0.75, two nuts (drawn by the maker) | Hirschmann T&M **BU 10, 930147000** | RS Americas (authorization not established; Newark or TME as flagged-authorized alternatives) |

The jack was chosen from its manufacturer's drawing and fits the existing
footprint with no washers and no change to the board
(`component_sourcing_report.md` §3, `manual_installation_guide.md` §5). How
the jacks would also hold a front panel is not designed: no enclosure is
defined in the design.

## Files

| File | What it is | Made by |
|---|---|---|
| `parts_to_order.xlsx` | The workbook. Formulas for every quantity and cost; yellow cells are inputs | `scripts/build_workbook.py` |
| `parts_to_order.csv` | The shopping list with quantities and cost for 2, 3, 4 and 5 boards | the same |
| `supplier_comparison.csv` | Every source looked at, with stock, price breaks, minimum order, status of the data | the same |
| `component_sourcing_report.md` | The purchasing report | `scripts/write_sourcing_report.py` |
| `manual_installation_guide.md` (+ `.pdf`) | Part-by-part fitting instructions with figures | written by hand; figures by `scripts/make_figures.py`, `scripts/make_diagrams.py` |
| `post_pcba_cleaning_sop.md` (+ `.pdf`) | Receipt inspection, wash, drying, local cleaning, electrical checks | written by hand |
| `cleaning_method_assessment.md` | Dry ice, solvent or neither; the special-parts remark | written by hand |
| `jlcpcb_support_messages.md` | Messages to send to JLCPCB, ready to paste | `scripts/write_order_docs.py` from `scripts/order_texts.py` (edit the texts there) |
| `procurement_validation.md` | The sixteen checks and their results | `scripts/validate_procurement.py` |
| `images/` | Figures: placement views from the board file, lead-form and jack-stack drawings, wash zones | scripts |
| `sources/sources.md` | Every external source with URL, access time and what it was used for | written by hand |
| `scripts/procurement_data.py` | The data behind the workbook and the reports: items, offers, installation map, temperature limits | edited by hand |
| `scripts/order_texts.py` | The exact texts for JLCPCB's text boxes and support messages, with their limits | edited by hand; `scripts/write_order_docs.py` writes the support messages and `../upload/stage1_iv_assembly_notes.pdf` from it |
| `scripts/findchips.py`, `scripts/vishay_stock.py` | Re-read distributor stock and price | |

## Rebuilding

```bash
cd manufacturing/jlcpcb/procurement/scripts
python3 build_workbook.py            # workbook and CSVs (needs openpyxl)
#   then recalculate the workbook once, in Excel or LibreOffice, so that it stores values
python3 write_sourcing_report.py
python3 write_order_docs.py          # support messages and the assembly-notes PDF (needs reportlab)
python3 validate_procurement.py --live
python3 make_diagrams.py             # needs matplotlib
python3 make_figures.py --dump board_geometry.json   # with the Python that has KiCad 10's pcbnew module
python3 make_figures.py --plot board_geometry.json   # with a Python that has matplotlib (may be another one)
./make_pdfs.sh                       # printable PDFs of the guide and the SOP (pandoc, Node Playwright)
```

## Data status, in short

Stock and price were read on 2026-12-02. Every row of the workbook says
where its figures came from:

- **SUPPLIER PAGE**: read by a script from the supplier's own page (TI's
  part page and store service; LCSC; JLCPCB). Only the INA128P line of the
  shopping list is of this kind.
- **AGGREGATOR SNAPSHOT**: read from the FindChips aggregator, which shows
  the distributor's figures; the distributor's own page refused automated
  reads (J1, SW1, the jacks).
- **MAKER STOCK-CHECK FEED**: the stock figure comes from the component
  maker's own stock-check page (Vishay, Bel Fuse); the distributor's price
  and minimum order could not be read (R10, R30, F1/F2 at Mouser). F1/F2
  carry a labelled reference price; R10 and R30 have none and are left out
  of the totals. Their minimum orders are inferred and flagged.
- **NOT VERIFIED**: nothing could be read; the link is given for you to
  check.

Read the price, stock and minimum quantity on the supplier's page when you
put the part in the cart. That is the one step this package could not do
for you. For R30 it matters most: if Mouser sells PR02000201000FR500 only as
a 5000 reel, the fallback is a 1000-piece back-order of the exact code.

## Not covered

Hardware for mounting the jacks in a front panel. The enclosure is not
defined in the design (`../reports/unresolved_issues.md` 1.9).
