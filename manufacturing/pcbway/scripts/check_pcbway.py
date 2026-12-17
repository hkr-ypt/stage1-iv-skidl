#!/usr/bin/env python3
"""Validate the PCBWay upload set against the board of record (checks 0-16).

    python3 check_pcbway.py          # exit 1 on any failure
    python3 check_pcbway.py --md     # also write reports/pcbway_file_checks.md

Pure Python (no KiCad needed). Checks:
  1  every footprint on the board is accounted for exactly once: fitted (BOM), DNS (R14), or not a part
  2  BOM quantities equal the number of designators; Type agrees with the footprint (SMD / through-hole)
  3  the BOM part numbers are exactly the order of record (manufacturing/jlcpcb/component_sourcing/sourcing.py)
  4  the xlsx and the csv BOM carry the same rows
  5  the centroid (one file, both sides) lists every fitted part once, no DNS part, no test pad, no hole
  6  centroid positions, sides and rotations equal KiCad's own position file (centroid/kicad_pos_reference.csv)
  7  centroid pin-1 positions equal the board's pad "1"/"A1"; Mid is the pad centre
  8  ODB++ (.tgz): components, outline, nets and drill counts match the board and the Gerber drill files
  9  the Gerber archive is byte-identical to the one in the JLCPCB package (the file already uploaded)
 10  the "Other Parameters" counts equal what the BOM and board give
 11  every text for a PCBWay text box fits its limit (from the quote page's own code)
 12  the upload archive contains exactly the files the ordering guide names
 13  the BOM descriptions agree with the part data recorded from LCSC/JLCPCB (value, voltage, tolerance, dielectric)
 14  the stencil (paste) Gerbers have no aperture on R14 and one for every SMD part; Substitutes = No everywhere
 15  every upload file named in the texts sent to PCBWay exists in upload/
 16  the ordering guide and the support messages carry the current order texts word for word
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import sys
import tarfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
JLC = os.path.join(REPO, "manufacturing", "jlcpcb")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(JLC, "scripts"))
import gen_pcbway_files as G  # noqa: E402
import pcbway_parts  # noqa: E402
from pcbway_parts import kicad_board, sourcing  # noqa: E402
import check_odb  # noqa: E402  (JLCPCB package's ODB++ reader)

UP = os.path.join(ROOT, "upload")
TOL = 0.011

UPLOAD_SET = ["stage1_iv_gerbers.zip", "pcbway_bom.xlsx", "pcbway_centroid.csv", "stage1_iv_pcbway_assembly_notes.pdf",
              "stage1_iv_odb.tgz"]


def uploaded_bom_lines():
    """The BOM as uploaded (upload/pcbway_bom.csv), not as the generator would make it."""
    rows = list(csv.DictReader(io.StringIO(open(os.path.join(UP, "pcbway_bom.csv"), encoding="utf-8").read())))
    lcsc = {r: ln["lcsc"] for ln in sourcing.LINES for r in ln["refs"]}
    out = []
    for row in rows:
        refs = [r.strip() for r in row["*Designator"].split(",") if r.strip()]
        out.append(dict(refs=refs, qty=row["*Qty"], type=row["Type"], mpn=row["*Mfg Part #"], mfr=row["Manufacturer"],
                        desc=row["Description / Value"], subst=row["Substitutes (Yes/No)"],
                        lcsc=lcsc.get(refs[0], "") if refs else ""))
    return out

results = []


def check(n, name, ok, detail):
    results.append((n, name, "PASS" if ok else "FAIL", detail))


class TarAsZip:
    """Just enough of zipfile.ZipFile's interface for check_odb's readers."""

    def __init__(self, path):
        self.t = tarfile.open(path, "r:gz")
        self.members = {m.name: m for m in self.t.getmembers() if m.isfile()}

    def namelist(self):
        return list(self.members)

    def read(self, name):
        return self.t.extractfile(self.members[name]).read()


SI = {"p": 1e-12, "n": 1e-9, "u": 1e-6, "µ": 1e-6, "m": 1e-3, "": 1.0, "k": 1e3, "K": 1e3, "M": 1e6}


def _num(text, unit_re):
    import re
    m = re.fullmatch(r"\s*([\d.]+)\s*([pnuµmkKM]?)" + unit_re + r"\s*", text)
    return float(m.group(1)) * SI[m.group(2)] if m else None


def desc_vs_attributes(desc: str, a: dict) -> list:
    """Each value the recorded attributes state must also be stated, equal, in the BOM description."""
    import re
    out = []
    d = desc.replace("+/-", "±")

    def values(unit_re):
        return [float(m.group(1)) * SI[m.group(2)] for m in
                re.finditer(r"(?<![\w.])([\d.]+)\s*([pnuµmkKM]?)" + unit_re + r"(?![A-Za-z])", d)]
    for key, unit_re in (("Capacitance", "F"), ("Voltage Rating", "V"), ("Resistance", "(?:Ω|Ohm)")):
        if key in a and (key != "Voltage Rating" or "capacitor" in desc.lower()):
            v = _num(a[key], unit_re)
            if v is not None and not any(abs(x - v) <= 1e-9 * max(1.0, v) or abs(x - v) / v < 1e-6 for x in values(
                    unit_re)) and not (key == "Resistance" and v == 0 and "0 Ohm" in desc):
                out.append(f"{key} {a[key]} not in '{desc}'")
    if "Tolerance" in a and ("resistor" in desc.lower() or "capacitor" in desc.lower()) and "jumper" not in desc:
        tol = a["Tolerance"].replace(" ", "")
        if tol.replace("%", "") + " %" not in d.replace(" ", " ") and tol not in d.replace(" ", ""):
            out.append(f"Tolerance {a['Tolerance']} not in '{desc}'")
    tc = a.get("Temperature Coefficient", "")
    if tc in ("X7R", "X5R", "C0G", "NP0") and tc not in desc:
        out.append(f"dielectric {tc} not in '{desc}'")
    if "Power(Watts)" in a and " W" in desc and "resistor" in desc.lower():
        p = _num(a["Power(Watts)"], "W")
        if p is not None and not any(abs(x - p) < 1e-9 for x in values("W")):
            out.append(f"power {a['Power(Watts)']} not in '{desc}'")
    return out


def main(argv) -> int:
    board = kicad_board.load(pcbway_parts.BOARD)
    fps = {f["ref"]: f for f in board["footprints"]}
    lines = uploaded_bom_lines()

    # 0 -----------------------------------------------------------------------------------
    stale = [rel for rel, text in G.build()["files"].items()
             if not os.path.exists(os.path.join(ROOT, rel))
             or open(os.path.join(ROOT, rel), encoding="utf-8", newline="").read() != text]
    check(0, "Committed BOM, centroid and counts = what the generator makes from the board and the order of record",
          not stale, f"stale: {stale}" if stale else "bom/pcbway_bom.csv, centroid/pcbway_centroid.csv, "
          "bom/assembly_counts.json are current")

    # 1 -----------------------------------------------------------------------------------
    seen = {}
    for ln in lines:
        for r in ln["refs"]:
            seen[r] = seen.get(r, 0) + 1
    dup = sorted(r for r, n in seen.items() if n > 1)
    missing_on_board = sorted(r for r in seen if r not in fps)
    not_parts = set(sourcing.NOT_PARTS) - {"R14"}
    unaccounted = sorted(r for r in fps if r not in seen and r not in not_parts)
    check(1, "Every footprint accounted for once", not dup and not missing_on_board and not unaccounted,
          f"{len(fps)} footprints = {sum(1 for ln in lines if ln['type'] != 'DNS' for _ in ln['refs'])} fitted + "
          f"{sum(1 for ln in lines if ln['type'] == 'DNS' for _ in ln['refs'])} DNS + {len(not_parts)} not parts "
          f"(TP1-TP8, H1-H3); duplicates {dup or 'none'}, unknown {missing_on_board or 'none'}, "
          f"unaccounted {unaccounted or 'none'}")

    # 2 -----------------------------------------------------------------------------------
    bad = []
    for ln in lines:
        if ln["type"] != "DNS" and str(len(ln["refs"])) != ln["qty"]:
            bad.append(f"{','.join(ln['refs'])}: *Qty {ln['qty']} but {len(ln['refs'])} designators")
        for r in ln["refs"]:
            m = fps[r]["mount"]
            want = {"smd": "SMD", "tht": "thru-hole"}.get(m)
            if ln["type"] == "DNS":
                if not fps[r]["dnp"]:
                    bad.append(f"{r} DNS in BOM but fitted on the board")
            elif ln["type"] != want:
                bad.append(f"{r}: Type {ln['type']} but footprint is {m}")
            if fps[r]["dnp"] and ln["type"] != "DNS":
                bad.append(f"{r} is DNP on the board but fitted in the BOM")
    check(2, "Uploaded BOM: *Qty = designator count; Type agrees with the footprints; DNP only as DNS", not bad,
          "; ".join(bad) or f"{len(lines)} rows of upload/pcbway_bom.csv; SMD/thru-hole/DNS from the footprint "
          "attributes")

    # 3 -----------------------------------------------------------------------------------
    rec = {}
    for ln in sourcing.LINES:
        for r in ln["refs"]:
            rec[r] = ln["mpn"]
    diff = [f"{r}: BOM {ln['mpn']} vs record {rec.get(r)}" for ln in lines if ln["type"] != "DNS"
            for r in ln["refs"] if rec.get(r) != ln["mpn"]]
    subst = sorted(r for ln in sourcing.LINES if ln["mode"] == "subst" for r in ln["refs"])
    check(3, "Uploaded BOM part numbers = the order of record (with the three approved substitutions)", not diff,
          "; ".join(diff) or f"all {len(rec)} designators; approved substitutions in it: {', '.join(subst)}")

    # 4 -----------------------------------------------------------------------------------
    from openpyxl import load_workbook
    ws = load_workbook(os.path.join(UP, "pcbway_bom.xlsx"), read_only=True)["BOM"]
    xrows = [[("" if v is None else str(v)) for v in row] for row in ws.iter_rows(values_only=True)]
    crows = list(csv.reader(io.StringIO(open(os.path.join(ROOT, "bom", "pcbway_bom.csv"), encoding="utf-8").read())))
    up_csv = open(os.path.join(UP, "pcbway_bom.csv"), encoding="utf-8").read() == \
        open(os.path.join(ROOT, "bom", "pcbway_bom.csv"), encoding="utf-8").read()
    check(4, "BOM xlsx = BOM csv; header is PCBWay's", xrows == crows and up_csv and crows[0][:9] == G.BOM_HEADER[:9],
          f"{len(crows) - 1} rows; header {crows[0][:9]}")

    # 5 + 6 + 7 -----------------------------------------------------------------------------
    cpl_text = open(os.path.join(ROOT, "centroid", "pcbway_centroid.csv"), encoding="utf-8").read()
    cpl = list(csv.DictReader(io.StringIO(cpl_text)))
    up_same = open(os.path.join(UP, "pcbway_centroid.csv"), encoding="utf-8").read() == cpl_text
    layers = [r["Layer"] for r in cpl]
    top_first = layers == sorted(layers, key=lambda x: 0 if x == "Top" else 1) and set(layers) <= {"Top", "Bottom"}
    fitted = sorted((r for ln in lines if ln["type"] != "DNS" for r in ln["refs"]), key=kicad_board.natural_key)
    crefs = [r["Designator"] for r in cpl]
    side_ok = all(r["Layer"] == fps[r["Designator"]]["side"] for r in cpl if r["Designator"] in fps)
    check(5, "Centroid (one file, both sides) lists every fitted part once and nothing else",
          sorted(crefs, key=kicad_board.natural_key) == fitted and len(set(crefs)) == len(crefs) and side_ok
          and top_first and up_same,
          f"{len(crefs)} rows: top {layers.count('Top')}, bottom {layers.count('Bottom')} "
          f"({sum(1 for r in cpl if r['Type'] == 'SMD')} SMD, {sum(1 for r in cpl if r['Type'] != 'SMD')} through-hole); "
          f"fitted parts in the uploaded BOM {len(fitted)}; Layer = the footprint's side; top rows first; upload copy "
          "identical")

    val = lambda s: float(s.replace("mm", ""))  # noqa: E731
    x0, y0, x1, y1 = board["outline"]
    # centroid frame -> KiCad frame: X = x - x0, Y = y1 - y   (lower-left corner, Y up)
    kx = lambda r, c: val(r[c + " X"]) + x0  # noqa: E731
    ky = lambda r, c: y1 - val(r[c + " Y"])  # noqa: E731
    pos_path = os.path.join(ROOT, "centroid", "kicad_pos_reference.csv")
    if os.path.exists(pos_path):
        kp = {r["Ref"]: r for r in csv.DictReader(open(pos_path, encoding="utf-8"))}
        bad = []
        for r in cpl:
            k = kp.get(r["Designator"])
            if not k:
                bad.append(f"{r['Designator']} not in KiCad's position file")
                continue
            # KiCad's own file: PosX = x, PosY = -y (page origin)
            if abs(kx(r, "Ref") - float(k["PosX"])) > TOL or abs(ky(r, "Ref") + float(k["PosY"])) > TOL:
                bad.append(f"{r['Designator']} position")
            if r["Layer"].lower() != k["Side"].lower():
                bad.append(f"{r['Designator']} side")
            dr = (float(r["Rotation"]) - float(k["Rot"])) % 360.0
            if min(dr, 360 - dr) > 0.01:
                bad.append(f"{r['Designator']} rotation {r['Rotation']} vs {k['Rot']}")
        inside = all(-TOL <= val(r[c + " X"]) <= x1 - x0 + TOL and -TOL <= val(r[c + " Y"]) <= y1 - y0 + TOL
                     for r in cpl for c in ("Mid", "Pad"))
        check(6, "Centroid = KiCad's own position file, moved to the lower-left board corner", not bad and inside,
              "; ".join(bad) or f"{len(cpl)} parts: Ref X/Y + corner ({x0}, {y1}) = KiCad's position within {TOL} mm; "
              f"side and rotation identical; every Mid and Pad point lies on the board (0-{x1 - x0:.2f} x "
              f"0-{y1 - y0:.2f} mm)")
    else:
        check(6, "Centroid = KiCad's own position file", False, "centroid/kicad_pos_reference.csv missing: run "
              "export_pcbway.sh")

    bad = []
    for r in cpl:
        fp = fps[r["Designator"]]
        p1 = G.pin1(fp)
        if abs(kx(r, "Pad") - p1["abs_x"]) > TOL or abs(ky(r, "Pad") - p1["abs_y"]) > TOL:
            bad.append(f"{r['Designator']} pin 1")
        xs = [p["abs_x"] for p in fp["pads"]]
        ys = [p["abs_y"] for p in fp["pads"]]
        if abs(kx(r, "Mid") - (min(xs) + max(xs)) / 2) > TOL or abs(ky(r, "Mid") - (min(ys) + max(ys)) / 2) > TOL:
            bad.append(f"{r['Designator']} mid")
        if r["Type"] == "SMD" and (abs(val(r["Mid X"]) - val(r["Ref X"])) > 0.05 or
                                   abs(val(r["Mid Y"]) - val(r["Ref Y"])) > 0.05):
            bad.append(f"{r['Designator']} SMD centre is not the origin")
    d79 = {r["Designator"]: r for r in cpl if r["Designator"] in ("D7", "D9")}
    jacks_x = max(val(r["Ref X"]) for r in cpl if r["Designator"] in ("J4", "J5", "J6", "J7"))
    pad_nets = {ref: {p["num"]: p["net"] for p in fps[ref]["pads"]} for ref in ("D7", "D9")}
    cathode_ok = (pad_nets["D7"].get("1", "").endswith("SSR_LED_K") and pad_nets["D9"].get("1") == "AGND"
                  and pad_nets["D7"].get("2") == "-15VA" and pad_nets["D9"].get("2") == "-15VA")
    jack_edge_ok = len(d79) == 2 and cathode_ok and all(
        jacks_x < val(r["Pad X"]) < val(r["Mid X"]) for r in d79.values())
    check(7, "Pin 1 and centre positions; D7/D9 cathode toward the jack edge", not bad and jack_edge_ok,
          "; ".join(bad) or "pin 1 of every part at its pad; SMD centre = origin; D7 and D9 (bottom): pad 1 is the "
          "cathode by net (D7 SSR_LED_K, D9 AGND; anodes -15VA) and lies between the jacks (X <= "
          f"{jacks_x:.2f} mm) and the part centre, i.e. toward the jack edge")

    # 8 -----------------------------------------------------------------------------------
    odb_path = os.path.join(UP, "stage1_iv_odb.tgz")
    if os.path.exists(odb_path):
        z = TarAsZip(odb_path)
        comps = check_odb.odb_components(z)
        bad = []
        for ref, fp in fps.items():
            c = comps.get(ref)
            if c is None:
                if not fp["board_only"]:
                    bad.append(f"{ref} missing")
                continue
            side = "bottom" if fp["side"] == "Bottom" else "top"
            if c["side"] != side or abs(c["x"] - fp["x"]) > TOL or abs(c["y"] + fp["y"]) > TOL:
                bad.append(f"{ref} {c} vs board ({fp['x']}, {-fp['y']}, {side})")
        ol = check_odb.odb_outline(z)
        x0, y0, x1, y1 = board["outline"]
        size_ok = ol is not None and abs((ol[2] - ol[0]) - (x1 - x0)) < TOL and abs((ol[3] - ol[1]) - (y1 - y0)) < TOL
        nets = check_odb.odb_nets(z)
        brd_nets = {p["net"] for f in board["footprints"] for p in f["pads"] if p["net"]}
        miss_nets = sorted(n for n in brd_nets if n not in nets and not n.startswith("unconnected-"))
        g = zipfile.ZipFile(os.path.join(UP, "stage1_iv_gerbers.zip"))
        hits = {}
        for kind in ("PTH", "NPTH"):
            name = [n for n in g.namelist() if n.endswith(f"-{kind}.drl")][0]
            hits[kind] = sum(1 for line in g.read(name).decode().splitlines() if line.startswith("X"))
        odb_hits = {"PTH": check_odb.odb_drill_count(z, "drill_plated_f.cu-b.cu"),
                    "NPTH": check_odb.odb_drill_count(z, "drill_non-plated_f.cu-b.cu")}
        ok = not bad and size_ok and not miss_nets and odb_hits == hits
        check(8, "ODB++ .tgz matches the board", ok,
              f"{len(comps)} components, positions within {TOL} mm, outline "
              f"{ol[2] - ol[0]:.2f} x {ol[3] - ol[1]:.2f} mm, {len(nets)} nets (board nets missing: "
              f"{miss_nets or 'none'}); holes PTH {odb_hits['PTH']}, NPTH {odb_hits['NPTH']} (Gerber drill files: "
              f"{hits['PTH']}, {hits['NPTH']})" + ("; " + "; ".join(bad[:5]) if bad else ""))
    else:
        check(8, "ODB++ .tgz matches the board", False, "upload/stage1_iv_odb.tgz missing: run export_pcbway.sh")

    # 9 -----------------------------------------------------------------------------------
    a = os.path.join(UP, "stage1_iv_gerbers.zip")
    b = os.path.join(JLC, "upload", "stage1_iv_gerbers.zip")
    ha = hashlib.sha256(open(a, "rb").read()).hexdigest() if os.path.exists(a) else "missing"
    hb = hashlib.sha256(open(b, "rb").read()).hexdigest()
    check(9, "Gerber archive = the one already uploaded (JLCPCB package)", ha == hb, f"sha256 {ha[:16]}")

    # 10 ----------------------------------------------------------------------------------
    cnt = json.load(open(os.path.join(ROOT, "bom", "assembly_counts.json")))
    calc = G.counts(board)
    check(10, "\"Other Parameters\" numbers", cnt == calc and cnt["fitted_parts"] == len(cpl),
          f"unique parts {cnt['unique_parts']}, SMD {cnt['smd_parts']}, BGA/QFP {cnt['bga_qfp_parts']} "
          f"({', '.join(cnt['bga_qfp_refs'])}), through-hole {cnt['through_hole_parts']}")

    # 11 ----------------------------------------------------------------------------------
    try:
        import order_texts as T
        over = [f"{name} {len(text)}/{lim}" for name, text, lim in T.LIMITED if len(text) > lim]
        check(11, "Texts fit PCBWay's boxes", not over,
              "; ".join(over) or ", ".join(f"{name} {len(text)}/{lim}" for name, text, lim in T.LIMITED))
    except ImportError:
        check(11, "Texts fit PCBWay's boxes", False, "order_texts.py missing")

    # 12 ----------------------------------------------------------------------------------
    zp = os.path.join(UP, "stage1_iv_pcbway_upload.zip")
    if os.path.exists(zp):
        names = sorted(zipfile.ZipFile(zp).namelist())
        same = all(zipfile.ZipFile(zp).read(n) == open(os.path.join(UP, n), "rb").read() for n in names
                   if os.path.exists(os.path.join(UP, n)))
        check(12, "Upload archive", names == sorted(UPLOAD_SET) and same, f"{names}")
    else:
        check(12, "Upload archive", False, "upload/stage1_iv_pcbway_upload.zip missing: run build_all.sh")

    # 13 ----------------------------------------------------------------------------------
    live = os.path.join(JLC, "component_sourcing", "live_part_data.json")
    bad, n_checked = [], 0
    if os.path.exists(live):
        attrs = json.load(open(live))["parts"]
        for ln in lines:
            a = attrs.get(ln.get("lcsc") or "", {}).get("attributes")
            if not a:
                continue
            n_checked += 1
            bad += [f"{ln['mpn']}: {m}" for m in desc_vs_attributes(ln["desc"], a)]
    check(13, "BOM descriptions agree with the recorded part data", not bad and n_checked > 50,
          "; ".join(bad) or f"{n_checked} LCSC-listed lines: value, voltage, tolerance, dielectric, power as recorded "
          f"from JLCPCB/LCSC on 2026-12-02 (component_sourcing/live_part_data.json)")

    # 14 ----------------------------------------------------------------------------------
    g = zipfile.ZipFile(os.path.join(UP, "stage1_iv_gerbers.zip"))
    paste = {n: g.read(n).decode("utf-8", "replace") for n in g.namelist() if n.endswith((".gtp", ".gbp"))}
    dns = [r for ln in lines if ln["type"] == "DNS" for r in ln["refs"]]
    on_paste = [f"{r} in {n}" for n, t in paste.items() for r in dns if f"TO.C,{r}*" in t]
    have_paste_for = sorted({m for t in paste.values() for m in __import__("re").findall(r"TO\.C,([A-Z]+\d+)\*", t)},
                            key=kicad_board.natural_key)
    smd_fitted = [r for ln in lines if ln["type"] == "SMD" for r in ln["refs"]]
    no_paste = sorted(set(smd_fitted) - set(have_paste_for), key=kicad_board.natural_key)
    subs = [row for row in crows[1:] if row[7] != "DNS" and row[9] != "No"]
    check(14, "Stencil data: no paste on R14; paste for every SMD part; Substitutes = No", len(paste) == 2 and
          not on_paste and not no_paste and not subs,
          f"paste layers {sorted(paste)}; paste apertures for {len(have_paste_for)} parts, none for "
          f"{', '.join(dns)}{'; DNS on paste: ' + ', '.join(on_paste) if on_paste else ''}"
          f"{'; SMD parts without paste: ' + ', '.join(no_paste) if no_paste else ''}; Substitutes column No on "
          f"{len(crows) - 1 - len(subs) - len(dns)} fitted rows{'; not No: ' + str(len(subs)) if subs else ''}")

    # 15 ----------------------------------------------------------------------------------
    import re
    import order_texts as T
    texts = [T.NOTES_SUBTITLE, T.ASSEMBLY_DETAIL, T.PCB_REQUEST] + [m["text"] for m in T.MESSAGES]
    named = sorted({n for t in texts for n in re.findall(r"[\w.-]+\.(?:xlsx|csv|pdf|zip|tgz)\b", t)})
    missing = [n for n in named if not os.path.exists(os.path.join(UP, n))]
    check(15, "Every upload file named in the texts sent to PCBWay exists", not missing and bool(named),
          f"missing: {missing}" if missing else f"{', '.join(named)}")

    # 16 ----------------------------------------------------------------------------------
    guide = open(os.path.join(ROOT, "order_configuration.md"), encoding="utf-8").read()
    msgs = open(os.path.join(ROOT, "pcbway_support_messages.md"), encoding="utf-8").read()
    miss = [name for name in ("PCB_REQUEST", "SENSITIVE", "ASSEMBLY_DETAIL")
            if f"```\n{getattr(T, name)}\n```" not in guide
            or f"<!-- count:{name} -->{len(getattr(T, name))}<!-- /count -->" not in guide]
    miss += [f"message {m['n']}" for m in T.MESSAGES if m["text"] not in msgs]
    check(16, "Guide and messages carry the current texts word for word", not miss,
          "; ".join(miss) or "the three box texts (with their counts) in order_configuration.md; all "
          f"{len(T.MESSAGES)} messages in pcbway_support_messages.md")

    # 17 ----------------------------------------------------------------------------------
    import contextlib
    try:
        import make_quote_reply as Q
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ok17 = Q.check()
        detail17 = " ".join(buf.getvalue().split())
    except ImportError as e:            # xlrd missing
        ok17, detail17 = False, f"cannot read .xls ({e}); pip install xlrd"
    except FileNotFoundError as e:
        ok17, detail17 = False, f"reply file missing: {e}"
    check(17, "Quotation reply file = PCBWay's quotation plus the Customer Reply answers of order_texts", ok17,
          detail17.replace("PASS ", "", 1))

    fails = [r for r in results if r[2] != "PASS"]
    for n, name, st, detail in results:
        print(f"{n:2d} {st}  {name}: {detail}")
    print("ALL PASS" if not fails else f"{len(fails)} FAILED")
    if "--md" in argv:
        md = ["# PCBWay file checks", "",
              "Generated by `scripts/check_pcbway.py --md`. Pure Python; reads the board of record and the files in "
              "`upload/`.", "", "| # | Check | Result | Detail |", "|---|---|---|---|"]
        md += [f"| {n} | {name} | **{st}** | {detail} |" for n, name, st, detail in results]
        md += ["", "ALL PASS" if not fails else f"{len(fails)} FAILED", ""]
        os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
        open(os.path.join(ROOT, "reports", "pcbway_file_checks.md"), "w", encoding="utf-8").write("\n".join(md))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
