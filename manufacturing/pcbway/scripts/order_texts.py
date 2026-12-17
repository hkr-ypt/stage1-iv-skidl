"""Every text that goes into a PCBWay text box or message, with its limit.

Limits are read from PCBWay's quote page (QuickOrderOnline.aspx, read 2026-12-11):
  * "Other special request" (PCB, textarea txtPCBNote) and "Detailed information of assembly"
    (textarea txtSmtNote): the page's script refuses more than 600 characters
    ("The number of words is over! It should be within 600 characters.").
  * "Pay attention: Contains sensitive components/parts" (textarea txtICSensitiveNote): maxlength="500".
  * "+ Add PO No." fields: maxlength="200" (not used).

check_pcbway.py fails if a text grows past its limit; write_pcbway_docs.py puts the texts into the
support messages and the assembly-notes PDF word for word.
"""

# ---------------------------------------------------------------------------------------------
# PCB: "Other special request"  (600)
# ---------------------------------------------------------------------------------------------
PCB_REQUEST = (
    "KiCad 10 Gerbers. Please build copper, pads and holes as designed and e-mail me before changing anything. "
    "Tracks are 0.20 mm min; the only gaps under 6 mil are 0.150 mm between pads inside U2, U4 (VSSOP-8) and J3: no "
    "solder mask dam there is OK, do not trim the pads. J3 (GCT USB4085, maker footprint): 16x 0.40 mm PTH on "
    "0.70 mm pads + 4 plated slots 0.6 mm wide, keep as drawn. J4-J7: 4x 6.10 mm PTH. H1-H3: 3.2 mm NPTH. Mask "
    "openings 1:1 by design. Silkscreen clipped near openings is OK. Vias tented as in the Gerbers."
)

# ---------------------------------------------------------------------------------------------
# Assembly: "Pay attention: Contains sensitive components/parts"  (500)
# PCBWay's own template: "Mfg Part No., <requirement>"
# ---------------------------------------------------------------------------------------------
SENSITIVE = (
    "TCJB106M035R0200 (C17,C18): MSL3, reflow only, no iron; dry at 40 C only.\n"
    "STM32F411RET6, OPA2277U/2K5, BZT52B24-TP, 1N4148W: MSL3.\n"
    "ABLS-8.000MHZ-B2-T, HY7680M49SSMDOB2R20: crystals, no ultrasonic.\n"
    "B3F-1000, 1715747, 0ZRM0010FF1E: do not wash; solder after cleaning.\n"
    "50SGV100M8X10.5, UWT1V101MCL1GS, RVT1C101M0605, LTST-C170KGKT, PR02000201000FA100: clean with "
    "isopropyl alcohol only.\n"
    "INA128P, STM32F411RET6: ESD sensitive.\n"
    "930147000: no solder, see notes."
)

# ---------------------------------------------------------------------------------------------
# Assembly: "Detailed information of assembly"  (600)
# ---------------------------------------------------------------------------------------------
ASSEMBLY_DETAIL = (
    "See stage1_iv_pcbway_assembly_notes.pdf. Lead-free. 1) R14 DNS: no paste/solder/flux. 2) Reflow bottom first. "
    "3) THT by hand, not wave: U5,J2,J3,U6,U7,R10,R30; R10 flat 1 mm above board, R30 3 mm above, leaning away from "
    "U12. 4) Clean by alcohol brushing (IPA), no ultrasonic, dry 60-70 C. 5) Then hand-solder F1,F2,SW1,J1, no wash. "
    "6) J4-J7 last: no solder, 2 M6x0.75 nuts below, no washer, max 0.6 Nm (no torque tool: finger-tight). If 4-5 "
    "is not possible: fit all parts, no cleaning or washing at all. 7) C6,C18 + on GND is correct. 8) No "
    "substitutes. 9) Rails, if added: remove."
)

LIMITED = [
    ("PCB 'Other special request'", PCB_REQUEST, 600),
    ("Assembly 'Pay attention'", SENSITIVE, 500),
    ("'Detailed information of assembly'", ASSEMBLY_DETAIL, 600),
]

# ---------------------------------------------------------------------------------------------
# The assembly-notes PDF (stage1_iv_pcbway_assembly_notes.pdf)
# ---------------------------------------------------------------------------------------------
NOTES_TITLE = "stage1-iv: assembly instructions for PCBWay"
NOTES_SUBTITLE = (
    "Precision analog instrument board, 2 layers, 107.25 x 62.25 mm, parts on both sides. Files: pcbway_bom.xlsx "
    "(65 part numbers, 123 parts per board, R14 DNS; the BOM governs part numbers and values), pcbway_centroid.csv "
    "(one file for both sides, Layer column Top/Bottom; millimetres; origin at the lower-left corner of the board "
    "outline, which is Gerber point X 69.25 / Y -95.00; Y up; both sides viewed from the top, bottom X not mirrored; "
    "rotation as KiCad writes it; Pad X/Y = pin 1), stage1_iv_gerbers.zip. The last two pages are the assembly "
    "drawings (reference designators and pad numbers only): top, and bottom as seen from the bottom. Please e-mail "
    "any question before deciding yourselves. Revision 2 (2026-12-14), replacing the first issue: as you do not ship "
    "parts loose, the fallback in step 8 is now 'fit all parts, no cleaning at all'; no return of unused parts; "
    "jack nuts finger-tight if no torque tool is available."
)

ORDER_OF_WORK = [
    "<b>Lead-free</b> solder throughout (SAC305 or equivalent). Through-hole parts <b>by hand</b> (or soldering "
    "robot), <b>not by wave</b>: 23 surface-mount parts are on the bottom side.",
    "<b>SMT, bottom side first</b>: 23 parts (21 chip resistors/capacitors, D7, D9). Then <b>SMT top side</b>: 85 "
    "parts. U2 (REF5025, top) should see the last reflow: TI asks that it be soldered in the last pass.",
    "<b>R14 is DNS.</b> No solder paste (its apertures are already removed from the paste Gerber), no solder, no "
    "flux on its two pads on the bottom side. They are a high-impedance node next to U7.",
    "<b>Through-hole, group A</b>: U5 (OPA547T), J2, J3, U6 and U7 (INA128P), R10, R30. Mounting heights and lead "
    "forms below.",
    "<b>Clean</b> the board, both sides, by <b>alcohol brushing</b> with <b>isopropyl alcohol only</b>, at room "
    "temperature, <b>5 minutes in total at most</b>; LED1 wet for less than 1 minute. <b>No ultrasonic</b> (crystals "
    "Y1, Y2). No water wash, no saponifier, no other solvent. Remove all flux around U6, U7, U5 and the empty R14 "
    "pads, flushing with clean alcohol so that no dissolved flux dries back on. Dry completely at <b>60-70 C, never "
    "above 80 C</b> (electrolytic capacitor sleeves); keep liquid out of J3. Why: Nichicon allows only isopropyl "
    "alcohol or a few named cleaners, 5 minutes in total (C7; applied to C5-C8); Lite-On allows alcohol only, under "
    "1 minute (LED1); Vishay tests R30's lacquer with isopropyl alcohol.",
    "<b>Through-hole, group B, after cleaning, by hand, no wash afterwards</b>: F1, F2 (PTC: no solvent contact), "
    "SW1 (not washable: 350 C max at the tip, 3 s per pin, at most two solderings 5 minutes apart, no flux on the top "
    "side), J1 (cavities hold liquid). Rosin-core (ROL0) wire only, as little flux as possible, all on the bottom "
    "side.",
    "<b>Mechanical, last</b>: J4-J7 (Hirschmann BU 10). No solder. Collar on the top ring, both nuts on the bottom. "
    "See the stack below.",
    "<b>If steps 5 and 6 cannot be done as written</b> (for example, your cleaning uses ultrasonic or water): "
    "<b>fit all parts</b> in the same order (group B after group A, the jacks last) and <b>do not clean or wash the "
    "board at all</b>; I will clean it myself. If the jack nuts cannot be tightened with a torque tool at 0.6 N.m or "
    "less, tighten nut and lock nut <b>finger-tight only</b>; I will torque them. Please tell me which you will do "
    "before production.",
    "<b>Sample photos</b>: please photograph both sides, including D7 and D9 on the bottom (cathode band), R10 and "
    "R30 (height above the board), U5, U6, U7 and J3 orientation, and the empty R14 pads.",
    "<b>Packing</b>: each assembled board in its own ESD bag, not vacuum-sealed or airtight (Nichicon: no airtight "
    "container after cleaning). No labels or tape on the board.",
]

SPECIAL_ROWS = [
    ["Ref.", "Part", "Requirement"],
    ["R14", "-", "DNS: pads stay bare and clean"],
    ["C6, C18", "Rubycon 50SGV100M8X10.5; Kyocera AVX TCJB106M035R0200", "The + terminal is on the GND pad. This is "
     "correct: do not turn them"],
    ["D7, D9 (bottom)", "MCC BZT52B24-TP; onsemi MBR0540T1G", "Cathode on the pad nearer the board edge that has the "
     "four 6 mm jack holes (Pad X/Y in the centroid = cathode). A reversed D9 shorts the -15 V rail"],
    ["C17, C18", "Kyocera AVX TCJB106M035R0200 (polymer tantalum)", "MSL 3. Reflow only, no soldering iron. If the "
     "parts need drying before placement: 40 C (maker), never a hot bake"],
    ["U9, U3, D7, D1-D4", "STM32F411RET6, OPA2277U/2K5, BZT52B24-TP, 1N4148W", "MSL 3: floor life per J-STD-033"],
    ["Y1, Y2", "HC-49S SMD crystals", "No ultrasonic cleaning"],
    ["U5", "TI OPA547T (TO-220-7, staggered leads)", "Vertical. Tab at -15 V: no heat sink. Bottom parts C19, R8 "
     "between its pin rows and R9, C16 under it: no bridges, do not disturb"],
    ["R18 (bottom)", "100 Ohm 0603", "A +15 V track runs between its pads: no bridge"],
    ["U6, U7", "TI INA128P (PDIP-8)", "Notch toward the board edge with R10. No socket. ESD: CDM rating only 50 V. "
     "Flux must be removed completely (high-impedance pins)"],
    ["R10", "Vishay Dale RS02B10R00BE12", "Leads formed symmetrically, body flat and parallel, 1 mm above the board. "
     "Pad 2 is in a solid ground pour"],
    ["R30", "Vishay PR02000201000FA100 (or reel code ...FR500)", "Body 3 mm above the board, leaning away from U12 "
     "(toward the jack edge). Hold the lead between the cap and the bend; reject a part whose lacquer cracks. "
     "Alcohol only"],
    ["F1, F2", "Bel Fuse 0ZRM0010FF1E", "After cleaning. Avoid contact with chemical solvents (Bel)"],
    ["SW1", "Omron (Aratas) B3F-1000", "After cleaning, by hand: 350 C max at the tip, 3 s max per pin, at most two "
     "solderings 5 minutes apart, no flux on the top side; not washable"],
    ["J1", "Phoenix Contact 1715747", "After cleaning. Wire openings toward the board edge"],
    ["J4-J7", "Hirschmann BU 10, 930147000", "Mechanical, last. Collar on the top ring, nut and lock nut below. No "
     "solder, no washers, 0.6 N.m max"],
    ["LED1", "Lite-On LTST-C170KGKT", "Cathode = pad 1, the end toward the jack edge, at the silkscreen cathode mark"],
    ["U6 pin 2, R10 pad 2, J1 pin 4, J2 pin 3, SW1, J3 shell", "-", "Pins in solid ground copper (no thermal "
     "relief): longer dwell; check hole fill"],
]

JACK_STACK = [
    "Socket from the TOP side; its collar sits on the top copper ring.",
    "Nut 1 (M6 x 0.75, 8 mm across flats) from the BOTTOM side, onto the bottom copper ring. Nut 2 locks nut 1.",
    "NO WASHERS: an M6 washer (12 mm) would bridge to the surrounding ground pour.",
    "Tighten to 0.6 N.m maximum (Hirschmann mounting instruction BA403). The electrical contact is the clamped "
    "collar and nut on the gold rings: keep the rings clean and dry, no flux, no solder.",
    "If the sockets came without nuts, ask me before fitting. Never ordinary M6 nuts (1.0 mm pitch).",
    "Without a torque tool: nut and lock nut finger-tight only; I will tighten them to 0.6 N.m.",
    "The solder lug at the end of the socket stays free.",
]

NOTES_SECTIONS = [
    ("1. Order of work", "list", ORDER_OF_WORK),
    ("2. Parts that need care", "table", ([24, 52, 104], SPECIAL_ROWS)),
    ("3. R10 and R30: lead form and height", "image", [
        ("r10_forming.png", 150, "R10: both leads formed the same, body level and parallel to the board, 1 mm above "
                                 "it. Pad 2 is in the solid ground pour."),
        ("r30_forming.png", 150, "R30: body 3 mm above the board, leaning away from U12, toward the jack edge."),
    ]),
    ("4. J4-J7: mounting stack (no solder)", "list", JACK_STACK),
    ("", "image", [("jack_stack.png", 120, "Section through a jack, top side up.")]),
    ("", "pagebreak", None),
    ("5. Where things are", "image", [("overview_pcbway.png", 175,
                                       "Top side, in the centroid's frame (mm from the lower-left board corner). The "
                                       "15 through-hole and mechanical positions are marked by group: A before "
                                       "cleaning, B after cleaning, M mechanical (last).")]),
    ("6. Questions", "para", [
        "Please e-mail any question before production; do not substitute any part without approval. The only "
        "alternatives named in the Notes column of the BOM are the same device in other packaging. Part numbers and "
        "values: the BOM governs; the drawings show reference designators only."]),
]

# ---------------------------------------------------------------------------------------------
# Messages to PCBWay support (pcbway_support_messages.md)
# ---------------------------------------------------------------------------------------------
MSG_PREORDER = """Hello,

before I order PCB + Turnkey assembly (5 PCBs, 1-5 assembled), I would like to confirm a few points. The board is a precision analog instrument (2 layers, 107.25 x 62.25 mm, parts on both sides, 123 parts, 15 of them through-hole). Gerbers, BOM (your template), centroid and an assembly-notes PDF are attached.

1. Cleaning: your website names ultrasonic cleaning and alcohol brushing as your main cleaning methods. Which would you use on this order, with what agent, and how are the boards dried (temperature)?
2. Can you clean this board by alcohol brushing with isopropyl alcohol only (no ultrasonic, no water wash, 5 minutes in total at room temperature), remove all flux around U6, U7, U5 and the empty R14 pads, and dry it at 60-70 C (never above 80 C)?
3. Can you do this sequence: SMT (bottom side first, top side last); through-hole U5, J2, J3, U6, U7, R10, R30 by hand; clean as in 2; then hand-solder F1, F2, SW1 and J1 with no washing afterwards; then fit J4-J7 mechanically? If not, please fit all parts and do not clean or wash the board at all; I will clean it myself.
4. R10 must be mounted flat 1 mm above the board and R30 3 mm above the board with formed leads (drawings in the PDF). How will you hold the heights, and will the sample photos show them?
5. J4-J7 (Hirschmann BU 10, 930147000) are panel sockets clamped to the board with their two M6 x 0.75 nuts (collar on the top ring, nut and lock nut below), no washers, 0.6 Nm maximum, no solder. Can you fit them with a torque tool set to 0.6 Nm or less (if not, finger-tight only, and I will torque them)? Do the sockets you buy come with the nuts? If they do not, please ask me before fitting (never M6 x 1.0 nuts).
6. The board has no fiducials and no break-away rails. All SMD pads are at least 5.8 mm from the two long edges and 4.3 mm from the short edges (the body of C5 comes to about 2.3 mm from the right edge); copper comes to 0.5 mm from the edge. Can you assemble it as single pieces, or do you need rails (at what cost)? If you add rails, please remove them before delivery.
7. Flying Probe Testing of the assembled boards: at which stage is it done (before or after through-hole soldering), what does it check, and what would it cost for this board? I can supply ODB++ (.tgz) and the BOM.
8. ENIG: what is the extra cost of 2U" gold instead of 1U" for 5 boards?
9. Will you send me the component quotation and any engineering questions for approval before buying parts and before production? Please do not substitute any part; the only alternatives in the BOM notes are the same device in other packaging.
10. In the quotation, please show the quantity you will buy for each line. Where a part is sold in small quantities (cut tape, single pieces), please do not buy full reels or minimum-buy lots; if a line is only available as a large lot (possibly R30, R10, F1/F2, J4-J7), please tell me before buying.
11. C17 and C18 (Kyocera AVX TCJB106M035R0200) are MSL 3 polymer tantalum capacitors: reflow only, no soldering iron, and if they need drying before placement only at 40 C. Is that possible?
12. Sample photos: will they show both sides of the board? Please include D7/D9 on the bottom side, R10/R30 heights and the empty R14 pads.
13. Packing: each assembled board in its own ESD bag, not vacuum-sealed or airtight after cleaning.
14. Centroid: I send one file for both sides, pcbway_centroid.csv (Layer column Top/Bottom, top rows first; mm; origin at the board's lower-left corner, Y up; rotation as KiCad writes it, bottom side seen from the top with X not mirrored; Pad X/Y = pin 1). Is one file fine, and will you read the bottom side this way?

Thank you,
<name>"""

MSG_AFTER_ORDER = """Hello,

order number <number>, stage1-iv, PCB + Turnkey assembly. Attached: pcbway_bom.xlsx, pcbway_centroid.csv (both sides in one file; origin at the board's lower-left corner), stage1_iv_pcbway_assembly_notes.pdf<, stage1_iv_odb.tgz>.

Please follow the assembly notes, in particular:
- R14 is DNS: no paste, no solder, no flux on its pads.
- Clean by alcohol brushing with isopropyl alcohol only, no ultrasonic, dry at 60-70 C (never above 80 C); then hand-solder F1, F2, SW1, J1 without washing; J4-J7 last, mechanical only (no solder, no washers, both nuts below, 0.6 Nm max; without a torque tool finger-tight only). If this sequence is not possible, fit all parts and do not clean or wash the board at all.
- C6 and C18 have their + terminal on the GND pad: this is correct.
- D7 and D9 on the bottom side: cathode on the pad nearer the board edge with the four 6 mm jack holes.
- No substitutions except Y1, as approved in my reply to quotation T-2Y4W1214178A (ECS ECS-76.8-18-5PXEN-TR, or JSCJ CJ03-076802020B20). The only other alternatives in the BOM notes are the same device in other packaging. Please ask me first.
- Sample photos: please photograph both sides, including D7/D9 on the bottom, R10/R30 heights, U5/U6/U7/J3 orientation and the empty R14 pads.

Please send the updated component quotation (if not yet sent) and any engineering question by e-mail before production. Thank you,
<name>"""

MSG_REPLY_EQ = """Hello,

thank you for the question about order <number>, <item>.

<answer>

The design files are correct as sent unless I say otherwise above; please do not change anything else without asking. Thank you,
<name>"""

MSG_SHORTAGE = """Hello,

about the part <MPN> for <designators> in order <number>: please do not substitute it. The only acceptable alternatives are the same-device packaging variants written in the BOM notes. If none of them can be bought, please tell me the lead time and your recommended replacement; I will decide after your reply (or send you the part myself).

Thank you,
<name>"""

MSG_PHOTOS = """Hello,

for order <number>, could you send photographs of one finished board before shipping: both sides, and close-ups of R10 and R30 (mounting height), J4-J7 (mounting) and D7/D9 on the bottom side (orientation)? Thank you,
<name>"""

MESSAGES = [
    dict(n=1, when="Before ordering (before paying)", title="Before ordering: process questions",
         purpose="Cleaning method and sequence, R10/R30 heights, jacks, rails, flying-probe test, 2U\" gold, "
                 "approvals, minimum-buy lots, C17/C18, sample photos, packing", needed="Recommended. Decision C1 of the ordering guide depends on "
                 "questions 1-3",
         text=MSG_PREORDER,
         intro="Attach `upload/stage1_iv_pcbway_upload.zip` (or its files). How to use the answers: "
               "`order_configuration.md` §9 (decision C1).",
         after="Reading the answer: if PCBWay confirms questions 2 and 3 as written, keep the "
               "\"Detailed information of assembly\" text as it is (it already says the same). If it cannot, the "
               "same text already tells it what to do instead (fit everything, no cleaning at all; PCBWay does not "
               "ship parts loose); you then clean the board yourself (`cleaning_and_setup/receipt_cleaning_and_setup.md`, "
               "variant N)."),
    dict(n=2, when="Right after ordering", title="After ordering: files and the key instructions",
         purpose="Gives PCBWay the files by e-mail if the order page did not take them, repeats the instructions "
                 "that matter most and asks for sample photos of both sides", needed="Recommended",
         text=MSG_AFTER_ORDER,
         intro="PCBWay asks for the order number in the subject: \"Files for order number <number>\". Attach the "
               "ODB++ archive only if Flying Probe Testing was ordered. Until the package is updated for the Y1 "
               "replacement (`quote_reply/README.md` §6), pcbway_bom.xlsx still names the out-of-stock Huiyuan Y1: "
               "the message's Y1 line covers that."),
    dict(n=3, when="When PCBWay sends an engineering question (EQ)", title="Reply to an engineering question",
         purpose="Answer, and keep everything else unchanged", needed="As needed", text=MSG_REPLY_EQ,
         intro="Typical questions and the right answers are in `order_configuration.md` §13."),
    dict(n=4, when="If PCBWay reports a part it cannot buy", title="Part shortage", purpose="No substitution "
         "without approval", needed="As needed", text=MSG_SHORTAGE),
    dict(n=5, when="Optional, before shipping", title="Photographs before shipping",
         purpose="Check the four things most likely to go wrong", needed="Optional", text=MSG_PHOTOS),
]

# ---------------------------------------------------------------------------------------------
# Reply to PCBWay's BOM quotation T-2Y4W1214178A (received 2026-12-14): the "Customer Reply" column
# (make_quote_reply.py writes these into PCBWay's .xls, row by *Designator) and the e-mail (message 6).
# ---------------------------------------------------------------------------------------------
QUOTE_NO = "T-2Y4W1214178A"
QUOTE_RECEIVED_FILE = "T-2Y4W1214178A_bom_quotation_received_2026-12-14.xls"
QUOTE_REPLY_FILE = "T-2Y4W1214178A-1units-pcbway_bom-customer-reply.xls"

_WITHDRAWN = "My BOM gave LCSC ({}) as the reference supplier for this line; that reference is withdrawn. "
_AUTH = ("Please buy it only from a TI-authorised source (TI.com, Digi-Key, Mouser, Arrow), not from LCSC or brokers, "
         "and write the supplier in the PCBWay Update column.")

QUOTE_REPLIES = {
    "Y1": "Please buy ECS Inc. ECS-76.8-18-5PXEN-TR instead. I approve only this part number (or the second choice "
          "below), only for Y1; no other crystal without asking me. 7.68 MHz fundamental quartz crystal, HC-49/US "
          "SMD (same footprint), load capacitance 18 pF, ESR 60 Ohm max, frequency tolerance +/-30 ppm, stability "
          "+/-50 ppm, -40 to +85 C. Digi-Key XC1688CT-ND: 10,787 in stock, USD 0.45 each (cut tape, checked "
          "2026-12-14): https://www.digikey.com/en/products/detail/ecs-inc/ECS-76-8-18-5PXEN-TR/2213790 . Second "
          "choice, only if you cannot get it: JSCJ CJ03-076802020B20 (LCSC C2875268: "
          "https://www.lcsc.com/product-detail/C2875268.html). Same handling as Y2: quartz crystal, no ultrasonic "
          "cleaning. C26/C27 do not change.",
    "R14": "Confirmed: R14 is DNS. Do not buy it and do not place it. Its two pads (bottom side, next to U7) must "
           "stay bare: no solder paste (the paste Gerber has no aperture there), no solder, no flux.",
    "R30": "Correct. PR02000201000FR500 is the same Vishay PR02 resistor (100 Ohm, 1 %, 2 W) on a reel; only the "
           "packaging code differs from PR02000201000FA100. Approved. Mounting notes unchanged (3 mm above the "
           "board, leaning away from U12).",
    "J4,J5,J6,J7": "Please re-check this price. 930147000 is the Hirschmann BU 10 socket (uninsulated, nickel-plated "
                   "brass; not the gold-plated BU 10 Au, 930147700). TME sells 930147000 at USD 1.09 each from 1 "
                   "piece (1,465 in stock; checked 2026-12-14): "
                   "https://www.tme.eu/en/details/bu10/4mm-banana-sockets/hirschmann-t-and-m/930147000/ . I need "
                   "only 4 per board; please do not buy a large lot. USD 27.63 each looks like another product or a "
                   "pack price. Please confirm that each socket comes with its two M6 x 0.75 nuts; if not, ask me "
                   "before buying. Mounting change (assembly notes revision 2): if you have no torque tool that can "
                   "be set to 0.6 N.m or less, do not use the AF 8 wrench from the BOM note; turn nut and lock nut "
                   "by hand only (no wrench, no pliers). I will tighten them.",
    "U6,U7": "Please re-check the price: Digi-Key INA128P-ND (TI-authorised) sells INA128P at USD 22.35 each, 592 in "
             "stock (checked 2026-12-14); your price is USD 47.82. Please keep to a TI-authorised source (TI.com, "
             "Digi-Key, Mouser, Arrow). Part number INA128P exactly. Not acceptable: INA128PA (no dot; lower "
             "grade). The same part and acceptable: INA128PG4 and INA128P.A (with a dot).",
    "U8": "Precision part. " + _WITHDRAWN.format("C28186") + _AUTH + " ADS1256 is often counterfeited, so I need it "
          "from an authorised source even at a higher price. Reference: TI.com USD 19.09 for 1-99 pieces; Digi-Key "
          "296-25898-1-ND USD 24.68, 4,217 in stock (checked 2026-12-14). Please show me the new price before "
          "buying.",
    "U4": "Precision part. " + _WITHDRAWN.format("C136020") + _AUTH + " Reference: TI.com USD 8.37 for 1-99 pieces; "
          "Digi-Key 296-46082-1-ND USD 10.59, 6,431 in stock (checked 2026-12-14). DAC8552IDGKT is the same part. "
          "Please show me the new price before buying.",
    "U3": "Precision part. " + _WITHDRAWN.format("C485984") + _AUTH + " Reference: Digi-Key 296-39113-1-ND USD 11.56 "
          "(cut tape), 6,580 in stock (checked 2026-12-14). OPA2277U (tube) is the same part; not OPA2277UA. "
          "Please show me the new price before buying.",
    "U5": "Precision part. " + _WITHDRAWN.format("C138711") + _AUTH + " Reference: Digi-Key OPA547T-ND USD 17.09, "
          "1,716 in stock (checked 2026-12-14). Please show me the new price before buying.",
    "U2": "Precision voltage reference. " + _WITHDRAWN.format("C75881") + _AUTH + " Your price is in line with "
          "TI.com (REF5025AIDGKR USD 3.23 for 1-99 pieces, checked 2026-12-14; REF5025AIDGKR is acceptable, see the "
          "BOM note).",
    "C1": "Please check this price: Digi-Key 478-5257-1-ND sells TAJB106K025RNJ at USD 0.80 for 1 piece "
          "(71,831 in stock, 2026-12-14); TME USD 0.74.",
    "C7": "Please check this price: Digi-Key sells UWT1V101MCL1GS at USD 0.50 for 1 piece (696,512 in stock, "
          "2026-12-14).",
    "C49": "Please check this price: Digi-Key 490-1642-1-ND sells GRM2195C1H103JA01D at USD 0.20 for 1 piece "
           "(214,680 in stock, 2026-12-14).",
    "R9": "Please check this price: Digi-Key 541-10.0UCT-ND sells CRCW120610R0FKEAHP at USD 0.24 for 1 piece "
          "(478,864 in stock, 2026-12-14).",
    "R38": "Please check this price: Digi-Key 541-100TCT-ND sells CRCW0805100RFKEAHP at USD 0.19 for 1 piece "
           "(42,818 in stock, 2026-12-14).",
}

MSG_QUOTE_REPLY = f"""Subject: Re: quotation T-2Y4W1214178A - answers in the BOM

Hello,

thank you for the quotation T-2Y4W1214178A. I attach two files:
A. T-2Y4W1214178A-1units-pcbway_bom-customer-reply.xls: your quotation file, with my answers in the "Customer Reply" column (green cells).
B. stage1_iv_pcbway_assembly_notes.pdf, revision 2: it replaces the assembly notes PDF I uploaded with the order.

My answers to your quotation, in short:

1. Y1 (out of stock): please buy ECS Inc. ECS-76.8-18-5PXEN-TR instead (Digi-Key XC1688CT-ND, in stock). Only if you cannot get it: JSCJ CJ03-076802020B20 (LCSC C2875268). I approve only these two part numbers, and only for Y1. Please do not use any other crystal without asking me, even one with the same frequency and package.
2. R14: confirmed, DNS (do not buy, do not place; its pads stay bare).
3. R30: PR02000201000FR500 is correct (the same resistor on a reel).
4. J4-J7 (Hirschmann 930147000): please re-check the price. USD 27.63 each is about 25 times TME's price (USD 1.09 each from 1 piece, in stock). Please also confirm that each socket comes with its two M6 x 0.75 nuts.
5. U6, U7 (INA128P): please re-check the price. Digi-Key (TI-authorised) sells it at USD 22.35 (your price USD 47.82). Please keep to a TI-authorised source (TI.com, Digi-Key, Mouser, Arrow).
6. U2, U3, U4, U5, U8 (TI): these are the precision parts of the instrument. My BOM gave LCSC as the reference supplier for them; I withdraw that. Please do not buy these five from LCSC or from brokers: buy them only from TI.com, Digi-Key, Mouser or Arrow, and write the supplier in the "PCBWay Update" column. Your prices for U3, U4, U5 and U8 are below Digi-Key's (for U4 and U8 also below TI.com's own price), so I expect them to go up, and I accept that. If you cannot buy one of them from an authorised channel, please tell me before buying it (I may send that part to you).
7. C1, C7, C49, R9, R38: priced at 5-8 times Digi-Key's single-piece price; please check.

I noted that you do not ship parts loose and do not return unused parts. Because of that, three of my assembly instructions change. They are already changed in file B (the PDF, revision 2). Please also replace the whole "Detailed information of assembly" text of the order with the text below (it is also printed at the end of section 6 of file B). If you cannot change that text on the order, please attach this e-mail to the order and tell me if I need to do anything. Where the order texts or the BOM notes differ, this e-mail, the Customer Reply column of file A and file B apply.

New "Detailed information of assembly" text:
{ASSEMBLY_DETAIL}

What changed:
- If you cannot do steps 5 and 6 of file B exactly as written (alcohol brushing with isopropyl alcohol only, no ultrasonic, no water, dry at 60-70 C; then F1, F2, SW1 and J1 by hand with rosin-core wire, no washing), please fit all parts and do not clean or wash the board at all, not even locally around U6, U7 and U5. The BOM notes' flux-removal requests apply only if you clean. R14 stays DNS. I will clean the board myself. This replaces my old instruction "do not fit F1, F2, SW1, J1, J4-J7, ship loose".
- The old item 9 "Return unused parts" is deleted; "Rails" is now item 9.
- J4-J7 (item 6): if you have no torque tool that can be set to 0.6 Nm or less, turn nut and lock nut by hand only, with no wrench or pliers; I will tighten them. This replaces "then an AF 8 wrench" in the BOM note.

I prefer the cleaning as asked (alcohol brushing, no ultrasonic, then F1, F2, SW1, J1 by hand, then J4-J7); please use the alternative (all parts fitted, no cleaning) only if you cannot. Before production, please tell me which of the two you will do, and whether you have a torque tool for J4-J7.

Please send me the updated quotation (the Y1 part number, the new prices and the suppliers for U2, U3, U4, U5, U8) before buying parts; I will pay after that.

Thank you,
<name>"""

MESSAGES.append(dict(
    n=6, when="Reply to the component quotation T-2Y4W1214178A (received 2026-12-14)",
    title="Reply to the component quotation",
    purpose="Y1 replacement, R14 and R30 confirmations, price and sourcing questions, and the two instruction "
            "changes forced by PCBWay's policies (no loose parts, no returned parts)",
    needed="Send now, as a reply to PCBWay's e-mail",
    text=MSG_QUOTE_REPLY,
    intro="Reply to the quotation e-mail and attach exactly two files: (A) "
          "`quote_reply/T-2Y4W1214178A-1units-pcbway_bom-customer-reply.xls`, PCBWay's own .xls with the answers in "
          "its Customer Reply column (written by `scripts/make_quote_reply.py`), and (B) "
          "`upload/stage1_iv_pcbway_assembly_notes.pdf` (revision 2). Do not attach `pcbway_bom.xlsx` or anything "
          "else. Sending it approves the Y1 replacement "
          "(ECS-76.8-18-5PXEN-TR, or JSCJ CJ03-076802020B20 as second choice), a new substitution, and accepts "
          "higher prices for U3, U4, U5 and U8: see `quote_reply/README.md` §2. The quotation is for 1 assembled "
          "board; for more, add before \"Thank you\": \"Please quote <N> assembled boards.\"",
    after="Reading the answer: PCBWay updates the prices in its \"PCBWay Update\" column. Check that U3, U4, U5, U8 "
          "and U6/U7 now carry authorised-channel prices and U2-U8 name TI.com, Digi-Key, Mouser or Arrow as the "
          "supplier, that Y1 shows one of the two approved part numbers, and which cleaning variant (W or N) "
          "PCBWay confirms."))

MSG_QUOTE_FOLLOWUP = """Subject: Re: quotation T-2Y4W1214178A - answers in the BOM

Hello,

thank you. Three short points while you update the BOM:

1. Assembly notes: please make sure your engineers use only "stage1_iv_pcbway_assembly_notes (2).pdf" (revision 2). If the first version is still on the order, please remove it or mark it as replaced. Where the assembly text says "stage1_iv_pcbway_assembly_notes.pdf", it means revision 2.
2. "Detailed information of assembly": could you confirm that you replaced it with the new text from my last e-mail? If you cannot change it on the order, please note on the order that my last e-mail and the PDF revision 2 apply.
3. With the updated BOM, please also tell me:
   a) whether you can do the cleaning as asked, or will use the alternative (all parts fitted, no cleaning at all);
   b) whether you have a torque tool for J4-J7 (0.6 Nm max; without one, nuts by hand only);
   c) whether the J4-J7 sockets come with their two M6 x 0.75 nuts.

Please send the updated quotation before buying any parts; I will pay after that.

Thank you,
<name>"""

MESSAGES.append(dict(
    n=7, when="After PCBWay's answer of 2026-12-15 (notes PDF revision 2 uploaded; BOM and cleaning being checked)",
    title="Follow-up while PCBWay updates the quotation",
    purpose="Make sure only the revision 2 PDF is used, confirm the order's assembly text was replaced, and get the "
            "open answers (cleaning, torque tool, jack nuts) with the updated quotation",
    needed="Send now, as a reply to PCBWay's e-mail of 2026-12-15",
    text=MSG_QUOTE_FOLLOWUP,
    intro="No attachments: PCBWay already has both files (it uploaded the notes PDF revision 2 to the order as "
          "\"stage1_iv_pcbway_assembly_notes (2).pdf\").",
    after="Reading the answer: the same checks as for message 6 (`quote_reply/README.md` §6)."))

MSG_QUOTE_ACCEPT = """Subject: Re: quotation T-2Y4W1214178A - answers in the BOM

Hello,

thank you for the updated quotation. I accept it and will pay for the order.

One point to check before production: the PCB size. The board is 107.25 x 62.25 mm (the board outline in the Gerber files), but the order page showed the default size of 100 x 100 mm. Please make sure the PCB is made and quoted at 107.25 x 62.25 mm.

Please send the sample photos of both sides before soldering the through-hole parts, as described in the PDF (revision 2).

Thank you,
<name>"""

MESSAGES.append(dict(
    n=8, when="After PCBWay's updated quotation of 2026-12-16 (Y1 = ECS-76.8-18-5PXEN-TR; TI parts from Mouser; "
              "jacks with nuts; cleaning as requested; no torque tool)",
    title="Accept the updated quotation",
    purpose="Accept the quotation (prices accepted as quoted: owner's decision), have the PCB size checked "
            "(107.25 x 62.25 mm, not the page default 100 x 100 mm) and remind of the sample photos",
    needed="Send, then pay",
    text=MSG_QUOTE_ACCEPT,
    intro="No attachments. If the order page already shows 107.25 x 62.25 mm, delete the PCB-size paragraph. "
          "After this, message 2 is not needed: PCBWay already has every file, the notes PDF revision 2 and a "
          "Chinese note for its factory.",
    after="When PCBWay confirms which Y1 it buys, update the order of record (`quote_reply/README.md` §6)."))

MSG_EQ_MASK = """Hello Clara,

yes, that is OK: please make each solder mask opening 0.05 mm larger than its pad on each side.

Please keep these two points:
1. Only the pad openings change. The vias stay tented (covered with solder mask), as in the Gerber files.
2. Between the fine-pitch pins of U2, U4, U8, U9 and J3, the larger openings will leave no solder mask dam. That is OK; please do not trim or shrink the pads to keep a dam.

Everything else stays as in my files.

Thank you,
<name>"""

MESSAGES.append(dict(
    n=9, when="Engineering question of 2026-12-17 (order W1214178AS2Y3): solder mask openings cannot be made 1:1",
    title="Answer to the solder-mask engineering question",
    purpose="Accept PCBWay's 0.05 mm per side mask expansion on pads; keep vias tented; accept the lost dams on "
            "U2, U4, U8, U9, J3 without trimming pads",
    needed="Send now: PCBWay restarts the build time when the EQ is answered",
    text=MSG_EQ_MASK,
    intro="No attachments. Checked on the board: the board sets 0 mask expansion (no per-pad overrides); every "
          "other-net track and via is at least 0.20 mm from the nearest pad, so a 0.05 mm expansion exposes none; "
          "vias are tented on both sides; pin gaps under 0.29 mm (PCBWay's 0.19 mm dam plus 2 x 0.05 mm) are "
          "J3, U2, U4 0.15 mm, U9 0.20 mm, U8 0.25 mm.",
    after="Nothing to change in the design files: PCBWay edits its own mask data."))

MSG_TORQUE = """Hello,

thank you for confirming the board size and the sample photos.

Good news about the torque tool. Please use it for J4-J7 instead of tightening by hand: collar on the top side, nut and lock nut on the bottom side, each tightened at 0.6 Nm or less (never more), no washers and no solder, as in section 4 of the PDF (revision 2).

Thank you,
<name>"""

MESSAGES.append(dict(
    n=10, when="After the factory's answer of 2026-12-17 (size 107.25 x 62.25 mm and sample photos confirmed; "
              "a 0.6 Nm torque tool is available after all)",
    title="Use the torque tool for the jacks",
    purpose="Replace the hand-tightening fallback: J4-J7 nuts tightened with the torque tool at 0.6 Nm or less",
    needed="Send now",
    text=MSG_TORQUE,
    intro="No attachments. Reply in the thread the factory used.",
    after="On arrival, check the nuts as in the receipt document §1.3 and after the bake (W4); no need to tighten "
          "them yourself unless one is loose."))
