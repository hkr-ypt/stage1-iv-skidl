#!/usr/bin/env python3
"""Distributor stock of a Vishay part, from Vishay's own public inventory search.

    python3 vishay_stock.py 'PR02000201000F*' RS02B10R00BE12 [--json]
    python3 vishay_stock.py            # the two Vishay parts fitted by hand on this board

Reads https://www.vishay.com/search?query=<part>&type=inv ("Inventory Search
Powered by netCOMPONENTS"; a trailing * is a wildcard) and prints, per row:
part number, quantity, distributor, region (columns Part #, Quantity,
Distributor, Region) and the link to the distributor's
product page. The page gives no prices.

Why this exists: the FindChips pages read by findchips.py carry no DigiKey,
Mouser or TTI rows when fetched from a script, so "stock 0" there does not
mean a part cannot be bought. Vishay's page does list those distributors.
It is a snapshot fed by a third party: confirm stock, price and the minimum
quantity on the distributor's page before paying.
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
BOARD_PARTS = ["PR02000201000F*", "RS02B10R00B*"]


def text_of(fragment: str) -> str:
    t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def clean(url: str) -> str:
    return re.split(r"[?&](?:utm|WT\.|cmp=|CMP=)", html.unescape(url))[0]


def search(query: str) -> dict:
    url = "https://www.vishay.com/search?" + urllib.parse.urlencode({"query": query, "type": "inv"})
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en"})
    with urllib.request.urlopen(req, timeout=60) as r:
        page = r.read().decode("utf-8", "replace")
    rows = []
    for tr in re.findall(r"(?is)<tr[^>]*>(.*?)</tr>", page):
        cells = [text_of(c) for c in re.findall(r"(?is)<td[^>]*>(.*?)</td>", tr)]
        if len(cells) >= 4 and re.fullmatch(r"[\d,]+", cells[1] or "") and re.match(r"^[A-Z0-9][A-Z0-9\-./ ]{5,}$", cells[0] or ""):
            links = [clean(h) for h in re.findall(r'href="([^"]+)"', tr) if h.startswith("http")]
            rows.append(dict(part=cells[0], stock=int(cells[1].replace(",", "")), distributor=cells[2], region=cells[-1],
                             url=links[0] if links else ""))
    none = "none of our distributors has this part in stock" in text_of(page)
    return dict(query=query, url=url, read=time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), rows=rows,
                note="Vishay: 'none of our distributors has this part in stock'" if none and not rows else "")


def main(argv) -> int:
    parts = [a for a in argv if not a.startswith("--")] or BOARD_PARTS
    out = []
    for p in parts:
        try:
            res = search(p)
        except Exception as e:  # noqa: BLE001
            res = dict(query=p, url="", read="", rows=[], note=f"READ FAILED: {e}")
        out.append(res)
        if "--json" not in argv:
            print(f'== Vishay inventory search: {res["query"]}   (read {res["read"]})\n   {res["url"]}')
            if res["note"]:
                print("   " + res["note"])
            for r in res["rows"]:
                print(f'   {r["part"]:<24} {r["stock"]:>7}  {r["distributor"]} ({r["region"]})\n      {r["url"]}')
    if "--json" in argv:
        print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
