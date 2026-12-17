# PCBWay order configuration: stage1-iv PCB + Turnkey assembly

Follow this top to bottom with PCBWay's quote page open
(`https://www.pcbway.com/QuickOrderOnline.aspx`, PCB + "Assembly Service").
It covers every field in the page capture supplied on 2026-12-11 (3 pages,
including the "Pricing And Build Time" panel), the fields hidden behind the
page's "More" links (read from the page itself on 2026-12-11), and the
steps after "Save to Cart".

How to read the tables:

- **Select** is the option to click. **Status** is *Required* (the board or
  the process needs it), *Recommended* (engineering choice, reason given),
  *Default* (leave as the page has it), *Not applicable*, or
  **YOUR DECISION**.
- Where a fact comes from: **[PDF]** visible in the capture; **[PW]** stated
  on PCBWay's quote page (its tooltips and program code) or on a PCBWay help
  or capability page, read on 2026-12-11 (`sources.md`); **[ENG]**
  engineering judgment from this board; **[?]** could not be verified,
  check on screen or ask PCBWay.

Nothing here has been submitted to PCBWay.

---

## 0. Summary

**What is ordered.** Five 2-layer FR-4 boards, 107.25 x 62.25 mm, 1.6 mm,
1 oz, ENIG with 2U" gold, green, plus **Turnkey** assembly on both sides of
1 to 5 of them (decision Q1; PCBWay's quotation of 2026-12-14 is for 1). PCBWay buys and fits **all 123 parts**: the
111 that JLCPCB would have fitted and the twelve that you would have fitted
yourself (U6, U7, F1, F2, R10, R30, SW1, J1, J4-J7). R14 stays empty, as
designed.

**The parts** are the order of record approved on 2026-12-02, including the
three approved substitutions (U3 OPA2277U/2K5, D7 MCC BZT52B24-TP, Y1
Huiyuan HY7680M49SSMDOB2R20). **Exception (§16):** the Huiyuan Y1 is out of
stock; sending message 6 approves a new substitution, Y1 = ECS
ECS-76.8-18-5PXEN-TR (second choice JSCJ CJ03-076802020B20). No other
substitution: the BOM says
"Substitutes: No" on every line, the page's China-alternatives switch is
No, and the manufacturer column is binding (several of these part numbers
are also sold by other makers under the same number). The only
alternatives the BOM names are the same device in other packaging: U2
REF5025AIDGKR (larger reel), U3 OPA2277U (tube), U4 DAC8552IDGKT and U8
ADS1256IDBT (small reels), U9 STM32F411RET6TR (tape and reel), U11
TMUX1101DBVRG4, U6/U7 INA128PG4 or INA128P.A, R30 PR02000201000FR500
(reel code), C17/C18 TCJB106M035R0200E.

**Stock.** PCBWay publishes no stock list for Turnkey parts (it buys from
local suppliers first, otherwise from Digi-Key, Mouser, Farnell, Arrow and
Avnet [PW]), so, as instructed, every part is assumed available.
Availability and price are first known from PCBWay's component quotation.
Known sourcing risks from the part-number checks of 2026-12-11, flagged in
the BOM notes: **Y1** (Huiyuan) is listed only by LCSC, which showed it out
of stock; **F1/F2** (Bel 0ZRM0010FF1E) are sold by distributors in boxes
of 3000, none in stock; **J2** (DEALON header) is listed only by LCSC. Each
note tells PCBWay to ask you rather than substitute
(`reports/unresolved_issues.md` §1). **PCBWay's quotation of 2026-12-14
settled two of the three:** it priced F1/F2 (7-10 working days) and J2, and
reported **Y1 out of stock**; the answer is in §16.

**Files** (all in `manufacturing/pcbway/upload/`; also together in
`stage1_iv_pcbway_upload.zip` for e-mail):

| When the page asks for | Upload |
|---|---|
| PCB file (already uploaded: "stage1_iv_gerbers.zip (176 kb) 100% Success" [PDF]) | `stage1_iv_gerbers.zip`: keep it; it is byte-identical to the file in the JLCPCB package |
| BOM (upload page after "Save to Cart") | `pcbway_bom.xlsx` (PCBWay's own template columns) |
| Pick and place / centroid | `pcbway_centroid.csv`: **one file, both sides** (Layer column Top/Bottom; top rows first) |
| Other files | `stage1_iv_pcbway_assembly_notes.pdf` (instructions, mounting drawings, assembly drawings top and bottom) |
| Only if Flying Probe Testing is ordered (decision F1) | `stage1_iv_odb.tgz` (ODB++ in the .tgz form PCBWay asks for) |

**PCB fields to change from the capture:** Size **107.25 x 62.25 mm**
(capture: 100 x 100, because the Gerber auto-detection did not fill it in);
Surface finish **Immersion gold (ENIG)** with **2U"** (capture: HASL lead
free); Remove product No. **Yes (extra +$1.5)** (capture: No); Other
special request filled in. Everything else stays as captured.

**Assembly fields to change from the capture:** Quantity **1-5** (capture:
1; PCBWay quoted 1); paste the §9 text into the sensitive-parts box ("Yes" is already
selected in the capture); the "Other Parameters" counts of §10; Detailed
information of assembly filled in (§12). Already right in the capture,
check only: Turnkey, Both sides, alternatives made in China **No**,
Function test **No**, Firmware loading **No**.

### Before you pay

| # | To do | Where |
|---|---|---|
| 1 | Send message 1 of `pcbway_support_messages.md` and keep the answer. It settles decision C1 (how PCBWay cleans, and whether it can solder F1, F2, SW1, J1 after cleaning) and asks about rails, the jacks, the flying-probe price, the 2U" price and minimum-buy lots | §9, §11 |
| 2 | On the quote page, compare the price of 2U" with 1U" (Calculate with each) | §3 |
| 3 | When PCBWay e-mails the **component quotation** (received 2026-12-14: §16 and message 6), check it line by line against `pcbway_bom.xlsx`: every part number exact (or one of the packaging variants named in the BOM notes), no substitute, the right maker. Quantities a little above per-board x boards are normal (PCBWay includes spares for loss [PW]); but where a line is a full reel or a minimum-buy lot (watch R30, R10, F1/F2, J4-J7), ask for cut tape or a small lot before accepting | §13 |
| 4 | Answer every engineering question by e-mail before production starts | §13 |
| 5 | Check the sample photographs PCBWay sends against the photo checklist before confirming them | §14 |

### Decisions that are yours

| # | Decision | Recommendation |
|---|---|---|
| **Q1** | Boards to assemble: 1 to 5 of the 5 | The quotation of 2026-12-14 is for 1 (components USD 326.78 for that board, before assembly and PCB cost). 2 or more if you can afford it, as the bring-up checklist has tests "only if a board can be spared". Type the same number into `parts/parts_to_order.xlsx` (Order summary, cell B3) |
| **Q2** | Build time and shipping (§12a) | Standard PCB build time, not 24 h: component sourcing (imported parts 5-10 working days [PW]), the review and the sample photos set the delivery date, not the PCB build. Shipping: your choice |
| **C1** | Cleaning and the order of the last steps | Ask first (message 1 or the quotation reply, message 6). The texts in §9 and §12 already tell PCBWay what to do in both cases: clean with alcohol, no ultrasonic, then solder F1, F2, SW1, J1 and fit the jacks; or, if that is not possible, fit everything and do not clean at all (you clean it) |
| **F1** | Flying Probe Testing of the assembled boards | **No** by default: PCBWay's standard line already has solder-paste inspection, AOI before and after reflow and a first-sample check of resistor and capacitor values (§11). Yes only if PCBWay quotes a small fee and keeps the probes off the high-impedance analog pads |
| **G1** | Gold thickness 2U" or 1U" | 2U" unless the price difference is out of proportion (§3) |
| **P1** | Remove PCBWay's product number (+$1.5) | Yes (§4) |

Settled and not to be reopened: the three substitutions (approved), except
Y1, which the reply of 2026-12-14 replaces (§16); the jack
(Hirschmann BU 10, 930147000, fits the board unchanged). Not settled and
not part of this order: how the jacks also hold a front panel (no enclosure
is defined; `reports/unresolved_issues.md`).

---

## 1. The Gerber upload you already made

| What the page shows [PDF] | Meaning | Action |
|---|---|---|
| "PCB file (optional): stage1_iv_gerbers.zip (176 kb) 100% Success" | The file is stored with the quote | Keep it. Do not re-upload a different export |
| "You have uploaded the file successfully and please **input** the parameters below" | The page has two messages: "...please **check** the parameters below" when its automatic detection worked, "...please **input**..." when it found no board size [PW, page code]. Size stayed at the default 100 x 100 mm | Type every PCB parameter by hand as in §2. Expect a manual review rather than the instant-payment path, which the page offers only to auto-detected orders [PW] |
| "Online Gerber Viewer" | | Open it: both copper layers must show the two large pours split by a vertical gap near the middle; the outline must be one rectangle; four large holes on the left edge |

The archive is the KiCad 10 export of the JLCPCB package (RS-274X with
Protel extensions and X2 attributes, Excellon drill files, plated and
non-plated separate, solder paste removed from the empty R14 pads). PCBWay
prefers RS-274X Gerbers and lists Protel extensions and separate PTH/NPTH
drill files among the forms it reads [PW]. `scripts/check_pcbway.py`
proves that the copy in `upload/` is byte-identical to the JLCPCB package's
file and that its paste layers have no aperture on R14 and one for every
surface-mount part.

## 2. PCB Specification Selection

| Field | Options in the capture [PDF] | Select | Why | Status |
|---|---|---|---|---|
| Board type | Single pieces, Panel by Customer, Panel by Supplier | **Single pieces** | One board per unit. PCBWay asks for panels only for boards under 50 x 100 mm or non-rectangular [PW]. See §11 for rails | Default |
| Different design in panel | 1-6 | **1** | One design. More designs cost extra [PW] | Default |
| Size (single) | 100 x 100 mm | **107.25 x 62.25 mm** | The board outline. The 100 x 100 is the page default, not this board | **Required** |
| Quantity (single) | 5 | **5** | PCBWay's minimum for a standard PCB [PW]. The boards not assembled arrive bare; the PCB quantity must be at least the assembly quantity [PW] | Default |
| Layers | 1-14 | **2 Layers** | F.Cu and B.Cu | Required |
| Material | FR-4, Aluminum, Rogers, HDI, Copper Base, Transparent | **FR-4** | Standard rigid board | Required |
| FR4-TG | TG 130-140, **TG 150-160**, TG 170-180, S1000H TG150, S1000-2M TG170 | **TG 150-160** | PCBWay's default and free; the page says 2-layer boards are "automatically upgraded to S1000H TG150 for FREE" [PW]. (A May 2024 PCBWay post limits that upgrade to larger orders [PW]; either way TG 150 suits two reflows, hand soldering and the 60 C bake [ENG].) Do not click "S1000H TG150" itself: the page script prices it separately [PW] | Default |
| Thickness | 0.2 ... 3.2 mm | **1.6** | Design value; the jacks and connectors assume it. Tolerance ±10 % [PW] | Required |
| Min track/spacing | 3/3, 4/4, 5/5, **6/6**, 8/8 mil and up | **6/6mil** | Every track is 0.20 mm (7.9 mil) or wider and every track gap at least 0.1524 mm (6 mil). The only smaller gaps are 0.150 mm between pads **inside** U2, U4 (VSSOP-8) and J3 (USB-C); PCBWay defines this option as "Minimum width of the copper trace and minimum distance between two traces" and accepts 0.15 mm between IC pads without trimming them [PW]. 8/8 would be wrong (tracks are 7.9 mil). The special request (§6) states the pad gaps. If PCBWay asks for 5/5 instead, accept the re-price | Required |
| Min hole size | 0.15, 0.2, 0.25, **0.3 mm and up**, 0.8 and up, 1.0 and up, No Drill | **0.3mm ↑** | Smallest hole is the 0.30 mm via drill. PCBWay's capabilities page charges extra for holes under 0.2 mm (its older Manufacturing Tolerances page says under 0.3 mm) [PW]; every hole here is 0.30 mm or larger, so neither applies | Required |
| Solder mask | Green, Red, Yellow, Blue, White, Black, Purple, Matte black, Matte green, Transparent, Translucent, None | **Green** | Green keeps the mask dams between U9's pins (0.20 mm gaps; PCBWay's minimum is 0.19 mm in green, 0.22 mm in white, black and other colours [PW]). U2, U4 and J3 (0.15 mm gaps) get no dam in any colour; PCBWay then opens the mask across those pads, which is acceptable (§6) | Recommended |
| Silkscreen | White, Black, Yellow, None | **White** | Default with green | Default |
| UV printing Multi-color | None, Single-sided top/bottom, Double-sided | **None** | Not used | Default |
| Edge connector | Yes, No | **No** | No gold fingers | Not applicable |
| Surface finish | HASL with lead, **HASL lead free**, Immersion gold (ENIG), OSP, Hard gold, Immersion silver, Immersion tin, HASL + selective gold variants, ENEPIG, None | **Immersion gold (ENIG)** | §3 | **Required** |
| Thickness of Immersion Gold (appears with ENIG) | 1U" (pre-selected), 2U", 3U" [PW] | **2U"** | §3; decision G1 | Recommended |
| "Tick means you accept we might change HASL to ENIG" | unticked | leave | No longer relevant with ENIG selected | Not applicable |
| Via process | **Tenting vias**, Plugged vias with solder mask, Vias not covered | **Tenting vias** | Matches the Gerbers. "For Gerber files this choice will not affect anything, PCB will be made using the parameters of the files" [PW]. Do not tick resin filling | Default |
| Finished copper | Bare board ... **1 oz Cu** ... 13 oz | **1 oz Cu** | Design value | Default |
| Remove product No. | **No**, Yes (extra+$ 1.5), Specify a location | **Yes (extra +$1.5)** | §4 | Recommended (P1) |

## 3. Surface finish: ENIG with 2U" gold

**Why ENIG, not the page's default HASL.** PCBWay itself lists HASL as "not
good for fine pitch components" [PW]; this board has U9 at 0.5 mm pitch and
U2, U4 and U8 at 0.65 mm. ENIG is flat, lead-free, inert on the pads that
stay bare (R14, the eight test pads that get wire stubs at bring-up), and
on the four jack rings, where the electrical contact is the clamped collar
and nut, not solder.

**Why 2U".** U" is microinch: 1U" = 0.0254 µm, 2U" = 0.0508 µm. This is
the immersion-gold layer over a nickel layer about a hundred times thicker
(PCBWay: nickel 100-150 µ" "Normal process" [PW]). PCBWay's own article
quotes IPC-4552: "the thickness of the gold layer of ENIG circuit board is
recommended between 2μ"～5μ" (0.05μm～0.125μm)" [PW]. The page pre-selects
1U", which is below that range; 2U" is inside it. Thin gold is porous and
lets the nickel under it oxidise, which matters most for surfaces that are
soldered or clamped after storage: the test-pad stubs, and the jack rings.
Neither penalty of thicker gold applies at 2U" (gold in the joints stays far
under the embrittlement threshold; it is far below the 0.10 µm ceiling IPC
set against nickel corrosion). The longer reasoning, with the same physics,
is in the JLCPCB guide (`../jlcpcb/order_configuration.md` §3).

**Cost.** Not published [?]. Click Calculate with 1U" and with 2U" and
compare (decision G1). If the difference is out of proportion, 1U" is
acceptable for a prototype; then solder the bring-up wire stubs to TP1-TP8
soon after delivery and keep the boards sealed and dry until then.

## 4. Remove product No.

| Choice | What PCBWay does [PW] | For this board |
|---|---|---|
| No | "PCBWay will add our product number on PCB", at a place of its choosing; its help note says it tries to put it under an IC | Ink placed by someone else on a board with high-impedance nodes and dense silkscreen. Electrically harmless on solder mask, but uncontrolled [ENG] |
| **Yes (extra+$ 1.5)** | No number on the board | **Recommended**: the board stays exactly as designed, for USD 1.50 |
| Specify a location | Free, but needs the text "WayWayWay" on a silkscreen layer of the Gerbers | Would mean editing and re-exporting the board: not done |

## 5. "Customized Services and Advanced Options" (PCB, behind "More")

Not visible in the capture; contents read from the page [PW]. "We may add
extra cost for these special options which will be confirmed after review."

| Option | Choices | Select | Why |
|---|---|---|---|
| Peelable soldermask | None, Top, Bottom, Both | **None** | Not used |
| Hole copper thickness | **Standard (20um)**, 25 ... 70 um | **Standard (20um)** | PCBWay cites 20 µm as the IPC-6012 minimum [PW]; enough here |
| UL marking | None, ... | **None** | Not a certified product; adds ink |
| Date code | None, ... | **None** | Adds ink |
| Package box | With PCBWay logo, Neutral box | either | Cosmetic. "Neutral box" omits the delivery note [PW] |
| + Add PO No. (PCB) | | optional | Your own reference, 200 characters |
| Add serial numbers | None, Yes ... | **None** | Adds ink at a place of PCBWay's choosing; mark the five boards yourself (e.g. on the bag) |
| Half-cut/castellated holes, Edge plating, Impedance control, Halogen-free, Custom stackup, Carbon ink, All vias filled with resin and capped, Via in pad, Press-fit holes, Countersink/Counterbore, Z-axis milling, Black FR4, Embedded copper, Cavity, Semi-Flex, Hybrid, Back drill, Leadless partially plated hard gold | unticked | **leave all unticked** | None of them is in the design |
| Paper between PCBs | unticked | leave | Not needed for five boards |

## 6. Other special request (PCB)

Limit: the page script refuses more than **600 characters** ("The number of
words is over! It should be within 600 characters.") [PW, page code]; the
"/200" counter beside it belongs to the PO number field. Paste exactly
(<!-- count:PCB_REQUEST -->522<!-- /count --> characters):

<!-- text:PCB_REQUEST -->
```
KiCad 10 Gerbers. Please build copper, pads and holes as designed and e-mail me before changing anything. Tracks are 0.20 mm min; the only gaps under 6 mil are 0.150 mm between pads inside U2, U4 (VSSOP-8) and J3: no solder mask dam there is OK, do not trim the pads. J3 (GCT USB4085, maker footprint): 16x 0.40 mm PTH on 0.70 mm pads + 4 plated slots 0.6 mm wide, keep as drawn. J4-J7: 4x 6.10 mm PTH. H1-H3: 3.2 mm NPTH. Mask openings 1:1 by design. Silkscreen clipped near openings is OK. Vias tented as in the Gerbers.
```

| Sentence | Why [source] |
|---|---|
| Build as designed, e-mail first | PCBWay holds the order and e-mails an engineering question (EQ) when it finds a problem [PW]; this asks it to do so rather than "fix" the files |
| 0.150 mm pad gaps, no dam is OK, do not trim | PCBWay trims IC pads closer than 0.15 mm and removes mask dams below 0.19 mm (green) [PW]. Saying that the mask may open, but the copper must not be trimmed, pre-answers the likely EQ |
| J3: 0.40 mm PTH, 0.70 mm pads, 4 slots | PCBWay's own KiCad rules flag exactly these (hole under 0.5 mm, ring 0.15 mm under its 0.25 mm), and its capability table sends component-hole rings under 8 mil to review [PW]. It is the connector maker's pattern; enlarging the holes would make the connector impossible to fit. Plated slots 0.6 mm wide are inside PCBWay's 0.5 mm minimum [PW] |
| J4-J7: 6.10 mm PTH | PCBWay's capability page puts drilled holes up to 6.0 mm and mills larger ones, possibly at a small surcharge [PW] [?] |
| H1-H3 NPTH | So no one plates them |
| Mask 1:1, silkscreen clipped, vias tented | Pre-answers three routine EQs: PCBWay suggests a 2-4 mil mask clearance; it clips legend closer than 0.15 mm to an opening (at U5, TP1-TP8, C44 on this board) [PW] |

## 7. SMD-Stencil

**Leave unticked.** The stencil for Turnkey assembly is PCBWay's own job;
this box orders a loose stencil "together with PCB". (Its own note, that
PCBWay "normally will reduce apertures for ICs", is about stencils and is
acceptable here: it helps at the 0.15 mm gaps.)

## 8. Assembly Service

Tick **"The PCBs above need assembly"** (ticked in the capture).

| Field | Options in the capture [PDF] | Select | Why | Status |
|---|---|---|---|---|
| 3 flexible options | **Turnkey** (PCBWay supply parts), Kitted or Consigned, Combo | **Turnkey** | PCBWay buys all 65 part numbers. Its sourcing: local suppliers first, otherwise Digi-Key, Mouser, Farnell, Arrow, Avnet [PW] | Required |
| Board type | **Single pieces**, Panelized PCBs | **Single pieces** | §11 "rails" | Default |
| Assembly side(s) | Top side, Bottom side, **Both sides** | **Both sides** | 100 parts on top, 23 on the bottom | Required |
| Quantity | 1 | **1 to 5** (quoted: 1) | Decision Q1. "Please fill in total quantity of single PCBs" [PDF] | **YOUR DECISION** |
| Pay attention: Contains sensitive components/parts | No, **Yes** | **Yes**, and paste the text of §9 | | Required |
| Do you accept alternatives/substitutes made in China? | **No**, Yes | **No** | Only the owner-approved parts. PCBWay: "No substitutes will be used without getting your approval" [PW] | Required |
| Function test | **No**, Yes | **No** | PCBWay needs your test method and equipment [PW]. This board needs ±15 V and 5 V supplies, firmware and judgment of analog readings: that is bring-up | Not applicable |
| Firmware loading | **No**, Yes | **No** | You flash the STM32 over SWD (J2) during bring-up, after the unpowered checks | Not applicable |
| + Add PO No. | | optional | 200 characters, your own reference | Optional |

## 9. "Pay attention": sensitive components (500 characters)

Limit **500** (`maxlength="500"` on the text box) [PW, page code]. PCBWay's
own placeholder asks for one line per part number in the form "Mfg Part No.,
requirement". Paste exactly (<!-- count:SENSITIVE -->455<!-- /count --> characters):

<!-- text:SENSITIVE -->
```
TCJB106M035R0200 (C17,C18): MSL3, reflow only, no iron; dry at 40 C only.
STM32F411RET6, OPA2277U/2K5, BZT52B24-TP, 1N4148W: MSL3.
ABLS-8.000MHZ-B2-T, HY7680M49SSMDOB2R20: crystals, no ultrasonic.
B3F-1000, 1715747, 0ZRM0010FF1E: do not wash; solder after cleaning.
50SGV100M8X10.5, UWT1V101MCL1GS, RVT1C101M0605, LTST-C170KGKT, PR02000201000FA100: clean with isopropyl alcohol only.
INA128P, STM32F411RET6: ESD sensitive.
930147000: no solder, see notes.
```

| Line | Maker's basis |
|---|---|
| C17, C18 | Kyocera AVX polymer tantalum: MSL 3, reflow only ("hand soldering is not recommended"), unsoldered parts dried at 40 °C for 168 h |
| MSL 3 parts | Their makers' moisture classification; floor life per J-STD-033 |
| Crystals | General rule for quartz crystals: no ultrasonic cleaning (risk to the crystal blank) |
| SW1, J1, F1, F2 | Omron: B3F "cannot be washed"; J1's open cavities trap liquid (the design's bring-up checklist fits it after the wash); Bel: "Avoid contact of PTC device with chemical solvent" |
| Alcohol only | Nichicon (C7, applied to C5, C6, C8): isopropyl alcohol or a few named water-based cleaners; Lite-On (LED1): alcohol only, under one minute; Vishay (R30): lacquer "not resistant to aggressive fluxes and cleaning solvents", tested with isopropyl alcohol |
| ESD | INA128P CDM rating only 50 V; STM32 CDM 250 V |

Sources for every line: `../jlcpcb/procurement/sources/sources.md` and
`cleaning_and_setup/cleaning_method_assessment.md`.

### Cleaning and the order of the last steps (decision C1)

PCBWay's process includes "Washing and Drying"; its factory "primarily
uses rosin-based flux", and it names "ultrasonic cleaning and alcohol
brushing" as its main cleaning methods [PW]. Which one an order gets is not
published [?]. What this board needs:

1. Flux removed completely at the high-impedance nodes (U6, U7 and the empty
   R14 pads, U5's current-limit node, R35, R37/C48), as the design's
   bring-up checklist requires.
2. No ultrasonic (Y1, Y2); alcohol only (C5-C8, LED1, R30).
3. Parts that must not be washed (SW1, J1, F1, F2) and the clamped jacks
   go on **after** the cleaning.

The "Detailed information of assembly" text (§12) asks for exactly that
sequence, and gives PCBWay a defined alternative if it cannot follow it:
fit all parts and do not clean or wash the board at all. (The first
alternative, shipping F1, F2, SW1, J1 and J4-J7 loose, was withdrawn:
PCBWay's sales reply of 2026-12-14 says it does not ship parts loose and
buys only the parts it assembles; §16.) Message 1, or the reply to the
quotation (message 6), asks which of the two PCBWay will do.

**PCBWay's answer (2026-12-16): it will clean as requested (variant W) and,
having no torque tool, tighten the jack nuts by hand only. Corrected by the
factory on 2026-12-17: it does have a torque tool set to 0.6 N·m or less,
and message 10 asks it to use it.**

| PCBWay's answer to message 1, questions 1-3 | Effect | What you do on arrival |
|---|---|---|
| Can clean with isopropyl alcohol, no ultrasonic, dry at 60-70 °C (never above 80 °C), and hand-solder F1, F2, SW1, J1 afterwards | **Variant W**: complete boards | `cleaning_and_setup/receipt_cleaning_and_setup.md`, variant W: inspection, local cleaning of the joints made after PCBWay's clean, a 60 °C bake, checks |
| Cannot (e.g. it would clean ultrasonically or with water) | **Variant N**: PCBWay fits all 123 parts and does not clean or wash the board | The same document, variant N: jacks off, your alcohol clean of the analog section (swabs only near F1, F2, SW1, J1, J3), 60 °C bake, jacks back on |
| Cannot tighten the jack nuts with a torque tool at 0.6 N·m | Nut and lock nut finger-tight only (order text item 6) | Tighten them yourself, 0.6 N·m at most (receipt document §1.3) |
| No answer before you order | PCBWay follows the §12 text: W or N may arrive | Decide on arrival with the "Which variant you have" table of the receipt document |

The texts first submitted with the order still carry the withdrawn
"ship loose" fallback and "Return unused parts". Message 6 asks PCBWay to
replace them with the §12 text and the notes PDF revision 2; check in
PCBWay's answer that it did. After that, both variants are covered and
nothing else on the order has to change.

## 10. Other Parameters (behind "More")

"Fill in to get the exact price, or leave it blank" [PDF]. Numbers per
board, from `bom/assembly_counts.json` (generated from the BOM and the
board):

| Field | Definition [PW tooltip] | Enter |
|---|---|---|
| Number of Unique Parts | "The variety of components in the BOM" | **65** (R14 not counted) |
| Number of SMD Parts | "The total number of SMDs on each board (including fine pitch and leadless)" | **108** |
| Number of BGA/QFP Parts | "ICs with more than 16pins and SMD irregular parts with more than 10pins on each board" | **2** (U8 SSOP-28, U9 LQFP-64) |
| Number of Through-Hole Parts | "The total number of THT parts on each board" | **15** (U5, U6, U7, J1, J2, J3, F1, F2, R10, R30, SW1, and the four mechanical jacks J4-J7) |

## 11. "Customized Services and Advanced Options" (assembly, behind "More")

"Below options, their cost is not included in the online quotation" [PW].

| Option | Select | Why |
|---|---|---|
| Depanel the boards to delivery | **No** | Single pieces. If PCBWay adds break-away rails (below), the §12 text already asks it to remove them before delivery |
| Conformal coating | **No** | Bring-up needs probe access, wire stubs and possible rework; a coating would also seal in residue before the leakage checks |
| Press-fit assembly | No | None |
| Box build assembly | No | The jacks are part of the board assembly (§12), not an enclosure |
| Cable wire harness assembly | No | None |
| Package box | **Neutral box** (the default here) | Leave it: "Custom box" is paid custom packaging [PW] |
| **Flying Probe Testing** | Decision **F1**: **No** by default | Tests the assembled board with moving probes "to check conductivity, shorts, and component parameters" (presence, value, polarity, opens, shorts), after assembly and before power-on; needs "ODB++ (*.tgz)" and a BOM [PW]: `stage1_iv_odb.tgz` and `pcbway_bom.xlsx`. Price not published [?] (message 1, question 7). PCBWay's own E-test page notes that probes can leave small marks and, without test pads, touch and loosen component leads [PW]. Its standard line already includes 3D solder-paste inspection, AOI before and after reflow, and a first-sample tester that checks resistor and capacitor values against the BOM [PW]; the unpowered diode checks of the bring-up checklist catch a reversed rail diode. Choose Yes only for a small fee, with the probes kept off the analog section's high-impedance pads |
| Number of X-ray test | leave empty (0) | No BGA, QFN or other hidden joints |

**Rails and fiducials.** The board has neither, and PCBWay's rules ask for
fiducials on single boards, for rails when a component is within 3 mm of
an edge, and for break-away rails on the long edges when copper comes
within 3.5 mm of the edge [PW]. Here the copper pours come to about 0.5-0.8
mm of the edge, so by PCBWay's published rule **rails are likely**. Every
surface-mount pad is at least 5.8 mm from both long edges and 4.3 mm from
the short ones; the body of C5 (a surface-mount electrolytic) comes to
about 2.3 mm from the right-hand short edge; the parts closer still are
through-hole and are soldered after reflow. Message 1, question 6 asks,
and the special request allows it ("e-mail me before changing anything").
If PCBWay wants rails: accept "Panel by Supplier" with rails on the two
long edges, removed before delivery, at the cost it states. Do not let it
change the board itself.

## 12. Detailed information of assembly (600 characters)

Limit **600** characters [PW, page code]. Paste exactly
(<!-- count:ASSEMBLY_DETAIL -->582<!-- /count --> characters):

<!-- text:ASSEMBLY_DETAIL -->
```
See stage1_iv_pcbway_assembly_notes.pdf. Lead-free. 1) R14 DNS: no paste/solder/flux. 2) Reflow bottom first. 3) THT by hand, not wave: U5,J2,J3,U6,U7,R10,R30; R10 flat 1 mm above board, R30 3 mm above, leaning away from U12. 4) Clean by alcohol brushing (IPA), no ultrasonic, dry 60-70 C. 5) Then hand-solder F1,F2,SW1,J1, no wash. 6) J4-J7 last: no solder, 2 M6x0.75 nuts below, no washer, max 0.6 Nm (no torque tool: finger-tight). If 4-5 is not possible: fit all parts, no cleaning or washing at all. 7) C6,C18 + on GND is correct. 8) No substitutes. 9) Rails, if added: remove.
```

| Item | Why |
|---|---|
| Instructions PDF | Everything that does not fit: mounting drawings, polarity list, the full order of work, assembly drawings top and bottom. PCBWay "strongly recommend[s]" such documents [PW] |
| Lead-free | PCBWay offers leaded and lead-free assembly and asks the customer to choose; the quote page has no selector [PW]. The ENIG board and every part are rated for lead-free reflow |
| R14 DNS | Pads on U7's gain node; PCBWay asks that such pads have no paste opening (done in the Gerbers) and that the order says so [PW] |
| Bottom first | TI asks that REF5025 (U2, top) be soldered in the last reflow pass ("Solder Heat Shift") |
| Through-hole by hand | 23 surface-mount parts on the bottom must not go through a solder wave; PCBWay usually hand-solders prototypes [PW] |
| R10, R30 heights | The design: R10 flat 1 mm above the board (thermal-EMF symmetry), R30 3 mm above and leaning away from U12 (heat). PCBWay accepts "leave some gap between components and PCB surface" as a BOM instruction [PW] |
| Alcohol brushing, no ultrasonic, then F1, F2, SW1, J1, then jacks | §9, decision C1. "Alcohol brushing" is one of the two cleaning methods PCBWay names; "PCB can't be washed by ultrasonic" is on its own list of customer requirements [PW] |
| Jacks | Hirschmann: 0.6 N·m maximum; an M6 washer would bridge to the ground pour; the thread is M6 x 0.75 |
| Fit all, no cleaning at all, if not possible | The defined fallback (variant N): an uncleaned board is what the owner's cleaning in variant N expects; PCBWay's standard wash may be ultrasonic with a water rinse. Shipping parts loose is not offered by PCBWay (§16) |
| Finger-tight without a torque tool | Hirschmann's 0.6 N·m is a maximum; the owner torques the nuts on arrival |
| C6, C18 | The two polarised capacitors whose + is on the ground pad: an inspector could "correct" them |
| No substitutes | The BOM is the approved order of record; the only exception is Y1, replaced by the reply of 2026-12-14 (§16): ECS-76.8-18-5PXEN-TR or JSCJ CJ03-076802020B20 |
| ("Return unused parts", dropped) | PCBWay buys only the parts it assembles and returns none (sales reply, 2026-12-14) |
| Rails | The board has no fiducials (§11) |
| Sample photos (notes PDF and message 2 only) | Both sides, so that D7/D9 on the bottom and the R10/R30 heights can be checked before PCBWay solders the through-hole parts |
| Packing | Anti-static packing is "on request" [PW]; the notes PDF asks for an ESD bag per board, not vacuum-sealed or airtight: Nichicon says not to keep capacitors in an airtight container after cleaning |

## 12a. Pricing And Build Time (right-hand panel)

Visible in the capture: "Build Time 24hours", "Shipping Cost: UNITED
STATES OF AMERICA, DHL 2-4 business days", the assembly price table
[PDF].

| Field | Select | Why | Status |
|---|---|---|---|
| PCB build time | the standard (cheapest) option, not "24hours" | With Turnkey assembly the delivery date is set by component sourcing (imported parts 5-10 working days), PCBWay's review and the sample-photo confirmation, not by the PCB build [PW] | Recommended (Q2) |
| Assembly build time, if offered | standard | The same reason | Recommended (Q2) |
| Ship to | your country | | Required |
| Shipping method | your choice | The page notes: "Customs duties and VAT are not included!" [PDF]; methods marked DDP/DTP include duty handling where offered [PW, page code] | **YOUR DECISION** |
| Calculate | click | Shows the rough price: before review it covers the PCB and assembly, not the components [PW] | Required |

## 13. After "Save to Cart"

The flow, from PCBWay's help pages [PW]:

1. **Calculate**, then **Save to Cart**. The online price is a rough one
   and, before review, covers assembly only, not components.
2. The upload page takes **Gerber, BOM, pick-and-place and "other
   files"**: upload the files of §0. If a slot refuses a PDF, zip it. The
   page can be completed later under the order list ("Under review").
   Alternatively e-mail the files to service@pcbway.com with the subject
   "Files for order number <number>" (message 2). The centroid is one file,
   `pcbway_centroid.csv`, for both sides.
3. **Review.** Files are usually reviewed within about 30 minutes; assembly
   orders take 1-2 working days. PCBWay then e-mails the **complete
   quotation including components**. Check it line by line (§0, step 3),
   including the bought quantity of each line (no full reels or minimum-buy
   lots without asking).
4. **Engineering questions** come by e-mail and hold the order until you
   answer. Reply to the sales representative by e-mail (message 3).
5. **Payment** after the review has passed.
6. PCBs and stencil are made while the parts are bought; imported parts take
   5-10 working days.
7. **Sample photographs** for confirmation during assembly: through-hole
   parts are placed but not yet soldered at that stage, so mistakes can
   still be corrected [PW]. The notes PDF and message 2 ask for photos of
   both sides. Use the checklist in §14.
8. Prototype assembly usually finishes about 3 working days after the
   photos are confirmed [PW]; then shipping.

Likely engineering questions and the answers:

| Question | Answer |
|---|---|
| J3 annular ring / hole size / hole spacing | Build as designed: it is the connector maker's footprint (GCT USB4085). Do not change the holes |
| U2/U4/J3 pad gaps, mask dams | Open the mask across those pads; do not trim the copper |
| 6/6 mil not enough, 5/5 needed | Accept, if the price change is stated |
| 6.10 mm holes milled, surcharge | Accept |
| No fiducials / copper near the edge: add rails? | Yes, rails on the two long edges, removed before delivery; do not change the board |
| Solder mask openings cannot be made 1:1; enlarge by 0.05 mm per side? (asked 2026-12-17) | **Yes** (message 9). Every other-net track and via is at least 0.20 mm from a pad, so none is exposed; vias stay tented; U8 and U9 lose their dams as U2, U4 and J3 already had; no pad trimming |
| Centroid: one file for both sides / bottom-side convention | One file by choice; the Layer column says Top or Bottom. Origin at the board's lower-left corner (Gerber point X 69.25 / Y -95.00), Y up; bottom X not mirrored, viewed from the top; rotation as KiCad writes it; the Pad X/Y columns give pin 1 (the cathode of D7 and D9) |
| Reference designators missing on the silkscreen | 37 fitted parts have no designator on the silkscreen (and H1-H3, TP3, TP5, TP6, which are not parts); all are on the assembly drawings, the last two pages of the notes PDF |
| Drawing or ODB++ shows another value or part number than the BOM | The BOM governs (the ODB++ carries the schematic's values; the drawings show designators only) |
| R14 in the drawings but not in the BOM placement | DNS by design |
| A part not available | No substitute: message 4 |

## 14. Sample photos, and the boards on arrival

Check PCBWay's sample photos (both sides, asked for in the notes PDF and
message 2) against this list before confirming them; check the
pre-shipping photos too if you sent message 5, and check again on arrival:

- **D7, D9 (bottom): cathode band on the pad nearer the board edge with the
  four jack holes.** A reversed D9 shorts the -15 V rail.
- C1, C2, C5-C8, C17, C18, C29: + end at the silkscreen + end. **C6 and C18
  have + on the ground pad**; that is correct.
- D1-D4, D8 (top): cathode band at the silkscreen bar. LED1: cathode
  (pad 1) at the silkscreen cathode mark, the end toward the jack edge.
- U1-U4, U8-U12, D6: pin 1 at the silkscreen mark. U5: tab side as the
  outline. U6, U7: notch toward the R10 edge. J3: opening at the board
  edge. J1: wire openings toward the board edge.
- R10 flat, 1 mm above the board; R30 3 mm above and leaning toward the
  jack edge, clear of U12.
- R14 pads empty and clean.
- J4-J7 (both variants): collar on top, one nut below plus a lock nut, no
  washers (finger-tight if PCBWay had no torque tool).

Then follow `cleaning_and_setup/receipt_cleaning_and_setup.md` and, from
there, `docs/bringup_checklist.md` §2.

## 15. What changed from the JLCPCB order

| Item | JLCPCB package | PCBWay package | Why |
|---|---|---|---|
| Who fits the twelve "customer" positions | You | **PCBWay** (Turnkey) | You asked for as many items in the BOM as possible; PCBWay buys from global distributors |
| BOM | `Comment, Designator, Footprint, JLCPCB Part #`, 58 rows, LCSC numbers | PCBWay's template: manufacturer + MPN, description, package, Type (SMD / thru-hole / DNS), instructions, Substitutes = No; 65 part numbers + R14 as DNS | PCBWay buys by manufacturer part number [PW] |
| Stock | JLCPCB's live stock, checked by script | Not published by PCBWay: all parts assumed available, as instructed; known risks flagged (Y1, F1/F2, J2). The quotation found all but Y1 | §0, §16 |
| Placement file | One CPL, JLCPCB rotation offsets, Gerber frame | One file for both sides (your choice; Layer column), KiCad rotations, origin at the board's lower-left corner, centre, origin and pin-1 positions in PCBWay's sample columns | PCBWay's KiCad guide puts the origin there [PW]; PCBWay's help also suggests one file per side, so the Layer column and the top-rows-first order keep the sides apart |
| ODB++ | `.zip` | `.tgz` | PCBWay's flying-probe option asks for "ODB++ (*.tgz)" [PW] |
| Text boxes | 200 / 500 / 500 characters | 600 / 500 / 600 | PCBWay's page code |
| Gold thickness choices | 1U", 2U" | 1U", 2U", 3U" | Page |
| Solder mask dams at U2, U4, J3 | Kept (JLCPCB green: 0.10 mm) | Opened (PCBWay green: 0.19 mm) | PCBWay's minimum [PW] |
| Cleaning | Owner's job after hand-fitting; JLCPCB told not to clean | PCBWay cleans with alcohol, then fits the non-washable parts; or fits everything without cleaning and you clean (PCBWay does not ship parts loose) | §9 |
| Receipt leakage check of U6/U7 gain holes | Possible (holes empty on arrival) | **Lost**: U6 and U7 arrive fitted. Replaced by inspection of the R14 pads and a humidity test of the calibrated gain (the bring-up calibration itself absorbs a static leak) | `cleaning_and_setup/receipt_cleaning_and_setup.md` §1.4 |
| Product number | JLCPCB adds none by default | Remove for USD 1.50 | §4 |
| Edge rails | JLCPCB adds them for Standard PCBA | Likely by PCBWay's published rule (copper within 3.5 mm of the edge); PCBWay decides and quotes; removed before delivery | §11 |
| Gerbers | | Unchanged | Same file |

## 16. The component quotation of 2026-12-14 and your reply

PCBWay's quotation **T-2Y4W1214178A** (1 assembled board, components USD
326.78; assembly and PCB not yet priced) matches the uploaded BOM line for
line. It asks three things and states two policies.

| PCBWay | Your reply (message 6, answers in the file's Customer Reply column) |
|---|---|
| Y1 out of stock: recommend a substitute or supply it | Use **ECS-76.8-18-5PXEN-TR** (7.68 MHz, 18 pF, 60 Ω, HC-49/US SMD, Digi-Key stock); second choice **JSCJ CJ03-076802020B20** (LCSC). A new substitution: sending the reply approves it |
| R14 DNS | Confirmed |
| R30 bought as PR02000201000FR500 | Correct (reel code, already allowed) |
| "We do not ship part loose" | The fallback becomes "fit all parts, no cleaning at all" (variant N, §9) |
| "We will not return unused parts" | "Return unused parts" withdrawn |

The reply also:
- asks PCBWay to re-check the jack price: USD 27.63 each, about 25x the
  distributor price;
- asks it to re-check the INA128P price (quoted at 2.1x Digi-Key) and keep
  to a TI-authorised source;
- withdraws the BOM's LCSC references for U2, U3, U4, U5 and U8 and asks
  PCBWay to buy them only from TI-authorised channels: U3, U4, U5 and U8
  are quoted below Digi-Key's price (U4 and U8 also below TI.com's own),
  which matches LCSC and broker prices;
- asks it to check five small passives.

The review, the evidence and what to check in PCBWay's answer:
[`quote_reply/README.md`](quote_reply/README.md). Attach
`quote_reply/T-2Y4W1214178A-1units-pcbway_bom-customer-reply.xls` and
`upload/stage1_iv_pcbway_assembly_notes.pdf` (revision 2).
