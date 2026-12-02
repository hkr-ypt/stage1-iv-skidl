#!/usr/bin/env python3
"""Generate the JLCPCB assembly BOM and CPL from the board of record.

    python3 gen_bom_cpl.py            # write bom/ and cpl/
    python3 gen_bom_cpl.py --check    # fail if the committed files are stale

Inputs (nothing is typed by hand):
  ../../../stage1_iv.kicad_pcb            placement, side, rotation, DNP flags
  ../component_sourcing/sourcing.py       which part goes on which reference
  ../cpl/rotation_db.json                 per-part rotation / origin offsets
                                          (scripts/derive_rotation_db.py)

Outputs, in two variants:
  bom/jlcpcb_bom.csv, cpl/jlcpcb_cpl.csv
        only parts that are the exact design part, or meet the design's
        generic specification, and are in JLCPCB stock
  bom/jlcpcb_bom_with_substitutions.csv, cpl/jlcpcb_cpl_with_substitutions.csv
        the same plus the PROPOSED SUBSTITUTIONS (sourcing mode "subst");
        upload these only after approving every substitution
  bom/customer_install.csv
        everything JLCPCB does not place, per variant

File formats follow JLCPCB's published samples:
  BOM  Comment, Designator, Footprint, JLCPCB Part #     (one row per part number)
  CPL  Designator, Mid X, Mid Y, Layer, Rotation         (mm; Top/Bottom; degrees,
       counter-clockwise positive)

CPL conventions (docs: cpl/cpl_validation.md):
  Mid X = KiCad X, Mid Y = -KiCad Y: the coordinate system of the Gerbers,
        both sides, viewed from the top. No mirroring of bottom-side X.
  Rotation, top    = KiCad orientation + rot_offset
  Rotation, bottom = 180 - KiCad orientation + rot_offset
  The point reported is the origin of JLCPCB's library footprint (its body
  centre), which for through-hole parts differs from KiCad's pin-1 origin.
"""
from __future__ import annotations

import csv
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "component_sourcing"))
import kicad_board  # noqa: E402
import sourcing  # noqa: E402

BOARD = os.path.join(REPO, "stage1_iv.kicad_pcb")
ROTDB = os.path.join(ROOT, "cpl", "rotation_db.json")
ORIGIN_OFFSET_MIN = 0.10   # mm; smaller library-origin differences are ignored

BOM_HEADER = ["Comment", "Designator", "Footprint", "JLCPCB Part #"]
CPL_HEADER = ["Designator", "Mid X", "Mid Y", "Layer", "Rotation"]


def fmt(v: float, nd: int = 4) -> str:
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def placements(board: dict, rotdb: dict, modes: tuple) -> list:
    fps = {f["ref"]: f for f in board["footprints"]}
    rows = []
    for line in sourcing.LINES:
        if line["mode"] not in modes:
            continue
        for ref in line["refs"]:
            fp = fps[ref]
            key = f'{fp["fp"]}|{line["lcsc"]}'
            if key not in rotdb:
                raise SystemExit(f"{ref}: no rotation_db entry for {key}; run derive_rotation_db.py")
            e = rotdb[key]
            if e["rot_offset"] is None:
                raise SystemExit(f"{ref}: rotation offset for {key} is unresolved")
            off, dx, dy = e["rot_offset"], e["dx"] or 0.0, e["dy"] or 0.0
            if (dx * dx + dy * dy) ** 0.5 < ORIGIN_OFFSET_MIN:
                dx = dy = 0.0
            bottom = fp["layer"] == "B.Cu"
            # library-frame offset -> board: KiCad stores bottom footprints mirrored in y
            ox, oy = kicad_board.rv(fp["rot"], dx, -dy if bottom else dy)
            x, y = fp["x"] + ox, fp["y"] + oy
            rot = (180.0 - fp["rot"] + off) % 360.0 if bottom else (fp["rot"] + off) % 360.0
            rows.append(dict(ref=ref, x=x, y=y, mid_x=x, mid_y=-y, layer="Bottom" if bottom else "Top",
                             rotation=rot, kicad_rot=fp["rot"], rot_offset=off, origin_dx=dx, origin_dy=dy,
                             lcsc=line["lcsc"], footprint=fp["fp"], mount=fp["mount"], mode=line["mode"],
                             jlc_package=e.get("jlc_package")))
    rows.sort(key=lambda r: kicad_board.natural_key(r["ref"]))
    return rows


def bom_rows(modes: tuple) -> list:
    """One row per LCSC part number (JLCPCB's uploader keys on the part)."""
    by = {}
    for line in sourcing.LINES:
        if line["mode"] not in modes:
            continue
        b = by.setdefault(line["lcsc"], dict(refs=[], comments=[], package=line["package"],
                                             mpn=line["mpn"], mfr=line["mfr"]))
        b["refs"] += line["refs"]
        if line["comment"] not in b["comments"]:
            b["comments"].append(line["comment"])
    out = []
    for lcsc, b in by.items():
        refs = sorted(b["refs"], key=kicad_board.natural_key)
        comment = b["comments"][0] if len(b["comments"]) == 1 else " / ".join(b["comments"])
        out.append([f'{comment} [{b["mpn"]}]', ",".join(refs), b["package"], lcsc])
    out.sort(key=lambda r: kicad_board.natural_key(r[1].split(",")[0]))
    return out


def to_csv(header, rows) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def customer_rows(board: dict, modes: tuple) -> list:
    fps = {f["ref"]: f for f in board["footprints"]}
    rows = []
    for line in sourcing.LINES:
        if line["mode"] in modes:
            continue
        for ref in sorted(line["refs"], key=kicad_board.natural_key):
            fp = fps[ref]
            what = ("proposed substitution not approved: fit the exact part" if line["mode"] == "subst"
                    else "customer-installed")
            exact = line["exact"] or ""
            mpn = line["mpn"] if line["mode"] == "customer" else fps[ref]["mpn"] or line["mpn"]
            rows.append([ref, fp["value"], mpn, fp["fp"].split(":")[1], fp["side"],
                         fmt(fp["x"], 3), fmt(fp["y"], 3), exact, what, line["why"]])
    rows.sort(key=lambda r: kicad_board.natural_key(r[0]))
    return rows


def build() -> dict:
    board = kicad_board.load(BOARD)
    rotdb = json.load(open(ROTDB))["parts"]
    files = {}
    report = {}
    for tag, modes in (("", ("jlcpcb",)), ("_with_substitutions", ("jlcpcb", "subst"))):
        pl = placements(board, rotdb, modes)
        files[f"bom/jlcpcb_bom{tag}.csv"] = to_csv(BOM_HEADER, bom_rows(modes))
        files[f"cpl/jlcpcb_cpl{tag}.csv"] = to_csv(
            CPL_HEADER, [[r["ref"], fmt(r["mid_x"]), fmt(r["mid_y"]), r["layer"], fmt(r["rotation"], 1)] for r in pl])
        files[f"bom/customer_install{tag}.csv"] = to_csv(
            ["Ref", "Value", "MPN", "KiCad footprint", "Side", "X (mm)", "Y (mm)", "LCSC code of exact part",
             "Status", "Why"], customer_rows(board, modes))
        report[tag or "strict"] = pl
    files["cpl/placement_report.json"] = json.dumps(report, indent=1, sort_keys=True) + "\n"
    return files


def main(argv) -> int:
    files = build()
    stale = []
    for rel, text in files.items():
        path = os.path.join(ROOT, rel)
        if "--check" in argv:
            if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
                stale.append(rel)
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        print(f"wrote {rel}  ({text.count(chr(10)) - 1} rows)" if rel.endswith(".csv") else f"wrote {rel}")
    if "--check" in argv:
        print("BOM/CPL are current" if not stale else f"STALE: {stale}")
        return 1 if stale else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
