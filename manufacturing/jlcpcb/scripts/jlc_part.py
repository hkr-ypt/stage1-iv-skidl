#!/usr/bin/env python3
"""Look up parts on JLCPCB's public part-detail pages.

    python3 jlc_part.py C25804 C14663 ...        # human-readable
    python3 jlc_part.py --json C25804 ...        # machine-readable

Reads https://jlcpcb.com/partdetail/<LCSC code> (the same page a browser
shows) and extracts the fields the assembly service keys on: manufacturer
part number, manufacturer, package, description, library class (Basic /
Preferred Extended / Extended), assembly mode, stock, MSL, attributes and
the data-sheet link. Nothing is cached; every call is a live read.

No account, cookie or private API is used.
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko)"
URL = "https://jlcpcb.com/partdetail/{code}"


def fetch(code: str, tries: int = 4) -> str:
    last = None
    for n in range(tries):
        try:
            req = urllib.request.Request(URL.format(code=code),
                                         headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001 - network: retry, then report
            last = e
            time.sleep(2 * (n + 1))
    raise RuntimeError(f"{code}: fetch failed: {last}")


def _unescape(s: str) -> str:
    # The page embeds its data as JSON strings inside JS string literals.
    return s.replace('\\"', '"').replace("\\\\", "\\")


def _field(text: str, key: str, code: str | None = None):
    """First value of "key": in the flattened page data."""
    m = re.search(r'"%s":("(?:[^"\\]|\\.)*"|-?\d+(?:\.\d+)?|true|false|null)'
                  % re.escape(key), text)
    if not m:
        return None
    v = m.group(1)
    if v.startswith('"'):
        v = v[1:-1]
        try:
            v = json.loads('"%s"' % v)
        except Exception:  # noqa: BLE001
            pass
        if v in ("$undefined", ""):
            return None
        return v
    if v in ("true", "false"):
        return v == "true"
    if v == "null":
        return None
    return float(v) if "." in v else int(v)


def parse(code: str, html: str) -> dict:
    # Rejoin the streamed chunks: '"])</script><script>self.__next_f.push([1,"'
    flat = re.sub(r'"\]\)</script><script>self\.__next_f\.push\(\[1,"', "", html)
    flat = _unescape(flat)
    # The main record is the object that carries componentLibraryType for
    # this code; restrict to a window around it so related parts on the page
    # (other codes) do not leak in.
    anchor = None
    for m in re.finditer(r'"componentCode":"%s"' % re.escape(code), flat):
        win = flat[max(0, m.start() - 600): m.start() + 4000]
        if '"componentLibraryType"' in win:
            anchor = win
            break
    out = {"lcsc": code, "found": anchor is not None,
           "url": URL.format(code=code)}
    if anchor is None:
        t = re.search(r"<title>([^<]*)</title>", html)
        out["title"] = t.group(1) if t else None
        return out
    for k_out, k_in in [
        ("mpn", "componentModelEn"), ("manufacturer", "componentBrandEn"),
        ("package", "componentSpecificationEn"), ("description", "describe"),
        ("library_type_raw", "componentLibraryType"),
        ("preferred_flag", "preferredComponentFlag"),
        ("assembly_mode", "assemblyMode"),
        ("msl", "moistureSensitivityLevelEn"), ("xray_flag", "xrayFlag"),
        ("need_audit_flag", "needAuditFlag"),
        ("fixture_flag", "fixtureFlag"),
        ("special_component_fee", "specialComponentFee"),
        ("order_instruction", "orderInstructionEnglish"),
        ("datasheet", "dataManualUrl"),
    ]:
        out[k_out] = _field(anchor, k_in)
    raw = out.get("library_type_raw")
    pref = out.get("preferred_flag")
    if raw == "base":
        out["library_class"] = "Basic"
    elif raw == "expand":
        out["library_class"] = ("Preferred Extended" if pref is True
                                else "Extended")
    else:
        out["library_class"] = raw
    # Stock and ordering quantities: the purchase record for this code
    # (the one that carries overseasStockCount, the figure the public page
    # shows as "In Stock").
    stock = least = loss = None
    for m in re.finditer(r'\{"componentCode":"%s"' % re.escape(code), flat):
        win = flat[m.start(): m.start() + 2500]
        s = re.search(r'"overseasStockCount":(\d+)', win)
        if s:
            stock = int(s.group(1))
            lp = re.search(r'"leastPatchNumber":(\d+)', win)
            ln = re.search(r'"lossNumber":(\d+)', win)
            least = int(lp.group(1)) if lp else None
            loss = int(ln.group(1)) if ln else None
            break
    out["stock"] = stock
    out["min_placement_qty"] = least
    out["attrition_qty"] = loss
    attrs = {}
    for m in re.finditer(
            r'\{"attribute_name_en":"([^"]*)","component_code":"%s",'
            r'"attribute_value_name":"([^"]*)"\}' % re.escape(code), flat):
        attrs[m.group(1)] = m.group(2)
    out["attributes"] = attrs
    cat = re.search(r'"firstTypeNameEn":"([^"]*)".{0,120}?'
                    r'"secondTypeNameEn":"([^"]*)"', flat)
    if cat:
        out["category"] = f"{cat.group(1)} / {cat.group(2)}"
    return out


def lookup(code: str) -> dict:
    code = code.strip().upper()
    if not re.fullmatch(r"C\d+", code):
        raise ValueError(f"not an LCSC code: {code!r}")
    return parse(code, fetch(code))


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    codes = [a for a in argv if not a.startswith("--")]
    if not codes:
        print(__doc__)
        return 2
    rows = [lookup(c) for c in codes]
    if as_json:
        json.dump(rows, sys.stdout, indent=1, ensure_ascii=False)
        print()
        return 0
    for r in rows:
        if not r["found"]:
            print(f"{r['lcsc']}: NOT FOUND ({r.get('title')})")
            continue
        print(f"{r['lcsc']}: {r['mpn']} | {r['manufacturer']} | "
              f"{r['package']} | {r['library_class']} | "
              f"assembly={r['assembly_mode']} | stock={r['stock']} | "
              f"MSL={r['msl']}")
        print(f"    {r['description']}")
        if r["attributes"]:
            print("    " + "; ".join(f"{k}={v}"
                                     for k, v in r["attributes"].items()))
        print(f"    datasheet: {r['datasheet']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
