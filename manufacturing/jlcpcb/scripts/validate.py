#!/usr/bin/env python3
"""Validate the JLCPCB BOM / CPL against the board and (optionally) JLCPCB itself.

    python3 validate.py                      # offline consistency checks
    python3 validate.py --live               # + live part pages (MPN, class, stock)
                                             # + placement simulation with JLCPCB's
                                             #   library footprints + overlay images
    python3 validate.py --live --qty 5       # stock check for 5 boards (default 5)
    options: --ee-cache DIR   cache library footprint reads there
             --no-reports     do not rewrite bom_validation.md / cpl_validation.md

Exit status 0 only if every check passes. Reports are written to
bom/bom_validation.md and cpl/cpl_validation.md (with --live also
component_sourcing/live_part_data.json and cpl/overlay_*.png).

Library footprint data: JLCEDA/EasyEDA Official Library (https://lceda.cn/ ,
https://easyeda.com), read at run time, pad centres only.
"""
from __future__ import annotations

import csv
import datetime
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "component_sourcing"))
import kicad_board  # noqa: E402
import sourcing  # noqa: E402
import gen_bom_cpl  # noqa: E402

VARIANTS = (("strict", "", ("jlcpcb",)), ("with_substitutions", "_with_substitutions", ("jlcpcb", "subst")))
PAD_TOL = 0.45      # mm: library land patterns differ; pad centres must still coincide
POLAR_PREFIX = ("D", "LED", "C")


class Results:
    def __init__(self):
        self.rows = []

    def add(self, name, ok, detail=""):
        self.rows.append((name, bool(ok), detail))
        print(f'{"PASS" if ok else "FAIL"}  {name}{("  - " + detail) if detail else ""}')

    @property
    def ok(self):
        return all(r[1] for r in self.rows)


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def offline(res: Results, board: dict):
    fps = {f["ref"]: f for f in board["footprints"]}
    x0, y0, x1, y1 = board["outline"]
    all_refs = [r for l in sourcing.LINES for r in l["refs"]]
    res.add("sourcing table: every reference exactly once", len(all_refs) == len(set(all_refs)),
            f"{len(all_refs)} references in {len(sourcing.LINES)} lines")
    res.add("sourcing table: every reference exists on the board", all(r in fps for r in all_refs))
    fitted = {r for r, f in fps.items() if not f["dnp"] and not f["board_only"] and r not in sourcing.NOT_PARTS}
    res.add("every fitted footprint is accounted for (placed or customer-installed)",
            fitted == set(all_refs), f"{len(fitted)} fitted footprints; unaccounted: {sorted(fitted ^ set(all_refs))}")
    np = set(sourcing.NOT_PARTS)
    res.add("non-parts (DNP, test pads, mounting holes) are documented and never sourced",
            np.isdisjoint(all_refs) and all(r in fps for r in np) and
            all(fps[r]["dnp"] or fps[r]["board_only"] or fps[r]["fp"].startswith("TestPoint") for r in np),
            ", ".join(sorted(np, key=kicad_board.natural_key)))
    res.add("board DNP flags agree with the sourcing table",
            {r for r, f in fps.items() if f["dnp"]} <= np, str(sorted(r for r, f in fps.items() if f["dnp"])))
    res.add("generated files are current (gen_bom_cpl.py --check)", gen_bom_cpl.main(["--check"]) == 0)
    summary = {}
    for name, tag, modes in VARIANTS:
        bh, brows = read_csv(os.path.join(ROOT, "bom", f"jlcpcb_bom{tag}.csv"))
        ch, crows = read_csv(os.path.join(ROOT, "cpl", f"jlcpcb_cpl{tag}.csv"))
        p = f"[{name}] "
        res.add(p + "BOM header is JLCPCB's", bh == gen_bom_cpl.BOM_HEADER, ",".join(bh))
        res.add(p + "CPL header is JLCPCB's", ch == gen_bom_cpl.CPL_HEADER, ",".join(ch))
        brefs = [r for row in brows for r in row[1].split(",")]
        crefs = [row[0] for row in crows]
        res.add(p + "no designator appears twice in the BOM", len(brefs) == len(set(brefs)))
        res.add(p + "no designator appears twice in the CPL", len(crefs) == len(set(crefs)))
        res.add(p + "BOM and CPL designator sets are identical", set(brefs) == set(crefs),
                f"{len(brefs)} parts, {len(brows)} BOM rows")
        res.add(p + "every BOM/CPL designator exists on the board", all(r in fps for r in brefs + crefs))
        expect = {r for l in sourcing.LINES if l["mode"] in modes for r in l["refs"]}
        res.add(p + "placed set = sourcing lines of this variant", set(brefs) == expect)
        res.add(p + "no DNP / test pad / mounting hole / customer part is in BOM or CPL",
                set(brefs).isdisjoint(np) and all(not fps[r]["dnp"] for r in brefs))
        res.add(p + "every BOM row has a well-formed LCSC part number",
                all(re.fullmatch(r"C\d{3,9}", row[3]) for row in brows))
        one = {}
        for row in brows:
            for r in row[1].split(","):
                one.setdefault(fps[r]["fp"], set()).add(row[3])
        bad_layer = [row[0] for row in crows if row[3] != fps[row[0]]["side"]]
        res.add(p + "CPL layer matches the board side of every part", not bad_layer, str(bad_layer))
        inside = [row[0] for row in crows
                  if not (x0 <= float(row[1]) <= x1 and y0 <= -float(row[2]) <= y1)]
        res.add(p + "every CPL coordinate lies inside the board outline", not inside,
                f"outline x {x0}..{x1}, y {-y1}..{-y0} (Gerber frame)" + (f"; outside: {inside}" if inside else ""))
        rots = [float(row[4]) for row in crows]
        res.add(p + "every rotation is in [0, 360) and a multiple of 90 (as the board's are)",
                all(0 <= r < 360 and r % 90 == 0 for r in rots))
        pkgfam = [row for row in brows if not consistent_package(row, fps)]
        res.add(p + "BOM package agrees with the KiCad footprint of every designator", not pkgfam,
                str([r[1] for r in pkgfam]))
        cust = expect ^ set(all_refs)
        ch2, cu = read_csv(os.path.join(ROOT, "bom", f"customer_install{tag}.csv"))
        res.add(p + "customer_install lists exactly the parts JLCPCB does not place",
                {r[0] for r in cu} == set(all_refs) - expect, f"{len(cu)} parts")
        summary[name] = dict(bom_rows=len(brows), placed=len(brefs),
                             top=sum(1 for r in crows if r[3] == "Top"), bottom=sum(1 for r in crows if r[3] == "Bottom"),
                             smd=sum(1 for r in brefs if fps[r]["mount"] == "smd"),
                             tht=sum(1 for r in brefs if fps[r]["mount"] == "tht"), customer=len(cu))
    return summary


FAMILY = {"0603": "_0603_", "0805": "_0805_", "1206": "_1206_", "CASE-B_3528": "3528", "SOD-123": "SOD-123",
          "SMB": "D_SMB", "SOT-23": "SOT-23", "SOT-23-5": "SOT-23-5", "SOT-23-6": "SOT-23-6", "SOT-223": "SOT-223",
          "SOIC-8": "SOIC-8", "VSSOP-8": "VSSOP-8", "SSOP-28": "SSOP-28", "LQFP-64": "LQFP-64", "SO6-4": "SOIC-4-6",
          "LED_0805": "LED_0805", "HC-49S-SMD": "HC49", "TO-220-7": "TO-220-7", "DIP-8": "DIP-8",
          "CP_Elec_8x10.5": "CP_Elec_8x10.5", "CP_Elec_6.3x7.7": "CP_Elec_6.3x7.7", "CP_Elec_6.3x5.4": "CP_Elec_6.3x5.4",
          "TerminalBlock_4P_5.08": "MKDS-1,5-4-5.08", "PinHeader_1x05_P2.54": "PinHeader_1x05", "USB-C_GCT_USB4085": "USB4085",
          "SW_PUSH_6mm": "SW_PUSH_6mm"}


def consistent_package(row, fps):
    key = FAMILY.get(row[2])
    return key is not None and all(key in fps[r]["fp"] for r in row[1].split(","))


def live_parts(res: Results, qty: int):
    import jlc_part
    data = {}
    need = {}
    for l in sourcing.LINES:
        if l["mode"] in ("jlcpcb", "subst"):
            need[l["lcsc"]] = need.get(l["lcsc"], 0) + len(l["refs"])
    codes = sorted(set(need) | {l["exact"] for l in sourcing.LINES if l["exact"]} | set(getattr(sourcing, "ALSO_CHECK", {})))
    for c in codes:
        data[c] = jlc_part.lookup(c)
    norm = lambda s: re.sub(r"[^A-Z0-9]", "", (s or "").upper())  # noqa: E731
    wrong, short, missing = [], [], []
    for l in sourcing.LINES:
        if l["mode"] == "customer":
            continue
        d = data[l["lcsc"]]
        if not d.get("found"):
            missing.append(l["lcsc"])
            continue
        if norm(d["mpn"]) != norm(l["mpn"]):
            wrong.append(f'{l["lcsc"]}: page says {d["mpn"]}, table says {l["mpn"]}')
        tot = need[l["lcsc"]] * qty + (d.get("attrition_qty") or 0)
        if (d.get("stock") or 0) < tot:
            short.append(f'{l["lcsc"]} {d["mpn"]}: stock {d.get("stock")} < {tot}')
    res.add("[live] every LCSC code resolves on jlcpcb.com", not missing, str(missing))
    res.add("[live] the manufacturer part number on JLCPCB's page is the one in the sourcing table", not wrong, "; ".join(wrong))
    res.add(f"[live] JLCPCB stock covers {qty} boards plus attrition for every placed part", not short, "; ".join(short))
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    json.dump(dict(read_at=stamp, qty=qty, parts=data), open(os.path.join(ROOT, "component_sourcing", "live_part_data.json"), "w"),
              indent=1, sort_keys=True, ensure_ascii=False)
    return data, stamp


def simulate(res: Results, board: dict, cache):
    """Place JLCPCB's library footprint as the CPL row says; compare with the board's pads."""
    import derive_rotation_db as drd
    fps = {f["ref"]: f for f in board["footprints"]}
    out = {}
    for name, tag, modes in VARIANTS:
        _, crows = read_csv(os.path.join(ROOT, "cpl", f"jlcpcb_cpl{tag}.csv"))
        lcsc_of = {r: l["lcsc"] for l in sourcing.LINES if l["mode"] in modes for r in l["refs"]}
        worst = []
        sim = {}
        for ref, mx, my, layer, rot in crows:
            fp = fps[ref]
            d = drd.fetch(lcsc_of[ref], cache)
            _, epl = drd.ee_pads(d)
            names = drd.ee_pin_names(d)
            px, py, rho = float(mx), -float(my), float(rot)
            placed = []
            for e in epl:
                if layer == "Top":
                    ax, ay = kicad_board.rv(rho, e["x"], e["y"])
                else:   # JLCPCB: library footprint mirrored left-right, angle counted from the bottom view
                    ax, ay = kicad_board.rv(-rho, -e["x"], e["y"])
                placed.append(dict(num=e["num"], x=px + ax, y=py + ay, w=e["w"], h=e["h"]))
            kp = [p for p in fp["pads"] if p["num"]]
            geo = max(min(math.hypot(p["abs_x"] - q["x"], p["abs_y"] - q["y"]) for q in placed) for p in kp)
            # pin-1 / polarity: which library pad must land on KiCad pad 1?
            prefix = re.sub(r"\d+$", "", ref)
            role = drd.KICAD_PAD1_ROLE.get(prefix)
            two = len({p["num"] for p in kp}) == 2 and len(placed) == 2
            target = "1"
            how = "pad numbers"
            if two and role and (prefix != "C" or "CP_" in fp["fp"]):
                n1, n2 = names.get("1", "").upper(), names.get("2", "").upper()
                if n2 in drd.ROLE_NAMES[role] and n1 not in drd.ROLE_NAMES[role]:
                    target, how = "2", f"library pin names (pad 2 = {n2})"
                elif n1 in drd.ROLE_NAMES[role]:
                    how = f"library pin names (pad 1 = {n1})"
                else:
                    how = "pad numbers (library pins unnamed; polarity mark checked by hand, see cpl_validation.md)"
            k1 = [p for p in kp if p["num"] == "1"]
            q1 = [q for q in placed if q["num"] == target]
            nums_k, nums_e = {p["num"] for p in kp}, {q["num"] for q in placed}
            if k1 and q1 and (nums_k <= nums_e or two):
                pin1 = min(math.hypot(p["abs_x"] - q["x"], p["abs_y"] - q["y"]) for p in k1 for q in q1)
            else:
                pin1, how = None, "pad numbering differs between libraries: geometry only"
            sim[ref] = dict(placed=placed, geo=geo, pin1=pin1, how=how, lcsc=lcsc_of[ref])
            sym = two and not (role and (prefix != "C" or "CP_" in fp["fp"]))
            bad = geo > PAD_TOL or (pin1 is not None and pin1 > PAD_TOL and not sym)
            if bad:
                worst.append(f"{ref} (pads {geo:.2f} mm, pin 1 {pin1})")
        res.add(f"[{name}] simulated JLCPCB placement lands pad-on-pad for every part (tolerance {PAD_TOL} mm)",
                not worst, "; ".join(worst) if worst else f"{len(crows)} parts, worst pad-centre mismatch "
                f"{max(s['geo'] for s in sim.values()):.2f} mm")
        out[name] = sim
    return out


def overlay(board: dict, sim: dict, path_prefix: str):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Circle
    import matplotlib.transforms as mt
    x0, y0, x1, y1 = board["outline"]
    for side, layer in (("top", "F.Cu"), ("bottom", "B.Cu")):
        fig, ax = plt.subplots(figsize=((x1 - x0) / 25.4 * 5.2, (y1 - y0) / 25.4 * 5.2), dpi=170)
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="#0e3b17", ec="k", lw=1))
        for f in board["footprints"]:
            placed = f["ref"] in sim
            for p in f["pads"]:
                on = any(layer.startswith(l[0]) or l.startswith("*") for l in p["layers"] if l.endswith(".Cu"))
                if not on:
                    continue
                tr = mt.Affine2D().rotate_deg_around(p["abs_x"], p["abs_y"], -p["rot"]) + ax.transData
                col = "#c9a24a" if placed else "#7a7a7a"
                if p["shape"] in ("circle", "oval") and abs(p["w"] - p["h"]) < 1e-6:
                    ax.add_patch(Circle((p["abs_x"], p["abs_y"]), p["w"] / 2, fc=col, ec="none"))
                else:
                    ax.add_patch(Rectangle((p["abs_x"] - p["w"] / 2, p["abs_y"] - p["h"] / 2), p["w"], p["h"],
                                           fc=col, ec="none", transform=tr))
                if p["num"] == "1":
                    ax.add_patch(Circle((p["abs_x"], p["abs_y"]), 0.22, fc="white", ec="k", lw=0.3, zorder=5))
            if (f["side"] == "Top") == (side == "top"):
                ax.text(f["x"], f["y"], f["ref"], fontsize=3.2, color="white" if placed else "#bbbbbb",
                        ha="center", va="center", zorder=7)
        for ref, s in sim.items():
            f = next(q for q in board["footprints"] if q["ref"] == ref)
            if (f["side"] == "Top") != (side == "top"):
                continue
            bad = s["geo"] > PAD_TOL
            tgt = "1"
            m = re.search(r"pad 2 = ", s["how"])
            if m:
                tgt = "2"
            for q in s["placed"]:
                ax.add_patch(Circle((q["x"], q["y"]), 0.16, fc="none", ec="red" if bad else "#35e0ff", lw=0.5, zorder=6))
                if q["num"] == tgt:
                    ax.add_patch(Circle((q["x"], q["y"]), 0.11, fc="#ff2bd6", ec="none", zorder=8))
        ax.set_xlim(x0 - 1, x1 + 1)
        ax.set_ylim(y1 + 1, y0 - 1)
        ax.set_aspect("equal")
        ax.tick_params(labelsize=5)
        ax.set_title(f"{side} side seen from the TOP (KiCad mm). Gold = board pads of parts JLCPCB places, grey = not placed. "
                     f"White dot = board pad 1. Cyan ring = pad centre of JLCPCB's library footprint placed per CPL; "
                     f"magenta = its pin 1 / polarity pad.\nFootprint data: JLCEDA/EasyEDA Official Library "
                     f"(https://lceda.cn/, https://easyeda.com)", fontsize=5)
        fig.savefig(f"{path_prefix}_{side}.png", bbox_inches="tight")
        plt.close(fig)


def main(argv) -> int:
    qty = int(argv[argv.index("--qty") + 1]) if "--qty" in argv else 5
    cache = argv[argv.index("--ee-cache") + 1] if "--ee-cache" in argv else None
    board = kicad_board.load(gen_bom_cpl.BOARD)
    res = Results()
    summary = offline(res, board)
    live = stamp = sim = None
    if "--live" in argv:
        live, stamp = live_parts(res, qty)
        sim = simulate(res, board, cache)
        overlay(board, sim["with_substitutions"], os.path.join(ROOT, "cpl", "overlay"))
    if "--no-reports" not in argv:
        import write_reports
        write_reports.write(res, summary, live, stamp, sim, qty, board)
    print("\nALL CHECKS PASSED" if res.ok else "\nCHECKS FAILED")
    return 0 if res.ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
