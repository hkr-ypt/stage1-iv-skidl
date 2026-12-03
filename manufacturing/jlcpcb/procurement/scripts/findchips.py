#!/usr/bin/env python3
"""Distributor stock and price for a manufacturer part number, from FindChips.

    python3 findchips.py PR02000201000FA100 [MPN ...] [--json] [--all]

Reads https://www.findchips.com/search/<MPN> (a public distributor aggregator
run by Supplyframe) and prints, per distributor row: whether FindChips marks
the distributor as authorized, the part number and maker the distributor
lists, stock, price breaks (quantity: unit price) and the distributor's own
product URL. Rows whose part number is not exactly the one asked for are
dropped unless --all is given.

This is the aggregator's snapshot, not the distributor's own page: confirm
stock and price on the distributor's page before paying.
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/126.0 Safari/537.36")


def fetch(mpn: str) -> str:
    url = "https://www.findchips.com/search/" + urllib.parse.quote(mpn, safe="")
    last = None
    for n in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en"})
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(3 * (n + 1))
    raise RuntimeError(f"{mpn}: {last}")


def clean_url(u: str) -> str:
    u = html.unescape(u)
    if u.startswith("//"):
        u = "https:" + u
    # drop the aggregator's campaign parameters, keep the product page
    p = urllib.parse.urlsplit(u)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query)
         if not re.match(r"(?i)^(cmp|utm_|qs$|ref|src|wt\.|mkwid|pid$|aid|source|partner|cm_mmc|s_kwcid|countrycode|currencycode)", k)]
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, urllib.parse.urlencode(q), ""))


def parse(mpn: str, page: str, exact_only: bool = True) -> list:
    rows = []
    norm = lambda s: re.sub(r"[^A-Z0-9]", "", s.upper())  # noqa: E731
    for blk in re.split(r'<div id="list\d+" class="distributor-results', page)[1:]:
        name = re.search(r'data-distributor_name="([^"]*)"', blk)
        auth = "Authorized Distributor" in blk[:6000]
        for tr in re.findall(r"<tr data-id=.*?</tr>", blk, re.S):
            g = lambda k: (re.search(k + r'="([^"]*)"', tr) or [None, ""])[1]  # noqa: E731
            pn = html.unescape(g("data-mfrpartnumber"))
            if exact_only and norm(pn) != norm(mpn):
                continue
            try:
                prices = [(int(q), cur, float(p)) for q, cur, p in json.loads(html.unescape(g("data-price")) or "[]")]
            except Exception:  # noqa: BLE001
                prices = []
            link = re.search(r'<div class="part-name">\s*<a[^>]*href="([^"]*)"', tr)
            desc = re.search(r'<span class="td-description[^"]*">(.*?)</span>', tr, re.S)
            stock_txt = re.search(r'<td class="td-stock">(.*?)</td>', tr, re.S)
            rows.append(dict(distributor=html.unescape(name.group(1)) if name else "?", authorized=auth,
                             mpn=pn, manufacturer=html.unescape(g("data-mfr")),
                             stock=int(g("data-instock") or 0),
                             stock_text=re.sub(r"<[^>]+>|\s+", " ", stock_txt.group(1)).strip()[:80] if stock_txt else "",
                             moq=min((q for q, _, _ in prices), default=None),
                             price_breaks=sorted(prices),
                             description=re.sub(r"\s+", " ", html.unescape(desc.group(1))).strip()[:120] if desc else "",
                             url=clean_url(link.group(1)) if link else ""))
    return rows


def main(argv) -> int:
    mpns = [a for a in argv if not a.startswith("--")]
    out = {}
    for m in mpns:
        rows = parse(m, fetch(m), exact_only="--all" not in argv)
        out[m] = rows
        if "--json" in argv:
            continue
        print(f"== {m}: {len(rows)} distributor rows   (FindChips, read {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})")
        for r in sorted(rows, key=lambda r: (not r["authorized"], -r["stock"])):
            pb = ", ".join(f"{q}: {p:g} {c}" for q, c, p in r["price_breaks"][:5])
            print(f'  {"AUTH" if r["authorized"] else "    "} {r["distributor"][:26]:26s} stock {r["stock"]:>7} | moq {r["moq"]} | {pb}')
            print(f'       {r["mpn"]} / {r["manufacturer"][:28]} | {r["description"][:70]}\n       {r["url"][:150]}')
    if "--json" in argv:
        json.dump(out, sys.stdout, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
