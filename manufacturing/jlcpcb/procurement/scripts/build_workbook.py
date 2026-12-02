#!/usr/bin/env python3
"""Build the procurement workbook and its CSV exports from procurement_data.py.

    python3 build_workbook.py            # writes ../parts_to_order.xlsx, .csv, supplier_comparison.csv
    python3 build_workbook.py --check    # recompute the quantities in Python and compare with the
                                         # values Excel/LibreOffice calculated in the saved workbook

Needs openpyxl. The workbook holds formulas (quantities, price-break look-ups,
totals); to store their calculated values in the file as well, recalculate it
once with LibreOffice or open and save it in Excel.

Sheets (the names and columns are the ones the owner asked for):
  Shopping List        one row per purchase item, at the recommended supplier
  Supplier Comparison  every offer looked at, with its price breaks
  Quantity Planner     the input cells (boards to complete, spares yes/no) and
                       the 2 / 3 / 4 / 5-board scenarios
  Installation Map     one row per hand-fitted position
  Ordering Checklist   ordered / received / inspected / installed, as Yes/No lists
  Notes                legend, data-status labels, check time
"""
from __future__ import annotations

import csv
import math
import os
import sys

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import procurement_data as D  # noqa: E402

FONT = "Arial"
F_BASE = Font(name=FONT, size=10)
F_BOLD = Font(name=FONT, size=10, bold=True)
F_HEAD = Font(name=FONT, size=10, bold=True, color="FFFFFF")
F_TITLE = Font(name=FONT, size=12, bold=True)
F_INPUT = Font(name=FONT, size=11, bold=True, color="0000FF")
F_LINK = Font(name=FONT, size=10, color="0563C1", underline="single")
F_WARN = Font(name=FONT, size=10, bold=True, color="C00000")
FILL_HEAD = PatternFill("solid", fgColor="305496")
FILL_INPUT = PatternFill("solid", fgColor="FFFF00")
FILL_WARN = PatternFill("solid", fgColor="FCE4D6")
FILL_OK = PatternFill("solid", fgColor="E2EFDA")
FILL_NOTE = PatternFill("solid", fgColor="F2F2F2")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="top", wrap_text=True)
USD = '"$"#,##0.00'
USD4 = '"$"#,##0.00##'
QTY = "#,##0"

SCENARIOS = (2, 3, 4, 5)
MAX_BREAKS = 5
SC = "'Supplier Comparison'"
QP = "'Quantity Planner'"
SL = "'Shopping List'"

# ---------------------------------------------------------------------------
# quantity logic, in Python (mirrors the workbook formulas; used for the CSVs
# and for --check)


def offers_of(item_key):
    return [o for o in D.OFFERS if o["item"] == item_key]


def recommended(item):
    for o in D.OFFERS:
        if o["id"] == item["buy_from"]:
            return o
    raise SystemExit(f'{item["key"]}: buy_from {item["buy_from"]!r} is not an offer id')


def breaks(offer):
    """Price breaks to calculate with: read by a script, or else a labelled reference figure."""
    return offer.get("price_breaks") or offer.get("ref_price_breaks") or []


def basis(offer):
    if offer.get("price_breaks"):
        return "Verified"
    if offer.get("ref_price_breaks"):
        return "REFERENCE, NOT VERIFIED"
    return "NO PRICE READ"


def qty_to_buy(item, offer, boards, spares_on=True):
    need = item["per_board"] * boards + (item["spares"] if spares_on else 0)
    if need == 0:
        return 0
    mult = offer.get("multiple") or 1
    return max(offer.get("moq") or 1, int(math.ceil(need / mult) * mult))


def unit_price(offer, qty):
    price = None
    for q, p in breaks(offer):
        if qty >= q:
            price = p
    if price is None and breaks(offer):
        price = breaks(offer)[0][1]
    return price


def cost(item, offer, boards, spares_on=True):
    q = qty_to_buy(item, offer, boards, spares_on)
    p = unit_price(offer, q)
    return None if p is None else q * p


# ---------------------------------------------------------------------------
# sheet helpers


def header(ws, row, names, widths):
    for c, (name, w) in enumerate(zip(names, widths), 1):
        cell = ws.cell(row=row, column=c, value=name)
        cell.font, cell.fill, cell.alignment, cell.border = F_HEAD, FILL_HEAD, CENTER, BORDER
        ws.column_dimensions[L(c)].width = w
    ws.row_dimensions[row].height = 42


def put(ws, row, col, value, fmt=None, font=None, align=None, fill=None):
    cell = ws.cell(row=row, column=col, value=value)
    cell.font = font or F_BASE
    cell.alignment = align or WRAP
    cell.border = BORDER
    if fmt:
        cell.number_format = fmt
    if fill:
        cell.fill = fill
    return cell


def link(ws, row, col, url, text=None):
    if not url:
        return put(ws, row, col, "")
    cell = put(ws, row, col, text or url, font=F_LINK)
    cell.hyperlink = url
    return cell


def finish_table(ws, head_row, last_row, ncols, freeze_col=1):
    ws.auto_filter.ref = f"A{head_row}:{L(ncols)}{last_row}"
    ws.freeze_panes = ws.cell(row=head_row + 1, column=freeze_col + 1)
    ws.sheet_view.zoomScale = 90


# ---------------------------------------------------------------------------


def build():
    wb = Workbook()
    items = D.ITEMS
    offer_row = {}

    # ----- Supplier Comparison (built first: the other sheets point into it)
    sc = wb.active
    sc.title = "Supplier Comparison"
    sc_cols = ["Item (designators)", "Component", "Supplier", "Recommendation", "Exact MPN (as the supplier lists it)",
               "Authorized source?", "Stock", "Unit price (USD, at the minimum order)", "Pack size", "Minimum order quantity",
               "Order multiple", "Shipping restrictions (to California, USA)", "Direct link", "Advantages / disadvantages",
               "Data status", "Checked (UTC)", "Price basis"]
    for i in range(1, MAX_BREAKS + 1):
        sc_cols += [f"Break {i} qty", f"Break {i} price (USD)"]
    sc_w = [16, 26, 22, 17, 24, 24, 16, 14, 16, 11, 9, 34, 30, 48, 30, 17, 16] + [9, 11] * MAX_BREAKS
    header(sc, 1, sc_cols, sc_w)
    BRK0 = 18  # first "Break 1 qty" column
    r = 2
    for it in items:
        for o in offers_of(it["key"]):
            offer_row[o["id"]] = r
            put(sc, r, 1, it["refs"])
            put(sc, r, 2, it["desc"])
            put(sc, r, 3, o["supplier"], font=F_BOLD)
            rec = o["role"]
            put(sc, r, 4, rec, font=F_BOLD if rec.startswith("RECOMMENDED") else F_BASE,
                fill=FILL_OK if rec.startswith("RECOMMENDED") else None)
            put(sc, r, 5, o["mpn_listed"])
            put(sc, r, 6, o["authorized"])
            stock = o.get("stock")
            put(sc, r, 7, stock if stock is not None else o.get("stock_text", "NOT VERIFIED"), fmt=QTY,
                font=F_WARN if stock in (None, 0) else F_BASE)
            if breaks(o):
                put(sc, r, 8, f"={L(BRK0 + 1)}{r}", fmt=USD4)
            else:
                put(sc, r, 8, o.get("price_text", "NOT VERIFIED"), font=F_WARN)
            put(sc, r, 9, o.get("pack", ""))
            put(sc, r, 10, o.get("moq") or 1, fmt=QTY)
            put(sc, r, 11, o.get("multiple") or 1, fmt=QTY)
            put(sc, r, 12, o.get("shipping", ""))
            link(sc, r, 13, o["url"])
            put(sc, r, 14, o.get("pros_cons", ""))
            ds = o["data_status"]
            put(sc, r, 15, ds, font=F_WARN if ds.upper().startswith("NOT") else F_BASE)
            put(sc, r, 16, o.get("checked", D.META["checked_utc"]))
            b = basis(o)
            put(sc, r, 17, b, font=F_BASE if b == "Verified" else F_WARN)
            blue = Font(name=FONT, size=10, color="0000FF")
            for i, (q, p) in enumerate(breaks(o)[:MAX_BREAKS]):
                put(sc, r, BRK0 + 2 * i, q, fmt=QTY, font=blue)
                put(sc, r, BRK0 + 2 * i + 1, p, fmt=USD4, font=blue)
            for c in range(BRK0 + 2 * len(breaks(o)[:MAX_BREAKS]), BRK0 + 2 * MAX_BREAKS):
                put(sc, r, c, "", font=blue, fmt=USD4 if (c - BRK0) % 2 else QTY)
            r += 1
    sc_last = r - 1
    finish_table(sc, 1, sc_last, len(sc_cols), freeze_col=3)

    def price_formula(offer, qty_ref):
        """Unit price at the quantity in qty_ref, from the offer's price-break cells on the Supplier Comparison sheet.

        Every break cell is tested for a number, so a price typed into an empty cell later is picked up.
        Nested IFs from the highest break down: plain functions that Excel and LibreOffice both evaluate."""
        row = offer_row[offer["id"]]
        q = lambda i: f"{SC}!${L(BRK0 + 2 * i)}${row}"        # noqa: E731
        p = lambda i: f"{SC}!${L(BRK0 + 2 * i + 1)}${row}"    # noqa: E731
        expr = f'IF(ISNUMBER({p(0)}),{p(0)},"")'
        for i in range(1, MAX_BREAKS):
            expr = f"IF(AND(ISNUMBER({q(i)}),ISNUMBER({p(i)}),{qty_ref}>={q(i)}),{p(i)},{expr})"
        return "=" + expr

    # ----- Quantity Planner
    qp = wb.create_sheet("Quantity Planner")
    put(qp, 1, 1, "Quantity planner: hand-fitted parts for the stage1-iv boards", font=F_TITLE).border = Border()
    put(qp, 2, 1, "Number of fully populated boards to complete (2 to 5)", font=F_BOLD)
    c = put(qp, 2, 2, D.META["default_boards"], fmt=QTY, font=F_INPUT, fill=FILL_INPUT, align=CENTER)
    put(qp, 2, 3, "INPUT. Set this to the PCBA quantity you order from JLCPCB (2, 3, 4 or 5). It is not the PCB quantity, "
                  "which stays 5: boards that JLCPCB does not assemble arrive bare and need the complete kit, not only these parts.",
        fill=FILL_NOTE)
    put(qp, 3, 1, "Include the recommended spares? (Yes / No)", font=F_BOLD)
    put(qp, 3, 2, "Yes", font=F_INPUT, fill=FILL_INPUT, align=CENTER)
    put(qp, 3, 3, "INPUT. Yes adds the 'Recommended spare quantity' of each row to what is bought; No buys the exact need "
                  "(still rounded up to the supplier's minimum order).", fill=FILL_NOTE)
    put(qp, 4, 1, "Prices and stock checked", font=F_BOLD)
    put(qp, 4, 2, D.META["checked_utc"], align=CENTER)
    put(qp, 4, 3, D.META["checked_note"], fill=FILL_NOTE)
    dv = DataValidation(type="list", formula1='"2,3,4,5"', allow_blank=False, showErrorMessage=True,
                        errorTitle="Boards", error="Choose 2, 3, 4 or 5 (the PCBA quantity JLCPCB offers for this order).")
    qp.add_data_validation(dv)
    dv.add("B2")
    dv2 = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False, showErrorMessage=True)
    qp.add_data_validation(dv2)
    dv2.add("B3")
    qp_cols = ["Designators", "Component", "Exact MPN", "Supplier (recommended)", "Required quantity per board",
               "Recommended spare quantity", "Minimum order quantity", "Order multiple"]
    for n in SCENARIOS:
        qp_cols += [f"{n} boards: required", f"{n} boards: to purchase", f"{n} boards: cost (USD)"]
    qp_cols += ["Selected: required", "Selected: spares added", "Selected: to purchase", "Selected: unit price (USD)",
                "Selected: cost (USD)", "Flag"]
    qp_w = [14, 30, 22, 22, 10, 11, 10, 9] + [10, 10, 12] * len(SCENARIOS) + [10, 10, 10, 12, 12, 30]
    QH = 6
    header(qp, QH, qp_cols, qp_w)
    qp_row = {}
    r = QH + 1
    for it in items:
        o = recommended(it)
        orow = offer_row[o["id"]]
        qp_row[it["key"]] = r
        put(qp, r, 1, it["refs"], font=F_BOLD)
        put(qp, r, 2, it["desc"])
        put(qp, r, 3, it["mpn"])
        put(qp, r, 4, o["supplier"])
        put(qp, r, 5, it["per_board"], fmt=QTY, font=Font(name=FONT, size=10, color="0000FF"))
        put(qp, r, 6, it["spares"], fmt=QTY, font=Font(name=FONT, size=10, color="0000FF"))
        put(qp, r, 7, f"={SC}!$J${orow}", fmt=QTY)
        put(qp, r, 8, f"={SC}!$K${orow}", fmt=QTY)
        col = 9
        for n in SCENARIOS:
            req, buy, cst = L(col), L(col + 1), L(col + 2)
            put(qp, r, col, f"=$E{r}*{n}", fmt=QTY)
            put(qp, r, col + 1,
                f'=IF({req}{r}+IF($B$3="Yes",$F{r},0)=0,0,MAX($G{r},CEILING({req}{r}+IF($B$3="Yes",$F{r},0),$H{r})))', fmt=QTY)
            pf = price_formula(o, f"{buy}{r}")[1:]
            put(qp, r, col + 2, f'=IF(ISNUMBER({pf}),{buy}{r}*({pf}),"")', fmt=USD)
            col += 3
        s_req, s_sp, s_buy, s_price, s_cost, s_flag = (L(col + i) for i in range(6))
        put(qp, r, col, f"=$E{r}*$B$2", fmt=QTY)
        put(qp, r, col + 1, f'=IF($B$3="Yes",$F{r},0)', fmt=QTY)
        put(qp, r, col + 2, f"=IF({s_req}{r}+{s_sp}{r}=0,0,MAX($G{r},CEILING({s_req}{r}+{s_sp}{r},$H{r})))", fmt=QTY, font=F_BOLD)
        put(qp, r, col + 3, price_formula(o, f"{s_buy}{r}"), fmt=USD4)
        put(qp, r, col + 4, f'=IF(ISNUMBER({s_price}{r}),{s_buy}{r}*{s_price}{r},"")', fmt=USD, font=F_BOLD)
        put(qp, r, col + 5,
            f'=IF({s_buy}{r}>=3*({s_req}{r}+{s_sp}{r}),"MINIMUM ORDER FAR ABOVE NEED: "&{s_buy}{r}&" bought, "'
            f'&({s_req}{r}+{s_sp}{r})&" needed","")', font=F_WARN)
        r += 1
    qp_last = r - 1
    SEL = 9 + 3 * len(SCENARIOS)   # first "Selected" column
    tot = qp_last + 2
    put(qp, tot, 1, "TOTAL (rows that have a price; see the Shopping List for the verified / reference split)", font=F_BOLD)
    col = 9
    for n in SCENARIOS:
        put(qp, tot, col + 2, f"=SUM({L(col + 2)}{QH + 1}:{L(col + 2)}{qp_last})", fmt=USD, font=F_BOLD)
        col += 3
    put(qp, tot, SEL + 4, f"=SUM({L(SEL + 4)}{QH + 1}:{L(SEL + 4)}{qp_last})", fmt=USD, font=F_BOLD)
    put(qp, tot + 1, 1, "Rows without any price (not in the total)", font=F_BOLD)
    put(qp, tot + 1, SEL + 4, f'=COUNTIF({L(SEL + 4)}{QH + 1}:{L(SEL + 4)}{qp_last},"")', fmt=QTY, font=F_WARN)
    put(qp, tot + 2, 1, "Hand-fitted positions covered (12 per board)", font=F_BOLD)
    npos = [it for it in items if it.get("position_count", True)]
    put(qp, tot + 2, SEL, "=" + "+".join(f"{L(SEL)}{qp_row[it['key']]}" for it in npos), fmt=QTY)
    put(qp, tot + 2, SEL + 1, f"=12*$B$2", fmt=QTY)
    put(qp, tot + 2, SEL + 2, f'=IF({L(SEL)}{tot + 2}={L(SEL + 1)}{tot + 2},"OK: equals 12 x boards","MISMATCH")', font=F_BOLD)
    rr = tot + 4
    put(qp, rr, 1, "What the numbers mean", font=F_BOLD)
    for k, text in enumerate(D.PLANNER_NOTES):
        put(qp, rr + 1 + k, 1, text[0], font=F_BOLD)
        put(qp, rr + 1 + k, 2, text[1])
        qp.row_dimensions[rr + 1 + k].height = 45
    qp.freeze_panes = qp.cell(row=QH + 1, column=4)
    qp.auto_filter.ref = f"A{QH}:{L(len(qp_cols))}{qp_last}"
    qp.column_dimensions["C"].width = 60
    qp.column_dimensions["B"].width = 34
    qp.row_dimensions[2].height = 45
    qp.row_dimensions[3].height = 32
    qp.row_dimensions[4].height = 45
    qp.sheet_view.zoomScale = 90

    # ----- Shopping List
    sl = wb.create_sheet("Shopping List", 0)
    sl_cols = ["Designators", "Component description", "Exact manufacturer", "Exact MPN", "Package/footprint",
               "Required quantity per board", "Number of boards selected", "Total required quantity",
               "Recommended spare quantity", "Quantity to purchase", "Supplier", "Direct purchase URL", "Unit price (USD)",
               "Pack price (USD, minimum order)", "Minimum order quantity", "Total estimated cost (USD)", "Stock availability",
               "Datasheet URL", "Mechanical drawing URL", "Notes", "Price basis", "Data status",
               "Checked (UTC)", "Flag"]
    sl_w = [14, 30, 18, 22, 22, 10, 10, 10, 11, 10, 22, 34, 11, 13, 10, 13, 22, 34, 34, 60, 16, 30, 17, 30]
    header(sl, 1, sl_cols, sl_w)
    sl_row = {}
    r = 2
    for it in items:
        o = recommended(it)
        orow = offer_row[o["id"]]
        q = qp_row[it["key"]]
        sl_row[it["key"]] = r
        hard = it.get("status", "").upper().startswith(("DIFFICULT", "UNAVAILABLE", "BLOCK"))
        put(sl, r, 1, it["refs"], font=F_BOLD)
        put(sl, r, 2, it["desc"])
        put(sl, r, 3, it["mfr"])
        put(sl, r, 4, it["mpn"], font=F_BOLD)
        put(sl, r, 5, it["package"])
        put(sl, r, 6, f"={QP}!$E${q}", fmt=QTY)
        put(sl, r, 7, f"={QP}!$B$2", fmt=QTY)
        put(sl, r, 8, f"=F{r}*G{r}", fmt=QTY)
        put(sl, r, 9, f"={QP}!${L(SEL + 1)}${q}", fmt=QTY)
        put(sl, r, 10, f"=IF(H{r}+I{r}=0,0,MAX(O{r},CEILING(H{r}+I{r},{SC}!$K${orow})))", fmt=QTY, font=F_BOLD)
        put(sl, r, 11, o["supplier"], font=F_BOLD)
        link(sl, r, 12, o["url"])
        put(sl, r, 13, price_formula(o, f"J{r}"), fmt=USD4)
        put(sl, r, 14, f'=IF(ISNUMBER({SC}!$H${orow}),{SC}!$H${orow}*O{r},"")', fmt=USD)
        put(sl, r, 15, f"={SC}!$J${orow}", fmt=QTY)
        put(sl, r, 16, f'=IF(ISNUMBER(M{r}),J{r}*M{r},"")', fmt=USD, font=F_BOLD)
        stock = o.get("stock")
        stock_text = (f"{stock:,} in stock" if isinstance(stock, int) and stock > 0 else
                      "0 - NOT IN STOCK" if stock == 0 else o.get("stock_text", "NOT VERIFIED"))
        put(sl, r, 17, stock_text, font=F_WARN if not (isinstance(stock, int) and stock > 0) else F_BASE)
        link(sl, r, 18, it.get("datasheet"))
        link(sl, r, 19, it.get("drawing"))
        put(sl, r, 20, (it.get("status", "") + " " if it.get("status") else "") + it.get("notes", ""),
            fill=FILL_WARN if hard else None)
        put(sl, r, 21, f"={SC}!$Q${orow}", font=F_BOLD)
        ds = o["data_status"]
        put(sl, r, 22, ds, font=F_WARN if ds.upper().startswith("NOT") else F_BASE)
        put(sl, r, 23, o.get("checked", D.META["checked_utc"]))
        put(sl, r, 24, f'=IF(J{r}>=3*(H{r}+I{r}),"MINIMUM ORDER FAR ABOVE NEED","")', font=F_WARN)
        sl.row_dimensions[r].height = 78
        r += 1
    sl_last = r - 1
    finish_table(sl, 1, sl_last, len(sl_cols), freeze_col=4)
    t = sl_last + 2
    put(sl, t, 1, "TOTAL", font=F_BOLD)
    put(sl, t, 2, "Sum of 'Total estimated cost' over the rows that have a price. Shipping, tax and duty are not included.")
    put(sl, t, 16, f"=SUM(P2:P{sl_last})", fmt=USD, font=F_BOLD)
    put(sl, t + 1, 1, "of which verified", font=F_BOLD)
    put(sl, t + 1, 2, "Rows whose price was read by a script from the page named in 'Data status'.")
    put(sl, t + 1, 16, f'=SUMIF(U2:U{sl_last},"Verified",P2:P{sl_last})', fmt=USD)
    put(sl, t + 2, 1, "of which reference", font=F_BOLD)
    put(sl, t + 2, 2, "Rows calculated with a reference figure that is NOT a verified price (see 'Data status'). Replace it "
                      "with the price on the supplier's page: Supplier Comparison, columns 'Break 1 qty' / 'Break 1 price'.")
    put(sl, t + 2, 16, f'=SUMIF(U2:U{sl_last},"REFERENCE, NOT VERIFIED",P2:P{sl_last})', fmt=USD, font=F_WARN)
    put(sl, t + 3, 1, "Unpriced rows", font=F_BOLD)
    put(sl, t + 3, 2, "Rows for which no price at all could be read. They are NOT in the total.")
    put(sl, t + 3, 16, f'=COUNTIF(U2:U{sl_last},"NO PRICE READ")', fmt=QTY, font=F_WARN)
    put(sl, t + 4, 1, "Boards", font=F_BOLD)
    put(sl, t + 4, 2, "Change the number of boards and the spares switch on the 'Quantity Planner' sheet (yellow cells B2, B3); "
                      "every quantity and cost here follows.")
    for k in range(5):
        sl.row_dimensions[t + k].height = 30

    # ----- Installation Map
    im = wb.create_sheet("Installation Map")
    im_cols = ["Designator", "Component", "PCB side", "PCB X (mm)", "PCB Y (mm)", "Footprint", "Orientation",
               "Installation height", "Lead spacing/forming requirements", "Relevant instructions",
               "Bring-up checklist reference", "Holes / pads (pin: net)", "Fit in step", "Figure"]
    im_w = [11, 26, 9, 9, 9, 26, 40, 30, 44, 60, 30, 44, 9, 26]
    header(im, 1, im_cols, im_w)
    r = 2
    for m in D.INSTALL:
        put(im, r, 1, m["ref"], font=F_BOLD)
        put(im, r, 2, m["component"])
        put(im, r, 3, m["side"])
        put(im, r, 4, m["x"], fmt="0.00")
        put(im, r, 5, m["y"], fmt="0.00")
        put(im, r, 6, m["footprint"])
        put(im, r, 7, m["orientation"])
        put(im, r, 8, m["height"])
        put(im, r, 9, m["forming"])
        put(im, r, 10, m["instructions"])
        put(im, r, 11, m["checklist"])
        put(im, r, 12, m["pads"])
        put(im, r, 13, m["step"], align=CENTER)
        put(im, r, 14, m["figure"])
        im.row_dimensions[r].height = 120
        r += 1
    finish_table(im, 1, r - 1, len(im_cols), freeze_col=2)
    put(im, r + 1, 1, "Note", font=F_BOLD)
    put(im, r + 1, 2, D.META["install_note"])
    im.row_dimensions[r + 1].height = 60

    # ----- Ordering Checklist
    oc = wb.create_sheet("Ordering Checklist")
    oc_cols = ["Component", "Supplier", "Quantity to order", "Ordered?", "Received?", "Inspected?", "Installed?",
               "Designators", "Exact MPN", "What to inspect on receipt", "Order number / notes"]
    oc_w = [30, 24, 10, 11, 11, 11, 11, 14, 24, 60, 30]
    header(oc, 1, oc_cols, oc_w)
    r = 2
    for it in items:
        o = recommended(it)
        put(oc, r, 1, it["desc"], font=F_BOLD)
        put(oc, r, 2, o["supplier"])
        put(oc, r, 3, f"={SL}!$J${sl_row[it['key']]}", fmt=QTY, font=F_BOLD)
        for c in (4, 5, 6, 7):
            put(oc, r, c, "No", align=CENTER, font=Font(name=FONT, size=10, color="0000FF"))
        put(oc, r, 8, it["refs"])
        put(oc, r, 9, it["mpn"])
        put(oc, r, 10, it.get("inspect", ""))
        put(oc, r, 11, "")
        oc.row_dimensions[r].height = 62
        r += 1
    oc_last = r - 1
    yn = DataValidation(type="list", formula1='"No,Yes,n/a"', allow_blank=False, showErrorMessage=True,
                        errorTitle="Checklist", error="Choose No, Yes or n/a from the list.")
    oc.add_data_validation(yn)
    yn.add(f"D2:G{oc_last}")
    oc.conditional_formatting.add(f"D2:G{oc_last}", CellIsRule(operator="equal", formula=['"Yes"'], fill=FILL_OK))
    oc.conditional_formatting.add(f"D2:G{oc_last}", CellIsRule(operator="equal", formula=['"No"'], fill=FILL_WARN))
    finish_table(oc, 1, oc_last, len(oc_cols), freeze_col=1)
    t = oc_last + 2
    put(oc, t, 1, "Progress", font=F_BOLD)
    put(oc, t, 2, "items marked Yes or n/a, of")
    put(oc, t, 3, f"=ROWS(D2:D{oc_last})", fmt=QTY)
    for c in (4, 5, 6, 7):
        col = L(c)
        put(oc, t, c, f'=COUNTIF({col}2:{col}{oc_last},"Yes")+COUNTIF({col}2:{col}{oc_last},"n/a")', fmt=QTY, font=F_BOLD,
            align=CENTER)
    put(oc, t + 1, 1, "How to use", font=F_BOLD)
    put(oc, t + 1, 2, "The four status columns are Yes/No lists (blue = cells to edit). Click a cell and pick from the list, "
                      "or type Yes / No / n/a. Filter any column to see what is still open.")
    oc.row_dimensions[t + 1].height = 45

    # ----- Notes
    nt = wb.create_sheet("Notes")
    nt.column_dimensions["A"].width = 30
    nt.column_dimensions["B"].width = 130
    put(nt, 1, 1, "Notes, legend and data status", font=F_TITLE).border = Border()
    for k, (a, b) in enumerate(D.NOTES, start=3):
        put(nt, k, 1, a, font=F_BOLD)
        cell = put(nt, k, 2, b)
        if isinstance(b, str) and b.startswith("http"):
            cell.hyperlink = b
            cell.font = F_LINK
        nt.row_dimensions[k].height = max(15, 15 * (1 + len(str(b)) // 125))
    nt.freeze_panes = "A3"

    wb.move_sheet("Supplier Comparison", offset=-(wb.index(wb["Supplier Comparison"]) - 1))
    order = ["Shopping List", "Supplier Comparison", "Quantity Planner", "Installation Map", "Ordering Checklist", "Notes"]
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.pageSetUpPr = None
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr = __import__("openpyxl").worksheet.properties.PageSetupProperties(fitToPage=True)
        ws.print_title_rows = "1:1" if ws.title != "Quantity Planner" else f"{QH}:{QH}"
    path = os.path.join(OUT, "parts_to_order.xlsx")
    wb.save(path)
    return path


def write_csvs():
    """Static copies of the purchasing list: quantities for every scenario, computed in Python."""
    rows = []
    head = ["Designators", "Component description", "Exact manufacturer", "Exact MPN", "Package/footprint",
            "Required quantity per board", "Recommended spare quantity", "Supplier", "Price basis",
            "Direct purchase URL", "Minimum order quantity", "Order multiple"]
    for n in SCENARIOS:
        head += [f"{n} boards: required", f"{n} boards: to purchase (with spares)", f"{n} boards: unit price (USD)",
                 f"{n} boards: cost (USD)"]
    head += ["Stock availability", "Data status", "Checked (UTC)", "Datasheet URL", "Mechanical drawing URL", "Notes"]
    for it in D.ITEMS:
        o = recommended(it)
        row = [it["refs"], it["desc"], it["mfr"], it["mpn"], it["package"], it["per_board"], it["spares"], o["supplier"],
               basis(o), o["url"], o.get("moq") or 1, o.get("multiple") or 1]
        for n in SCENARIOS:
            q = qty_to_buy(it, o, n)
            p = unit_price(o, q)
            row += [it["per_board"] * n, q, "" if p is None else f"{p:.4f}".rstrip("0").rstrip("."),
                    "" if p is None else f"{q * p:.2f}"]
        stock = o.get("stock")
        row += [stock if stock is not None else o.get("stock_text", "NOT VERIFIED"), o["data_status"],
                o.get("checked", D.META["checked_utc"]), it.get("datasheet", ""), it.get("drawing", ""),
                (it.get("status", "") + " " if it.get("status") else "") + it.get("notes", "")]
        rows.append(row)
    with open(os.path.join(OUT, "parts_to_order.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    head2 = ["Item (designators)", "Component", "Supplier", "Recommendation", "Exact MPN (as the supplier lists it)",
             "Authorized source?", "Stock", "Price breaks (qty: USD each)", "Pack size", "Minimum order quantity", "Order multiple",
             "Shipping restrictions (to California, USA)", "Direct link", "Advantages / disadvantages", "Data status",
             "Checked (UTC)"]
    with open(os.path.join(OUT, "supplier_comparison.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head2)
        for it in D.ITEMS:
            for o in offers_of(it["key"]):
                stock = o.get("stock")
                brk = "; ".join(f"{q}: {p:g}" for q, p in breaks(o))
                brk = (brk + (" [" + basis(o) + "]" if brk else "")) or o.get("price_text", "NOT VERIFIED")
                w.writerow([it["refs"], it["desc"], o["supplier"], o["role"], o["mpn_listed"], o["authorized"],
                            stock if stock is not None else o.get("stock_text", "NOT VERIFIED"), brk, o.get("pack", ""),
                            o.get("moq") or 1, o.get("multiple") or 1, o.get("shipping", ""), o["url"], o.get("pros_cons", ""),
                            o["data_status"], o.get("checked", D.META["checked_utc"])])


def check() -> int:
    """Compare the values stored in the workbook (after a recalculation) with the Python model."""
    path = os.path.join(OUT, "parts_to_order.xlsx")
    wb = load_workbook(path, data_only=True)
    qp, sl = wb["Quantity Planner"], wb["Shopping List"]
    boards = qp["B2"].value
    spares_on = qp["B3"].value == "Yes"
    bad, n = [], 0
    head = {c.value: c.column for c in qp[6] if c.value}
    for i, it in enumerate(D.ITEMS):
        o = recommended(it)
        r = 7 + i
        for s in SCENARIOS:
            exp_q = qty_to_buy(it, o, s, spares_on)
            exp_c = cost(it, o, s, spares_on)
            got_q = qp.cell(row=r, column=head[f"{s} boards: to purchase"]).value
            got_c = qp.cell(row=r, column=head[f"{s} boards: cost (USD)"]).value
            n += 2
            if got_q != exp_q:
                bad.append(f'{it["refs"]} {s} boards: quantity {got_q} != {exp_q}')
            if (exp_c is None) != (got_c in (None, "")) or (exp_c is not None and abs(got_c - exp_c) > 0.005):
                bad.append(f'{it["refs"]} {s} boards: cost {got_c} != {exp_c}')
        exp_q = qty_to_buy(it, o, boards, spares_on)
        got_q = sl.cell(row=2 + i, column=10).value
        n += 1
        if got_q != exp_q:
            bad.append(f'{it["refs"]} Shopping List quantity {got_q} != {exp_q}')
    positions = sum(it["per_board"] for it in D.ITEMS if it.get("position_count", True))
    n += 1
    if positions != 12:
        bad.append(f"hand-fitted positions per board = {positions}, expected 12")
    for b in bad:
        print("FAIL", b)
    print(f"{n} workbook values compared with the Python model: {'all agree' if not bad else str(len(bad)) + ' differ'}")
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    print("wrote", os.path.relpath(build(), OUT))
    write_csvs()
    print("wrote parts_to_order.csv, supplier_comparison.csv")
