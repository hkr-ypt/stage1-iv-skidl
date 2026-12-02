#!/usr/bin/env python3
"""Check that the ODB++ archive describes the same board as the Gerbers, BOM and CPL.

    python3 check_odb.py            # exit 1 on any mismatch
    python3 check_odb.py --md       # print the result as a markdown table

The flying-probe test of a "Yes (Other Design)" order is programmed from the
ODB++ file, so a stale archive would test the assembled boards against the
wrong netlist. export_fab.sh writes the Gerbers and the ODB++ from the same
temporary board copy in one run; this script proves it after the fact by
comparing the archive, feature by feature, with

  ../../../stage1_iv.kicad_pcb     every footprint: reference, side, position
                                   the board outline
                                   the set of net names
  ../gerbers/*-PTH.drl, *-NPTH.drl the number of plated / non-plated holes
  ../cpl/jlcpcb_cpl_with_substitutions.csv
                                   every placed reference exists in the ODB++
                                   on the same side

Pure Python; needs no KiCad.
"""
from __future__ import annotations

import csv
import hashlib
import io
import os
import re
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
sys.path.insert(0, HERE)
import kicad_board  # noqa: E402

BOARD = os.path.join(REPO, "stage1_iv.kicad_pcb")
ODB = os.path.join(ROOT, "upload", "stage1_iv_odb.zip")
GERBER_ZIP = os.path.join(ROOT, "upload", "stage1_iv_gerbers.zip")
CPL = os.path.join(ROOT, "cpl", "jlcpcb_cpl_with_substitutions.csv")
TOL = 0.011  # mm; the ODB++ export rounds to 0.01 mm


def sha(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def odb_read(z: zipfile.ZipFile, suffix: str) -> str:
    names = [n for n in z.namelist() if n.lower().endswith(suffix)]
    if len(names) != 1:
        raise SystemExit(f"ODB++: expected one entry ending in {suffix}, found {names}")
    return z.read(names[0]).decode("utf-8", "replace")


def odb_components(z: zipfile.ZipFile) -> dict:
    out = {}
    for side, layer in (("top", "comp_+_top"), ("bottom", "comp_+_bot")):
        text = odb_read(z, f"layers/{layer}/components")
        if "UNITS=MM" not in text:
            raise SystemExit(f"ODB++ {layer}: units are not millimetres")
        for line in text.splitlines():
            if line.startswith("CMP "):
                f = line.split()
                out[f[6]] = dict(x=float(f[2]), y=float(f[3]), rot=float(f[4]), side=side)
    return out


def odb_outline(z: zipfile.ZipFile):
    xs, ys = [], []
    for line in odb_read(z, "steps/pcb/profile").splitlines():
        f = line.split()
        if f and f[0] in ("OB", "OS", "OC"):
            xs.append(float(f[1]))
            ys.append(float(f[2]))
    return min(xs), min(ys), max(xs), max(ys)


def odb_nets(z: zipfile.ZipFile) -> set:
    nets = set()
    for line in odb_read(z, "netlists/cadnet/netlist").splitlines():
        m = re.match(r"\$\d+ (.+)$", line)
        if m and m.group(1) != "$NONE$":
            nets.add(m.group(1))
    return nets


def odb_drill_count(z: zipfile.ZipFile, layer: str) -> int:
    text = odb_read(z, f"layers/{layer}/features")
    return sum(1 for line in text.splitlines() if line[:2] in ("P ", "L "))


def excellon_hits(path: str) -> int:
    return sum(1 for line in open(path) if line.startswith("X"))


def main(argv) -> int:
    board = kicad_board.load(BOARD)
    fps = {f["ref"]: f for f in board["footprints"]}
    z = zipfile.ZipFile(ODB)
    rows, ok = [], True

    def check(name, good, detail):
        nonlocal ok
        ok &= bool(good)
        rows.append((name, "PASS" if good else "FAIL", detail))

    comps = odb_components(z)
    missing = sorted(set(fps) - set(comps))
    extra = sorted(set(comps) - set(fps))
    check("Every board footprint is in the ODB++ component layers", not missing and not extra,
          f"{len(fps)} footprints on the board, {len(comps)} in the ODB++"
          + (f"; missing {missing}; extra {extra}" if missing or extra else ""))

    worst, bad = 0.0, []
    for ref, c in comps.items():
        if ref not in fps:
            continue
        f = fps[ref]
        d = max(abs(c["x"] - f["x"]), abs(c["y"] + f["y"]))
        worst = max(worst, d)
        side = "bottom" if f["layer"] == "B.Cu" else "top"
        if d > TOL or side != c["side"]:
            bad.append(ref)
    check("Component positions and sides agree with the board", not bad,
          f"largest difference {worst:.3f} mm (ODB++ is rounded to 0.01 mm)" + (f"; differ: {bad}" if bad else ""))

    x0, y0, x1, y1 = odb_outline(z)
    bx0, by0, bx1, by1 = board["outline"]
    same = max(abs(x0 - bx0), abs(x1 - bx1), abs(-y1 - by0), abs(-y0 - by1)) <= TOL
    check("Board outline agrees", same,
          f"ODB++ profile {x1 - x0:.2f} x {y1 - y0:.2f} mm; board {bx1 - bx0:.2f} x {by1 - by0:.2f} mm")

    pad_nets = {p["net"] for f in board["footprints"] for p in f["pads"] if p.get("net")}
    onets = odb_nets(z)
    check("Net names agree", pad_nets == onets,
          f"{len(pad_nets)} nets on pads of the board, {len(onets)} in the ODB++ netlist"
          + (f"; only on board {sorted(pad_nets - onets)}; only in ODB++ {sorted(onets - pad_nets)}"
             if pad_nets != onets else ""))

    gerbers = os.path.join(ROOT, "gerbers")
    pth = [os.path.join(gerbers, n) for n in os.listdir(gerbers) if n.endswith("-PTH.drl")][0]
    npth = [os.path.join(gerbers, n) for n in os.listdir(gerbers) if n.endswith("-NPTH.drl")][0]
    for label, layer, path in (("Plated", "drill_plated_f.cu-b.cu", pth),
                               ("Non-plated", "drill_non-plated_f.cu-b.cu", npth)):
        a, b = odb_drill_count(z, layer), excellon_hits(path)
        check(f"{label} hole count equals the Excellon file", a == b,
              f"{a} in the ODB++, {b} in {os.path.basename(path)}")

    cpl = list(csv.DictReader(io.StringIO(open(CPL, encoding="utf-8").read())))
    wrong = [r["Designator"] for r in cpl
             if r["Designator"] not in comps or comps[r["Designator"]]["side"] != r["Layer"].lower()]
    check("Every CPL placement exists in the ODB++ on the same side", not wrong,
          f"{len(cpl)} placements checked" + (f"; wrong: {wrong}" if wrong else ""))

    info = odb_read(z, "misc/info")
    app = re.search(r"SAVE_APP=(.+)", info)
    files = (("Board of record", BOARD), ("Gerber archive", GERBER_ZIP), ("ODB++ archive", ODB), ("CPL", CPL))
    if "--md" in argv:
        print("| Check | Result | Detail |\n|---|---|---|")
        for r in rows:
            print(f"| {r[0]} | {r[1]} | {r[2]} |")
        print()
        print("| File | SHA-256 (first 16 hex digits) |\n|---|---|")
        for label, path in files:
            print(f"| {label}: `{os.path.relpath(path, REPO)}` | `{sha(path)}` |")
        print(f"\nODB++ written by: {app.group(1).strip() if app else 'unknown'}")
    else:
        for r in rows:
            print(f"{r[1]}  {r[0]}: {r[2]}")
        for label, path in files:
            print(f"      {label}: {os.path.relpath(path, REPO)}  sha256 {sha(path)}")
        print("ODB++ MATCHES THE BOARD" if ok else "ODB++ DOES NOT MATCH THE BOARD")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
