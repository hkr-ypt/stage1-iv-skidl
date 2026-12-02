#!/usr/bin/env python3
"""Draw the dimensioned side views used by manual_installation_guide.md.

    python3 make_diagrams.py        # needs matplotlib; writes ../images/*.png

These are drawn from numbers, not from the board file:
  jack_stack.png      section through a jack position with the Hirschmann BU 10 fitted
  r10_forming.png     R10 (RS-2B) lead form and height
  r30_forming.png     R30 (PR02) lead form, height and lean
Every dimension drawn is listed, with its source, in the guide next to the figure.
"""
from __future__ import annotations

import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "images")

FR4 = "#7aa35a"
CU = "#d9a521"
MASK = "#2f6b3a"
METAL = "#c9ccd1"
EDGE = "#30343b"
BODY = "#9a6b3f"
RED = "#c00000"


def dim(ax, x0, y0, x1, y1, text, off=(0, 0), ha="center", va="center", color="black", fs=8):
    ax.annotate("", xy=(x0, y0), xytext=(x1, y1), arrowprops=dict(arrowstyle="<->", color=color, lw=0.8))
    ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], text, ha=ha, va=va, fontsize=fs, color=color,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))


def note(ax, x, y, tx, ty, text, fs=8, ha="left"):
    ax.annotate(text, xy=(x, y), xytext=(tx, ty), fontsize=fs, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color="#555555", lw=0.7))


def jack_stack():
    """Section on the jack axis. y up = top (component) side. All mm."""
    t = 1.6                      # board
    cu = 0.18                    # copper drawn 5x too thick so that it shows
    r_hole, r_pad, r_pour = 6.1 / 2, 10.16 / 2, 5.38
    r_collar, h_collar = 7.5 / 2, 2.5
    r_thread, l_thread, l_lug = 6.0 / 2, 17.5, 2.0
    r_nut, h_nut = 8.0 / math.cos(math.radians(30)) / 2, 2.0
    W = 8.2
    fig, ax = plt.subplots(figsize=(9.6, 8.8), dpi=150)
    for s in (-1, 1):
        ax.add_patch(Rectangle((s * r_hole, -t), s * (W - r_hole), t, fc=FR4, ec=EDGE, lw=0.6))
        ax.add_patch(Rectangle((s * r_hole, -t - cu), s * cu, t + 2 * cu, fc=CU, ec="none"))        # plated barrel
        for yb in (0, -t - cu):   # top and bottom faces
            ax.add_patch(Rectangle((s * r_hole, yb), s * (r_pad - r_hole), cu, fc=CU, ec="none"))   # bare land
            ax.add_patch(Rectangle((s * r_pour, yb), s * (W - r_pour), cu, fc=CU, ec="none"))       # pour
            ax.add_patch(Rectangle((s * r_pad, yb + cu if yb == 0 else yb - 0.22), s * (W - r_pad), 0.22, fc=MASK, ec="none"))
            ax.add_patch(Rectangle((s * r_pad, yb), s * (r_pour - r_pad), cu, fc=MASK, ec="none"))  # mask in the 0.3 mm gap
    top = cu                     # the collar sits on the top land
    ax.add_patch(Rectangle((-r_collar, top), 2 * r_collar, h_collar, fc=METAL, ec=EDGE, lw=1.0))
    ax.add_patch(Rectangle((-r_thread, top - l_thread), 2 * r_thread, l_thread, fc=METAL, ec=EDGE, lw=1.0))
    for k in range(1, 23):       # thread
        y = top - k * 0.75
        ax.plot([-r_thread, r_thread], [y, y - 0.2], color="#8a8d93", lw=0.4)
    ax.add_patch(Polygon([(-r_thread, top - l_thread), (r_thread, top - l_thread), (0.9, top - l_thread - l_lug),
                          (-0.9, top - l_thread - l_lug)], closed=True, fc=METAL, ec=EDGE, lw=1.0))
    ax.add_patch(Rectangle((-2.0, top - 14.5), 4.0, 14.5 + h_collar, fc="white", ec=EDGE, lw=0.5, ls="--", alpha=0.55))
    y1 = -t - cu - h_nut
    for k, lab in enumerate(("nut 1", "nut 2")):
        yb = y1 - k * h_nut
        ax.add_patch(Rectangle((-r_nut, yb), 2 * r_nut, h_nut, fc="#aeb2b8", ec=EDGE, lw=1.0))
        ax.text(0, yb + h_nut / 2, lab, ha="center", va="center", fontsize=7)
    ax.text(0, top + h_collar / 2, "collar", ha="center", va="center", fontsize=7)
    dim(ax, -r_collar, 3.8, r_collar, 3.8, "collar 7.5")
    dim(ax, -r_pad, 5.0, r_pad, 5.0, "bare ENIG land 10.16, both faces")
    dim(ax, -r_pour, 6.2, r_pour, 6.2, "AGND pour starts at 10.76 (radius 5.38), under solder mask")
    for s in (-1, 1):
        ax.plot([s * r_pad, s * r_pad], [0.3, 5.2], color="#777777", lw=0.5, ls=":")
        ax.plot([s * r_pour, s * r_pour], [0.3, 6.4], color="#777777", lw=0.5, ls=":")
    dim(ax, W + 0.8, top, W + 0.8, top + h_collar, "2.5 above", off=(0.3, 0), ha="left")
    dim(ax, W + 0.8, 0.0, W + 0.8, -t, "board 1.6", off=(0.3, 0), ha="left")
    yend = top - l_thread - l_lug
    dim(ax, W + 3.6, -t, W + 3.6, yend, "17.9 below", off=(0.3, 0), ha="left")
    LX = -16.5
    note(ax, -r_collar + 0.1, top + 0.05, LX, 2.6, "contact 1: collar on\nthe top land\n(ring 0.70 mm wide)")
    note(ax, -r_nut + 0.5, -t - cu - 0.05, LX, -1.2, "contact 2: nut 1 on\nthe bottom land\n(ring 0.95 mm wide)")
    note(ax, -r_nut, y1 - h_nut / 2, LX, -5.6, "nuts: 8.0 across flats =\n9.24 across corners;\nnut 2 locks nut 1;\n0.6 N.m maximum (maker)")
    note(ax, -r_thread, -11.0, LX, -11.0, "thread M6 x 0.75 in the\n6.1 mm plated hole")
    note(ax, -0.5, yend + 0.5, LX, yend + 0.5, "solder lug: left free")
    note(ax, 0.0, top + h_collar, 6.5, 3.8, "4 mm socket", ha="left")
    note(ax, W - 1.2, top + 0.3, W + 0.8, 4.9, "solder mask\nover the pour", ha="left")
    ax.text(LX, 7.9, "J4-J7 with Hirschmann BU 10 (930147000): section on the jack axis, top side up, mm",
            fontsize=10, fontweight="bold", ha="left")
    ax.text(LX, yend - 1.4, "No washer anywhere. The nut thickness (about 2 mm) is scaled from the maker's drawing; it is not dimensioned.\n"
            "Copper is drawn about five times too thick so that the lands, the 0.3 mm gap and the pour can be seen.",
            fontsize=7.5, ha="left", va="top")
    ax.set_xlim(LX - 0.5, W + 9)
    ax.set_ylim(yend - 3.2, 8.6)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(os.path.join(IMG, "jack_stack.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def axial(name, title, pitch, body_len, body_dia, lead_dia, standoff, hole, lean_text=None, extra=()):
    """Side view of an axial resistor formed to its hole pitch. y up."""
    t = 1.6
    fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=150)
    half = pitch / 2
    ax.add_patch(Rectangle((-half - 6, -t), pitch + 12, t, fc=FR4, ec=EDGE, lw=0.6))
    yc = standoff + body_dia / 2
    ax.add_patch(Rectangle((-body_len / 2, standoff), body_len, body_dia, fc=BODY, ec=EDGE, lw=1.0))
    r = 1.0  # drawn bend radius
    for s in (-1, 1):
        ax.plot([s * body_len / 2, s * (half - r)], [yc, yc], color=EDGE, lw=2.2, solid_capstyle="butt")
        th = [math.radians(a) for a in range(0, 91, 10)]
        ax.plot([s * (half - r + r * math.sin(a)) for a in th], [yc - r + r * math.cos(a) for a in th], color=EDGE, lw=2.2)
        ax.plot([s * half, s * half], [yc - r, -t - 1.5], color=EDGE, lw=2.2, solid_capstyle="butt")
        ax.add_patch(Polygon([(s * half - 1.0, -t), (s * half + 1.0, -t), (s * half, -t - 0.9)], closed=True, fc=METAL, ec=EDGE, lw=0.5))
    dim(ax, -half, yc + body_dia / 2 + 2.2, half, yc + body_dia / 2 + 2.2, f"hole pitch {pitch:.2f}")
    dim(ax, -body_len / 2, yc + body_dia / 2 + 0.9, body_len / 2, yc + body_dia / 2 + 0.9, f"body {body_len:g} max")
    dim(ax, half + 3.2, 0, half + 3.2, standoff, f"{standoff:g} above the board", off=(0.5, 0), ha="left")
    dim(ax, -half - 3.0, standoff, -half - 3.0, standoff + body_dia, f"dia. {body_dia:g} max", off=(-0.4, 0), ha="right")
    gap = half - body_len / 2
    lines = [f"Lead {lead_dia:g} mm in {hole:g} mm holes; solder fillets on the bottom side" + (f"; {lean_text}." if lean_text else "."),
             f"{gap:.2f} mm from the end of a maximum-length body to the hole centre."] + list(extra)
    for k, line in enumerate(lines):
        ax.text(-half - 6, -t - 4.3 - 1.15 * k, line, fontsize=8, ha="left")
    ax.text(-half - 6, yc + body_dia / 2 + 4.0, title, fontsize=9, fontweight="bold", ha="left")
    ax.set_xlim(-half - 9.5, half + 13)
    ax.set_ylim(-t - 6.6 - 1.15 * len(extra), yc + body_dia / 2 + 5)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(os.path.join(IMG, name + ".png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    import diagram_dims as DD
    os.makedirs(IMG, exist_ok=True)
    jack_stack()
    for a in DD.AXIAL:
        axial(**a)
    print("wrote", ", ".join(["jack_stack.png"] + [a["name"] + ".png" for a in DD.AXIAL]))
