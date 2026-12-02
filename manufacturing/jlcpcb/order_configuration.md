# JLCPCB order configuration: stage1-iv PCB + assembly

Follow this top to bottom while the JLCPCB quote page is open. It covers every
field in the page capture supplied on 2026-12-01 (`Online PCB Instant Quote`,
3 pages), the fields that have appeared since (ENIG gold thickness, the Board
Cleaning choices, the Flying Probe Test choices), and the steps that follow
the quote page.

How to read the tables:

- **Select** is the option to click. **Status** is one of *Required* (the
  board or the process needs it), *Recommended* (engineering choice, reason
  given), *Default* (leave as the page has it), *Not applicable*, or
  **YOUR DECISION**.
- Where a fact comes from: **[PDF]** visible in the capture; **[JLC]** stated
  on an official JLCPCB page or in the quote page's own texts and program
  code, read on 2026-12-02; **[ENG]** engineering judgment from this board;
  **[?]** could not be verified, check on screen.

Nothing here has been submitted to JLCPCB.

---

## 0. Summary

**What is ordered.** Five 2-layer FR-4 boards, 107.25 x 62.25 mm, 1.6 mm,
1 oz, ENIG with 2 U" gold, green, with Standard PCBA on both sides.

**The parts.** The three substitutions (U3 OPA2277U/2K5 C485984, D7 MCC
BZT52B24-TP C507293, Y1 Huiyuan HY7680M49SSMDOB2R20 C5265772) were approved
by the owner on 2026-12-02. There is one BOM and one CPL; the earlier
"strict" pair no longer exists.

**Files** (all in `manufacturing/jlcpcb/upload/`, also together in
`stage1_iv_jlcpcb_upload.zip`):

| When the page asks for | Upload |
|---|---|
| Gerber file (use **Re-Upload**: do not keep the files already on the page) | `stage1_iv_gerbers.zip` |
| BOM | `jlcpcb_bom_with_substitutions.csv` |
| CPL | `jlcpcb_cpl_with_substitutions.csv` |
| File for the Flying Probe Test (upload control under that option) | `stage1_iv_odb.zip` |
| Attachment in the Assembly remark dialog ("Attach") | `stage1_iv_assembly_notes.pdf` |

**PCB settings that differ from the capture:** Surface Finish **ENIG**
(capture: OSP) with Gold Thickness **2 U"**; Confirm Production file **Yes**
with "Do not confirm automatically" ticked; PCB Remark filled in. Optional:
Material Type KB6165F - TG155. Everything else stays as captured.

**PCBA settings that differ from the capture:** Confirm Parts Placement
**Yes** with "Do not confirm automatically" ticked; Depanel boards & edge
rail **Yes**; Flying Probe Test **Yes (Other Design)** with the ODB++ file;
Assembly remark **Yes** with the text of section 9 and the PDF attached;
Board Cleaning per decision C1 (default **No**). Photo Confirmation is
optional.

**JLCPCB assembles 111 parts** (58 part numbers; 88 on top, 23 on the
bottom): every surface-mount part, plus through-hole U5 (OPA547T), J2 (SWD
header) and J3 (USB-C), which it solders by hand.

**You install twelve positions per board afterwards**
(`bom/customer_install_with_substitutions.csv`). What to buy, where, how to
fit it and how to clean the board is in [`procurement/`](procurement/README.md):

| Parts | Why JLCPCB does not fit them |
|---|---|
| U6, U7 INA128P (DIP-8) | exact part has zero JLCPCB stock |
| F1, F2 0ZRM0010FF1E | exact part has zero JLCPCB stock; no equivalent meets the design |
| R10 RS02B10R00BE12, R30 PR02000201000FA100 | not in JLCPCB's library; both need special lead forming and mounting height |
| SW1 tact switch, J1 terminal block | fitted after the wash (SW1 cannot be washed, J1 traps liquid). JLCPCB stocks both and does not sell loose parts |
| J4-J7 4 mm sockets (Hirschmann BU 10, 930147000) | clamped hardware, fitted last |

### Before you pay

| # | To do | Where |
|---|---|---|
| 1 | Decide **C1**, Board Cleaning. Default: "No". "Caution for Special Parts" only after JLCPCB has answered the pre-order message | section 8, `procurement/cleaning_method_assessment.md` |
| 2 | Click Gold Thickness 2 U" and see that PCB Assembly stays available | section 3 |
| 3 | Check on the distributors' pages that the hand-fitted parts can be bought: all seven were in stock at a listed distributor on 2026-12-02, but Mouser's prices **and minimum quantities** for R10, R30 and F1/F2 could not be read. Above all: is R30's order code PR02000201000FR500 sold in pieces, or only as a 5000 reel? | `procurement/parts_to_order.xlsx`, `procurement/component_sourcing_report.md` |
| 4 | Re-check JLCPCB's stock: `python3 scripts/validate.py --live` | `component_sourcing/component_availability.md` |
| 5 | Choose payment **Review Before Payment**, so that the fees JLCPCB adds at review (flying probe) are shown before you pay | section 10 |

### Decisions that are yours

| # | Decision | Recommendation |
|---|---|---|
| **Q1** | PCBA Qty: 2, 3, 4 or 5 of the 5 boards | 5 if the parts cost is acceptable (the checklist has tests "only if a board can be spared"); otherwise 3. The procurement workbook follows this number |
| **Q2** | PCB build time and shipping method | No engineering preference. Do not pick a 24 h build: the confirmations need your replies |
| **C1** | Board Cleaning: "No", or "Caution for Special Parts" | "No" unless JLCPCB confirms five points in writing (section 8). Never "Solvent-based cleaning"; never "Dry-ice cleaning" on its own |
| **F1** | Accept the fee JLCPCB quotes for the Flying Probe Test at review | The test is selected by default in this guide. The fee is not published; if it is out of proportion, ask support to remove the option |

Settled since the first issue of this guide: the three substitutions
(approved); who fits the out-of-stock parts (you); the jack (chosen from its
drawing; fits the board unchanged). Not settled, and not part of this
order: how the jacks also hold a front panel (no enclosure is defined in
the design; `reports/unresolved_issues.md` 1.9).

---

## 1. Upload

| Setting | Select | Why | Status |
|---|---|---|---|
| **Re-Upload** (top right) | `upload/stage1_iv_gerbers.zip` | The committed board stores its ground pours unfilled; this archive is plotted with the pours filled, after a clean DRC, with no solder paste on the DNP part R14. It replaces whatever is on the page now | Required |
| "Detected 2 layer board of 62.25x107.25mm" | must read exactly this again after the upload [PDF] | The outline is 107.25 x 62.25 mm. A different size means the wrong file | Required check |
| **Gerber Viewer** | open it; both copper layers must show two large pours split by a vertical gap near the middle | Guards against an unfilled plot | Recommended |

## 2. Board basics

| Setting | Options in the capture | Select | Why | Status |
|---|---|---|---|---|
| Base Material | FR-4, Flex, Aluminum, Copper Core, Rogers, PTFE Teflon, HDI | **FR-4** | The design is a standard rigid FR-4 board | Required |
| Layers | 1, 2, 4, 6 ... 16, More | **2** | F.Cu and B.Cu only | Required |
| Dimensions | 107.25 * 72.25 mm | leave as filled in | 62.25 mm plus the two 5 mm edge rails JLCPCB adds for assembly [PDF] | Default |
| PCB Qty | 5 | **5** | Smallest quantity offered; boards that are not assembled arrive bare | Default |
| Product Type | Industrial/Consumer electronics, Aerospace, Medical | **Industrial/Consumer electronics** | A laboratory instrument. Aerospace/Medical force extra options [JLC] | Required |

## 3. PCB Specifications

| Setting | Options | Select | Why | Status |
|---|---|---|---|---|
| Different Design | 1, 2, 3, 4, free field | **1** | One design in the files | Required |
| Delivery Format | Single PCB, Panel by Customer, Panel by JLCPCB (row hidden behind the page header in the capture) | **Single PCB** | One board per unit; JLCPCB adds the assembly rails itself | Required |
| PCB Thickness | 0.4 ... 2.0 mm | **1.6mm** | Design value; connector and jack hardware assume it | Required |
| PCB Color | Green, Purple, Red, Yellow, Blue, White, Black | **Green** | Finest solder-mask bridge JLCPCB offers (0.10 mm between pads; black and white need 0.13 mm) [JLC]: the 0.15 mm gaps of U2, U4 and J3 and the 0.20 mm gaps of U9 can keep their mask dams. Another JLCPCB page says bridges on 2-layer boards must be asked for, so the PCB remark asks; check them in the production file | Recommended |
| Silkscreen | White | **White** | Only choice | Default |
| Material Type | FR4 TG135, KB6164 - TG135, KB6165F - TG155, Nan Ya NP-140F | **KB6165F - TG155** | Two reflow passes, hand soldering by JLCPCB and by you, a wash and bake, and rework during bring-up: the higher-Tg laminate is the more forgiving [ENG]. JLCPCB's tooltip calls Tg 155 "appropriate for lead-free assembly", but its own list of cases for choosing it does not include a board like this one [JLC]; price and lead-time effect were not established. **FR4 TG135** (as captured) is acceptable | Optional |
| Surface Finish | OSP (New), HASL(with lead), LeadFree HASL, ENIG | **ENIG** | See "Why ENIG" | Required |
| **Gold Thickness** (appears when ENIG is selected) | 1 U", 2 U" | **2 U"** | See "Gold thickness" | Recommended |

**Why ENIG.** (a) Flat pads for the 0.5 mm-pitch LQFP-64 and the 0.65 mm
VSSOP/SSOP parts; JLCPCB calls both HASL finishes "unsuitable for fine-pitch
components" [JLC]. (b) Many pads stay bare after assembly and are soldered or
contacted later: the customer-installed parts, the eight test pads, the
empty R14 pads and the four jack pads, where the electrical joint is a
clamped contact. JLCPCB says OSP "requires prompt use" and that on
double-sided boards "the second side shall be soldered immediately" [JLC];
bare OSP copper would be oxidised by the time you solder to it. (c) No
HASL flux on the bare board next to high-impedance nodes. (d) Lead-free, so
JLCPCB's standard lead-free paste applies.

### Gold thickness: select 2 U"

U" is microinch: 1 U" = 0.0254 µm (25 nm), 2 U" = 0.0508 µm (51 nm). **This
is the immersion-gold layer only.** Under it lies the electroless nickel,
"approximately 3-6 micrometers" at JLCPCB [JLC], a hundred times thicker and
the same for both options. Solder wets the nickel; the gold's one job is to
keep the nickel free of oxide until then.

| | 1 U" (page default) | 2 U" |
|---|---|---|
| Against IPC-4552 (immersion gold: at least 0.05 µm at −4 sigma in the 2002 edition; 0.04 µm only by documented exception under Amendments 1 and 2; 0.04-0.10 µm from Rev A) | 0.0254 µm: **below the minimum of every edition** | 0.0508 µm: at the 2002 minimum and inside the Rev A/B window, if JLCPCB's figure is nominal (JLCPCB states no tolerance) |
| Corrosion protection of the nickel | "a low gold thickness bears a high risk for porous layer formation" (plating supplier's study; its thinnest sample, 40 nm, is already thicker than 1 U") | the same study: from about 0.05 µm "the gold layer appears to be dense enough" |
| Oxidation in storage and through heat | nickel oxide reaches the surface through the pores and grows with thermal exposure. IPC allowed gold as thin as 0.04 µm only with "limited time from manufacturing to assembly" | the bare pads tolerate months rather than weeks [ENG; JLCPCB states no shelf life for either] |
| Solderability of pads soldered at JLCPCB | no practical difference: they are soldered within hours | the same |
| Hand soldering and rework by you, after two reflow passes and storage | **the weak case.** The holes of the 12 hand-fitted positions, the 8 test pads and the R14 pads go through both reflow passes bare. A tarnished nickel pad wants an active flux, the opposite of what the high-impedance nodes want | wets more readily with the mild rosin flux this board calls for |
| Contact at the test pads and the jack pads | neither thickness is a wear surface (JLCPCB: thin ENIG gold wears away "in only a couple of dozen insertion cycles"). What counts is clean nickel under the gold when the jack is clamped | better, for the porosity reason. JLCPCB's own text treats ENIG as adequate for fewer than about 20 insertion cycles; probe touches are gentler than insertions, but solder the wire stubs early and probe the stubs rather than the pads |
| Downside: nickel corrosion ("black pad") | least gold-bath exposure | slightly more, at half the 0.10 µm ceiling that IPC set against it |
| Downside: gold embrittlement of solder joints (threshold about 3 % gold by weight) | 0.1-0.3 % | 0.2-0.7 % on this board's pads (0603: 0.22-0.26 %; LQFP-64 lead: 0.4-0.7 %): 4 to 15 times under the threshold [ENG, calculated] |
| Cost | none extra | a price-list line "2 U" Gold Thickness" appears on the page; the amount is not published [?]. JLCPCB's surcharge by exposed-copper area applies only above 30 % coverage, which this board does not reach |

So the extra gold buys margin exactly where this board is unusual (bare
pads that are soldered and clamped by hand after storage), and neither
known penalty of thicker gold comes into play at 2 U".

**If the page will not take 2 U" with assembly.** The page's code contains a
notice "The PCB specs you chose are not available for SMT assembly" that
lists "2 U" gold thickness is not supported." It sits among the limits of
Economic assembly (the same list rules out 2 oz copper and purple boards),
and JLCPCB's capability page gives Standard PCBA "No limit" on surface
finish, so 2 U" should be accepted for this Standard order; this could not
be tried without operating the page [?]. Click 2 U" and look: if PCB
Assembly (Standard) stays available, done. If the page refuses, or shows no
Gold Thickness row at all, either ask support
(`procurement/jlcpcb_support_messages.md`, message 4) or order **1 U"** and
compensate: keep the boards sealed and dry, and fit the hand-soldered parts
and the test-pad stubs within a few weeks of delivery.

## 4. High-spec Options

| Setting | Options in the capture | Select | Why | Status |
|---|---|---|---|---|
| Outer Copper Weight | 1, 2, 2.5, 3.5, 4.5 oz | **1 oz** | Design value; routed at 0.20 mm | Required |
| Via Covering | Tented, Untented, Plugged, Epoxy Filled & Capped, Copper paste Filled & Capped | **Tented** | Matches the Gerbers (vias covered both sides). Plugged would seal the barrels against trapped flux and wash liquid, but JLCPCB cannot ink-plug vias closer than 0.35 mm to a pad [JLC] and 13 of the 113 vias are; choosing it invites an engineering query for little gain. The post-wash bake covers tented vias | Recommended |
| Via Plating Method | Not Specified, Conductive Adhesive, Horizontal Electroless Copper Plating | **Not Specified** | The other two are for heavy copper and filled vias [JLC] | Default |
| Min via hole size/diameter | 0.3mm/(0.4/0.45mm) ... 0.1mm/(0.2/0.25mm) | **0.3mm/(0.4/0.45mm)** | Smallest via is 0.30 mm drill, 0.60 mm pad | Required |
| Board Outline Tolerance | ±0.2mm(Regular), ±0.1mm(Precision) | **±0.2mm(Regular)** | Plain rectangle, no fit-critical edge | Default |
| Confirm Production file | No, Yes | **Yes**, and in the dialog that opens tick **Do not confirm automatically**, then Confirm | JLCPCB sends its processed production file for approval before fabrication. Check there that J3's 0.40 mm holes and 0.6 mm slots are unchanged and both pours are present. Without the tick it approves itself: "please confirm within {0} hours ... Otherwise, your order will be automatically confirmed and put into production directly" [JLC]. With the tick, "production will not start until we have your confirmation" [JLC], so answer promptly | Recommended |
| Mark on PCB | Remove Mark, 2D barcode (Serial Number) | **Remove Mark** | "No mark will be added on the PCB by default" [JLC]; no free silkscreen area was reserved for a barcode | Default |
| Electrical Test | Flying Probe Fully Test | **Flying Probe Fully Test** | Only choice. This is the **bare-board** test: every unassembled board is tested for opens and shorts in the copper. It is not the assembled-board test of section 8 | Default |
| Gold Fingers | No, Yes | **No** | None on the board | Not applicable |
| Castellated Holes | No, Yes | **No** | None | Not applicable |
| Edge Plating | No, Yes (greyed) | **No** | None | Not applicable |
| Blind Slots | No, Yes | **No** | None. J3's four slots are ordinary plated through slots, 0.6 mm wide (JLCPCB minimum 0.5 mm on 2 layers [JLC]) | Not applicable |
| UL Marking | No, Yes (Any Position), Yes (Specify Position) | **No** | Not a certified product | Not applicable |
| Humidity Indicator Card | No, Yes (greyed) | **No** | "Not supported for PCB assembly" [JLC] | Not applicable |

## 5. PCB "Advanced Options" (collapsed in the capture)

The capture does not show this block. Its contents below come from the quote
page's own tooltip texts [JLC]; confirm on screen and leave anything not
listed at its default.

| Setting | Select | Why | Status |
|---|---|---|---|
| 4-Wire Kelvin Test | **No** | Milliohm test of via barrels, required by JLCPCB only for aerospace/medical orders. The board has 113 ordinary vias and no current above 150 mA | Optional |
| Paper between PCBs | leave as is | Disabled automatically for assembly orders [JLC] | Not applicable |
| Superb Quality Appearance | leave as is | Disabled automatically for assembly orders [JLC] | Not applicable |
| Silkscreen Technology | default; choose **High-definition Exposure** if it is offered | The silkscreen outlines are 0.12 mm wide and eight labels are 0.8-0.9 mm high, under JLCPCB's stated 0.15 mm / 1.0 mm for legibility [JLC]. The tooltip says this option is "currently unavailable" for some orders | Optional |
| Package Box | default | Cosmetic (logo on the box) | Default |
| Inspection Report | **No** | Adds delay [JLC]; nothing here needs a certificate | Optional |

## 6. PCB Remark (text box, 200 characters)

Limit: 200 characters (`maxlength:"200"` in the page code [JLC]). Paste
exactly (194 characters):

```
J3 USB-C: keep the 0.40 mm plated pin holes and four 0.6 mm plated slots as drawn (GCT USB4085), do not reduce. The three 3.2 mm holes are NPTH. Keep solder mask bridges between IC and J3 pads.
```

Why: J3's pin pads have a 0.15 mm annular ring, under the 0.18 mm JLCPCB
states as its minimum for 2-layer boards [JLC]. JLCPCB's own library
footprint for this connector uses an even smaller ring, so it is built
routinely, but a CAM engineer who "repairs" the ring by shrinking the drill
would make the connector impossible to fit. The last sentence asks for the
solder-mask webs between the pads of U2, U4 and J3 (0.15 mm gaps) and U9
(0.20 mm), which JLCPCB may otherwise open up on a 2-layer board. Nothing about gold
thickness, cleaning or assembly belongs here: the page keeps PCB and
assembly remarks apart ("Other remarks about the PCBA or stencil, please
fill in the corresponding areas" [JLC]). Status: Recommended.

## 7. PCB Assembly

Switch **PCB Assembly** on. Both thumbnails ("Assemble top side", "Assemble
bottom side") stay selected.

| Setting | Options in the capture | Select | Why | Status |
|---|---|---|---|---|
| PCBA Type | Economic (greyed), Standard | **Standard** | Economic "only supports single sided placement" [JLC]; 23 placed parts are on the bottom | Required |
| Assembly Side | Top Side, Bottom Side, Both Sides | **Both Sides** | 88 placed parts on top, 23 on the bottom | Required |
| PCBA Qty | 5, Custom Qty ("Qty from 2 to 5") | **5**, or Custom Qty 2-4 | Decision Q1. Set the same number in `procurement/parts_to_order.xlsx` (Quantity Planner, cell B2) | **YOUR DECISION** |
| Edge Rails/Fiducials | Added by JLCPCB, Added by Customer | **Added by JLCPCB** | "Edge rails and fiducials are required for Standard PCBA" [JLC]; the board has neither, and pads sit 0.9-3 mm from all four edges. JLCPCB adds two 5 mm rails with its fiducials. The page words this as rails "on the shorter sides"; the size it shows (107.25 x 72.25 mm [PDF]) means they run along the two 107.25 mm edges | Required |
| Confirm Parts Placement | No, Yes | **Yes**, and in the dialog that opens tick **Do not confirm automatically**, then Confirm | JLCPCB's engineers "check and adjust the parts placement and polarity within 4-6 hours" and ask you to confirm in Order History > DFM Analysis [JLC]. Compare with `cpl/overlay_top.png` and `overlay_bottom.png`; pass criteria in section 12. Without the tick the order "will be automatically confirmed and put into production" after a stated number of hours [JLC] | Recommended |
| Stencil Storage | No, Yes | **No** | One-off build | Not applicable |
| Fixture Storage | No, Yes | **No** | One-off build | Not applicable |
| Parts Selection | By Customer (Self-Service), By JLCPCB (Manual Match) | **By Customer (Self-Service)** | Every BOM row carries a verified JLCPCB part number; manual matching could pick look-alike parts | Required |

## 8. PCBA "Advanced Options"

Each of these is a drop-down. JLCPCB reviews advanced options and remarks
after the order is placed ("reviewed to confirm technical feasibility and
process compatibility") and may add fees at that stage [JLC].

| Setting | Capture shows | Select | Why | Status |
|---|---|---|---|---|
| Bake Components | No | **No** | The moisture-sensitive parts here are MSL 3 at most and come from JLCPCB's stock; JLCPCB's tooltip says parts normally need baking only at MSL 5 or higher [JLC]. Its baking service is a hot pre-bake of loose components; Kyocera AVX gives 40 °C for 168 h as the drying condition for C17/C18 (MSL 3), and the design's checklist asks for that instead of a hot bake. This is about pre-baking parts, not about drying a finished board | Recommended |
| **Board Cleaning** | No | Decision **C1**: **No** (default), or **Caution for Special Parts** | See "Board Cleaning" below | **YOUR DECISION** |
| Packaging | Antistatic bubble film | **Antistatic bubble film** | Adequate for five boards. U5 stands upright about 19 mm above the board: check on arrival that its leads are not bent | Default |
| Depanel boards & edge rail before delivery | No | **Yes** | Otherwise boards arrive with the rails attached [JLC] and you break them off next to F1, R10 and the jack pads | Recommended |
| **Flying Probe Test** | No | **Yes (Other Design)**, then upload `stage1_iv_odb.zip` in the upload control that appears under the option | See "Flying Probe Test" below | Recommended; fee is decision F1 |
| Function test | No | **No** | JLCPCB needs your test procedure and equipment [JLC]. This board needs ±15 V and +5 V supplies, firmware flashed over SWD and judgment of analog readings: that is bring-up, not a factory test | Not applicable |
| Photo Confirmation | No | **Yes** if its tooltip confirms photographs for your approval before shipment; else **No** | No official description of this option, its fee or its timing was found [?]. Read the tooltip on screen. If it is what the name says, it is a cheap polarity check on a 5-board build | Optional |
| Conformal Coating (cleaning included) | No | **No** | Bring-up needs probe access, soldered wire stubs on TP1-TP8 and possible rework (R7, R38, R15/R17); coating would also seal in any residue before the leakage checks | Required |
| Special stencil | No | **No** | Finest pitch is 0.5 mm with ordinary 0603 passives; a standard stencil suits | Default |
| Solder Paste | High temp. | **High temp.** | Standard lead-free paste. Medium/low-temperature pastes give weaker joints and exist for heat-sensitive parts [JLC]; every part here, C17/C18 included (260 °C peak), tolerates the standard profile | Required |
| Nitrogen reflow soldering | No | **No** | No benefit on ENIG with these packages | Default |
| Assembly remark | No | **Yes**, paste the text of section 9, and **Attach** `stage1_iv_assembly_notes.pdf` | Carries the polarity, handling and cleaning requirements | Required |
| "I agree to the Terms and Conditions of JLCPCB assembly Service" | unticked | tick | Needed to continue. Note two terms: boards are not washed unless asked, and a part whose footprint does not match is left off without liability [JLC] | Required |

### Board Cleaning (decision C1)

JLCPCB's choices now are "Dry-ice cleaning" (about USD 0.16 per piece),
"Solvent-based cleaning" (about USD 0.25 per piece) and "Caution for Special
Parts" (with a remark box); cleaning adds a day [JLC, the page's help text].
The full assessment is `procurement/cleaning_method_assessment.md`. In short:

- JLCPCB publishes nothing about either process: not the solvent, not
  whether there is a rinse or a drying step, not any ESD protection during
  dry-ice blasting, not a cleanliness level. It describes the service as one
  for boards with "strict appearance requirements" [JLC].
- The clean that decides this instrument's accuracy is yours whatever is
  ordered: U6, U7, R10 and R30, at the highest-impedance nodes, are soldered
  by you after delivery (`procurement/post_pcba_cleaning_sop.md`).
- A solvent wash of unknown chemistry, without a known rinse, is the one
  option that can leave the board worse than untouched, under ICs and inside
  J3 where you cannot follow.
- The page builds every advanced option as one single-choice list, so the
  three entries almost certainly exclude each other: "Caution for Special
  Parts" is a third way of ordering cleaning, not an addition to a method.
  **Look at the page: one list or two.**

| What you find or decide | Select | Paste |
|---|---|---|
| You order today, or JLCPCB's answer is missing or incomplete | Board Cleaning: **No** | nothing here; item 5 of the Assembly remark tells JLCPCB not to clean |
| JLCPCB has confirmed in writing (questions 1-5 of the pre-order message): with "Caution for Special Parts" the board is still cleaned; your remark reaches the operator; dry ice only, with the jet kept off Y1 and Y2; an ESD control is used and named; the boards are completely dry when packed | Board Cleaning: **Caution for Special Parts** | the special-parts remark below, in the remark box of that option |
| "Caution for Special Parts" is a separate control, and you do **not** have the five confirmations | Board Cleaning **No**; leave "Caution for Special Parts" **unselected** | nothing (the remark asks for cleaning; item 5 of the Assembly remark already rules out ultrasonic and solvent) |
| "Caution for Special Parts" is a separate control, and you **do** have the five confirmations | Board Cleaning **Dry-ice cleaning** **and** "Caution for Special Parts". If the page will not combine them, Board Cleaning **No** | the special-parts remark below |
| Never | "Solvent-based cleaning"; "Dry-ice cleaning" without the special-parts declaration; "Caution for Special Parts" together with "Solvent-based cleaning" | |

Special-parts remark. Limit 500 characters (every advanced-option remark
dialog has `maxlength:"500"` in the page code [JLC]; that this option uses
that dialog is by construction, the label itself is not in the static code
[?]). Paste exactly (455 characters):

```
Y1 (Huiyuan HY7680M49SSMDOB2R20) and Y2 (Abracon ABLS-8.000MHZ-B2-T) are HC-49S quartz crystals (crystal oscillator parts): no ultrasonic cleaning, and do not aim the dry-ice jet at them. Please clean with dry ice only, with ESD protection if you have it. No solvent or liquid cleaning: the makers of the electrolytics C5-C8 and of LED1 restrict cleaning agents, and USB connector J3 is open. If this cannot be done, do not clean the boards and e-mail me.
```

It names Y1 and Y2 by designator and part number and as what they are,
forbids ultrasonic cleaning, keeps the dry-ice jet off them, restricts the
method to dry ice, and makes the untouched board the fallback. C17 and C18
are deliberately not in it: their maker calls tantalum chip capacitors
"compatible with most PCB board cleaning systems"; their 40 °C figure
concerns drying unsoldered parts before reflow and is in the Assembly
remark. Whichever choice you make, the Assembly remark's item 5 is valid.

### Flying Probe Test

| Question | Answer | Basis |
|---|---|---|
| Which choice | **Yes (Other Design)** | "If designed with EDA, a PCBDOC file is needed ... If designed with other software, an ODB++ file is needed." [JLC, help article on personalized services, item 14]. "EDA" is JLCPCB's own EasyEDA. This design was made with KiCad and SKiDL: "other software" (the article names Altium and Fusion 360, not KiCad; KiCad falls under it by exclusion) |
| Why two "Yes" choices | They tell JLCPCB which design file to expect: its own PCBDOC, or ODB++ | the same article |
| File | `upload/stage1_iv_odb.zip`: ODB++ 8.1 written by KiCad 10 from the same board copy as the Gerbers. One step, copper, mask, paste, drill, profile 107.25 x 62.25 mm, component layers for both sides (135 footprints), CAD netlist (124 nets). `scripts/check_odb.py` proves it matches the board, the drill files and the CPL | `procurement/procurement_validation.md`, check 14 |
| How it is submitted | On the quote page: selecting the choice should show a one-file upload control under the option (zip or rar, under 50 MB), and "Save to cart" waits for the file [JLC, page code]. Which choice shows the control is decided when the page runs and was not observed [?] | page code |
| If no upload control appears | Attach the zip in the Assembly remark dialog (it takes zip files up to 10 MB; this one is 0.3 MB), and send message 3 of `procurement/jlcpcb_support_messages.md` after ordering | JLCPCB: "you can make a note when placing an order, or contact our Support team" |
| Other files | None asked for. BOM and CPL are part of the order | |
| What is tested | The **assembled** board, "typically performed after SMT placement and before through-hole assembly": "Open and short circuit detection", "Component value verification", and "forward voltage, conduction state, and component polarity" of parts whose leads can be touched [JLC, inspection and testing capabilities] | |
| What is not | Not a functional test: nothing is powered, no IC is exercised. The through-hole joints JLCPCB makes afterwards (U5, J2, J3) are not covered. Parts in parallel are measured as one; megohm values and small capacitors beside large ones cannot be told apart [ENG] | |
| The 0.5 mm-pitch MCU (U9) | All its leads are gull-wing and can be touched; JLCPCB states "positioning accuracy reaching ±0.02 mm" and parts down to 0201, but publishes no statement that every pin of a 0.5 mm-pitch IC is probed, and no coverage figure [?]. Ask (message 3). It remains the only JLCPCB step that can find a bridged or open lead on U9, U8 and the VSSOP parts electrically | |
| Not to be confused with | "Electrical Test: Flying Probe Fully Test" in section 4, the bare-board copper test | |
| Fee, added time | Not published. Quoted at JLCPCB's review; with **Review Before Payment** "the system will update the final amount due before payment" [JLC] | decision F1 |
| Restrictions to check on screen | The page can grey out a choice with "This option is not available for double-sided assembly." or for some quantities; whether it does for this option is not in the static code [?]. If "Yes (Other Design)" is greyed out, select **No** | |

One thing JLCPCB must be told: the ODB++ describes the whole board, so the
twelve positions you fit yourself look populated in it (only R14 is marked
as not fitted). The note below, which is also in the attached PDF, says to
test against the BOM. If the Flying Probe Test option opens a remark box of
its own, paste it there (384 characters; the box takes 500):

```
Flying probe test: the design was made in KiCad (not EasyEDA). ODB++ job: stage1_iv_odb.zip (KiCad 10 export, units mm, step pcb, component layers top and bottom, CAD netlist). Please test against the BOM as ordered: R14 is not fitted; U6, U7, R10, R30, F1, F2, SW1, J1, J4-J7 are fitted by me later; TP1-TP8 are bare test pads, H1-H3 are holes. Please tell me the fee before testing.
```

## 9. Assembly remark (text box, 500 characters)

Limit: **500 characters**, with a counter (`maxlength:"500"` in the page
code [JLC]). The browser cuts a longer paste off silently, so read the
counter after pasting. The same dialog has an **Attach** button: up to 3
files of 10 MB each (jpg, png, pdf, zip, rar) [JLC].

Paste exactly (492 characters):

```
1) No paste/solder on R14 or any pad/hole not in BOM; keep holes open. 2) C6, C18: + on GND is correct. D7, D9 (bottom): cathode on the pad nearer the edge with four 6 mm holes. 3) C17, C18: reflow only, no iron, no pre-bake above 40 C. 4) U5: do not disturb C19, R8 (between its pins), R9, C16 (under it). R18 (bottom): no bridge to its inner track. 5) Clean only if Board Cleaning is ordered, dry ice only; no ultrasonic, no solvent (crystals Y1, Y2). 6) No substitutions. See attached PDF.
```

Then **Attach** `upload/stage1_iv_assembly_notes.pdf` (one page: points 1 to
6 of the box in full, with the same numbers, then A, the ground-joint note,
and B, the flying-probe note). If the
dialog has no Attach button, delete the last three words ("See attached
PDF.") and send the PDF with message 2a or 2b after ordering.

| Item | Why it is there | Can JLCPCB be held to it? |
|---|---|---|
| 1 Unpopulated pads | JLCPCB's own hint for this box lists "unpopulated pads". Paste on the empty R14 pads would leave solder and flux across U7's gain pins; solder in the open holes would have to be removed before you fit your parts | Yes |
| 2 Polarity | C6 and C18 are the two capacitors whose + is on ground; an inspector could "correct" them. D7 and D9 are the only polarised parts on the bottom, their designators are not printed, and JLCPCB documents no rule for bottom-side angles: the sentence gives a criterion a person can check on the board | Yes; JLCPCB places by silkscreen when it disagrees with the CPL |
| 3 C17, C18 | Maker: reflow, no hand soldering; unsoldered parts are dried at 40 °C only. This is about the loose parts before reflow, not about the finished board | Yes |
| 4 U5, R18 | On the bottom side C19 and R8 sit between U5's pin rows and R9 and C16 under its body; a +15 V track runs between R18's pads | As far as care goes: inspect on arrival |
| 5 Cleaning | One sentence that is right for both outcomes of C1: no cleaning unless ordered, and then dry ice only; never ultrasonic or solvent | A request; see C1 |
| 6 No substitutions | JLCPCB sometimes offers alternatives for shortages | Yes |

Left out for lack of room, and carried by the attached PDF: the ground-joint
note for J2 pin 3 and J3's shell (A), the flying-probe note (B), the part
numbers of C17/C18, the list of the positions that stay empty.

## 10. Stencil, build time, shipping, payment

| Setting | Select | Why | Status |
|---|---|---|---|
| Stencil ("Order together with PCB") | leave off | JLCPCB makes its own stencil for the assembly; you need none | Not applicable |
| PCB Build Time (sidebar: 2 days / 24 hours / 24 hours, labels cut off in the capture) | Decision Q2 | Faster options cost more; confirmation steps add your reply time either way | **YOUR DECISION** |
| Shipping method (sidebar: UPS Express ...) | Decision Q2 | Commercial choice | **YOUR DECISION** |
| Coupons | apply if you have one | The page advertises assembly coupons | Optional |
| Payment, at checkout | **Review Before Payment** | Advanced options are priced at review: "if there are cost changes resulting from ... changes in Advanced Options fees, the system will update the final amount due before payment" [JLC]. This is how you see the flying-probe fee (and a cleaning fee, if any) before paying | Recommended |

## 11. After "Next": the assembly pages

These pages are not in the capture; the flow below is from JLCPCB's ordering
help [JLC].

1. **Upload BOM and CPL.** `jlcpcb_bom_with_substitutions.csv` and
   `jlcpcb_cpl_with_substitutions.csv`. Columns are JLCPCB's own
   (`Comment, Designator, Footprint, JLCPCB Part #` and `Designator, Mid X,
   Mid Y, Layer, Rotation`); no column mapping should be asked for. If it
   is, map them by name.
2. **Parts matching.** Every row should match by part number with stock
   shown. Expect 58 rows and 111 parts. Do not accept an "alternative" the
   page suggests for a shortage: deselect that part instead and note it. If
   a part shows as out of stock, re-run `scripts/validate.py --live` and see
   `component_availability.md` for the named fallback (only U2 has one:
   C2156492, the same device on another reel).
3. **Parts that are not in the files.** JLCPCB knows only the designators
   in the BOM and CPL. The parts you fit (U6, U7, F1, F2, R10, R30, SW1, J1,
   J4-J7), R14 and the test pads do not appear in the matched list or the
   preview. That is intended.
4. **Placement preview.** Pass criteria: section 12.
5. **Quote.** Indicative Standard-PCBA charges from JLCPCB's price page:
   feeder loading about USD 1.53 per part number (Basic and Extended alike),
   hand-soldering labour about USD 3.58 per order plus about USD 0.016 per
   joint (32 joints), plus set-up, stencil and parts [JLC, indicative]. The
   flying-probe fee and the price of 2 U" gold are not published.
6. **After ordering** watch your e-mail daily (JLCPCB works in GMT+8). With
   "Do not confirm automatically" ticked, the production file and the
   placement wait for you, and JLCPCB's clock stops while they wait; an
   engineering question also holds the order until you answer. Send message
   2a or 2b, and message 3, from `procurement/jlcpcb_support_messages.md`.

## 12. Checking JLCPCB's placement drawing, and the boards on arrival

Pass criteria that do not depend on how a drawing is oriented:

- **D7 and D9 (bottom side): cathode band on the pad nearer the board edge
  with the four jack holes.** Look at these two first: the rule for
  bottom-side angles comes from the KiCad plugins JLCPCB recommends, not
  from a JLCPCB specification (`cpl/cpl_validation.md`). A reversed D9
  shorts the -15 V rail.
- C1, C2, C5, C6, C7, C8, C17, C18, C29: the part's + end on the silkscreen
  + end. C6 and C18 have + on the ground pad.
- D1-D4, D8 (top): cathode band at the silkscreen bar.
- LED1: cathode toward R23. JLCPCB's library marks this part's **anode**, so
  a mark at the +3.3 V end is correct.
- U1, U2, U3, U4, U8, U9, U10, U11, U12, D6: pin 1 at the silkscreen pin-1
  mark. U5: tab side as the silkscreen outline. J3: opening toward the
  board edge.

`cpl/overlay_top.png` and `overlay_bottom.png` show the expected result; the
bottom picture is drawn as seen from the top, through the board, so a bottom
view from JLCPCB is its mirror image. If a part looks turned, do not edit by
eye: tell JLCPCB which part and where its pin 1 or cathode belongs (message
6). JLCPCB's engineers "review and fix the rotation and polarity ... based
on the silkscreen markings" [JLC].

When the boards arrive, the same list is the polarity inspection. From
there on:

1. Inspect: `procurement/post_pcba_cleaning_sop.md` step 2.
2. Fit, wash, dry, fit, clean, clamp: `procurement/manual_installation_guide.md`
   and the SOP, in the order the SOP's first table gives.
3. Electrical cleanliness checks: SOP step 7.
4. Bring-up: `docs/bringup_checklist.md` from §2.

## 13. The new fields at a glance

Everything this revision added, in one table.

| Field, as named on the page | Select | Mandatory? | Text to paste | Characters / limit | Basis |
|---|---|---|---|---|---|
| Surface Finish | ENIG | Required | | | section 3 |
| Gold Thickness | 2 U" | Recommended; 1 U" is the fallback | | | IPC-4552 window, plating-supplier study, JLCPCB help centre (section 3) |
| PCB Remark | fill in | Recommended | section 6 | 193 / 200 | page code |
| Confirm Production file | Yes + "Do not confirm automatically" | Recommended | | | page texts |
| PCBA Type, Assembly Side | Standard, Both Sides | Required | | | 23 parts on the bottom |
| BOM, CPL | the `_with_substitutions` pair | Required | | | substitutions approved 2026-12-02 |
| Confirm Parts Placement | Yes + "Do not confirm automatically" | Recommended | | | page texts |
| Board Cleaning | No (default) or Caution for Special Parts (C1) | Your decision | | | `procurement/cleaning_method_assessment.md` |
| Board Cleaning remark, only with "Caution for Special Parts" | paste | Required with that choice | section 8 | 455 / 500 | page code (limit); makers' data (content) |
| Flying Probe Test | Yes (Other Design) | Recommended; fee is your decision F1 | section 8, if a remark box opens | 384 / 500 | JLCPCB help article, item 14 |
| File for the Flying Probe Test | `stage1_iv_odb.zip`, in the option's upload control | Required with that choice | | zip, under 50 MB | page code; `scripts/check_odb.py` |
| Assembly remark | Yes, paste, attach the PDF | Required | section 9 | 492 / 500 | page code |
| Payment | Review Before Payment | Recommended | | | JLCPCB help article |
