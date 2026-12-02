# JLCPCB order configuration: stage1-iv PCB + assembly

Follow this top to bottom while the JLCPCB quote page is open. It covers every
field in the page capture supplied on 2026-12-01 (`Online PCB Instant Quote`,
3 pages), plus the steps that follow that page.

How to read the tables:

- **Select** is the option to click. **Status** is one of *Required* (the
  board or the process needs it), *Recommended* (engineering choice, reason
  given), *Default* (leave as the page has it), *Not applicable*, or
  **USER DECISION REQUIRED**.
- Where a fact comes from: **[PDF]** visible in the capture; **[JLC]** stated
  on an official JLCPCB page read on 2026-12-02 (help centre, capabilities
  page, the quote page's own tooltip texts); **[ENG]** engineering judgment
  from this board; **[?]** could not be verified, check on screen.

Nothing here has been submitted to JLCPCB.

---

## 0. Summary

**What is ordered.** Five 2-layer FR-4 boards, 107.25 x 62.25 mm, 1.6 mm,
1 oz, ENIG, green, with Standard PCBA on both sides.

**Files to upload** (all in `manufacturing/jlcpcb/upload/`, also in
`stage1_iv_jlcpcb_upload.zip`):

| When the page asks for | Upload |
|---|---|
| Gerber file (use **Re-Upload**: do not keep the files already on the page) | `stage1_iv_gerbers.zip` |
| BOM | `jlcpcb_bom.csv`, or `jlcpcb_bom_with_substitutions.csv` (decision D1) |
| CPL | `jlcpcb_cpl.csv`, or `jlcpcb_cpl_with_substitutions.csv` (same choice as the BOM) |
| ODB++ (only if the PCBA flying-probe test is ordered) | `stage1_iv_odb.zip` |

**PCB settings that differ from the capture:** Surface Finish **ENIG** (capture:
OSP), Confirm Production file **Yes** (capture: No), PCB Remark filled in.
Optional: Material Type KB6165F - TG155 (capture: FR4 TG135).
Everything else stays as captured.

**PCBA settings that differ from the capture:** Confirm Parts Placement **Yes**,
Board Cleaning **Yes**, Depanel boards & edge rail **Yes**, Assembly remark
**Yes** with the text in section 9. Flying Probe Test is a decision (D4);
Photo Confirmation is optional.

**Special services requested:** board cleaning with drying; removal of the
edge rails; placement drawing and production file sent for confirmation;
hand soldering of three through-hole parts.

**JLCPCB assembles 108 parts** (55 part numbers): every surface-mount part
except U3, D7 and Y1, on both sides, plus through-hole U5 (OPA547T), J2 (SWD
header) and J3 (USB-C). With the three proposed substitutions approved (D1)
it is 111 parts (58 part numbers) and no surface-mount part is left to fit.

**You install after delivery** (`bom/customer_install.csv`):

| Parts | Why JLCPCB does not fit them |
|---|---|
| U6, U7 INA128P (DIP-8) | exact part has zero JLCPCB stock |
| F1, F2 0ZRM0010FF1E | exact part has zero JLCPCB stock; no approved equivalent |
| R10 RS02B10R00BE12, R30 PR02000201000FA100 | not in JLCPCB's library; both need special lead forming and mounting height |
| SW1 tact switch, J1 terminal block | the bring-up checklist fits both after the wash (SW1 is not washable, J1 traps liquid). JLCPCB stocks both; they are four joints each |
| J4-J7 banana jacks | panel hardware, part not yet chosen |
| U3, D7, Y1 | only if the substitutions of D1 are **not** approved |

**Open points before ordering** (details in `reports/unresolved_issues.md`):

1. D1-D5 below need your decision.
2. The design documents make three things conditions of ordering the board,
   and none of them is settled yet: choose the J4-J7 jack **from its
   drawing** (stud 6 mm or less, bearing metal 10 mm or less: the 6.1 mm
   plated hole and 10.16 mm pad are fixed by this order); confirm that you
   can actually buy the parts you will fit (INA128P x 2 per board,
   0ZRM0010FF1E x 2, RS02B10R00BE12, PR02000201000FA100, and U3/D7/Y1 if D1
   is refused); and note that the 1 % PR02 was found only as a 1000-piece
   pack (`docs/final_audit.md` §6). Boards without those parts do not work.
3. Stock changes daily: run `python3 scripts/validate.py --live` on the day you order.
4. JLCPCB does not publish how its board cleaning is done. Treat it as a first
   wash; the final clean, bake and leakage check after your own soldering
   remain yours (section 12).
5. JLCPCB's confirmation requests approve themselves if you do not answer
   in time (sections 4 and 7).

### Decisions only you can make

| # | Decision | Recommendation |
|---|---|---|
| **D1** | Approve the three proposed substitutions? U3 OPA2277U/2K5 (tighter grade of the same TI part) for OPA2277UA; D7 MCC BZT52B24-TP (same ±2 % grade) for Vishay BZT52B24-E3-08; Y1 a 20 pF-load 7.68 MHz crystal where the design asks 12-18 pF | Approve all three and upload the `_with_substitutions` pair. U3 is strictly better (TI data sheet: 25 µV vs 50 µV max offset). D7 meets the checklist's own wording ("the ±2 % grade, e.g. Vishay"). Y1 is estimated to run 70-300 ppm fast on this board; a crystal inside the design window would itself run about 60-265 ppm fast here, so the substitute adds some tens of ppm, and nothing in the design depends on it. Details: `component_sourcing/component_availability.md` |
| **D2** | PCBA Qty: 2, 3, 4 or 5 of the 5 boards | 5 if the parts cost is acceptable (the checklist has tests "only if a board can be spared"); otherwise 3 |
| **D3** | PCB build time and shipping method | No engineering preference. Do not pick a 24 h build with flying-probe or confirmation steps pending: they need your replies |
| **D4** | PCBA Flying Probe Test (fee quoted after review; needs the ODB++ file) | Yes if the quoted fee is acceptable: it is the one add-on that finds solder bridges and opens on the 0.5 mm-pitch MCU. Otherwise No |
| **D5** | Get the out-of-stock exact parts (INA128P, 0ZRM0010FF1E, and U3/D7 if D1 is refused) fitted by JLCPCB through its parts pre-order / Global Sourcing service, which delays the order until they arrive, or fit them yourself | Fit them yourself: 20 through-hole joints (U6, U7, F1, F2), beside the 12 of R10, R30, SW1 and J1 that are yours anyway |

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
| PCB Qty | 5 | **5** | Smallest quantity offered; unassembled boards arrive bare | Default |
| Product Type | Industrial/Consumer electronics, Aerospace, Medical | **Industrial/Consumer electronics** | A laboratory instrument. Aerospace/Medical force extra options [JLC] | Required |

## 3. PCB Specifications

| Setting | Options in the capture | Select | Why | Status |
|---|---|---|---|---|
| Different Design | 1, 2, 3, 4, free field | **1** | One design in the files | Required |
| Delivery Format | Single PCB, Panel by Customer, Panel by JLCPCB (row hidden behind the page header in the capture) | **Single PCB** | One board per unit; JLCPCB adds the assembly rails itself | Required |
| PCB Thickness | 0.4 ... 2.0 mm | **1.6mm** | Design value; connector and jack hardware assume it | Required |
| PCB Color | Green, Purple, Red, Yellow, Blue, White, Black | **Green** | Finest solder-mask bridge JLCPCB offers (0.10 mm between pads; black and white need 0.13 mm) [JLC]: the 0.15 mm gaps of U2, U4 and J3 can keep their mask dams. Another JLCPCB page says bridges on 2-layer boards must be asked for, so the PCB remark asks; check them in the production file | Recommended |
| Silkscreen | White | **White** | Only choice | Default |
| Material Type | FR4 TG135, KB6164 - TG135, KB6165F - TG155, Nan Ya NP-140F | **KB6165F - TG155** | Two reflow passes, hand soldering by JLCPCB and by you, a wash and bake, and rework during bring-up: the higher-Tg laminate is the more forgiving [ENG]. JLCPCB's tooltip calls Tg 155 "appropriate for lead-free assembly", but its own list of cases for choosing it does not include a board like this one [JLC]; price and lead-time effect were not established. **FR4 TG135** (as captured) is acceptable | Optional |
| Surface Finish | OSP (New), HASL(with lead), LeadFree HASL, ENIG | **ENIG** | See below | Required |

**Why ENIG.** (a) Flat pads for the 0.5 mm-pitch LQFP-64 and the 0.65 mm
VSSOP/SSOP parts; JLCPCB calls both HASL finishes "unsuitable for fine-pitch
components" [JLC]. (b) Many pads stay bare after assembly and are soldered or
contacted later: the customer-installed parts, the eight test pads, the
empty R14 pads and the four jack pads, where the electrical joint may be a
pressure contact. JLCPCB says OSP "requires prompt use" and that on
double-sided boards "the second side shall be soldered immediately" [JLC];
bare OSP copper would be oxidised by the time you solder to it. (c) No
HASL flux on the bare board next to high-impedance nodes. (d) Lead-free, so
JLCPCB's standard lead-free paste applies. If the page then shows a gold
thickness choice, keep the standard (thinnest) one [?].

## 4. High-spec Options

| Setting | Options in the capture | Select | Why | Status |
|---|---|---|---|---|
| Outer Copper Weight | 1, 2, 2.5, 3.5, 4.5 oz | **1 oz** | Design value; routed at 0.20 mm | Required |
| Via Covering | Tented, Untented, Plugged, Epoxy Filled & Capped, Copper paste Filled & Capped | **Tented** | Matches the Gerbers (vias covered both sides). Plugged would seal the barrels against trapped flux and wash liquid, but JLCPCB cannot ink-plug vias closer than 0.35 mm to a pad [JLC] and 13 of the 113 vias are; choosing it invites an engineering query for little gain. The post-wash bake covers tented vias | Recommended |
| Via Plating Method | Not Specified, Conductive Adhesive, Horizontal Electroless Copper Plating | **Not Specified** | The other two are for heavy copper and filled vias [JLC] | Default |
| Min via hole size/diameter | 0.3mm/(0.4/0.45mm) ... 0.1mm/(0.2/0.25mm) | **0.3mm/(0.4/0.45mm)** | Smallest via is 0.30 mm drill, 0.60 mm pad | Required |
| Board Outline Tolerance | ±0.2mm(Regular), ±0.1mm(Precision) | **±0.2mm(Regular)** | Plain rectangle, no fit-critical edge | Default |
| Confirm Production file | No, Yes | **Yes** | JLCPCB sends its processed production file for approval before fabrication and "highly recommend[s]" it for high-value projects [JLC]. Check there that J3's 0.40 mm holes and 0.6 mm slots are unchanged and both pours are present. **It approves itself if you do not answer in time**: the page's own text says the file "will be automatically confirmed" after a stated number of hours unless you choose "Do not confirm automatically" [JLC]. Tick that if it is offered; otherwise answer inside the window | Recommended |
| Mark on PCB | Remove Mark, 2D barcode (Serial Number) | **Remove Mark** | "No mark will be added on the PCB by default" [JLC]; no free silkscreen area was reserved for a barcode | Default |
| Electrical Test | Flying Probe Fully Test | **Flying Probe Fully Test** | Only choice; every bare board is tested for opens and shorts | Default |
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

Paste exactly (194 characters):

```
J3 USB-C: keep the 0.40 mm plated pin holes and four 0.6 mm plated slots exactly as drawn (GCT USB4085), do not reduce. The three 3.2 mm holes are NPTH. Keep solder mask bridges between IC pads.
```

Why: J3's pin pads have a 0.15 mm annular ring, under the 0.18 mm JLCPCB
states as its minimum for 2-layer boards [JLC]. JLCPCB's own library
footprint for this connector uses an even smaller ring, so it is built
routinely, but a CAM engineer who "repairs" the ring by shrinking the drill
would make the connector impossible to fit. The last sentence asks for the
solder-mask webs between the 0.15-0.20 mm pad gaps of U2, U4 and U9, which
JLCPCB may otherwise open up on a 2-layer board. Status: Recommended.

## 7. PCB Assembly

Switch **PCB Assembly** on. Both thumbnails ("Assemble top side", "Assemble
bottom side") stay selected.

| Setting | Options in the capture | Select | Why | Status |
|---|---|---|---|---|
| PCBA Type | Economic (greyed), Standard | **Standard** | Economic "only supports single sided placement" [JLC]; 22 placed parts are on the bottom (23 with the substitutions) | Required |
| Assembly Side | Top Side, Bottom Side, Both Sides | **Both Sides** | 86 placed parts on top and 22 on the bottom with the strict files; 88 and 23 with the substitutions | Required |
| PCBA Qty | 5, Custom Qty ("Qty from 2 to 5") | **5**, or Custom Qty 2-4 | Decision D2 | **USER DECISION REQUIRED** |
| Edge Rails/Fiducials | Added by JLCPCB, Added by Customer | **Added by JLCPCB** | "Edge rails and fiducials are required for Standard PCBA" [JLC]; the board has neither, and pads sit 0.9-3 mm from all four edges. JLCPCB adds two 5 mm rails with its fiducials. The page words this as rails "on the shorter sides"; the size it shows (107.25 x 72.25 mm [PDF]) means they run along the two 107.25 mm edges | Required |
| Confirm Parts Placement | No, Yes | **Yes** | JLCPCB sends its placement drawing for approval before assembly. Compare it with `cpl/overlay_top.png` and `overlay_bottom.png`; check every polarised part (list in section 11). JLCPCB's zero orientation is per library part, so this is the step that catches a wrong rotation before it is soldered. Like the production file, it is "automatically confirmed and put into production" if you do not answer in time, unless "Do not confirm automatically" is chosen [JLC]: tick that if offered | Recommended |
| Stencil Storage | No, Yes | **No** | One-off build | Not applicable |
| Fixture Storage | No, Yes | **No** | One-off build | Not applicable |
| Parts Selection | By Customer (Self-Service), By JLCPCB (Manual Match) | **By Customer (Self-Service)** | Every BOM row carries a verified JLCPCB part number; manual matching could pick look-alike parts | Required |

## 8. PCBA "Advanced Options"

The capture shows each of these as a drop-down set to its current value; the
other choices are not visible, so "Yes" below means the affirmative choice
offered [?]. JLCPCB reviews advanced options after the order is placed and
e-mails any extra fee [JLC].

| Setting | Capture shows | Select | Why | Status |
|---|---|---|---|---|
| Bake Components | No | **No** | The moisture-sensitive parts here are MSL 3 at most and come from JLCPCB's stock; JLCPCB's tooltip says parts normally need baking only at MSL 5 or higher [JLC]. Its baking service is a hot pre-bake of the components, which the maker of C17/C18 (polymer tantalum) excludes before soldering (dry at 40 °C only). The remark says so. This is about pre-baking parts, not about drying the washed board | Recommended |
| Board Cleaning | No | **Yes** | JLCPCB uses no-clean paste and by default does not wash [JLC]. This board has nodes where 1 µA of leakage is a 4.6 mA error (U5 current limit), megohm-level nodes at U11, and the empty R14 pads across U7's gain pins. Remark item 1 states what is wanted. JLCPCB lists board cleaning at about USD 0.16 per board [JLC, indicative]. What method it uses is not published: see section 12 | Required |
| Packaging | Antistatic bubble film | **Antistatic bubble film** | Adequate for five boards. U5 stands upright about 19 mm above the board: check on arrival that its leads are not bent | Default |
| Depanel boards & edge rail before delivery | No | **Yes** | Otherwise boards arrive with the rails attached [JLC] and you break them off next to F1, R10 and the jack pads | Recommended |
| Flying Probe Test | No | **Yes** if the fee is acceptable, else **No** | Decision D4. Tests the assembled board for opens, shorts and component values before the through-hole parts go in; needs an ODB++ file for non-EasyEDA designs [JLC] (`upload/stage1_iv_odb.zip`, sent to support if the page has no upload field) | **USER DECISION REQUIRED** |
| Function test | No | **No** | JLCPCB needs your test procedure and equipment [JLC]. This board needs ±15 V and +5 V supplies, firmware flashed over SWD and judgement of analog readings: that is bring-up, not a factory test | Not applicable |
| Photo Confirmation | No | **Yes** if its tooltip confirms photographs for your approval before shipment; else **No** | No official description of this option, its fee or its timing was found [?]. Read the tooltip on screen. If it is what the name says, it is a cheap polarity check on a 5-board build | Optional |
| Conformal Coating (cleaning included) | No | **No** | Bring-up needs probe access, soldered wire stubs on TP1-TP8 and possible rework (R7, R38, R15/R17); coating would also seal in any residue before the leakage checks | Required |
| Special stencil | No | **No** | Finest pitch is 0.5 mm with ordinary 0603 passives; a standard stencil suits | Default |
| Solder Paste | High temp. | **High temp.** | Standard lead-free paste. Medium/low-temperature pastes give weaker joints and exist for heat-sensitive parts [JLC]; every part here, C17/C18 included (260 °C peak), tolerates the standard profile | Required |
| Nitrogen reflow soldering | No | **No** | No benefit on ENIG with these packages | Default |
| Assembly remark | No | **Yes**, then paste the text of section 9 | Carries the cleaning, polarity and handling requirements | Required |
| "I agree to the Terms and Conditions of JLCPCB assembly Service" | unticked | tick | Needed to continue. Note two terms: boards are not washed unless asked, and a part whose footprint does not match is left off without liability [JLC] | Required |

## 9. Assembly remark (text box)

The page's own hint for this box is "Please specify if you have any
requirements for conformal coating, component baking, unpopulated pads, step
stencil opening, etc." [JLC]. Its character limit is not visible in the
capture [?]. Paste the full text for the files you upload. If the box refuses
it, paste the short text (470 characters) and send the full text to JLCPCB
support with the order number.

**Full text for the `_with_substitutions` files** (1414 characters):

```
Precision analog board - please read.
1) CLEANING: after all soldering, wash both sides to remove flux residue (high-impedance circuits around U2-U7, U11, R7, C14, R11-R14, R32, R33, R35, R37, C48). Rinse and dry fully (a drying bake of about 65 C is fine). No ultrasonic cleaning (crystals Y1, Y2). No conformal coating.
2) UNPOPULATED PADS: no solder paste and no solder on R14 (DNP) or on any pad or hole not in the BOM (U6, U7, R10, R30, F1, F2, SW1, J1, J4-J7). Keep those holes open.
3) POLARITY: follow the silkscreen marks. C6 and C18 have + on GND and - on -15 V: this is correct. D7 and D9 are on the BOTTOM side (not labelled on the board, position per CPL): cathode at the silkscreen bar, on the pad nearer the board edge with the four 6 mm holes.
4) C17, C18 (TCJB106M035R0200, polymer tantalum, MSL 3): reflow only, no soldering iron, peak 260 C max. No component pre-bake above 40 C before reflow.
5) U5 (OPA547T, TO-220-7): hand solder. Four bottom-side chips (C19, R8, R9, C16) lie between its pin rows and under its body: do not move or bridge them. Trim leads carefully.
6) J2 pin 3 and the J3 shell tabs sit in solid ground copper: use enough heat for full hole fill. J3 seated flush, all 20 joints soldered.
7) R18 (bottom side, under U8, not labelled on the board): a +15 V track runs between its two pads; check there is no solder bridge.
8) No part substitution without my written approval.
```

**Full text for the strict files** (U3, D7, Y1 not fitted; 1413 characters):

```
Precision analog board - please read.
1) CLEANING: after all soldering, wash both sides to remove flux residue (high-impedance circuits around U2-U7, U11, R7, C14, R11-R14, R32, R33, R35, R37, C48). Rinse and dry fully (a drying bake of about 65 C is fine). No ultrasonic cleaning (crystal Y2). No conformal coating.
2) UNPOPULATED PADS: no solder paste and no solder on R14 (DNP) or on any pad or hole not in the BOM (U3, D7, Y1, U6, U7, R10, R30, F1, F2, SW1, J1, J4-J7). Keep those holes open.
3) POLARITY: follow the silkscreen marks. C6 and C18 have + on GND and - on -15 V: this is correct. D9 is on the BOTTOM side (not labelled on the board, position per CPL): cathode at the silkscreen bar, on the pad nearer the board edge with the four 6 mm holes.
4) C17, C18 (TCJB106M035R0200, polymer tantalum, MSL 3): reflow only, no soldering iron, peak 260 C max. No component pre-bake above 40 C before reflow.
5) U5 (OPA547T, TO-220-7): hand solder. Four bottom-side chips (C19, R8, R9, C16) lie between its pin rows and under its body: do not move or bridge them. Trim leads carefully.
6) J2 pin 3 and the J3 shell tabs sit in solid ground copper: use enough heat for full hole fill. J3 seated flush, all 20 joints soldered.
7) R18 (bottom side, under U8, not labelled on the board): a +15 V track runs between its two pads; check there is no solder bridge.
8) No part substitution without my written approval.
```

**Short text** (either variant):

```
Precision analog board. 1) Wash both sides after soldering to remove flux, rinse, dry fully; no ultrasonic. 2) No paste/solder on R14 or any pad/hole not in BOM; keep holes open. 3) Polarity per silkscreen; C6, C18 have + on GND (correct); bottom diodes: cathode toward the edge with the four 6 mm holes. 4) C17, C18: reflow only, no iron, no pre-bake above 40 C. 5) U5: hand solder, do not disturb C19, R8, R9, C16 beside/under it. 6) No substitutions without approval.
```

Several of the parts named are not labelled on the board (their designators
are on the fabrication layer only: D7, D9, R18, C16 among them), so the text
says where they are. What JLCPCB can and cannot be held to: items 2-8 are
ordinary assembly instructions. Item 1 is a request: JLCPCB offers board
cleaning but does not state the method, the chemistry or a cleanliness
level, so the result is not guaranteed to instrument grade. The drying bake
of item 1 and the "no pre-bake" of item 4 do not conflict: the 40 °C limit
is the maker's rule for drying C17/C18 **before** soldering; the design's
own checklist bakes the finished board at 60-70 °C.

## 10. Stencil section, build time, shipping

| Setting | Select | Why | Status |
|---|---|---|---|
| Stencil ("Order together with PCB") | leave off | JLCPCB makes its own stencil for the assembly; you need none | Not applicable |
| PCB Build Time (sidebar: 2 days / 24 hours / 24 hours, labels cut off in the capture) | Decision D3 | Faster options cost more; confirmation steps add your reply time either way | **USER DECISION REQUIRED** |
| Shipping method (sidebar: UPS Express ...) | Decision D3 | Commercial choice | **USER DECISION REQUIRED** |
| Coupons | apply if you have one | The page advertises assembly coupons | Optional |

## 11. After "Next": the assembly pages

These pages are not in the capture; the flow below is from JLCPCB's ordering
help [JLC].

1. **Upload BOM and CPL.** The pair chosen in D1. Columns are JLCPCB's own
   (`Comment, Designator, Footprint, JLCPCB Part #` and `Designator, Mid X,
   Mid Y, Layer, Rotation`); no column mapping should be asked for. If it is,
   map them by name.
2. **Parts matching.** Every row should match by part number with stock
   shown. Expect 55 rows and 108 parts (58 rows and 111 parts with substitutions). Do not accept an
   "alternative" the page suggests for a shortage: deselect that part
   instead and note it. If a part shows as out of stock, re-run
   `scripts/validate.py --live` and see `component_availability.md` for the
   named fallback (only U2 has one: C2156492, the same device on another reel).
3. **Parts that are not in the files.** JLCPCB knows only the designators
   in the BOM and CPL. The customer-fitted parts (U6, U7, F1, F2, R10, R30,
   SW1, J1, J4-J7, and U3, D7, Y1 with the strict files), R14 and the test
   pads simply do not appear in the matched list or the preview. That is
   intended.
4. **Placement preview, and the placement drawing JLCPCB sends.** Pass
   criteria that do not depend on how a drawing is oriented:
   - **D7 and D9 (bottom side): cathode band on the pad nearer the board
     edge with the four jack holes.** These two are the parts to look at
     first: the rule for bottom-side angles comes from the KiCad plugins
     JLCPCB recommends, not from a JLCPCB specification
     (`cpl/cpl_validation.md`). A reversed D9 shorts the -15 V rail.
   - C1, C2, C5, C6, C7, C8, C17, C18, C29: the part's + end on the
     silkscreen + end. C6 and C18 have + on the ground pad.
   - D1-D4, D8 (top): cathode band at the silkscreen bar.
   - LED1: cathode toward R23. JLCPCB's library marks this part's **anode**,
     so a mark at the +3.3 V end is correct.
   - U1, U2, U3, U4, U8, U9, U10, U11, U12, D6: pin 1 at the silkscreen
     pin-1 mark. U5: tab side as the silkscreen outline. J3: opening toward
     the board edge.
   `cpl/overlay_top.png` and `overlay_bottom.png` show the expected result;
   the bottom picture is drawn as seen from the top, through the board, so a
   bottom view from JLCPCB is its mirror image. If a part looks turned, do
   not edit by eye: tell JLCPCB which part and where its pin 1 or cathode
   belongs. JLCPCB's engineers "review and fix the rotation and polarity ...
   based on the silkscreen markings" [JLC].
5. **Quote.** Indicative Standard-PCBA charges from JLCPCB's price page:
   feeder loading about USD 1.53 per part number (Basic and Extended alike),
   hand-soldering labour about USD 3.58 per order plus about USD 0.016 per
   joint (32 joints), plus set-up, stencil and parts [JLC, indicative].
6. **After payment** watch your e-mail daily (JLCPCB works in GMT+8). The
   production-file and placement confirmations approve themselves after the
   stated number of hours unless you ticked "Do not confirm automatically";
   an engineering question holds the order until you answer.

## 12. When the boards arrive

JLCPCB's wash is the first clean, not the last. Then:

1. Inspect under magnification: R18 (no bridge), U9/U8/U2/U4 pins, polarity
   of the parts listed in step 4 above, U5 seated, J3 flush.
2. Fit the customer-installed parts in the order and manner of
   `docs/bringup_checklist.md` §1 (`bringup_checklist_mapping.md` lists each
   step): U6, U7, F1, F2, R10 (flat, 1 mm up, symmetric leads), R30 (3 mm
   up, leaning away from U12), then wash, then SW1, J1 and the jacks.
3. Clean your own flux off with IPA and a brush (or the cleaner matched to
   your flux), rinse, and bake 1 h at 60-70 °C, as the checklist requires.
4. Check leakage before first power as the checklist's §2 does (DAC_ARM to
   DGND about 100 kΩ, DAC_VREF to AGND 0.3-1 MΩ and not lower, U5 ILIM node
   clean).
5. Continue with the bring-up checklist from §2.
