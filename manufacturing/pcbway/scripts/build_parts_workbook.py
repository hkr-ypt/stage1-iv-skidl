#!/usr/bin/env python3
"""Build the owner's parts workbook for the PCBWay order: parts/parts_to_order.xlsx (+ CSV).

    python3 build_parts_workbook.py
    then recalculate once (Excel, LibreOffice, or the xlsx skill's recalc.py) so the formulas store values.

With a Turnkey order PCBWay buys every part. The workbook is therefore:
  Order summary   the one input (boards to assemble, 1-5) and the totals derived from it
  BOM             every line PCBWay buys, with the quantity for the chosen number of boards (formula)
  You buy         what is left for the owner: nothing for the board itself; tools and supplies for the
                  receipt inspection and cleaning (PCBWay does not ship parts loose)
  Checklist       the ordering steps, to tick off
Quantities are formulas on the "Order summary" input. No prices: PCBWay quotes the components by e-mail
after reviewing the BOM, and its quote is the only price that counts.
"""
from __future__ import annotations

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import gen_pcbway_files as G  # noqa: E402
import order_texts as T  # noqa: E402
import pcbway_parts  # noqa: E402

OUT = os.path.join(ROOT, "parts", "parts_to_order.xlsx")
OUT_CSV = os.path.join(ROOT, "parts", "parts_to_order.csv")

SUPPLIES = [
    # (item, why, needed when, quantity)
    ("Isopropyl alcohol, 99 % or better (electronics or laboratory grade), in a wash bottle",
     "The only cleaner every relevant maker allows (Nichicon C7, Lite-On LED1, Vishay R30). Not 70 % rubbing alcohol",
     "Receipt: local cleaning if residue is found; variant N: cleaning of the analog section", "250-500 ml"),
    ("Lint-free swabs and wipes", "Local cleaning without leaving fibres", "Receipt", "1 pack each"),
    ("Soft ESD-safe brush (natural hair or dissipative bristles)", "Scrubbing without charging the board",
     "Receipt", "1"),
    ("Nitrile gloves; ESD mat and wrist strap", "INA128P CDM rating only 50 V; handle boards by the edges",
     "Always", "1 set"),
    ("Magnifier 5x-10x and a side light", "Inspection of flux residue, solder balls, polarity", "Receipt", "1"),
    ("Digital multimeter with ohms and diode test", "Unpowered checks before bring-up", "Receipt", "1"),
    ("Oven or warm-air cabinet that holds 60 C, with a thermometer", "Drying bake of the finished board (60 C max "
     "with J1 and SW1 fitted)", "Receipt", "1"),
    ("Two thin 8 mm open-end spanners, or one spanner and an 8 mm nut driver; torque tool reading 0.6 N.m if you "
     "have one", "Check, tighten or refit the jack nuts (Hirschmann: 0.6 N.m max; PCBWay may leave them finger-tight; "
     "variant N takes the jacks off for cleaning)", "Receipt; variant N", "1 set"),
    ("Temperature-controlled soldering iron, rosin-core (ROL0) solder wire", "Bring-up wire stubs; touch-up",
     "Bring-up", "1"),
]

CHECKLIST = [
    "Read order_configuration.md section 0 (summary) and decide Q1 (boards to assemble, 1-5)",
    "Send message 1 of pcbway_support_messages.md (before paying) and keep the answer",
    "Quote page: PCB fields as order_configuration.md sections 2-5, size typed as 107.25 x 62.25 mm",
    f"Quote page: PCB 'Other special request' pasted ({len(T.PCB_REQUEST)} / 600 characters)",
    f"Quote page: assembly fields as sections 8-11; 'Pay attention' ({len(T.SENSITIVE)} / 500) and 'Detailed "
    f"information of assembly' ({len(T.ASSEMBLY_DETAIL)} / 600) pasted",
    "Pricing and build time panel as section 12a; Calculate; Save to Cart",
    "Upload page: pcbway_bom.xlsx, pcbway_centroid.csv and the assembly-notes PDF (section 13)",
    "Check PCBWay's e-mailed component quotation line by line against the BOM: part numbers, no substitutes, "
    "bought quantities (no full reels or minimum-buy lots without asking)",
    "Answer the component quotation: message 6 of pcbway_support_messages.md with "
    "quote_reply/T-2Y4W1214178A-1units-pcbway_bom-customer-reply.xls and the notes PDF revision 2 "
    "(quote_reply/README.md); check PCBWay's updated prices and suppliers before paying",
    "Answer every engineering question by e-mail (order_configuration.md section 13)",
    "Check PCBWay's sample photos (both sides) against the checklist in section 14 before confirming",
    "On arrival: cleaning_and_setup/receipt_cleaning_and_setup.md",
]


def write(path):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation

    thin = Side(style="thin", color="999999")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    hfont = Font(name="Arial", bold=True, size=10, color="FFFFFF")
    hfill = PatternFill("solid", fgColor="1F4E78")
    f9 = Font(name="Arial", size=9)
    f10 = Font(name="Arial", size=10)
    bold = Font(name="Arial", size=10, bold=True)
    inp = PatternFill("solid", fgColor="FFFF00")
    blue = Font(name="Arial", size=11, bold=True, color="0000FF")
    wrap = Alignment(wrap_text=True, vertical="top")

    def header(ws, row, names, widths):
        for i, (n, w) in enumerate(zip(names, widths), 1):
            c = ws.cell(row, i, n)
            c.font, c.fill, c.border = hfont, hfill, border
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
            ws.column_dimensions[get_column_letter(i)].width = w

    board = pcbway_parts.kicad_board.load(pcbway_parts.BOARD)
    cnt = G.counts(board)
    lines = pcbway_parts.lines()

    wb = Workbook()
    # ---- Order summary --------------------------------------------------------------------------
    s = wb.active
    s.title = "Order summary"
    s.column_dimensions["A"].width = 46
    s.column_dimensions["B"].width = 14
    s.column_dimensions["C"].width = 90
    s["A1"] = "stage1-iv: PCBWay order, parts"
    s["A1"].font = Font(name="Arial", size=14, bold=True)
    s["A2"] = "Yellow cell = the one input. Everything else is calculated. PCBWay buys every part (Turnkey)."
    s["A2"].font = f9
    rows = [
        ("Boards to assemble (decision Q1: 1 to 5)", 1, "INPUT. Set to 1, the quantity of PCBWay's component "
         "quotation T-2Y4W1214178A of 2026-12-14. PCBWay assembles this many of the 5 PCBs; the rest arrive bare. "
         "Type the same number in the quote page's assembly Quantity."),
        ("PCBs ordered", 5, "Fixed: PCBWay's minimum PCB quantity; must be at least the number assembled"),
        ("Part numbers (unique parts) per board", cnt["unique_parts"], "Quote page, Other Parameters: Number of Unique "
         "Parts"),
        ("SMD parts per board", cnt["smd_parts"], "Other Parameters: Number of SMD Parts"),
        ("BGA/QFP parts per board (ICs over 16 pins)", cnt["bga_qfp_parts"], "U8 (SSOP-28), U9 (LQFP-64)"),
        ("Through-hole parts per board", cnt["through_hole_parts"], "Other Parameters: Number of Through-Hole Parts "
         "(J4-J7 are mechanical, included)"),
        ("Parts per board", "=B6+B8", "100 top, 23 bottom; R14 is not fitted"),
        ("Parts for the whole order", "=B9*B3", "Sum of column E of the BOM sheet must equal this"),
        ("Check: sum of the BOM sheet", f"=SUM(BOM!E2:E{len(lines) + 1})", "Must equal B10"),
        ("PCBWay $29 assembly offer: total parts within its 600-part limit?",
         '=IF(B10<=600,"Within 600 (other conditions apply)","No: over 600 parts")',
         "Offer conditions (PCBWay blog): all parts from PCBWay, max 200 parts per board, max 600 per order, max 100 "
         "part types, through-hole joint limit. Not counted on in this package."),
    ]
    for i, (a, b, c) in enumerate(rows, 3):
        s.cell(i, 1, a).font = f10
        s.cell(i, 2, b).font = f10
        s.cell(i, 3, c).font = f9
        for col in (1, 2, 3):
            s.cell(i, col).border = border
            s.cell(i, col).alignment = wrap
    s["B3"].fill = inp
    s["B3"].font = blue
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=False,
                        showErrorMessage=True, errorTitle="1 to 5", error="Assemble 1 to 5 of the 5 PCBs.")
    s.add_data_validation(dv)
    dv.add("B3")
    s["A15"] = "Prices: not in this workbook. PCBWay e-mails a component quotation after reviewing the BOM (1-2 " \
               "working days); its parts prices include procurement, shipping and spare parts for loss."
    s["A15"].font = f9
    s.merge_cells("A15:C15")
    s["A15"].alignment = wrap
    s.row_dimensions[15].height = 30

    # ---- BOM --------------------------------------------------------------------------------
    b = wb.create_sheet("BOM")
    names = ["Item", "Designators", "Type", "Qty per board", "Qty for the order", "Manufacturer", "Mfg Part #",
             "Description", "Package", "Substitutes", "Notes", "Reference supplier", "Link"]
    header(b, 1, names, [5, 30, 9, 8, 9, 22, 22, 36, 20, 10, 60, 22, 36])
    for i, ln in enumerate(lines, 2):
        qty = 0 if ln["type"] == "DNS" else len(ln["refs"])
        vals = [i - 1, ",".join(ln["refs"]), ln["type"], qty, f"=D{i}*'Order summary'!$B$3", ln["mfr"], ln["mpn"],
                ln["desc"], ln["package"], "-" if ln["type"] == "DNS" else "No", ln["notes"], ln["ref_supplier"],
                ln["ref_url"]]
        for j, v in enumerate(vals, 1):
            c = b.cell(i, j, v)
            c.font, c.border, c.alignment = f9, border, wrap
        if ln["ref_url"]:
            b.cell(i, 13).hyperlink = ln["ref_url"]
            b.cell(i, 13).font = Font(name="Arial", size=9, color="0563C1", underline="single")
        if ln["type"] == "DNS":
            for j in range(1, 14):
                b.cell(i, j).font = Font(name="Arial", size=9, strike=True)
    last = len(lines) + 1
    t = last + 1
    b.cell(t, 3, "Total").font = bold
    b.cell(t, 4, f"=SUM(D2:D{last})").font = bold
    b.cell(t, 5, f"=SUM(E2:E{last})").font = bold
    b.freeze_panes = "C2"
    b.auto_filter.ref = f"A1:M{last}"

    # ---- You buy ------------------------------------------------------------------------------
    y = wb.create_sheet("You buy")
    y.column_dimensions["A"].width = 60
    y["A1"] = "What is left for you to buy"
    y["A1"].font = Font(name="Arial", size=13, bold=True)
    y["A2"] = ("For the board itself: nothing. PCBWay buys all 65 part numbers (Turnkey) and fits all 123 parts; it "
               "does not ship parts loose and does not return unused parts (sales reply, 2026-12-14). If it cannot "
               "clean and then hand-solder as asked, it fits everything without cleaning (variant N of the receipt "
               "procedure) and you clean. Not designed and not part of this order: hardware to mount the jacks in a "
               "front panel.")
    y["A2"].alignment = wrap
    y["A2"].font = f10
    y.merge_cells("A2:D2")
    y.row_dimensions[2].height = 60
    header(y, 4, ["Tool or supply", "Why", "Needed for", "Quantity"], [60, 60, 30, 12])
    for i, row in enumerate(SUPPLIES, 5):
        for j, v in enumerate(row, 1):
            c = y.cell(i, j, v)
            c.font, c.border, c.alignment = f9, border, wrap
    n = 5 + len(SUPPLIES) + 1
    y.cell(n, 1, "No spares come back: PCBWay buys only the quantity it assembles. Nothing else needs buying.")
    y.cell(n, 1).font = f9
    y.cell(n, 1).alignment = wrap
    y.merge_cells(start_row=n, start_column=1, end_row=n, end_column=4)
    y.row_dimensions[n].height = 28

    # ---- Checklist -----------------------------------------------------------------------------
    k = wb.create_sheet("Checklist")
    header(k, 1, ["#", "Step", "Done (Yes/No)"], [4, 100, 14])
    dv2 = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True)
    k.add_data_validation(dv2)
    for i, step in enumerate(CHECKLIST, 2):
        k.cell(i, 1, i - 1).font = f9
        k.cell(i, 2, step).font = f9
        k.cell(i, 3).fill = inp
        dv2.add(f"C{i}")
        for j in (1, 2, 3):
            k.cell(i, j).border = border
            k.cell(i, j).alignment = wrap

    import datetime
    wb.properties.creator = "stage1-iv manufacturing scripts"
    wb.properties.created = datetime.datetime(2026, 12, 11)
    wb.properties.modified = datetime.datetime(2026, 12, 11)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    wb.save(path)


def write_csv(path):
    lines = pcbway_parts.lines()
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["Designators", "Type", "Qty per board", "Qty for 2 boards", "Qty for 3", "Qty for 4", "Qty for 5",
                "Manufacturer", "Mfg Part #", "Description", "Package", "Substitutes", "Reference supplier", "Link"])
    for ln in lines:
        q = 0 if ln["type"] == "DNS" else len(ln["refs"])
        w.writerow([",".join(ln["refs"]), ln["type"], q, 2 * q, 3 * q, 4 * q, 5 * q, ln["mfr"], ln["mpn"], ln["desc"],
                    ln["package"], "-" if ln["type"] == "DNS" else "No", ln["ref_supplier"], ln["ref_url"]])
    open(path, "w", encoding="utf-8", newline="").write(buf.getvalue())


if __name__ == "__main__":
    write(OUT)
    write_csv(OUT_CSV)
    print("wrote parts/parts_to_order.xlsx and parts/parts_to_order.csv (recalculate the xlsx once)")
