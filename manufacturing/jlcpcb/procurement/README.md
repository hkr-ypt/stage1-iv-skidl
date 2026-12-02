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
| R30 | 100 Ω 1 % 2 W, copper leads | Vishay **PR02000201000FA100**, bought as **PR02000201000FR500** (same resistor, reel code) | Mouser |
| J1 | 4-way screw terminal block | Phoenix Contact **1715747** | Sager |
| SW1 | 6 x 6 mm tactile switch | Omron (Aratas) **B3F-1000** | Sager |
| J4-J7 | 4 mm socket, M6 x 0.75, two nuts | Hirschmann T&M **BU 10, 930147000** | RS Americas |

The jack was chosen from its manufacturer's drawing and fits the existing
footprint with no washers and no change to the board
(`component_sourcing_report.md` §3, `manual_installation_guide.md` §5).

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
| `jlcpcb_support_messages.md` | Messages to send to JLCPCB, ready to paste | written by hand; texts checked by the validator |
| `procurement_validation.md` | The sixteen checks and their results | `scripts/validate_procurement.py` |
| `images/` | Figures: placement views from the board file, lead-form and jack-stack drawings, wash zones | scripts |
| `sources/sources.md` | Every external source with URL, access time and what it was used for | written by hand |
| `scripts/procurement_data.py` | The data behind the workbook and the reports: items, offers, installation map, temperature limits | edited by hand |
| `scripts/order_texts.py` | The exact texts for JLCPCB's text boxes, with their limits | edited by hand |
| `scripts/findchips.py`, `scripts/vishay_stock.py` | Re-read distributor stock and price | |

## Rebuilding

```bash
cd manufacturing/jlcpcb/procurement/scripts
python3 build_workbook.py            # workbook and CSVs (needs openpyxl)
#   then recalculate the workbook once, in Excel or LibreOffice, so that it stores values
python3 write_sourcing_report.py
python3 validate_procurement.py --live
python3 make_diagrams.py             # needs matplotlib
python3 make_figures.py --dump board_geometry.json   # with the Python that has KiCad 10's pcbnew module
python3 make_figures.py --plot board_geometry.json   # with a Python that has matplotlib (may be another one)
./make_pdfs.sh                       # printable PDFs of the guide and the SOP (pandoc, Node Playwright)
```

## Data status, in short

Stock and price were read on 2026-12-02. Three kinds of figure appear, and
the workbook labels every row:

- **Verified**: read by a script from the page named (TI's part page;
  distributor rows of the FindChips aggregator; LCSC pages).
- **Stock verified, price not**: Mouser, DigiKey and TTI refuse automated
  reads. Their stock comes from the component makers' own stock-check pages
  (Vishay, Bel Fuse); their prices could not be read. Two such rows carry a
  labelled reference price so that the total is not empty; one (R30) has no
  price at all.
- **Not verified**: nothing could be read; the link is given for you to
  check.

Read the price and stock on the supplier's page when you put the part in
the cart. That is the one step this package could not do for you.
