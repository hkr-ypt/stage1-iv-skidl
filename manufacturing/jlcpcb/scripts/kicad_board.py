"""Minimal reader for a .kicad_pcb file: footprints, their attributes and pads.

Pure Python (no KiCad needed), so the BOM/CPL generator and the validator run
anywhere. Geometry conventions are KiCad's: millimetres, +x right, +y DOWN,
footprint orientation positive = counter-clockwise as seen from the top.
"""
from __future__ import annotations

import math
import re

_TOK = re.compile(r'\(|\)|"(?:[^"\\]|\\.)*"|[^\s()]+')


def parse_sexpr(text: str):
    stack = [[]]
    for m in _TOK.finditer(text):
        t = m.group(0)
        if t == "(":
            new = []
            stack[-1].append(new)
            stack.append(new)
        elif t == ")":
            stack.pop()
        else:
            if t[0] == '"':
                t = t[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            stack[-1].append(t)
    return stack[0][0]


def _find(node, key):
    return [c for c in node if isinstance(c, list) and c and c[0] == key]


def rv(a_deg: float, x: float, y: float):
    """Rotate (x, y) by a_deg counter-clockwise as seen on screen (y-down axes)."""
    a = math.radians(a_deg)
    return (x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a))


def load(path: str) -> dict:
    """-> {"outline": (x0, y0, x1, y1), "footprints": [ {...} ]}"""
    pcb = parse_sexpr(open(path, encoding="utf-8").read())
    fps = []
    for fp in _find(pcb, "footprint"):
        at = _find(fp, "at")[0]
        x, y = float(at[1]), float(at[2])
        rot = float(at[3]) if len(at) > 3 else 0.0
        props = {p[1]: p[2] for p in _find(fp, "property")}
        attr = _find(fp, "attr")
        attrs = list(attr[0][1:]) if attr else []
        layer = _find(fp, "layer")[0][1]
        pads = []
        for p in _find(fp, "pad"):
            pa = _find(p, "at")[0]
            px, py = float(pa[1]), float(pa[2])
            prot = float(pa[3]) if len(pa) > 3 else 0.0
            size = _find(p, "size")[0]
            net = _find(p, "net")
            drill = _find(p, "drill")
            ax, ay = rv(rot, px, py)
            pads.append(dict(num=p[1], type=p[2], shape=p[3], x=px, y=py, rot=prot,
                             w=float(size[1]), h=float(size[2]),
                             abs_x=x + ax, abs_y=y + ay,
                             net=net[0][2] if net else None,
                             drill=[d for d in drill[0][1:] if not isinstance(d, list)] if drill else None,
                             layers=list(_find(p, "layers")[0][1:])))
        fps.append(dict(ref=props.get("Reference"), value=props.get("Value"), fp=fp[1],
                        layer=layer, side="Bottom" if layer == "B.Cu" else "Top",
                        x=x, y=y, rot=rot, attrs=attrs,
                        dnp="dnp" in attrs, exclude_from_bom="exclude_from_bom" in attrs,
                        exclude_from_pos="exclude_from_pos_files" in attrs,
                        board_only="board_only" in attrs,
                        mount="tht" if "through_hole" in attrs else ("smd" if "smd" in attrs else "other"),
                        mpn=props.get("MPN"), pads=pads))
    outline = None
    for r in _find(pcb, "gr_rect"):
        if _find(r, "layer")[0][1] == "Edge.Cuts":
            s, e = _find(r, "start")[0], _find(r, "end")[0]
            outline = (min(float(s[1]), float(e[1])), min(float(s[2]), float(e[2])),
                       max(float(s[1]), float(e[1])), max(float(s[2]), float(e[2])))
    return dict(outline=outline, footprints=fps)


def natural_key(ref: str):
    m = re.match(r"([A-Za-z#]+)(\d+)", ref)
    return (m.group(1), int(m.group(2))) if m else (ref, 0)
