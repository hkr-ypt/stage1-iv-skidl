#!/usr/bin/env python3
"""Write ../component_sourcing_report.md from procurement_data.py.

    python3 write_sourcing_report.py

The tables (what to buy, quantities and cost for 2 to 5 boards, every offer
looked at) are generated from the same data as the workbook, so the report
and the workbook cannot disagree. The prose per part is kept here.
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_workbook as W  # noqa: E402
import procurement_data as D  # noqa: E402

PROSE = {
    "INA128P": """\
**Status.** TI lists INA128P as ACTIVE; "Same as: INA128P.A, INA128PG4 - This part number is identical to the part
number listed above" (ti.com part page). Package quantity 50, tube.

**Where.** TI's own store is the only place where both stock and price could be read: 4,664 pieces (TI's store
inventory service) at USD 22.267 each for 1 to 99. Ordering needs a TI account, and the page mentions a per-part
purchase limit whose value is shown only after log-in: **confirm in a browser that the quantity you want is inside
it.** If it is not, DigiKey and Mouser are the two broad-line distributors on TI's authorized list; their pages refuse
automated reads, so their stock and price are not verified here. Rochester Electronics has 58,000 pieces but sells
from 25 pieces (USD 339.50), which beats TI only above about 15 pieces.

**Not a substitute: INA128PA.** TI's data sheet (SBOS051G, electrical characteristics): offset voltage RTI
±(50 + 500/G) µV max for the P grade against ±(125 + 1000/G) µV for the PA grade; offset drift ±(0.5 + 20/G)
against ±(1 + 20/G) µV/°C; common-mode rejection at G = 1 80 dB min against 73 dB. The PA parts (order codes
INA128PA, INA128PA.A) are marked "INA128P A". Brokers (Win Source and others)
list INA128P as well; TI gives no warranty or support for parts bought outside its authorized network, and they
are not used here.

**Handling.** Charged-device-model ESD rating ±50 V (TI §6.2): open the tube only at an ESD-safe bench.""",
    "PTC": """\
**Status.** Bel's product page marks the part as not discontinued. The order code decodes as 0ZRM series, 0010 =
0.10 A hold, F F = standard electrical and mechanical design, 1E = bulk, 3000 per box; 0ZRM0010FF2C is the same
device on tape (2000 per reel).

**Where.** One distributor has stock: Mouser, 3,733 pieces, as shown by the Stock Check panel on Bel's own product
page (read 2026-12-02 16:11 UTC; nine other distributors "No Stock"). Mouser's page could not be read by script, so
**the price and the minimum quantity must be confirmed there**; 3,733 is not a multiple of the 3000-piece box, so
pieces are probably sold, but that is an inference. The first figure in Bel's price list is USD 0.65, used in the
estimate as a labelled reference. If that stock goes, the only authorized path is a factory order: 3000 pieces
(about USD 667, Sager) or 2000 of the taped version 0ZRM0010FF2C (about USD 476, Avnet), lead time not shown. Bel's
data sheet does not show the taped version's lead form: if it is bought, check the leads against Fig. 1.

**Why no other 100 mA PTC will do.** The design's fault analysis for a source on J7 needs F2's minimum resistance
to be 3.0 Ω (`docs/final_audit.md`). Every in-stock alternative whose data sheet was read has 2.5 Ω: Bel
0ZRR0010FF1E, Bel 0ZRC0010FF1E, Bourns MF-R010. With 2.5 Ω the same formula gives about 15.4 W in R10 against its
15 W short-time rating. They are listed for the record only and are **not proposed**.""",
    "J1": """\
**Where.** Sager (flagged authorized by the aggregator; US stock 3,257 at USD 2.00, aggregator snapshot), in one
cart with SW1. Newark
(1,421) and TME (307) also hold it. LCSC has it at USD 0.84 (C5443561, 1,430 pieces) but ships from China, the
buyer paying duty and courier fees.

**Not from JLCPCB.** JLCPCB holds the part as assembly stock (C5443561) but does not sell loose parts: "the parts
won't be shipped separately to you" (JLCPCB help, global sourcing parts service). It is left off the assembly BOM
on purpose: the bring-up checklist fits J1 after the wash.""",
    "JACK": """\
**The choice.** Hirschmann Test & Measurement **BU 10, article 930147000**: a bare nickel-plated brass 4 mm socket
with an M6 x 0.75 thread and two hexagon nuts. Its manufacturer drawing and the manufacturer's operating
instruction BA403 give every dimension the design asked for (read 2026-12-02; the drawing itself was inspected, not
a distributor's description):

| Requirement of the design | BU 10 | Result |
|---|---|---|
| 4 mm socket | "ø 4", "4 mm system" | met |
| M6 thread | "M 6x0,75" | met |
| Passes the 6.1 mm plated hole (stud 6 mm or less) | maker's own mounting hole: "Ø 6.0 mm" (BA403) | met |
| Bearing metal 10 mm or less, top | collar "ø 7,5" | met |
| Bearing metal 10 mm or less, bottom | nut "AF 8" (BA403) = 9.24 mm across corners | met |
| Fits the 10.16 mm pad | 7.5 mm and 9.24 mm, both inside it | met |
| Board 1.6 mm | "till 11 mm wall thickness", no minimum | met |
| Electrical joint to the pad | metal collar and metal nut on the two faces of the plated pad | met |
| Insulating washers | none needed on the board; none to be added | - |

Tightening torque "max. 0.6 Nm" (BA403). The mounting stack on the board, clearances to every neighbour and the
checks are in `manual_installation_guide.md` §5. **On the board it fits the existing footprint with no change and no
hardware beyond the two nuts drawn with it** (the drawing and photograph show two nuts; the data sheet does not say
so in words: count them on receipt). Cost for four jacks: four sockets, nothing else (see the table below).

**What is not settled: the front panel.** The design carries the board's front edge "on the panel-mounted jacks"
(`docs/bringup_checklist.md` §1, `docs/final_corrections.md`), but no enclosure is defined in the repository
(`DESIGN_DOCUMENT.md`). With its two nuts a BU 10 clamps the board **or** a panel, not both. A panel needs, per
jack, a third M6 x 0.75 nut (8 mm across flats) or a spacer, and a check that panel + spacer + board + nuts fit in
the 17.5 mm thread; a metal panel also needs insulating bushings, or the insulated BUG 10 instead (the collars and
tails are at circuit potential). No orderable part number for a loose M6 x 0.75 nut was found; ordinary M6 nuts
(1.0 mm pitch) do not fit. This is an enclosure decision for you; it does not affect the PCB order, because the
hole and pad already suit either arrangement (`reports/unresolved_issues.md` 1.9).

**Also examined.** Hirschmann BUG 10 (insulated 10 mm head, fits, contact on the bottom face only, die-cast zinc);
BO 10 (collar diameter not dimensioned on its drawing, panel 1.5 mm minimum, no stock); Schuetzinger BU 404 /
BU 405 / BU 403 (fit on paper, but their maker asks for a panel of at least 1.5 mm, 0.1 mm under the nominal board); Hirschmann BIL 20 / BIL 30 (8 mm spigot, does not pass the hole), PKI 10 A (M4,
14 mm head); Pomona 3267 (1/4-32 thread, 6.35 mm, does not pass the hole); Staubli LB4-R/I (nut size not verified,
maker's hole 6.2 mm). Cal Test, Keystone and E-Z-Hook: no drawing could be read, so they are not candidates.

**Where.** RS Americas lists it (maker shown as Altech Corp) at USD 1.09 with 100 in stock, single pieces, US
stock: aggregator snapshot, RS's own page refused the script, and **its authorization is not established**. RS is
on your list of reputable distributors, which is why it is the recommended row; if its page does not show the
article as Hirschmann / Altech 930147000, or you want a flagged-authorized source, use Newark (5,107 in stock, US;
the listing says "Pk5" with a Canadian-dollar price, so read its selling unit and US price on the page) or TME
(flagged authorized, 1,895 at USD 1.17, ships from Poland).""",
    "R10": """\
**Order code.** RS02B = model RS-2B (3 W), 10R00 = 10.00 Ω, B = 0.1 %, E12 = lead-free, bulk (Vishay doc. 30204).
The other packaging and finish codes of the same resistor (…BE70, …BB12, …BS70) have no stock anywhere.

**Where.** In stock at three authorized distributors according to Vishay's own inventory search (read 2026-12-02
16:23 UTC): TTI 120, Mouser 119, DigiKey 96. None of their pages could be read by script, so **neither the price nor
the minimum quantity was read**; the estimate leaves R10 unpriced. For scale only: factory orders of 100 pieces are
USD 4.04 each at RS and USD 14.84 at Avnet. Mouser is recommended only because R30 and F1/F2 are bought there too. The earlier finding "stock 0, minimum 100" came
from an aggregator whose pages, as fetched by a script, do not include these three distributors.

**Trap.** RS02B10R00**F**E12 is the 1 % version, stocked everywhere and looking identical. It is not the part.""",
    "R30": """\
**The exact order code is not on any shelf.** PR02000201000FA100 (ammo pack of 1000): Vishay's inventory search
says "none of our distributors has this part in stock"; Avnet and Newark offer it only as a 1000-piece back-order
(about USD 104).

**The same resistor is in stock under its reel code.** Vishay's part-number table (doc. 28729) decodes the code
as: PR0200 (type/size) | variant 0 | wire type 2 = Cu 0.78 mm | TCR 0 = standard | 1000 = 100 Ω | **F = 1 %** |
**packaging** | 00. The packaging field is the only thing that differs:

| Order code | Packaging field | Meaning | Device |
|---|---|---|---|
| PR02000201000F**A1**00 | A1 | ammo pack, 1000 pieces, axial, taped | the design's code |
| PR02000201000F**R5**00 | R5 | reel, 5000 pieces, axial, taped | **the same resistor** |

The data sheet's wire table lists "A1, R5 | Axial | Cu | 0.78 mm" on one line: both codes are the straight-lead,
copper-wire, 2 W part. Mouser holds 2,535 pieces of …FR500 (Vishay inventory search, 16:23 UTC), the only stock of
a 1 % copper-lead 100 Ω PR02 at any Vishay distributor. **Recommendation: buy …FR500.** This is a packaging code of
the identical device and not a component substitution, but because the string differs from the BOM it is recorded
here and in the workbook ("Order code" column) rather than done silently.

**Not verified, and to be checked before paying:** that Mouser sells …FR500 in pieces (cut tape) and not only as a
full 5000-piece reel, and its price. Both are unknown: Mouser's page refuses automated reads, and the stock figure
of 2,535 (not a whole reel) only suggests piece sales. If Mouser sells only full reels, the path is the 1000-piece
back-order of …FA100 (Avnet, about USD 104, lead time not shown), which the workbook would then flag as a minimum
far above need.

**Never.** …JA100 / …JR500 (5 %): forbidden by the design (the fault envelope exceeds 2 W) and stocked everywhere,
so easy to buy by mistake. Any PR02 with FeCu leads (wire-type digit 3 or 4): a 1.3 W part.

**Looked at and not proposed.** Vishay CPF2100R00FKE14 (2 W at 70 °C, 1 %, fits the footprint; lead material not
confirmed as copper, ±100 ppm/°C instead of ±250, no overload data comparable to the PR02's) and Yageo
FMP200FRF52-100R (data sheet not read). Neither is needed while the …FR500 stock exists, and neither may be fitted
without re-running the design's fault calculation.""",
    "SW1": """\
**Maker name.** Authorized distributors now list B3F-1000 under "Aratas" (the former Omron electronic-components
business; Avnet's and Newark's own URLs say "aratas (formerly omron components)"). The part number and the data
sheets, still Omron-branded, are unchanged.

**Where.** Sager (18,369 at USD 0.2005), with J1. Newark, TME, Avnet and Heilind also hold it. LCSC C93157 is
cheapest (USD 0.10, minimum 5) but ships from China. LCSC code C2733592 is the B3F-1100 with a fifth, ground
terminal: a different part that does not fit the four-hole footprint.

**Spares.** Omron allows a switch to be soldered at most twice, and its two ground terminals sit in solid copper
on this board; buy a few extra.""",
}


def money(v):
    return "not priced" if v is None else f"USD {v:,.2f}"


def main():
    L = []
    A = L.append
    A("# Component sourcing report: the hand-fitted parts\n")
    A("Generated by `procurement/scripts/write_sourcing_report.py` from `procurement_data.py`, the same data as "
      "[`parts_to_order.xlsx`](parts_to_order.xlsx). Stock and prices were read on " + D.META["checked_utc"] +
      "; each figure's source and time is in the tables. Nothing was ordered.\n")
    A("## 1. What to buy\n")
    A("JLCPCB fits 111 parts per board. You fit twelve positions per board, seven different parts:\n")
    A("| Designators | Part | Order code (put in the cart) | Per board | Buy from | Stock when checked | Unit price | "
      "Price basis | Minimum order |")
    A("|---|---|---|---:|---|---:|---:|---|---|")
    for it in D.ITEMS:
        o = W.recommended(it)
        p = W.unit_price(o, W.qty_to_buy(it, o, 5))
        A(f'| {it["refs"]} | {it["desc"]} | {W.order_code_text(it)} | {it["per_board"]} | [{o["supplier"]}]({o["url"]}) | '
          f'{o["stock"]:,} | {"-" if p is None else f"{p:g}"} | {W.basis(o)} | '
          f'{o.get("moq") or 1}{"" if W.moq_status(o) == "VERIFIED" else " (inferred, NOT VERIFIED)"} |')
    A("")
    A("Price basis: SUPPLIER PAGE = read by a script from the supplier's own page; AGGREGATOR SNAPSHOT = read from the "
      "FindChips aggregator, the supplier's page was not read; REFERENCE, NOT VERIFIED = a figure not read for this "
      "supplier; NO PRICE READ = nothing could be read. Stock figures carry the same distinction in the tables of §3 "
      "('Data status').")
    A("")
    A("Seven lines, four carts:\n")
    carts = {}
    for it in D.ITEMS:
        o = W.recommended(it)
        carts.setdefault(o["supplier"], []).append(it["refs"])
    for sup, refs in carts.items():
        A(f"- **{sup}**: {'; '.join(refs)}")
    A("")
    A("Fewer carts are possible but could not be verified by script: Mouser and DigiKey are both authorized for TI and "
      "normally carry terminal blocks and tactile switches, so U6/U7, J1 and SW1 may fit into the Mouser cart with R10, "
      "R30 and F1/F2. Check in a browser before splitting the order. Newark holds J1, SW1 and the jacks together.\n")

    A("## 2. Quantities and cost for 2, 3, 4 and 5 boards\n")
    A("\"Boards\" is the number you will complete, i.e. the PCBA quantity ordered from JLCPCB. The PCB quantity stays 5: "
      "with fewer than five assembled, the remaining boards arrive bare and would need all 123 parts each.\n")
    A("Required = per board x boards. To purchase = required + recommended spares, rounded up to the supplier's minimum "
      "order. Spares are per order, not per board, and are optional.\n")
    head = "| Designators | Per board | Spares |" + "".join(f" {n}: required | {n}: to purchase |" for n in W.SCENARIOS)
    A(head)
    A("|---|---:|---:|" + "---:|---:|" * len(W.SCENARIOS))
    for it in D.ITEMS:
        o = W.recommended(it)
        A(f'| {it["refs"]} | {it["per_board"]} | {it["spares"]} |' +
          "".join(f' {it["per_board"] * n} | {W.qty_to_buy(it, o, n)} |' for n in W.SCENARIOS))
    A("| **Positions filled** | **12** | |" + "".join(f" **{12 * n}** | |" for n in W.SCENARIOS))
    A("")
    A("| Cost (with spares) | " + " | ".join(f"{n} boards" for n in W.SCENARIOS) + " |")
    A("|---|" + "---:|" * len(W.SCENARIOS))
    for label, pick in (("Prices read from the supplier's page", "SUPPLIER PAGE"),
                        ("Prices from the aggregator snapshot", "AGGREGATOR SNAPSHOT"),
                        ("Reference prices (NOT verified)", "REFERENCE, NOT VERIFIED")):
        row = []
        for n in W.SCENARIOS:
            row.append(sum(W.cost(it, W.recommended(it), n) or 0 for it in D.ITEMS if W.basis(W.recommended(it)) == pick))
        A(f"| {label} | " + " | ".join(money(v) for v in row) + " |")
    tot = [sum(W.cost(it, W.recommended(it), n) or 0 for it in D.ITEMS) for n in W.SCENARIOS]
    A("| **Total of priced lines** | " + " | ".join(f"**{money(v)}**" for v in tot) + " |")
    nopr = [it["refs"] for it in D.ITEMS if W.basis(W.recommended(it)) == "NO PRICE READ"]
    A(f"| Lines with no price at all | " + " | ".join(", ".join(nopr) or "none" for _ in W.SCENARIOS) + " |")
    A("")
    A("Before shipping, sales tax and duty. The reference line is F1/F2 (USD 0.65, the first figure of the price list in "
      "Bel's stock-check panel). R10 and R30 (both at Mouser) have no price at all and are not in the totals. Read all "
      "three, and the three minimum quantities, on Mouser's pages.\n")

    A("## 3. Part by part\n")
    for it in D.ITEMS:
        o = W.recommended(it)
        A(f'### {it["refs"]}: {it["mfr"]} {it["mpn"]}\n')
        A(f'{it["desc"]}. {it["package"]}. [Data sheet]({it["datasheet"]})'
          + (f', [drawing / instruction]({it["drawing"]})' if it.get("drawing") and it["drawing"] != it["datasheet"] else "") + ".\n")
        A(PROSE[it["key"]] + "\n")
        A("| Supplier | Role | Listed as | Authorized? | Stock | Price (USD each) | Min. order | Data status | Checked (UTC) |")
        A("|---|---|---|---|---:|---|---:|---|---|")
        for o in W.offers_of(it["key"]):
            stock = o.get("stock")
            br = "; ".join(f"{q}+: {p:g}" for q, p in W.breaks(o))
            if br:
                br += f" ({W.basis(o).lower()})"
            A(f'| [{o["supplier"]}]({o["url"]}) | {o["role"]} | {o["mpn_listed"]} | {o["authorized"]} | '
              f'{f"{stock:,}" if isinstance(stock, int) else "not verified"} | {br or o.get("price_text", "not verified")} | '
              f'{o.get("moq") or 1}{"" if W.moq_status(o) == "VERIFIED" else " (inferred, not verified)"} | '
              f'{o["data_status"]} | {o.get("checked", "")} |')
        A("")

    A("## 4. What could not be verified\n")
    A("- **DigiKey, Mouser, TTI, Newark, RS, Avnet, Sager: their own pages.** All refuse automated reads from here. Stock "
      "figures for them come from the makers' stock-check pages (Vishay, Bel) or from the FindChips aggregator, as each row "
      "says. Of the seven recommended lines only the TI line was read from the supplier's own page. Prices at Mouser for "
      "R10, R30 and F1/F2 were not read at all.")
    A("- **Minimum quantities at Mouser** for the three parts: inferred as single pieces from stock figures that are not "
      "multiples of the factory pack. For R30 this decides between about nine pieces and a 1000-piece back-order: check it "
      "first.")
    A("- **TI.com**: the purchase limit for INA128P and the shipping charge; both appear after log-in.")
    A("- **The jack**: whether RS Americas is authorized for this article, the meaning of \"Pk5\" at Newark, and the "
      "number of nuts in the bag (two are drawn). The front-panel hardware is not designed (§3, jacks).")
    A("- **Shipping costs** to California from every supplier, and LCSC's duty handling: shown only at checkout.")
    A("- **Aratas / Omron**: the first-party statement of the business transfer could not be read; the distributors' own "
      "listings are the evidence.")
    A("")
    A("## 5. Re-checking on the day you order\n")
    A("```bash")
    A("python3 manufacturing/jlcpcb/procurement/scripts/findchips.py INA128P 1715747 B3F-1000 930147000")
    A("python3 manufacturing/jlcpcb/procurement/scripts/vishay_stock.py          # R10 and R30 at Vishay's distributors")
    A("python3 manufacturing/jlcpcb/scripts/jlc_part.py C1348601 C3762076        # still out of stock at JLCPCB?")
    A("```")
    A("")
    A("F1/F2: open <https://www.belfuse.com/products/circuit-protection/ptc-resettable-fuses/0zrm0010ff1e> and use its "
      "Stock Check button. INA128P: <https://www.ti.com/product/INA128/part-details/INA128P> after logging in.\n")
    A("## 6. Rules followed\n")
    A("- Exact manufacturer part numbers only. The one deviation in the order code, R30's packaging field, is the same "
      "device and is stated wherever the part appears.")
    A("- No broker or marketplace listing is recommended, even where it was the only one with a price.")
    A("- The only component substitutions in this build are the three approved for the JLCPCB assembly (U3, D7, Y1); none "
      "is added here.")
    A("- Every figure says where it was read (supplier page, aggregator snapshot, maker's stock-check feed); a figure "
      "that was not read for that supplier is labelled NOT VERIFIED or reference.")
    path = os.path.join(OUT, "component_sourcing_report.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("wrote component_sourcing_report.md")


if __name__ == "__main__":
    main()
