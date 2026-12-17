# Reply to PCBWay's component quotation T-2Y4W1214178A

PCBWay e-mailed its BOM quotation on 2026-12-14 and asked for answers in
the "Customer Reply" column of its file. This folder holds that file as
received, the same file with the answers filled in, and the evidence
behind them. Nothing has been sent to PCBWay by this package.

| File | What it is |
|---|---|
| `T-2Y4W1214178A_bom_quotation_received_2026-12-14.xls` | PCBWay's quotation, exactly as received |
| `T-2Y4W1214178A-1units-pcbway_bom-customer-reply.xls` | **Attachment 1.** The same file with 15 answers in column P (green). Written by `../scripts/make_quote_reply.py` from `order_texts.QUOTE_REPLIES`; check 17 of `check_pcbway.py` confirms that nothing else differs (values, fills, red and bold text) |
| `../upload/stage1_iv_pcbway_assembly_notes.pdf` | **Attachment 2.** The assembly notes, revision 2 (replaces the first issue) |
| `../pcbway_support_messages.md`, message 6 | **The e-mail text** |
| `research_2026-12-14.json` | The research record: Y1 candidates and their adversarial verification, distributor prices, PCBWay's policy pages, all with URLs as read that day |

## 1. What PCBWay sent

- The quote is for **1 assembled board**. Its component cost is **USD
  326.78**. The assembly and PCB cost cells are still empty.
- All 66 lines match the uploaded BOM: designators, quantities, makers,
  part numbers, packages, types and notes; 124 parts in total (123 fitted,
  plus R14 as DNS). Nothing was substituted without asking.
- PCBWay **found and priced F1/F2 and J2**, two of the three lines flagged
  as sourcing risks (F1/F2 with 7-10 working days).
- Two lines carry a highlighted PCBWay Note, and one line names what
  PCBWay will buy:

| Line | PCBWay's note | Answer |
|---|---|---|
| Y1 (Huiyuan HY7680M49SSMDOB2R20) | "It's out of stock. Please recommend substitutes or you can supply this part to us." | A replacement, §3. LCSC, the only seller, shows 0 stock (its live product data, 2026-12-14) |
| R14 (DNS) | "[DNS/DO NOT FIT/Not fitted] components" | Confirmed: do not buy, do not place, pads bare |
| R30 | "*Actual Purchase Mfg Part #": PR02000201000FR500 | Correct. It is the reel code the BOM notes already allow |

- The e-mail adds: **"we do not ship part loose, and we only purchase
  parts that we will use in assembly, so we will not return unused
  parts."** PCBWay's Terms of Service (effective 2026-12-08) agree on the
  first point: "PCBWay does not provide standalone electronic component
  sales." (Older, undated FAQ pages offer returns on request; the rep's
  e-mail is the newer statement.) Two instructions
  depended on the opposite:
  - the fallback "ship F1, F2, SW1, J1, J4-J7 loose";
  - "return unused parts".

  Both are replaced (§4).

## 2. What you approve by sending the reply, and what it costs

1. **One new substitution**, beyond the three you approved on 2026-12-02:
   **Y1 = ECS Inc. ECS-76.8-18-5PXEN-TR**, or, only if PCBWay cannot get
   it, **JSCJ CJ03-076802020B20**. Both replace the out-of-stock Huiyuan
   part, which was itself the approved substitute. The reply allows these
   two part numbers and nothing else.
   - PCBWay buys locally first, so it may well choose JSCJ.
   - JSCJ has CL 20 pF, outside the design requirement of 12-18 pF
     (`docs/final_audit.md`), as was the Huiyuan part you accepted. The
     expected clock offset at bring-up is +70 to +300 ppm with it, against
     +60 to +265 ppm with the 18 pF ECS part.
   - To allow only the ECS part, delete the "Second choice ..." sentence
     from the Y1 answer (`order_texts.QUOTE_REPLIES`, then run
     `scripts/make_quote_reply.py`) and the "Only if you cannot get it:
     JSCJ ..." sentence from item 1 of the e-mail.
2. **A change of supplier and higher prices for the TI precision parts.**
   The BOM gave LCSC as the reference supplier for U2, U3, U4, U5 and U8;
   the reply withdraws that and asks for TI-authorised channels only, with
   no price limit ("I accept that").
   - At Digi-Key single-piece prices, U3, U4, U5 and U8 go from USD 24.91
     to about USD 63.92 (+39); U2 stays about the same.
   - PCBWay's own costs (shipping, customs, procurement, spares [PW]) come
     on top, so the real figure may be higher. The reply asks for the new
     prices and suppliers before PCBWay buys anything. To cap the increase,
     add a limit to item 6 of the e-mail.
3. **An uncleaned board as the allowed fallback** (variant N): you then
   clean it (receipt document Part N). The jacks may also arrive
   finger-tight.
4. **"Return unused parts" withdrawn** (PCBWay's policy; no cost).

The rest only asks questions: the jack price, INA128P's price and the five
passives. The total falls only if PCBWay agrees. With every query accepted
at the reference prices, components would come to about USD 114-125 less
than the 326.78 quoted (§5). With the jack and INA128P prices unchanged,
they would come to about USD 40 more.

## 3. Y1: the replacement

The requirement is the design's (`docs/final_audit.md`):
- fundamental-mode AT-cut quartz, 7.68 MHz, HC-49/US SMD;
- ESR ≤ 80 Ω (100 Ω at most);
- load capacitance 12-18 pF; the board presents 11-14 pF, with C26/C27 at
  18 pF C0G.

The approved Huiyuan part had CL 20 pF, which you accepted.

The board pads (KiCad `Crystal_SMD_HC49-SD`) are 4.5 x 2.0 mm at ±4.25 mm,
so the copper spans 2.0 to 6.5 mm from the centre on each side.

| | Huiyuan HY7680M49SSMDOB2R20 (approved, out of stock) | **ECS-76.8-18-5PXEN-TR (first choice)** | **JSCJ CJ03-076802020B20 (second choice)** |
|---|---|---|---|
| Frequency, mode | 7.68 MHz, fundamental | 7.68 MHz, fundamental | 7.68 MHz, fundamental |
| Load capacitance | 20 pF | **18 pF** (inside 12-18 pF) | 20 pF (as approved) |
| ESR max | 60 Ω | 60 Ω | 70 Ω |
| Tolerance / stability | ±20 / ±50 ppm | ±30 / ±50 ppm | ±20 / ±20 ppm |
| Temperature | -40 to +85 °C | -40 to +85 °C | -40 to +85 °C |
| Package | HC-49S SMD | HC-49/US SMD (ECS CSM-7X, 4.3 mm max) | HC-49S SMD (4.0 ± 0.5 mm) |
| Leads on the board pads | yes | yes: lead ends 2.2 to ≤ 6.6 mm from centre; ECS's own land has the same 4.0 mm gap and 2.0 mm width (worst-case toe 0.1 mm past the pad end) | yes: 2.34-2.54 to 6.05-6.65 mm (worst case 0.15 mm past the pad end) |
| Stock, 2026-12-14 | LCSC C5265772: 0 | **Digi-Key XC1688CT-ND: 10,787**, USD 0.45 at 1 (cut tape) | LCSC C2875268: 4,875, USD 0.086 at 5 (LCSC marks JSCJ as an authorised brand) |
| Data sheet | LCSC | [ECS CSM-7X](https://ecsxtal.com/store/pdf/csm-7x.pdf) | [JSCJ, via LCSC](https://datasheet.lcsc.com/datasheet/pdf/e92e8f5acd3d2be2d79ad4ecacef5982.pdf?productCode=C2875268) |

Why the ECS part is first:
- Its 18 pF is the better match to the board: the clock runs closer to
  7.68 MHz.
- `../../jlcpcb/bringup_checklist_mapping.md` estimates +60 to +265 ppm
  with an 18 pF part, against +70 to +300 ppm with a 20 pF one.
- Digi-Key, an authorised distributor, has deep stock.

The JSCJ part is the local China option, which PCBWay buys from first. It
has the same 20 pF you already accepted and better stability.

Also verified as acceptable, but not offered:
- **ABLS-7.680MHZ-R60-D4-T** (Abracon, 18 pF, 60 Ω): Digi-Key 1,000. The
  "R60" is essential; the standard ABLS-7.680MHZ-D-4-Y-T is 100 Ω.
- **ECS-76.8-18-5PX-GM-TR** (-20 to +70 °C only).
- **QT49S-7.680MAHJ-T** (ESR 80 Ω, at the limit).

Rejected:
- **ABLS-7.680MHZ-D-4-Y-T**: 100 Ω.
- **JYJE S1T76800ZWJAC**: not an authorised brand at LCSC; generic data
  sheet; 10-50 µW typical drive.

No board change is needed: C26/C27 stay 18 pF and the footprint is
unchanged. At bring-up, the checklist's DRDY check (30.000 kHz, a few
hundred ppm high) applies unchanged.

## 4. The instruction changes in the reply

| Was | Now | Why |
|---|---|---|
| If PCBWay cannot clean before F1, F2, SW1, J1 and J4-J7: "do not clean, do not fit F1, F2, SW1, J1, J4-J7, ship loose" | "fit all parts, no cleaning or washing at all"; you clean the board yourself (`../cleaning_and_setup/receipt_cleaning_and_setup.md`, **variant N**) | PCBWay does not ship parts loose |
| "Return unused parts" | withdrawn | PCBWay returns none and buys only what it fits |
| J4-J7 at 0.6 N·m max | the same, or **finger-tight** if PCBWay has no torque tool; you torque them on arrival | Avoids an over-tightened jack |

These changes are in:
- the order texts (`../scripts/order_texts.py`): "Detailed information of
  assembly" is now 582 characters;
- the notes PDF, revision 2;
- messages 1, 2 and 4;
- the ordering guide (§9, §12).

The reply asks PCBWay to apply them to the text already on the order.

## 5. Prices and sourcing

PCBWay says its prices include "shipping cost, customs charge, Labor
procurement cost" and spares for loss [PW]. Some premium over distributor
prices is therefore expected. These lines fall outside that.

All references were read live on 2026-12-14. Every Digi-Key price was
read again by a second agent, which could not re-read the TI.com prices;
those were read once, from TI's store. Mouser, Arrow and Newark blocked
automated reads, so their prices are not used. TME's authorisation for
Hirschmann was not established.

| Line | PCBWay (USD each) | Reference (USD, 1 piece unless stated) | Ratio | Reply asks |
|---|---|---|---|---|
| J4-J7 Hirschmann 930147000 | 27.626 (x4 = 110.50) | TME 1.09 (1,465 in stock); Digi-Key 930147000-ND 2.08 at 200 (factory stock) | **25x** | Re-check the price; confirm the bare BU 10 (not BU 10 Au) with two M6 x 0.75 nuts |
| U6, U7 TI INA128P | 47.817 (x2 = 95.63) | Digi-Key INA128P-ND 22.35 (592 in stock) | **2.1x** | Re-check the price; keep to a TI-authorised source (the BOM already named TI.com) |
| U8 TI ADS1256IDBR | 4.955 | TI.com 19.09 (1-99); Digi-Key 24.68 (4,217) | **0.2-0.26x** | LCSC reference withdrawn; TI-authorised source only; ADS1256 is widely counterfeited |
| U4 TI DAC8552IDGKR | 3.301 | TI.com 8.37 (1-99); Digi-Key 10.59 (6,431) | 0.3-0.4x | LCSC reference withdrawn; TI-authorised source only |
| U3 TI OPA2277U/2K5 | 6.416 | Digi-Key 11.56 cut tape (6,580); below even the 2,500-reel price 6.88 | 0.55x | LCSC reference withdrawn; TI-authorised source only |
| U5 TI OPA547T | 10.238 | Digi-Key 17.09 (1,716); below the 500-piece price 10.97 | 0.6x | LCSC reference withdrawn; TI-authorised source only |
| U2 TI REF5025AIDGKT | 3.22 | TI.com REF5025AIDGKR 3.23 (1-99), REF5025AIDGKT 3.88 | in line | LCSC reference withdrawn; TI-authorised source only (no price question) |
| C1 TAJB106K025RNJ | 4.101 | Digi-Key 0.80 (71,831); TME 0.74 | 5x | Check the price |
| C7 UWT1V101MCL1GS | 2.958 | Digi-Key 0.50 (696,512) | 6x | Check the price |
| C49 GRM2195C1H103JA01D | 1.279 | Digi-Key 0.20 (214,680) | 6x | Check the price |
| R9 CRCW120610R0FKEAHP | 1.884 | Digi-Key 0.24 (478,864) | 8x | Check the price |
| R38 CRCW0805100RFKEAHP | 1.174 | Digi-Key 0.19 (42,818) | 6x | Check the price |

**Not queried:**
- Lines up to about 3x with stock: C2/C29, C5/C6, C17/C18, J3, U12, R10.
- C9 (13x, but no authorised stock found: Digi-Key backorder, 4,000 due
  2026-12-28; TME 0; Mouser unreadable).
- F1/F2 (2.4x, but no authorised stock found at Digi-Key, Avnet, Sager,
  Newark or TME; Mouser unreadable).
- U2, U9, U11, which are in line.

**Why authorised channels for U3, U4, U5, U8.**
- PCBWay's prices for them sit below Digi-Key's (a TI-authorised
  distributor), even below Digi-Key's 2,500-reel (U3) and 500-piece (U5)
  prices. For U4 and U8 they are also below TI.com's own 1-99 and 1000+
  prices. TI.com's prices for U3 and U5 could not be read.
- They match Chinese-market and broker offers. They also match the BOM's
  own LCSC references for these lines, so PCBWay followed the BOM; LCSC is
  not on TI's distributor list. The reply therefore withdraws the LCSC
  references (U2 included, whose price is in line) rather than blame
  PCBWay.
- These are the instrument's reference-grade parts: the ADC, the DAC, the
  sweep amplifier and the output stage. A remarked or reject part would
  not be found until bring-up.
- PCBWay itself writes that components "are procured exclusively from
  authorized distributors" [PW] and accepts a named supplier ("please
  remark the supplier name or include the link in the BOM").

**Expected effect on the component total.** This is an estimate, not a
quotation, at the reference prices before PCBWay's own costs:

| Change | Effect (USD) |
|---|---|
| J4-J7 | about -102 to -106 |
| U6/U7 | about -51 |
| U8 | +14 to +20 |
| U4 | +5 to +7 |
| U3 | +5 |
| U5 | +7 |
| Y1 | +0.45 |

Net: about USD 114-125 less than the 326.78 quoted (a component total of
about USD 201-213), before any change to the small passives. This is the
best case: it assumes PCBWay corrects J4-J7 and U6/U7 and prices U3, U4,
U5 and U8 at the reference prices before its own costs. The only firm
change is the increase on U3, U4, U5 and U8 (§2).

## 6. After PCBWay answers

- [ ] Y1 shows ECS-76.8-18-5PXEN-TR (or CJ03-076802020B20) in "Actual
      Purchase Mfg Part #", nothing else.
- [ ] U2, U3, U4, U5, U8: the "PCBWay Update" column names TI.com,
      Digi-Key, Mouser or Arrow as the supplier, and U3, U4, U5, U8 and
      U6/U7 carry prices in line with the references above. If PCBWay will
      not buy one of them from an authorised channel, decide whether to
      supply it yourself. That is a "Combo" order:
      - PCBWay accepts customer parts; you pay shipping and customs.
      - Label each bag with the part number and designators, and give the
        PCB order number.
      - The address comes from the sales representative [PW].
- [ ] J4-J7: price corrected, and PCBWay confirms the two nuts per socket.
- [ ] Which cleaning variant PCBWay will use (W or N), and whether it has
      a torque tool for the jacks.
- [ ] PCBWay confirms that it replaced the order's "Detailed information of
      assembly" text and the notes PDF (revision 2).
- [ ] Decide Q1 (boards to assemble). If more than 1, make sure the updated
      quotation is for that quantity, and set `../parts/parts_to_order.xlsx`
      B3 to match.
- [ ] Then pay, and send message 2 after ordering.

Once you have sent the reply, the order of record changes for Y1 and for
the reference supplier of U2, U3, U4, U5 and U8. These places still name
the Huiyuan part or LCSC, and are updated when you confirm what PCBWay
buys:
- the BOM: `../scripts/pcbway_parts.py`, `../upload/pcbway_bom.xlsx` and
  `.csv`;
- the centroid's part-number column: `../centroid/` and
  `../upload/pcbway_centroid.csv`;
- the sensitive-parts text (`../order_configuration.md` §9);
- the parts workbook;
- `../order_configuration.md` §0 and `../reports/unresolved_issues.md` §0,
  which already mark the exception;
- the maker column of the W4 bake table in
  `../cleaning_and_setup/receipt_cleaning_and_setup.md`. Its 85 °C limit
  holds for both replacements.

The texts already on the order may keep the old name; the reply
supersedes them.

## 7. Correspondence

| Date | From | Content |
|---|---|---|
| 2026-12-14 | PCBWay | Quotation T-2Y4W1214178A (1 board, components USD 326.78); Y1 out of stock; no loose parts, no returns |
| 2026-12-14 | You | Message 6 with file A (reply .xls) and file B (notes PDF revision 2) |
| 2026-12-15 | PCBWay | "I have uploaded the new file "stage1_iv_pcbway_assembly_notes (2).pdf" online. We will update the bom file again and will check if we can do the cleaning as you request." |
| 2026-12-15 | You | Message 7 (no attachments): only revision 2 to be used; confirm the assembly text was replaced; cleaning, torque tool and jack nuts to be answered with the updated quotation |
| 2026-12-16 | PCBWay | BOM updated "according to your reply"; quotation complete, price updated online; "The current component cost is the lowest that we can provide", parts with a lower price may be supplied by you. Old notes PDF removed, only revision 2 used; a Chinese note for the factory carries the new requirements; **cleaning as requested (variant W)**; **no torque tool: jack nuts by hand only**; the jacks bought come with nuts as shown on the seller's website, "subject to the actual goods received" |
| 2026-12-16 | PCBWay | Updated quotation (`T-2Y4W1214178A_bom_quotation_updated_2026-12-16.xls`): **Y1 bought as ECS-76.8-18-5PXEN-TR**; U2, U3, U4, U5, U6/U7, U8 "quoted from mouser" (TI-authorised); J4-J7 USD 2.616 each, "come with nuts"; C1 and C7 repriced; nothing else changed (designators, part numbers, quantities, notes). Totals for 1 board: components USD 310.21, assembly 29.00, PCB 83.87, **USD 423.08**, lead time 28-30 days. The Customer Reply column was emptied; its instructions are in the notes PDF revision 2 and PCBWay's Chinese factory note |
| 2026-12-16 | You | Message 8 (no attachments): quotation accepted (prices as quoted, your decision); PCB size to be checked (107.25 x 62.25 mm, not the page default 100 x 100 mm); sample photos of both sides. Then pay. Message 2 is no longer needed |
| 2026-12-17 | PCBWay (EQ, Clara) | Order W1214178AS2Y3: "the soldermask opening cannot be fabricated 1:1"; proposes openings 0.05 mm larger than the pad on each side |
| 2026-12-17 | You | Message 9 (no attachments): accepted; vias stay tented; no dam between the pins of U2, U4, U8, U9, J3 is OK, pads not trimmed |
| 2026-12-17 | PCBWay (factory, separate thread) | Confirms the board size 107.25 x 62.25 mm from the Gerbers and sample photos of both sides before through-hole soldering; **the factory does have a torque tool settable to 0.6 Nm or less** |
| 2026-12-17 | You | Message 10 (no attachments): use the torque tool for J4-J7 (0.6 Nm or less, nut and lock nut below, no washers, no solder) instead of hand-tightening |
