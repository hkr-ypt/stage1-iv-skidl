#!/usr/bin/env python3
"""Draw images/overview_pcbway.png: the board from the top, in the centroid's frame (mm from the lower-left
corner of the outline, Y up), with the 15 through-hole and mechanical positions marked by PCBWay work group:

  A  soldered before the cleaning: U5, J2, J3, U6, U7, R10, R30
  B  soldered by hand after the cleaning: F1, F2, SW1, J1
  M  mechanical, fitted last: J4-J7

    python3 make_overview.py        (needs matplotlib)

Pure Python board reading (manufacturing/jlcpcb/scripts/kicad_board.py); no KiCad needed.
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from pcbway_parts import BOARD, kicad_board  # noqa: E402

GROUPS = {
    "A": (["U5", "J2", "J3", "U6", "U7", "R10", "R30"], "#1f77b4", "A: before cleaning"),
    "B": (["F1", "F2", "SW1", "J1"], "#d62728", "B: by hand after cleaning"),
    "M": (["J4", "J5", "J6", "J7"], "#2ca02c", "M: mechanical, last"),
}


def main() -> int:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle

    b = kicad_board.load(BOARD)
    x0, y0, x1, y1 = b["outline"]
    fx = lambda x: x - x0  # noqa: E731
    fy = lambda y: y1 - y  # noqa: E731
    group_of = {r: g for g, (refs, _, _) in GROUPS.items() for r in refs}

    fig, ax = plt.subplots(figsize=(11, 6.6), dpi=150)
    ax.add_patch(Rectangle((0, 0), x1 - x0, y1 - y0, fill=True, facecolor="#e9f0e4", edgecolor="black", lw=1.2))
    for f in b["footprints"]:
        if f["board_only"] and not f["pads"]:
            continue
        g = group_of.get(f["ref"])
        top = f["side"] == "Top"
        for p in f["pads"]:
            w, h = p["w"], p["h"]
            rot = (f["rot"] + p["rot"]) % 180
            if 45 < rot < 135:
                w, h = h, w
            color = GROUPS[g][1] if g else ("#9a9a9a" if top else "#d8d8d8")
            kw = dict(facecolor=color, edgecolor="none", alpha=0.9 if g else 0.8, zorder=3 if g else 2)
            if p["shape"] == "circle":
                ax.add_patch(Circle((fx(p["abs_x"]), fy(p["abs_y"])), w / 2, **kw))
            else:
                ax.add_patch(Rectangle((fx(p["abs_x"]) - w / 2, fy(p["abs_y"]) - h / 2), w, h, **kw))
        if g:
            xs = [fx(p["abs_x"]) for p in f["pads"]]
            ys = [fy(p["abs_y"]) for p in f["pads"]]
            cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            ax.annotate(f'{f["ref"]} ({g})', (cx, max(ys) + 1.2), ha="center", va="bottom", fontsize=8,
                        color=GROUPS[g][1], weight="bold", zorder=5,
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
    for g, (_, color, label) in GROUPS.items():
        ax.plot([], [], "s", color=color, label=label)
    ax.plot([], [], "s", color="#9a9a9a", label="other pads, top")
    ax.plot([], [], "s", color="#d8d8d8", label="pads of bottom-side parts")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=5, fontsize=8, frameon=False)
    ax.set_xlim(-2, x1 - x0 + 2)
    ax.set_ylim(-2, y1 - y0 + 2)
    ax.set_aspect("equal")
    ax.set_xlabel("X (mm from the left board edge)")
    ax.set_ylabel("Y (mm from the bottom board edge)")
    ax.set_title("stage1-iv, top side: the 15 through-hole and mechanical positions (centroid frame)", fontsize=11)
    ax.grid(True, lw=0.3, alpha=0.5)
    out = os.path.join(ROOT, "images", "overview_pcbway.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.tight_layout()
    fig.savefig(out, metadata={"Software": None})
    print("wrote images/overview_pcbway.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
