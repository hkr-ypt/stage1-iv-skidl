#!/usr/bin/env python3
"""Generate the PCBWay assembly BOM and centroid (pick-and-place) file from the board of record.

    python3 gen_pcbway_files.py            # write bom/, centroid/ and the upload copies
    python3 gen_pcbway_files.py --check    # fail if a committed file is stale

Inputs (nothing typed by hand except the per-part PCBWay columns in pcbway_parts.py):
  ../../../stage1_iv.kicad_pcb                       placement, side, rotation, pads, DNP flags
  ../../jlcpcb/component_sourcing/sourcing.py        which part goes on which reference (order of record)
  pcbway_parts.py                                    description, package, Type, notes per part number

Outputs:
  bom/pcbway_bom.csv, upload/pcbway_bom.xlsx         PCBWay's BOM layout (their Sample_BOM_PCBWay.xlsx):
        Item #, *Designator, *Qty, Manufacturer, *Mfg Part #, Description / Value,
        *Package/Footprint , Type, Your Instructions / Notes
        + two reference columns (a supplier where the part was found, and its link).
        One row per manufacturer part number; *Qty is per board. Type is SMD, thru-hole or DNS.
  centroid/pcbway_centroid.csv
        ONE file for both sides (the owner's choice; the Layer column says Top or Bottom; top rows first, then
        bottom rows), in the column layout of PCBWay's sample centroid:
        Designator, Footprint, Mid X, Mid Y, Ref X, Ref Y, Pad X, Pad Y, Layer, Rotation, Comment, Type
        Millimetres, origin at the LOWER-LEFT corner of the board outline, Y up (PCBWay's KiCad guide puts the
        place-file origin there). Both sides viewed from the TOP: bottom-side X is not mirrored.
          Mid  = centre of the part's pads (for every SMD part this is also KiCad's origin)
          Ref  = KiCad footprint origin (pin 1 for the through-hole parts)
          Pad  = position of pin 1 (pad "1", or "A1" for J3). Pin 1 is the CATHODE of D1-D4, D7, D8, D9 and
                 LED1 and the + terminal of every polarised capacitor; D5 is bidirectional; D6 (BAT54S) pin 1
                 is the anode of its first diode (SOT-23 pin-1 position).
          Rotation = KiCad orientation in degrees, counter-clockwise positive, as KiCad's own position file and
                     PCBWay's KiCad plugin write it, for both sides.
        Every fitted part, SMD and through-hole (PCBWay: THT rows may be left out, but the designator sets of
        BOM and centroid should agree). Not listed: R14 (DNS), test pads TP1-TP8, mounting holes H1-H3.
  bom/assembly_counts.json                           the numbers for "Other Parameters" on the quote page
"""
from __future__ import annotations

import csv
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import pcbway_parts  # noqa: E402
from pcbway_parts import kicad_board, sourcing  # noqa: E402

BOM_HEADER = ["Item #", "*Designator", "*Qty", "Manufacturer", "*Mfg Part #", "Description / Value",
              "*Package/Footprint ", "Type", "Your Instructions / Notes", "Substitutes (Yes/No)",
              "Reference supplier (any authorised source is fine)", "Reference link"]
CPL_HEADER = ["Designator", "Footprint", "Mid X", "Mid Y", "Ref X", "Ref Y", "Pad X", "Pad Y", "Layer", "Rotation",
              "Comment", "Type"]


def fmt(v: float, nd: int = 4) -> str:
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def mm(v: float) -> str:
    return fmt(v) + "mm"


def to_csv(header, rows) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def pin1(fp: dict) -> dict:
    by = {}
    for p in fp["pads"]:          # first pad of each number (SW1 has two pads named "1")
        by.setdefault(p["num"], p)
    for name in ("1", "A1"):
        if name in by:
            return by[name]
    raise SystemExit(f'{fp["ref"]}: no pad "1" or "A1"')


def bom_rows():
    rows = []
    for i, ln in enumerate(pcbway_parts.lines(), 1):
        rows.append([i, ",".join(ln["refs"]), len(ln["refs"]), ln["mfr"], ln["mpn"], ln["desc"], ln["package"],
                     ln["type"], ln["notes"], "-" if ln["type"] == "DNS" else "No", ln["ref_supplier"], ln["ref_url"]])
    return rows


def centroid_rows(board: dict):
    """Coordinates from the lower-left corner of the board outline, Y up (PCBWay's KiCad guide)."""
    fps = {f["ref"]: f for f in board["footprints"]}
    ox, oy = board["outline"][0], board["outline"][3]      # KiCad x of the left edge, y of the bottom edge

    def xy(x, y):
        return (x - ox, oy - y)
    rows = []
    for ln in pcbway_parts.lines():
        if ln["type"] == "DNS":
            continue
        for ref in ln["refs"]:
            fp = fps[ref]
            xs = [p["abs_x"] for p in fp["pads"]]
            ys = [p["abs_y"] for p in fp["pads"]]
            cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            p1 = pin1(fp)
            rows.append(dict(ref=ref, footprint=fp["fp"].split(":")[1], mid=xy(cx, cy), origin=xy(fp["x"], fp["y"]),
                             pad1=xy(p1["abs_x"], p1["abs_y"]), layer=fp["side"], rot=fp["rot"] % 360.0,
                             comment=ln["mpn"], type=ln["type"]))
    rows.sort(key=lambda r: kicad_board.natural_key(r["ref"]))
    return rows


def counts(board: dict) -> dict:
    lines = [ln for ln in pcbway_parts.lines() if ln["type"] != "DNS"]
    fps = {f["ref"]: f for f in board["footprints"]}
    smd = [r for ln in lines if ln["type"] == "SMD" for r in ln["refs"]]
    tht = [r for ln in lines if ln["type"] == "thru-hole" for r in ln["refs"]]
    mech = [r for r in tht if r.startswith("J") and fps[r]["fp"].endswith("Banana_Jack_1Pin")]

    def pins(ref):
        return len({p["num"] for p in fps[ref]["pads"] if p["num"]})
    big = sorted([r for r in smd if pins(r) > 16], key=kicad_board.natural_key)
    return dict(
        unique_parts=len(lines),
        smd_parts=len(smd),
        bga_qfp_parts=len(big), bga_qfp_refs=big,
        through_hole_parts=len(tht), through_hole_refs=sorted(tht, key=kicad_board.natural_key),
        of_which_mechanical_no_solder=sorted(mech, key=kicad_board.natural_key),
        fitted_parts=len(smd) + len(tht),
        top=sum(1 for r in smd + tht if fps[r]["side"] == "Top"),
        bottom=sum(1 for r in smd + tht if fps[r]["side"] == "Bottom"),
        dns=[r for ln in pcbway_parts.lines() if ln["type"] == "DNS" for r in ln["refs"]],
        through_hole_solder_joints=sum(len([p for p in fps[r]["pads"] if p["type"] in ("thru_hole",)])
                                       for r in tht if r not in mech),
    )


def write_xlsx(path: str, rows, cnt: dict):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    ws = wb.active
    ws.title = "BOM"
    thin = Side(style="thin", color="999999")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    hfont = Font(name="Arial", bold=True, size=10, color="FFFFFF")
    hfill = PatternFill("solid", fgColor="1F4E78")
    font = Font(name="Arial", size=9)
    dnsfill = PatternFill("solid", fgColor="FCE4D6")
    thtfill = PatternFill("solid", fgColor="EAF1DD")
    ws.append(BOM_HEADER)
    for c in ws[1]:
        c.font, c.fill, c.border = hfont, hfill, border
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    for r in rows:
        ws.append(r)
    widths = [7, 34, 6, 24, 24, 40, 24, 10, 70, 12, 26, 40]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        typ = row[7].value
        for c in row:
            c.font, c.border = font, border
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if typ == "DNS":
                c.fill = dnsfill
                c.font = Font(name="Arial", size=9, strike=True)
            elif typ == "thru-hole":
                c.fill = thtfill
        if row[11].value:
            row[11].hyperlink = row[11].value
            row[11].font = Font(name="Arial", size=9, color="0563C1", underline="single")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(BOM_HEADER))}{ws.max_row}"
    ws.row_dimensions[1].height = 42

    rd = wb.create_sheet("Read me")
    notes = [
        ("stage1-iv - PCBWay Turnkey BOM", True),
        ("Board: stage1-iv, 2 layers, 107.25 x 62.25 mm, assembly on both sides.", False),
        ("*Qty is the quantity PER BOARD. The number of boards to assemble is set on the order.", False),
        (f"{cnt['unique_parts']} part numbers, {cnt['fitted_parts']} parts per board: {cnt['smd_parts']} SMD and "
         f"{cnt['through_hole_parts']} through-hole ({', '.join(cnt['of_which_mechanical_no_solder'])} are mechanical: "
         f"clamped with nuts, not soldered). {cnt['top']} on top, {cnt['bottom']} on the bottom.", False),
        ("R14 is DNS (do not fit): no solder paste, no solder on its pads. Test pads TP1-TP8 and holes H1-H3 are not "
         "parts.", False),
        ("Type column: SMD = machine placed; thru-hole = through-hole or mechanical; DNS = do not stuff. Green rows "
         "are through-hole, orange is DNS.", False),
        ("Substitutions: only those written in the Notes column of a row are acceptable. Do not substitute any other "
         "part; ask by e-mail first.", False),
        ("Reference supplier / link: where the part was found when the BOM was made (LCSC numbers are exact "
         "listings). Any authorised source is fine.", False),
        ("Centroid: pcbway_centroid.csv, one file for both sides (Layer column: Top or Bottom). Millimetres, origin at "
         "the lower-left corner of the board outline (Gerber point X 69.25 / Y -95.00 mm), Y up, both sides viewed "
         "from the top (bottom X not mirrored), rotation as KiCad writes it. Pad X / Pad Y give the position of pin 1 "
         "(pad 1): the cathode of D1-D4, D7, D8, D9 and LED1, the + terminal of C1, C2, C5-C8, C17, C18 and C29. "
         "D5 is bidirectional; D6 (BAT54S) pin 1 is the SOT-23 pin-1 position.", False),
        ("Substitutes column: No on every line. The only alternatives named in the Notes column are the same "
         "device in other packaging (reel size, tube, packaging code). Nothing else without my written approval.",
         False),
        ("Manufacturer column is binding: a part sold under the same number by another maker is not acceptable.",
         False),
        ("Part numbers and values: this BOM governs. The assembly drawings show reference designators only.", False),
        ("Assembly drawings and special instructions: stage1_iv_pcbway_assembly_notes.pdf.", False),
    ]
    for text, bold in notes:
        rd.append([text])
        rd.cell(rd.max_row, 1).font = Font(name="Arial", size=10, bold=bold)
        rd.cell(rd.max_row, 1).alignment = Alignment(wrap_text=True, vertical="top")
    rd.column_dimensions["A"].width = 120
    # deterministic file: fixed document properties
    import datetime
    wb.properties.creator = "stage1-iv manufacturing scripts"
    wb.properties.created = datetime.datetime(2026, 12, 11, 0, 0, 0)
    wb.properties.modified = datetime.datetime(2026, 12, 11, 0, 0, 0)
    wb.save(path)


def build() -> dict:
    board = kicad_board.load(pcbway_parts.BOARD)
    rows = bom_rows()
    cpl = centroid_rows(board)
    cnt = counts(board)
    ordered = [r for r in cpl if r["layer"] == "Top"] + [r for r in cpl if r["layer"] == "Bottom"]
    files = {
        "bom/pcbway_bom.csv": to_csv(BOM_HEADER, rows),
        "centroid/pcbway_centroid.csv": to_csv(CPL_HEADER, [
            [r["ref"], r["footprint"], mm(r["mid"][0]), mm(r["mid"][1]), mm(r["origin"][0]), mm(r["origin"][1]),
             mm(r["pad1"][0]), mm(r["pad1"][1]), r["layer"], fmt(r["rot"], 2), r["comment"], r["type"]]
            for r in ordered]),
        "bom/assembly_counts.json": json.dumps(cnt, indent=1) + "\n",
    }
    return dict(files=files, rows=rows, counts=cnt)


def main(argv) -> int:
    out = build()
    files = out["files"]
    stale = []
    for rel, text in files.items():
        path = os.path.join(ROOT, rel)
        if "--check" in argv:
            if not os.path.exists(path) or open(path, encoding="utf-8", newline="").read() != text:
                stale.append(rel)
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        print(f"wrote {rel}")
    if "--check" in argv:
        print("PCBWay BOM/centroid are current" if not stale else f"STALE: {stale}")
        return 1 if stale else 0
    write_xlsx(os.path.join(ROOT, "upload", "pcbway_bom.xlsx"), out["rows"], out["counts"])
    for rel in ("bom/pcbway_bom.csv", "centroid/pcbway_centroid.csv"):
        dst = os.path.join(ROOT, "upload", os.path.basename(rel))
        with open(dst, "w", encoding="utf-8", newline="") as f:
            f.write(files[rel])
    print("wrote upload/pcbway_bom.xlsx, upload/pcbway_bom.csv, upload/pcbway_centroid.csv")
    print(json.dumps(out["counts"], indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
