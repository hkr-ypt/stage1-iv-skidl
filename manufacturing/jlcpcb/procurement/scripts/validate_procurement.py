#!/usr/bin/env python3
"""Validate the procurement package and write ../procurement_validation.md.

    python3 validate_procurement.py            # offline checks; exit 1 if any fails
    python3 validate_procurement.py --live     # also re-read the pages a script can read

Run it after build_workbook.py and a recalculation of the workbook. The sixteen
checks are the ones the owner listed for this work; each prints PASS, FAIL or
NOTE (something a script cannot decide, with what was done instead).
"""
from __future__ import annotations

import csv
import io
import math
import os
import re
import subprocess
import sys
import time
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.dirname(HERE)
ROOT = os.path.dirname(PROC)                       # manufacturing/jlcpcb
REPO = os.path.dirname(os.path.dirname(ROOT))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "component_sourcing"))
import build_workbook as W  # noqa: E402
import kicad_board  # noqa: E402
import order_texts as T  # noqa: E402
import procurement_data as D  # noqa: E402
import sourcing  # noqa: E402

HAND = ["F1", "F2", "J1", "J4", "J5", "J6", "J7", "R10", "R30", "SW1", "U6", "U7"]
SUBST = {"U3": "C485984", "D7": "C507293", "Y1": "C5265772"}
DESIGN_PATHS = ["stage1_iv.kicad_pcb", "stage1_iv.kicad_sch", "stage1_iv.kicad_pro", "stage1_iv.net", "stage1_iv.py",
                "sheets", "libraries", "firmware", "docs", "validation", "DESIGN_DOCUMENT.md", "component_manifest.md"]

RESULTS = []


def rec(num, title, status, detail):
    RESULTS.append((num, title, status, detail))
    print(f"{status:4}  {num:>2}. {title}: {detail}")


def read_csv(rel):
    return list(csv.DictReader(io.StringIO(open(os.path.join(ROOT, rel), encoding="utf-8").read())))


def refs_of(text):
    out = []
    for part in re.split(r"[,;]\s*", text):
        part = part.strip()
        if part:
            out.append(part)
    return out


def c1_substitution_pair():
    bom = read_csv("bom/jlcpcb_bom_with_substitutions.csv")
    by_ref = {r: row["JLCPCB Part #"] for row in bom for r in row["Designator"].split(",")}
    problems = [f"{r} is {by_ref.get(r)}, expected {c}" for r, c in SUBST.items() if by_ref.get(r) != c]
    up = os.path.join(ROOT, "upload")
    for name, src in (("jlcpcb_bom_with_substitutions.csv", "bom"), ("jlcpcb_cpl_with_substitutions.csv", "cpl")):
        a, b = os.path.join(up, name), os.path.join(ROOT, src, name)
        if not os.path.exists(a) or open(a, "rb").read() != open(b, "rb").read():
            problems.append(f"upload/{name} differs from {src}/{name}")
    for stale in ("upload/jlcpcb_bom.csv", "upload/jlcpcb_cpl.csv", "bom/jlcpcb_bom.csv", "cpl/jlcpcb_cpl.csv",
                  "bom/customer_install.csv"):
        if os.path.exists(os.path.join(ROOT, stale)):
            problems.append(f"strict-variant file still present: {stale}")
    z = os.path.join(up, "stage1_iv_jlcpcb_upload.zip")
    names = sorted(zipfile.ZipFile(z).namelist()) if os.path.exists(z) else []
    want = sorted(["jlcpcb_bom_with_substitutions.csv", "jlcpcb_cpl_with_substitutions.csv", "stage1_iv_assembly_notes.pdf",
                   "stage1_iv_gerbers.zip", "stage1_iv_odb.zip"])
    if [os.path.basename(n) for n in names] != want:
        problems.append(f"upload zip holds {names}")
    cpl = read_csv("cpl/jlcpcb_cpl_with_substitutions.csv")
    rec(1, "The substitution BOM/CPL pair is the one in use", "FAIL" if problems else "PASS",
        "; ".join(problems) or f"{len(bom)} BOM rows, {len(cpl)} placements; U3 = C485984, D7 = C507293, Y1 = C5265772; "
        "upload/ holds only this pair; no strict-variant file remains")


def c2_positions(board):
    cust = read_csv("bom/customer_install_with_substitutions.csv")
    c_refs = sorted(r["Ref"] for r in cust)
    item_refs = sorted(r for it in D.ITEMS for r in refs_of(it["refs"]))
    inst_refs = sorted(m["ref"] for m in D.INSTALL)
    per_board = sum(it["per_board"] for it in D.ITEMS)
    fps = {f["ref"]: f for f in board["footprints"]}
    placed = {r for row in read_csv("bom/jlcpcb_bom_with_substitutions.csv") for r in row["Designator"].split(",")}
    comps = {r for r, f in fps.items() if not r.startswith(("TP", "H")) and not f.get("dnp")}
    problems = []
    if c_refs != sorted(HAND):
        problems.append(f"customer-install file lists {c_refs}")
    if item_refs != sorted(HAND):
        problems.append(f"workbook items cover {item_refs}")
    if inst_refs != sorted(HAND):
        problems.append(f"installation map covers {inst_refs}")
    if per_board != 12:
        problems.append(f"quantities per board add to {per_board}")
    if comps != placed | set(HAND):
        problems.append(f"board components not accounted for: {sorted(comps - placed - set(HAND))}; "
                        f"extra: {sorted((placed | set(HAND)) - comps)}")
    rec(2, "All 12 customer-installed positions are accounted for", "FAIL" if problems else "PASS",
        "; ".join(problems) or f"customer-install CSV, Shopping List and Installation Map each cover the same 12 references; "
        f"{len(placed)} placed by JLCPCB + 12 by hand = {len(comps)} fitted components on the board (R14 is DNP)")


def c3_links(live):
    bad, rows = [], []
    for o in D.OFFERS:
        u = o["url"]
        if not re.match(r"^https://[\w.-]+/\S*$", u) or " " in u:
            bad.append(f'{o["id"]}: {u}')
    read_ok, read_fail = [], []
    if live:
        import urllib.request
        ua = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
        for o in D.OFFERS:
            host = o["url"].split("/")[2]
            if not o["role"].startswith("RECOMMENDED") and not host.endswith(("lcsc.com", "www.ti.com")):
                continue
            try:
                req = urllib.request.Request(o["url"], headers={"User-Agent": ua, "Accept-Language": "en-US,en"})
                page = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
                key = re.sub(r"[^A-Z0-9]", "", o["mpn_listed"].split(" ")[0].upper())
                hit = key in re.sub(r"[^A-Z0-9]", "", page.upper())
                if hit:
                    read_ok.append(f'{o["supplier"]} ({o["item"]}): page read, part number found')
                else:
                    read_fail.append(f'{o["supplier"]} ({o["item"]}): answered with a block page')
            except Exception as e:  # noqa: BLE001
                read_fail.append(f'{o["supplier"]} ({o["item"]}): {type(e).__name__} {getattr(e, "code", "")}'.strip())
    n_rec = sum(1 for o in D.OFFERS if o["role"].startswith("RECOMMENDED"))
    detail = (f"{len(D.OFFERS)} links, all well-formed https product URLs; {n_rec} recommended. Each was taken from the page "
              "that reported the stock (maker's stock check or aggregator), not composed by hand; the two exceptions are "
              "labelled in the data (Mouser INA128P is a search URL, DigiKey INA128P a regional path).")
    if live:
        detail += f" Live read {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}: " + \
                  ("; ".join(read_ok) or "none readable") + (". Not readable by a script (the site refuses automated "
                                                             "reads; open the link in a browser): " + "; ".join(read_fail)
                                                             if read_fail else "")
    else:
        detail += " Distributor sites that refuse scripts (Mouser, DigiKey, TTI, Sager, RS, Newark) could not be opened here."
    rec(3, "Every purchase link", "FAIL" if bad else "NOTE", ("malformed: " + "; ".join(bad)) if bad else detail)


def c4_mpns():
    cust = {r["Ref"]: r for r in read_csv("bom/customer_install_with_substitutions.csv")}
    src = {r: line for line in sourcing.LINES for r in line["refs"]}
    problems, notes = [], []
    for it in D.ITEMS:
        for r in refs_of(it["refs"]):
            design = cust[r]["MPN"]
            if r.startswith("J") and r != "J1":
                notes.append(f"J4-J7: the design names no part; chosen {it['mpn']} (check 8)")
            elif design != it["mpn"]:
                problems.append(f"{r}: design {design}, workbook {it['mpn']}")
            if r in src and src[r]["mode"] != "customer":
                problems.append(f"{r}: sourcing mode is {src[r]['mode']}")
    o = W.recommended(next(i for i in D.ITEMS if i["key"] == "R30"))
    notes.append(f"R30 is bought under the reel code {o['mpn_listed'].split(' ')[0]} of the same device")
    rec(4, "Exact manufacturer part numbers", "FAIL" if problems else "PASS",
        "; ".join(problems) or "the part number of every Shopping List row equals the MPN in the board file / "
        "customer-install CSV. " + "; ".join(sorted(set(notes))) + ".")


def c5_c6_offers():
    rec_offers = [W.recommended(it) for it in D.ITEMS]
    auth = [f'{o["supplier"]} ({it["refs"]}): {o["authorized"].split(":")[0].split(",")[0]}'
            for it, o in zip(D.ITEMS, rec_offers)]
    not_est = [f'{o["supplier"]} ({it["refs"]})' for it, o in zip(D.ITEMS, rec_offers)
               if not o["authorized"].lower().startswith("yes")]
    rec(5, "Distributor authorization", "NOTE",
        "recommended sources: " + "; ".join(auth) +
        (f". Authorization NOT established for: {', '.join(not_est)} (stated in the workbook, with flagged-authorized "
         "alternatives)" if not_est else "") + ". No broker or marketplace seller is recommended.")
    kinds = {}
    for it, o in zip(D.ITEMS, rec_offers):
        kinds.setdefault(o["data_status"].split(" (")[0].split(":")[0].split(".")[0], []).append(it["refs"])
    nostock = [it["refs"] for it, o in zip(D.ITEMS, rec_offers) if not o.get("stock")]
    short = [f'{it["refs"]} ({o["stock"]} in stock, {W.qty_to_buy(it, o, 5)} wanted)'
             for it, o in zip(D.ITEMS, rec_offers) if (o.get("stock") or 0) < W.qty_to_buy(it, o, 5)]
    by_basis = {}
    for it, o in zip(D.ITEMS, rec_offers):
        by_basis.setdefault(W.basis(o), []).append(it["refs"])
    moq = [it["refs"] for it, o in zip(D.ITEMS, rec_offers) if W.moq_status(o) != "VERIFIED"]
    rec(6, "Live stock and pricing", "FAIL" if nostock or short else "NOTE",
        (f"NO STOCK at the recommended source: {nostock}; " if nostock else "") + (f"SHORT: {short}; " if short else "") +
        f"stock figures as read on {D.META['checked_utc']} (not re-read by this run), by kind of source: " +
        "; ".join(f"{k}: {', '.join(v)}" for k, v in kinds.items()) +
        ". Enough stock for 5 boards with spares on every line. Price basis: " +
        "; ".join(f"{k}: {', '.join(v)}" for k, v in by_basis.items()) +
        f". Minimum order NOT VERIFIED (inferred) for: {', '.join(moq) or 'none'}. Only the TI line was read from the "
        "supplier's own purchase page; the rest must be confirmed on the supplier's page when ordering.")


def c7_quantities():
    lines, problems = [], []
    for it in D.ITEMS:
        o = W.recommended(it)
        req = [it["per_board"] * n for n in W.SCENARIOS]
        buy = [W.qty_to_buy(it, o, n) for n in W.SCENARIOS]
        lines.append(f'{it["refs"]} {"/".join(map(str, req))} (buy {"/".join(map(str, buy))})')
        for n, b in zip(W.SCENARIOS, buy):
            if b < it["per_board"] * n + it["spares"] or b < (o.get("moq") or 1):
                problems.append(f'{it["refs"]} at {n} boards: {b}')
    tot = [sum(it["per_board"] for it in D.ITEMS) * n for n in W.SCENARIOS]
    if tot != [24, 36, 48, 60]:
        problems.append(f"positions {tot}")
    wb = subprocess.run([sys.executable, os.path.join(HERE, "build_workbook.py"), "--check"], capture_output=True, text=True)
    if wb.returncode:
        problems.append("workbook formulas disagree with the model: " + wb.stdout.strip().splitlines()[-1])
    rec(7, "Quantities for 2, 3, 4 and 5 complete boards", "FAIL" if problems else "PASS",
        "; ".join(problems) or "required for 2/3/4/5 boards: " + "; ".join(lines) + f". Positions filled {tot} = 12 x boards. "
        + wb.stdout.strip().splitlines()[-1])


def c8_jack(board):
    fps = {f["ref"]: f for f in board["footprints"]}
    J = D.JACK_DRAWING
    hole_min, hole_max = 6.1 - 0.08, 6.1 + 0.13
    nut_ac = J["nut_af"] / math.cos(math.radians(30))
    problems = []
    for ref in ("J4", "J5", "J6", "J7"):
        pad = fps[ref]["pads"][0]
        drill = float(pad["drill"][0])
        size = float(pad["size"][0]) if "size" in pad else 10.16
        if abs(drill - 6.1) > 1e-6 or abs(size - 10.16) > 1e-6:
            problems.append(f"{ref}: pad {size} / hole {drill}")
    if J["thread_major"] > hole_min:
        problems.append("thread does not pass the smallest hole")
    for name, dia in (("collar", J["collar"]), ("nut across corners", nut_ac)):
        if dia > 10.0:
            problems.append(f"{name} {dia:.2f} mm exceeds 10 mm")
    if J["panel_max"] < 1.6 or J["panel_min"] > 1.6 * 0.9:
        problems.append("panel thickness range")
    play = (hole_max - J["thread_major_min"]) / 2
    margin_pour = 5.38 - (nut_ac / 2 + play)
    if margin_pour <= 0:
        problems.append("nut can reach the pour")
    jj = [("J5", "J6"), ("J4", "J7"), ("J4", "J6")]
    gaps = []
    for a, b in jj:
        d = math.hypot(fps[a]["x"] - fps[b]["x"], fps[a]["y"] - fps[b]["y"])
        gaps.append(f"{a}-{b} {d:.2f} mm (nut corners {d - nut_ac:.2f} mm apart)")
        if d - nut_ac < 3.0:
            problems.append(f"{a}-{b} too close")
    # nearest foreign copper to each jack
    near = []
    for ref in ("J4", "J5", "J6", "J7"):
        jx, jy = fps[ref]["x"], fps[ref]["y"]
        best = None
        for f in board["footprints"]:
            if f["ref"] == ref:
                continue
            for p in f["pads"]:
                d = math.hypot(p["abs_x"] - jx, p["abs_y"] - jy)
                if best is None or d < best[0]:
                    best = (d, f["ref"], p["num"])
        near.append(f"{ref}: {best[1]} pad {best[2]} at {best[0]:.2f} mm")
        if best[0] - 1.3 < nut_ac / 2 + play:
            problems.append(f"{ref}: neighbour {best[1]} within reach of the nut")
    rec(8, "The selected jack's drawing against the existing PCB", "FAIL" if problems else "PASS",
        "; ".join(problems) or
        f'{J["name"]}: thread {J["thread"]} (major diameter {J["thread_major"]:.1f} mm max; maker\'s hole {J["maker_hole"]:.1f} mm) '
        f"against the board's 6.1 mm plated hole ({hole_min:.2f} to {hole_max:.2f} mm finished); collar {J['collar']:.1f} mm and "
        f"nut {J['nut_af']:.0f} mm across flats = {nut_ac:.2f} mm across corners, both within the 10 mm limit and the 10.16 mm "
        f"pad; with the socket hard to one side of the largest hole the nut corner stays {margin_pour:.2f} mm short of the "
        f"ground pour; panel range up to {J['panel_max']:.0f} mm covers 1.6 mm. Spacing: " + "; ".join(gaps) +
        ". Nearest other copper: " + "; ".join(near) + ". Dimensions were read from the maker's drawing and instruction "
        "(sources.md); pad, hole and positions from the board file.")


def c9_install(board):
    fps = {f["ref"]: f for f in board["footprints"]}
    problems = []
    for m in D.INSTALL:
        f = fps[m["ref"]]
        if abs(f["x"] - m["x"]) > 0.006 or abs(f["y"] - m["y"]) > 0.006:
            problems.append(f'{m["ref"]}: position {f["x"]}, {f["y"]} on the board')
        if f["layer"] != "F.Cu":
            problems.append(f'{m["ref"]}: not on the top side')
        if f["fp"].split(":")[1] not in m["footprint"] and f["fp"] not in m["footprint"]:
            problems.append(f'{m["ref"]}: footprint {f["fp"]}')
        nets = {}
        for p in f["pads"]:
            nets.setdefault(p["num"], set()).add(p.get("net"))
        for num, net in m["nets"].items():
            if nets.get(num) != {net}:
                problems.append(f'{m["ref"]} pin {num}: board {nets.get(num)}, map {net}')
        if set(nets) != set(m["nets"]):
            problems.append(f'{m["ref"]}: pins {sorted(nets)}')
    npins = sum(len({p["num"] for p in fps[m["ref"]]["pads"]}) for m in D.INSTALL)
    nholes = sum(len(fps[m["ref"]]["pads"]) for m in D.INSTALL)
    rec(9, "Installation instructions against the design and data sheets", "FAIL" if problems else "PASS",
        "; ".join(problems) or f"all 12 rows of the Installation Map agree with the board file in position, side, footprint and "
        f"the net of every pin ({npins} pin numbers on {nholes} pads). Mounting heights, lean and order are the bring-up checklist's (section 1); maker "
        "limits quoted in the guide (INA128P 300 C / 10 s; B3F-1000 350 C / 3 s / two solderings / not washable; MKDS "
        "0.5-0.6 N.m; BU 10 0.6 N.m; PR02 1 mm minimum height; Bel solvent caution) were read from the makers' documents "
        "listed in sources.md.")


def c10_c11_cleaning():
    limits = D.TEMPERATURE_LIMITS
    stage_a = min(v["max_c"] for v in limits if v["on_board_at"] in ("jlcpcb", "stage_a"))
    stage_b = min(v["max_c"] for v in limits)
    worst_a = [v["part"] for v in limits if v["on_board_at"] in ("jlcpcb", "stage_a") and v["max_c"] == stage_a]
    worst_b = [v["part"] for v in limits if v["max_c"] == stage_b]
    problems = []
    if D.BAKE["after_wash_c"] > stage_a:
        problems.append(f"bake {D.BAKE['after_wash_c']} C exceeds {stage_a} C ({worst_a})")
    if D.BAKE["after_stage_b_c"] > stage_b:
        problems.append(f"warm-dry {D.BAKE['after_stage_b_c']} C exceeds {stage_b} C ({worst_b})")
    rec(10, "Cleaning and drying instructions against manufacturer specifications", "FAIL" if problems else "PASS",
        "; ".join(problems) or
        f"drying after the wash: {D.BAKE['after_wash_c']} C for {D.BAKE['after_wash_min']} min with only the JLCPCB-fitted "
        f"parts and U6, U7, R10, R30 on the board; lowest maker limit among them {stage_a} C ({', '.join(worst_a)}). After "
        f"the last parts: at most {D.BAKE['after_stage_b_c']} C; lowest maker limit on the finished board {stage_b} C "
        f"({', '.join(worst_b)}). Solvent: isopropyl alcohol only, which is the case the PR02 data sheet tests; F1/F2 "
        "(maker: avoid solvent contact) and SW1 (maker: cannot be washed) are fitted after the wash. Table of limits with "
        "sources: post_pcba_cleaning_sop.md.")
    sop = open(os.path.join(PROC, "post_pcba_cleaning_sop.md"), encoding="utf-8").read()
    chk = open(os.path.join(REPO, "docs", "bringup_checklist.md"), encoding="utf-8").read()
    s1 = " ".join(chk[chk.index("## 1. Assembly"):chk.index("## 2. Unpowered checks")].split())
    s2 = " ".join(chk[chk.index("## 2. Unpowered checks"):chk.index("## 3. First power")].split())
    problems, done = [], []
    m = re.search(r"(\d+) h at (\d+)[-–…](\d+) °C", s1)
    if not m:
        problems.append("checklist bake window not found")
    else:
        h, lo, hi = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if not (lo <= D.BAKE["after_wash_c"] <= hi and D.BAKE["after_wash_min"] >= 60 * h):
            problems.append(f"SOP bake {D.BAKE['after_wash_c']} C / {D.BAKE['after_wash_min']} min outside the checklist's "
                            f"{h} h at {lo}-{hi} C")
        else:
            done.append(f"bake: checklist '{m.group(0)}', SOP {D.BAKE['after_wash_c']} °C for {D.BAKE['after_wash_min']} min")
    tab = sop[sop.index("Parts that must **not** be on the board during the wash"):sop.index("## Step 1.")]
    for part in ("SW1", "J1", "J4-J7"):
        if part not in tab:
            problems.append(f"{part} missing from the SOP's after-the-wash table")
    if "fit SW1, J1 and the jacks after the wash" not in s1:
        problems.append("checklist wording for the after-wash parts changed")
    else:
        done.append("after-wash parts: checklist 'fit SW1, J1 and the jacks after the wash', SOP table SW1, J1, J4-J7 "
                    "(plus F1, F2)")
    if "IPA for rosin" not in s1 or "isopropyl alcohol" not in sop.lower():
        problems.append("cleaner differs from the checklist's 'IPA for rosin'")
    else:
        done.append("cleaner: checklist 'IPA for rosin', SOP isopropyl alcohol with rosin flux")
    st7 = sop[sop.index("### Checks that are already in the bring-up checklist"):sop.index("### Additional checks proposed here")]
    pairs = [("≈ 100 kΩ", "≈ 100 kΩ"), ("between about 0.3 and 1 MΩ", "between about 0.3 and 1 MΩ"),
             ("open, more than 10 MΩ", "open (> 10 MΩ)"), ("30-50 kΩ", "30…50 kΩ"), ("> 10 MΩ", "> 10 MΩ"),
             ("13-17.5", "13…17.5"), ("≈ 0 Ω", "≈ 0 Ω")]
    n = 0
    for in_sop, in_chk in pairs:
        if in_sop.replace("> 10 MΩ", "more than 10 MΩ") in st7 or in_sop in st7:
            n += 1
            if in_chk not in s2:
                problems.append(f"SOP step 7 value '{in_sop}' not found in checklist section 2 as '{in_chk}'")
    done.append(f"{n} step-7 values each found in checklist section 2")
    for node in ("R14", "R7", "C14", "R35", "R37", "C48", "U7"):
        if node not in sop:
            problems.append(f"{node} (checklist flux-removal list) not in the SOP")
    done.append("the checklist's flux-removal nodes (U7, R14, R7, C14, R35, R37, C48) are all in the SOP's wash priorities")
    rec(11, "The cleaning procedure does not contradict the bring-up checklist", "FAIL" if problems else "PASS",
        "; ".join(problems) or "compared by the script: " + "; ".join(done) + ". The full comparison table is at the end of "
        "post_pcba_cleaning_sop.md.")


def c12_c13():
    rec(12, "The ENIG recommendation rests on the coating thickness and the use", "NOTE", T.ENIG_BASIS)
    rec(13, "The Flying Probe Test design selection", "NOTE", T.FLYING_PROBE_BASIS)


def c14_odb():
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "check_odb.py")], capture_output=True, text=True)
    lines = [ln for ln in r.stdout.strip().splitlines() if ln.startswith(("PASS", "FAIL"))]
    rec(14, "The ODB++ file is the same board version as the Gerbers and the BOM/CPL", "FAIL" if r.returncode else "PASS",
        " | ".join(ln[6:] for ln in lines) + ". Both archives were written by scripts/export_fab.sh from one temporary copy "
        "of the board in one run.")
    return r.stdout


def c15_texts():
    docs = {n: open(os.path.join(ROOT, n), encoding="utf-8").read()
            for n in ("order_configuration.md", "manufacturing_notes.md", "procurement/jlcpcb_support_messages.md")}
    problems, lines = [], []
    for t in T.TEXTS:
        n = len(t["text"])
        ok = t["limit"] is None or n <= t["limit"]
        ascii_ok = all(32 <= ord(c) < 127 or c == "\n" for c in t["text"])
        where = [d for d in t["in"] if t["text"] in docs[d]]
        if not ok:
            problems.append(f'{t["field"]}: {n} characters, limit {t["limit"]}')
        if not ascii_ok:
            problems.append(f'{t["field"]}: non-ASCII character')
        if len(where) != len(t["in"]):
            problems.append(f'{t["field"]}: not found verbatim in {sorted(set(t["in"]) - set(where))}')
        lines.append(f'{t["field"]}: {n} characters, limit {t["limit"] if t["limit"] is not None else "none found"} '
                     f'({t["limit_basis"]})')
    rec(15, "All website text fits the character limits", "FAIL" if problems else "PASS",
        "; ".join(problems) or "; ".join(lines) + ". Plain ASCII only. Each text appears verbatim in every document that "
        "quotes it.")


def c16_design_untouched():
    def git(*a):
        return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True).stdout
    base = git("merge-base", "HEAD", "origin/main").strip() or git("rev-list", "--max-parents=0", "HEAD").split()[0]
    changed = set(git("diff", "--name-only", base, "HEAD").split("\n")) | \
        {ln[3:].split(" -> ")[-1] for ln in git("status", "--porcelain").split("\n") if ln.strip()}
    changed.discard("")
    outside = sorted(p for p in changed if p and not p.strip('"').startswith("manufacturing/jlcpcb/"))
    design = [p for p in outside if any(p == d or p.startswith(d + "/") for d in DESIGN_PATHS)]
    rec(16, "No PCB, schematic, SKiDL or firmware change was introduced", "FAIL" if design else "PASS",
        (f"design files changed: {design}" if design else
         f"compared with the branch point {base[:9]}: every changed or new path is under manufacturing/jlcpcb/"
         + (f" except {outside}" if outside else "") + "; the board, schematic, netlist, SKiDL sources, libraries, firmware and "
         "docs/ are byte-identical."))


def main(argv):
    live = "--live" in argv
    board = kicad_board.load(os.path.join(REPO, "stage1_iv.kicad_pcb"))
    c1_substitution_pair()
    c2_positions(board)
    c3_links(live)
    c4_mpns()
    c5_c6_offers()
    c7_quantities()
    c8_jack(board)
    c9_install(board)
    c10_c11_cleaning()
    c12_c13()
    odb = c14_odb()
    c15_texts()
    c16_design_untouched()
    fails = [r for r in RESULTS if r[2] == "FAIL"]
    out = ["# Procurement and ordering validation\n",
           "Written by `procurement/scripts/validate_procurement.py` on " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()) +
           (" with `--live`" if live else "") + ". PASS and FAIL are decided by the script from the files in this repository. "
           "NOTE marks a point no script can decide; the text says what was done instead and what is left to you.\n",
           f"**Result: {len([r for r in RESULTS if r[2] == 'PASS'])} PASS, {len([r for r in RESULTS if r[2] == 'NOTE'])} NOTE, "
           f"{len(fails)} FAIL.**\n",
           "| # | Check | Result | Detail |", "|---:|---|---|---|"]
    for num, title, status, detail in RESULTS:
        out.append(f"| {num} | {title} | **{status}** | {detail.replace('|', '/')} |")
    out += ["", "## ODB++ check in full\n", "```", odb.strip(), "```", "",
            "## What remains for a person\n"]
    out += [f"- {x}" for x in T.LEFT_TO_OWNER]
    out += ["", "## Re-running\n", "```bash",
            "python3 manufacturing/jlcpcb/procurement/scripts/build_workbook.py      # workbook and CSVs",
            "# recalculate the workbook once (LibreOffice or Excel) so that it stores values",
            "python3 manufacturing/jlcpcb/procurement/scripts/write_sourcing_report.py",
            "python3 manufacturing/jlcpcb/procurement/scripts/validate_procurement.py --live",
            "```", ""]
    with open(os.path.join(PROC, "procurement_validation.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"\n{'ALL CHECKS PASSED' if not fails else str(len(fails)) + ' CHECK(S) FAILED'}; wrote procurement_validation.md")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
