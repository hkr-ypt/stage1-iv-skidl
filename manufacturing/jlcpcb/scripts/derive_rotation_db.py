#!/usr/bin/env python3
"""Derive JLCPCB placement offsets per part from JLCPCB's own library footprints.

For every part in component_sourcing/sourcing.py that JLCPCB is to place, this
reads the footprint JLCPCB's library holds for that LCSC part (public EasyEDA
component API, the same data JLCPCB's placement preview draws) and compares
its pads, by pad number, with the pads of the KiCad footprint on the board.
The result is, per part:

  rot_offset   degrees to ADD to the KiCad orientation so that the JLCPCB
               library footprint, placed at that rotation, lands pad-on-pad
  dx, dy       where the JLCPCB footprint's origin sits in the KiCad
               footprint's own frame (mm, KiCad axes: +x right, +y down)
  rms          residual pad-centre mismatch after alignment (mm)

Output: cpl/rotation_db.json (committed; gen_bom_cpl.py reads only that file,
so the CPL is reproducible offline). Re-run this script to refresh or audit
the table against the live library:

    python3 derive_rotation_db.py            # rewrite cpl/rotation_db.json
    python3 derive_rotation_db.py --check    # compare live data with the file
    option: --cache DIR                      # keep the library reads there

Footprint data source: JLCEDA/EasyEDA Official Library
(https://lceda.cn/ , https://easyeda.com). Only pad-centre coordinates are
read, to compute the offsets above; no footprint is stored or redistributed.
"""
from __future__ import annotations

import json
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "component_sourcing"))
sys.path.insert(0, HERE)
import sourcing  # noqa: E402

API = "https://easyeda.com/api/products/{code}/components?version=6.4.19.5"
UA = "Mozilla/5.0 (X11; Linux x86_64)"
UNIT = 0.254  # EasyEDA canvas unit = 10 mil
DB = os.path.join(ROOT, "cpl", "rotation_db.json")

# Two-terminal polarised parts: KiCad pad 1 is the cathode (diodes, LED) or
# the positive terminal (capacitors). EasyEDA symbols name their pins; the
# names below identify which EasyEDA pad plays the role of KiCad pad 1.
KICAD_PAD1_ROLE = {"D": "K", "LED": "K", "C": "+"}
ROLE_NAMES = {"K": {"K", "C", "CATHODE", "-", "NEG"},
              "+": {"+", "P", "POS", "A", "ANODE"}}
OTHER_NAMES = {"K": {"A", "ANODE", "+", "POS"},
               "+": {"-", "N", "NEG", "K", "C", "CATHODE"}}


def fetch(code: str, cache: str | None) -> dict:
    if cache:
        p = os.path.join(cache, code + ".json")
        if os.path.exists(p):
            return json.load(open(p))
    last = None
    for n in range(4):
        try:
            req = urllib.request.Request(API.format(code=code), headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                d = json.load(r)
            break
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 * (n + 1))
    else:
        raise RuntimeError(f"{code}: {last}")
    if cache:
        os.makedirs(cache, exist_ok=True)
        json.dump(d, open(os.path.join(cache, code + ".json"), "w"))
    return d


def ee_pads(d: dict):
    pk = d["result"]["packageDetail"]
    ds = pk["dataStr"]
    ox, oy = float(ds["head"]["x"]), float(ds["head"]["y"])
    pads = []
    for s in ds["shape"]:
        if not s.startswith("PAD~"):
            continue
        f = s.split("~")
        pads.append(dict(num=f[8], x=(float(f[2]) - ox) * UNIT, y=(float(f[3]) - oy) * UNIT,
                         w=float(f[4]) * UNIT, h=float(f[5]) * UNIT, layer=f[6]))
    return pk.get("title"), pads


def ee_pin_names(d: dict) -> dict:
    """pad number -> pin name, from the EasyEDA schematic symbol."""
    out = {}
    try:
        for s in d["result"]["dataStr"]["shape"]:
            if not s.startswith("P~"):
                continue
            seg = s.split("^^")
            num = seg[0].split("~")[3]
            name = seg[3].split("~")[4] if len(seg) > 3 else ""
            out[num] = name.strip()
    except Exception:  # noqa: BLE001
        pass
    return out


def rv(a_deg: float, x: float, y: float):
    """Rotate by a_deg counter-clockwise AS SEEN ON SCREEN in y-down axes."""
    a = math.radians(a_deg)
    return (x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a))


def align(kpads: dict, epads: dict):
    """Best delta in {0,90,180,270} with EE = Rv(delta) K + t. Returns delta, t, rms, n."""
    common = [k for k in kpads if k in epads]
    if len(common) < 2:
        return None
    best = None
    for delta in (0, 90, 180, 270):
        rk = {k: rv(delta, *kpads[k]) for k in common}
        tx = sum(epads[k][0] - rk[k][0] for k in common) / len(common)
        ty = sum(epads[k][1] - rk[k][1] for k in common) / len(common)
        err = math.sqrt(sum((epads[k][0] - rk[k][0] - tx) ** 2 + (epads[k][1] - rk[k][1] - ty) ** 2
                            for k in common) / len(common))
        if best is None or err < best[2] - 1e-9:
            best = (delta, (tx, ty), err, len(common))
    return best


def align_geometry(kxy: list, exy: list):
    """Pin-number-agnostic fit (for parts whose pad numbering differs between
    the libraries): centre both pad sets on their bounding boxes and pick the
    rotation with the smallest nearest-neighbour mismatch."""
    def centre(pts):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        return ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    kc, ec = centre(kxy), centre(exy)
    best = None
    for delta in (0, 90, 180, 270):
        rk = [rv(delta, x - kc[0], y - kc[1]) for x, y in kxy]
        err = math.sqrt(sum(min((ex - ec[0] - x) ** 2 + (ey - ec[1] - y) ** 2 for ex, ey in exy)
                            for x, y in rk) / len(rk))
        if best is None or err < best[1] - 1e-6:
            best = (delta, err)
    delta, err = best
    rkc = rv(delta, *kc)
    return delta, (ec[0] - rkc[0], ec[1] - rkc[1]), err, len(kxy)


def centroid_by_num(pads):
    acc = {}
    for p in pads:
        acc.setdefault(p["num"], []).append((p["x"], p["y"]))
    return {k: (sum(x for x, _ in v) / len(v), sum(y for _, y in v) / len(v)) for k, v in acc.items()}


def analyse(board_fps: dict, cache: str | None):
    rows = {}
    for line in sourcing.LINES:
        if line["mode"] == "customer" or not line["lcsc"]:
            continue
        ref0 = line["refs"][0]
        fp = board_fps[ref0]
        key = f'{fp["fp"]}|{line["lcsc"]}'
        if key in rows:
            rows[key]["refs"] += line["refs"]
            continue
        # KiCad library-frame pad centres (undo the bottom-side mirror KiCad stores)
        sgn = -1.0 if fp["layer"] == "B.Cu" else 1.0
        kp = centroid_by_num([dict(num=p["num"], x=p["x"], y=sgn * p["y"]) for p in fp["pads"] if p["num"]])
        d = fetch(line["lcsc"], cache)
        title, epl = ee_pads(d)
        ep = centroid_by_num(epl)
        names = ee_pin_names(d)
        note = ""
        prefix = re.sub(r"\d+$", "", ref0)
        role = KICAD_PAD1_ROLE.get(prefix)
        polar2 = role and len(kp) == 2 and len(ep) == 2 and "TVS" not in line["comment"] and "SMBJ" not in line["comment"] \
            and (prefix != "C" or "CP_" in fp["fp"])
        if polar2:
            n1 = names.get("1", "").upper()
            n2 = names.get("2", "").upper()
            if n1 in ROLE_NAMES[role] and n2 not in ROLE_NAMES[role]:
                note = f"polarity by pin names: EasyEDA pad 1 = '{n1}' = KiCad pad 1 ({role})"
            elif n2 in ROLE_NAMES[role] and n1 not in ROLE_NAMES[role]:
                ep = {"1": ep["2"], "2": ep["1"]}
                note = f"polarity by pin names: EasyEDA pad 2 = '{n2}' plays KiCad pad 1 ({role}); numbers swapped"
            else:
                note = f"POLARITY NOT PROVEN by pin names (EasyEDA pins: 1='{n1}', 2='{n2}'); matched by pad number"
        # pads whose number is unique in BOTH libraries carry the alignment
        kcount = {}
        for p in fp["pads"]:
            kcount[p["num"]] = kcount.get(p["num"], 0) + 1
        ecount = {}
        for p in epl:
            ecount[p["num"]] = ecount.get(p["num"], 0) + 1
        ku = {k: v for k, v in kp.items() if kcount.get(k) == 1 and ecount.get(k, 1) == 1}
        res = align(ku, ep)
        if res is None or res[2] > 0.6:
            kxy = [(p["x"], sgn * p["y"]) for p in fp["pads"] if p["num"]]
            exy = [(p["x"], p["y"]) for p in epl]
            g = align_geometry(kxy, exy)
            if res is None or g[2] < res[2]:
                res = g
                note = (note + "; " if note else "") + "pad numbering differs between libraries: fitted on pad geometry"
        if res is None:
            rows[key] = dict(refs=list(line["refs"]), footprint=fp["fp"], lcsc=line["lcsc"], jlc_package=title,
                             rot_offset=None, dx=None, dy=None, rms=None, pads_matched=0,
                             note="pad numbers do not correspond; " + note)
            continue
        delta, (tx, ty), rms, n = res
        # Translation: centre of all pad centres on centre of all pad centres. A component is
        # placed centred on its land pattern, and the two libraries' land patterns differ in
        # size, so individual pads must not drag the origin (SOT-223: pins vs tab).
        kall = [(p["x"], sgn * p["y"]) for p in fp["pads"] if p["num"]]
        eall = [(p["x"], p["y"]) for p in epl]
        kc = ((min(x for x, _ in kall) + max(x for x, _ in kall)) / 2, (min(y for _, y in kall) + max(y for _, y in kall)) / 2)
        ec = ((min(x for x, _ in eall) + max(x for x, _ in eall)) / 2, (min(y for _, y in eall) + max(y for _, y in eall)) / 2)
        rkc = rv(delta, *kc)
        tx, ty = ec[0] - rkc[0], ec[1] - rkc[1]
        # EE = Rv(delta) K + t  ->  JLC rotation = KiCad rotation - delta ; origin of the JLC
        # footprint, expressed in the KiCad footprint frame, is -Rv(-delta) t.
        ox, oy = rv(-delta, -tx, -ty)
        sym = len(kp) == 2 and not polar2
        rows[key] = dict(refs=list(line["refs"]), footprint=fp["fp"], lcsc=line["lcsc"], jlc_package=title,
                         rot_offset=(-delta) % 360, dx=round(ox, 3), dy=round(oy, 3), rms=round(rms, 3),
                         pads_matched=n, kicad_pads=len(kp), jlc_pads=len(ep),
                         symmetric_two_terminal=bool(sym), note=note)
    return rows


def main(argv):
    cache = None
    if "--cache" in argv:
        cache = argv[argv.index("--cache") + 1]
    import kicad_board
    board = {f["ref"]: f for f in kicad_board.load(os.path.join(os.path.dirname(os.path.dirname(ROOT)), "stage1_iv.kicad_pcb"))["footprints"]}
    rows = analyse(board, cache)
    if "--check" in argv:
        old = json.load(open(DB))["parts"]
        bad = [k for k in rows if k not in old or any(old[k].get(f) != rows[k].get(f) for f in ("rot_offset", "dx", "dy"))]
        print("rotation_db.json matches the live library" if not bad else f"DIFFERS for: {bad}")
        return 1 if bad else 0
    out = {"_source": "Derived by scripts/derive_rotation_db.py from pad coordinates in the JLCEDA/EasyEDA Official Library "
                      "(https://lceda.cn/ , https://easyeda.com) and the KiCad footprints on the board.",
           "_convention": "CPL rotation, top = KiCad orientation + rot_offset; bottom = 180 - KiCad orientation + rot_offset. "
                          "dx, dy: JLCPCB footprint origin in the KiCad footprint frame (mm, +y down).",
           "parts": rows}
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    json.dump(out, open(DB, "w"), indent=1, sort_keys=True)
    for k, r in sorted(rows.items(), key=lambda kv: kv[1]["footprint"]):
        print(f'{r["footprint"].split(":")[1][:34]:34s} {r["lcsc"]:9s} {str(r["jlc_package"])[:34]:34s} off={r["rot_offset"]} '
              f'dx={r["dx"]} dy={r["dy"]} rms={r["rms"]} n={r["pads_matched"]}/{r.get("kicad_pads")}/{r.get("jlc_pads")} {r["note"][:70]}')
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
