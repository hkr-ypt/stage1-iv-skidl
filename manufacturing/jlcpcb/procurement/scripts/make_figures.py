#!/usr/bin/env python3
"""Draw the placement figures used by manual_installation_guide.md.

Two steps, because KiCad's Python (pcbnew) and matplotlib usually live in
different interpreters:

    python3 make_figures.py --dump board_geometry.json   # the Python that has KiCad 10's pcbnew module
    python3 make_figures.py --plot board_geometry.json   # a Python that has matplotlib

Output: ../images/*.png. Every figure is the board seen from the TOP
(component side), in KiCad millimetre coordinates, y increasing downward.
Gold = copper pads, white = silkscreen, light blue = fabrication-layer
outlines and text, red outline = the part being fitted.
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
IMG = os.path.join(HERE, "..", "images")


def dump(path):
    import pcbnew
    b = pcbnew.LoadBoard(os.path.join(REPO, "stage1_iv.kicad_pcb"))
    mm = pcbnew.ToMM
    out = {"pads": [], "gfx": [], "fps": []}

    def polys(sps):
        return [[(mm(o.CPoint(j).x), mm(o.CPoint(j).y)) for j in range(o.PointCount())]
                for o in (sps.Outline(i) for i in range(sps.OutlineCount()))]

    for fp in b.GetFootprints():
        ref = fp.GetReference()
        out["fps"].append(dict(ref=ref, x=mm(fp.GetPosition().x), y=mm(fp.GetPosition().y), flipped=fp.IsFlipped()))
        for p in fp.Pads():
            for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
                if not p.IsOnLayer(layer):
                    continue
                sps = pcbnew.SHAPE_POLY_SET()
                p.TransformShapeToPolygon(sps, layer, 0, pcbnew.FromMM(0.01), pcbnew.ERROR_INSIDE)
                out["pads"].append(dict(ref=ref, num=p.GetNumber(), net=p.GetNetname(), layer=b.GetLayerName(layer),
                                        x=mm(p.GetPosition().x), y=mm(p.GetPosition().y), poly=polys(sps),
                                        drill=mm(p.GetDrillSize().x)))
        for d in fp.GraphicalItems():
            ln = b.GetLayerName(d.GetLayer())
            if ("Silk" in ln or "Fab" in ln) and d.GetClass() == "PCB_SHAPE":
                sps = pcbnew.SHAPE_POLY_SET()
                d.TransformShapeToPolygon(sps, d.GetLayer(), 0, pcbnew.FromMM(0.01), pcbnew.ERROR_INSIDE)
                out["gfx"].append(dict(ref=ref, layer=ln, poly=polys(sps)))
    for d in b.GetDrawings():
        ln = b.GetLayerName(d.GetLayer())
        if d.GetClass() == "PCB_SHAPE" and ("Silk" in ln or "Edge" in ln):
            sps = pcbnew.SHAPE_POLY_SET()
            d.TransformShapeToPolygon(sps, d.GetLayer(), 0, pcbnew.FromMM(0.01), pcbnew.ERROR_INSIDE)
            out["gfx"].append(dict(ref="", layer=ln, poly=polys(sps)))
        elif "TEXT" in d.GetClass() and "Silk" in ln:
            out["gfx"].append(dict(ref="", layer=ln, text=d.GetText(), x=mm(d.GetPosition().x), y=mm(d.GetPosition().y)))
    json.dump(out, open(path, "w"))
    print("wrote", path)


MANUAL = ["F1", "F2", "J1", "J4", "J5", "J6", "J7", "R10", "R30", "SW1", "U6", "U7"]
# name, side, x0, y0, x1, y1, highlighted refs, pixels per mm, caption
VIEWS = [
    ("overview_top", "top", 68, 31.5, 178, 96.5, MANUAL, 13, "All twelve hand-fitted positions (red)"),
    ("u6_r10_f2_j7", "top", 70, 32, 117, 53, ["U6", "R10", "F2", "J7"], 30, "U6, R10, F2, J7 (top-left corner)"),
    ("u7_f1_j5", "top", 70, 73, 113, 95.5, ["U7", "F1", "J5"], 30, "U7, F1, J5 (bottom-left corner)"),
    ("r30_u12_j4_j6", "top", 70, 50, 100, 80, ["R30", "J4", "J6"], 30, "R30 beside U12, with J4 and J6"),
    ("j1", "top", 148, 32, 177, 50, ["J1"], 34, "J1 bench-supply terminal block (top-right corner)"),
    ("sw1", "top", 152, 62, 177, 80, ["SW1"], 34, "SW1 reset switch"),
    ("u6_bottom", "bottom", 88, 38, 112, 54, ["U6"], 40, "Solder side under U6: R11 across the gain pins (view from the TOP, through the board)"),
    ("u7_bottom", "bottom", 94, 72, 114, 90, ["U7"], 40, "Solder side under U7: empty R14 pads and R13 (view from the TOP, through the board)"),
    ("wash_zones", "top", 68, 31.5, 178, 96.5, ["U2", "U3", "U4", "U5", "U6", "U7", "U11", "R7", "C14", "R12", "R32", "R33", "R35",
                                              "R37", "C48", "D6", "J3", "LED1", "Y1", "Y2", "C5", "C6", "C7", "C8"], 13,
     "Wash zones for the owner's IPA wash (post_pcba_cleaning_sop.md step 3)"),
]
# overlays of the wash_zones figure: (x0, x1, colour, label)
ZONES = [(69.25, 138.0, "#3aa0ff", "FLOOD-AND-FLUSH ZONE, both sides\n(analog section: every high-impedance node is here)"),
         (138.0, 152.0, "#bbbbbb", "let nothing pool\nhere"),
         (152.0, 176.5, "#ff9a30", "KEEP DRY: damp swab only\n(J3, J2, LED1, C5, C6;\nSW1 and J1 holes)")]


def plot(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    g = json.load(open(path))
    os.makedirs(IMG, exist_ok=True)
    side_of = {f["ref"]: ("bottom" if f["flipped"] else "top") for f in g["fps"]}
    pos = {f["ref"]: (f["x"], f["y"]) for f in g["fps"]}
    acc = {}
    for p in g["pads"]:
        acc.setdefault(p["ref"], []).append((p["x"], p["y"]))
    for ref, pts in acc.items():      # label at the middle of the part, not at its pin-1 origin
        pos[ref] = (sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts))
    single = {ref for ref, pts in acc.items() if len(set(pts)) == 1}
    for name, side, x0, y0, x1, y1, hi, ppm, caption in VIEWS:
        cu = "F.Cu" if side == "top" else "B.Cu"
        pre = "F." if side == "top" else "B."
        fig, ax = plt.subplots(figsize=((x1 - x0) * ppm / 100, (y1 - y0) * ppm / 100), dpi=100)
        ax.set_facecolor("#0d3a16")
        big = name in ("overview_top", "wash_zones")
        for p in g["pads"]:
            if p["layer"] != cu or not (x0 - 6 < p["x"] < x1 + 6 and y0 - 6 < p["y"] < y1 + 6):
                continue
            target = p["ref"] in hi
            for poly in p["poly"]:
                ax.add_patch(Polygon(poly, closed=True, fc="#d9b25a" if not target else "#f0d080",
                                     ec="#ff2020" if target else "none", lw=1.6 if target else 0, zorder=2))
            if p["drill"] > 0:
                ax.add_patch(plt.Circle((p["x"], p["y"]), p["drill"] / 2, fc="#111111", ec="none", zorder=3))
            inview = x0 <= p["x"] <= x1 and y0 <= p["y"] <= y1
            if not big and inview and (target or (x1 - x0) < 40):
                net = p["net"].split("/")[-1]
                if target:
                    lab = net if p["ref"] in single else f'{p["num"]}: {net}'
                    dy = 1.6 if p["ref"] in single else 0
                    ax.text(p["x"], p["y"] + dy, lab, fontsize=6.5, ha="center", va="center", color="#000000",
                            fontweight="bold", zorder=8, clip_on=True, bbox=dict(fc="#ffffffdd", ec="none", pad=0.6))
                elif p["ref"][0] in "RCDU":
                    ax.text(p["x"], p["y"], p["num"], fontsize=4.5, ha="center", va="center", color="#000000",
                            zorder=6, clip_on=True)
        for d in g["gfx"]:
            ln = d["layer"]
            if not (ln.startswith(pre) or "Edge" in ln):
                continue
            col = "#ffffff" if "Silk" in ln else ("#ffe000" if "Edge" in ln else "#66b6ff")
            if "poly" in d:
                for poly in d["poly"]:
                    if any(x0 - 2 <= x <= x1 + 2 and y0 - 2 <= y <= y1 + 2 for x, y in poly):
                        ax.add_patch(Polygon(poly, closed=True, fc=col, ec="none", alpha=0.95 if "Silk" in ln else 0.8, zorder=4))
            elif x0 <= d["x"] <= x1 and y0 <= d["y"] <= y1:
                ax.text(d["x"], d["y"], d["text"], fontsize=6 if not big else 4, color=col, ha="center", va="center", zorder=5, clip_on=True)
        for ref, (x, y) in pos.items():
            if not (x0 <= x <= x1 and y0 <= y <= y1) or ref.startswith(("TP", "H")) and big:
                continue
            if side_of[ref] != side and ref not in hi:
                continue
            if big and ref not in hi:
                continue
            yy = y - (1.6 if (ref in hi and ref in single and not big) else 0)
            ax.text(x, yy, ref, fontsize=(9 if big else 8) if ref in hi else 5.5,
                    color="#ff5050" if ref in hi else "#d0ffd0", ha="center", va="center", fontweight="bold", zorder=7,
                    clip_on=True, bbox=dict(fc="#000000aa", ec="none", pad=0.8))
        if name == "wash_zones":
            from matplotlib.patches import Rectangle
            for zx0, zx1, col, lab in ZONES:
                ax.add_patch(Rectangle((zx0, 32.75), zx1 - zx0, 62.25, fc=col, ec=col, alpha=0.22, lw=1.5, zorder=9))
                ax.text((zx0 + zx1) / 2, 93.2, lab, fontsize=6.5, ha="center", va="center", color="#ffffff", fontweight="bold",
                        zorder=10, bbox=dict(fc="#000000cc", ec=col, pad=1.5))
            ax.annotate("hold this edge UP", xy=(177.4, 64), xytext=(177.4, 80), rotation=90, fontsize=7, color="#ffffff",
                        ha="center", va="center", fontweight="bold", zorder=11, annotation_clip=False,
                        arrowprops=dict(arrowstyle="->", color="#ffffff", lw=1.5))
            ax.annotate("run-off leaves\nat this edge", xy=(68.6, 64), xytext=(68.6, 82), rotation=90, fontsize=7, color="#ffffff",
                        ha="center", va="center", fontweight="bold", zorder=11, annotation_clip=False,
                        arrowprops=dict(arrowstyle="->", color="#ffffff", lw=1.5))
        ax.set_xlim(x0, x1)
        ax.set_ylim(y1, y0)
        ax.set_aspect("equal")
        ax.tick_params(labelsize=6)
        ax.set_xlabel("board X (mm)", fontsize=6)
        ax.set_ylabel("board Y (mm)", fontsize=6)
        ax.set_title(caption + ("" if side == "top" else "") + "  [KiCad coordinates, seen from the top]", fontsize=7)
        fig.savefig(os.path.join(IMG, name + ".png"), bbox_inches="tight")
        plt.close(fig)
        print("wrote images/" + name + ".png")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--dump":
        dump(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "--plot":
        plot(sys.argv[2])
    else:
        print(__doc__)
        sys.exit(2)
