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
    "U12. 4) Clean by alcohol brushing (IPA), no ultrasonic, dry max 80 C. 5) Then hand-solder F1,F2,SW1,J1, no wash. "
    "6) J4-J7 last: no solder, 2 M6x0.75 nuts, no washer, max 0.6 Nm. If 4-6 is not possible, do not fit "
    "F1,F2,SW1,J1,J4-J7: ship loose. 7) C6,C18 + on GND is correct. 8) No substitutes. 9) Return unused parts. "
    "10) Rails, if added: remove. 11) ESD bags."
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
    "(65 part numbers, 123 parts per board, R14 DNS), pcbway_centroid.csv (millimetres, Gerber coordinate frame, "
    "both sides viewed from the top; Pad X/Y = pin 1), stage1_iv_gerbers.zip. The last two pages are the assembly "
    "drawings: top, and bottom as seen from the bottom. Please e-mail any question before deciding yourselves."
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
    "<b>Clean</b> the board, both sides, by <b>alcohol brushing</b> with isopropyl alcohol (or ethanol) only. "
    "<b>No ultrasonic</b> (crystals Y1, Y2). No water wash, no saponifier, no other solvent (the makers of C5-C8, "
    "LED1 and R30 allow alcohol only). Remove all flux around U6, U7, U5 and the empty R14 pads, flushing with clean "
    "alcohol so that no dissolved flux dries back on. Dry completely, <b>80 C maximum</b> (electrolytic capacitor "
    "sleeves); keep liquid out of J3.",
    "<b>Through-hole, group B, after cleaning, by hand, no wash afterwards</b>: F1, F2 (PTC: no solvent contact), "
    "SW1 (not washable: 350 C max at the tip, 3 s per pin), J1 (cavities hold liquid). Rosin or no-clean wire only, "
    "as little flux as possible, all on the bottom side.",
    "<b>Mechanical, last</b>: J4-J7 (Hirschmann BU 10). No solder. See the stack below.",
    "<b>If steps 5-7 cannot be done as written</b> (for example, your cleaning uses ultrasonic or water, or the jack "
    "nuts cannot be tightened to 0.6 N.m or less): do not clean, do not fit F1, F2, SW1, J1, J4-J7, and pack those "
    "parts (with the jacks' nuts) loose with the boards. Please tell me which you will do before production.",
    "<b>Packing</b>: each assembled board in an ESD bag; if possible vacuum-sealed moisture-barrier bag with "
    "desiccant and a humidity indicator card. No labels or tape on the board. Please ship the unused purchased parts "
    "back with the boards.",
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
    ["SW1", "Omron (Aratas) B3F-1000", "After cleaning, by hand: 350 C max at the tip, 3 s max per pin; not washable"],
    ["J1", "Phoenix Contact 1715747", "After cleaning. Wire openings toward the board edge"],
    ["J4-J7", "Hirschmann BU 10, 930147000", "Mechanical, last. No solder, no washers, 0.6 N.m max"],
    ["U6 pin 2, R10 pad 2, J1 pin 4, J2 pin 3, SW1, J3 shell", "-", "Pins in solid ground copper (no thermal "
     "relief): longer dwell; check hole fill"],
]

JACK_STACK = [
    "Socket from the TOP side; its collar sits on the top copper ring.",
    "Nut 1 (M6 x 0.75, 8 mm across flats) from the BOTTOM side, onto the bottom copper ring. Nut 2 locks nut 1.",
    "NO WASHERS: an M6 washer (12 mm) would bridge to the surrounding ground pour.",
    "Tighten to 0.6 N.m maximum (Hirschmann mounting instruction BA403). The electrical contact is the clamped "
    "collar and nut on the gold rings: keep the rings clean and dry, no flux, no solder.",
    "Do not use ordinary M6 nuts (1.0 mm pitch). If the sockets came without nuts, ask me.",
    "The solder lug at the end of the socket stays free.",
]

NOTES_SECTIONS = [
    ("1. Order of work", "list", ORDER_OF_WORK),
    ("2. Parts that need care", "table", ([24, 52, 104], SPECIAL_ROWS)),
    ("", "pagebreak", None),
    ("3. R10 and R30: lead form and height", "image", [
        ("r10_forming.png", 150, "R10: both leads formed the same, body level and parallel to the board, 1 mm above "
                                 "it. Pad 2 is in the solid ground pour."),
        ("r30_forming.png", 150, "R30: body 3 mm above the board, leaning away from U12, toward the jack edge."),
    ]),
    ("4. J4-J7: mounting stack (no solder)", "list", JACK_STACK),
    ("", "image", [("jack_stack.png", 120, "Section through a jack, top side up.")]),
    ("", "pagebreak", None),
    ("5. Where things are", "image", [("overview_top.png", 175, "Top side. The four jack holes are on the left edge; "
                                                               "J1 top right; J3 (USB-C) on the right edge.")]),
    ("6. Questions", "para", [
        "Please e-mail any question before production; do not substitute any part without approval. Acceptable "
        "alternatives are only those written in the Notes column of the BOM (same device, other packaging, or the "
        "design's own original part)."]),
]

# ---------------------------------------------------------------------------------------------
# Messages to PCBWay support (pcbway_support_messages.md)
# ---------------------------------------------------------------------------------------------
MSG_PREORDER = """Hello,

before I order PCB + Turnkey assembly (5 PCBs, 2-5 assembled), I would like to confirm a few points. The board is a precision analog instrument (2 layers, 107.25 x 62.25 mm, parts on both sides, 123 parts, 15 of them through-hole). Gerbers, BOM (your template), centroid and an assembly-notes PDF are attached.

1. Cleaning: your website names ultrasonic cleaning and alcohol brushing as your main cleaning methods. Which would you use on this order, with what agent, and how are the boards dried (temperature)?
2. Can you clean this board by alcohol brushing with isopropyl alcohol only (no ultrasonic, no water wash), remove all flux around U6, U7, U5 and the empty R14 pads, and dry it at 80 C or less?
3. Can you do this sequence: SMT (bottom side first, top side last); through-hole U5, J2, J3, U6, U7, R10, R30 by hand; clean as in 2; then hand-solder F1, F2, SW1 and J1 with no washing afterwards; then fit J4-J7 mechanically? If not, please fit everything except F1, F2, SW1, J1, J4-J7 and pack those parts loose with the boards.
4. R10 must be mounted flat 1 mm above the board and R30 3 mm above the board with formed leads (drawings in the PDF). How will you hold the heights, and will the sample photos show them?
5. J4-J7 (Hirschmann BU 10, 930147000) are panel sockets clamped to the board with their two M6 x 0.75 nuts, no washers, 0.6 Nm maximum, no solder. Can you fit them with a torque tool set to 0.6 Nm or less? Do the sockets you buy come with the nuts? If not, please ship them loose.
6. The board has no fiducials and no break-away rails. All SMD pads are at least 5.8 mm from the two long edges and 4.3 mm from the short edges; copper comes to 0.5 mm from the edge. Can you assemble it as single pieces, or do you need rails (at what cost)? If you add rails, please remove them before delivery.
7. Flying Probe Testing of the assembled boards: at which stage is it done (before or after through-hole soldering), what does it check, and what would it cost for this board? I can supply ODB++ (.tgz) and the BOM.
8. ENIG: what is the extra cost of 2U" gold instead of 1U" for 5 boards?
9. Will you send me the component quotation and any engineering questions for approval before buying parts and before production? Please do not substitute any part; the BOM notes list the only acceptable alternatives.
10. C17 and C18 (Kyocera AVX TCJB106M035R0200) are MSL 3 polymer tantalum capacitors: reflow only, no soldering iron, and if they need drying before placement only at 40 C. Is that possible?
11. Packing: can each assembled board go in an ESD bag, vacuum-sealed with desiccant and a humidity indicator card, and can the unused purchased parts be shipped back with the boards?

Thank you,
<name>"""

MSG_AFTER_ORDER = """Hello,

order number <number>, stage1-iv, PCB + Turnkey assembly. Attached: pcbway_bom.xlsx, pcbway_centroid.csv, stage1_iv_pcbway_assembly_notes.pdf<, stage1_iv_odb.tgz>.

Please follow the assembly notes, in particular:
- R14 is DNS: no paste, no solder, no flux on its pads.
- Clean with isopropyl alcohol only, no ultrasonic, dry at 80 C max; then hand-solder F1, F2, SW1, J1 without washing; J4-J7 last, mechanical only (no solder, no washers, 0.6 Nm max). If this sequence is not possible, do not fit F1, F2, SW1, J1, J4-J7 and pack them loose with the boards.
- C6 and C18 have their + terminal on the GND pad: this is correct.
- D7 and D9 on the bottom side: cathode on the pad nearer the board edge with the four 6 mm jack holes.
- No substitutions other than those written in the BOM notes. Please ask me first.

Please send the component quotation and any engineering question by e-mail before production. Thank you,
<name>"""

MSG_REPLY_EQ = """Hello,

thank you for the question about order <number>, <item>.

<answer>

The design files are correct as sent unless I say otherwise above; please do not change anything else without asking. Thank you,
<name>"""

MSG_SHORTAGE = """Hello,

about the part <MPN> for <designators> in order <number>: please do not substitute it. The only acceptable alternatives are those written in the BOM notes. If none of them can be bought, please tell me the lead time, or leave the position(s) unfitted and pack the part(s) separately if they arrive later; I will decide after your reply.

Thank you,
<name>"""

MSG_PHOTOS = """Hello,

for order <number>, could you send photographs of one finished board before shipping: both sides, and close-ups of R10 and R30 (mounting height), J4-J7 (mounting) and D7/D9 on the bottom side (orientation)? Thank you,
<name>"""

MESSAGES = [
    dict(n=1, when="Before ordering (before paying)", title="Before ordering: process questions",
         purpose="Cleaning method and sequence, R10/R30 heights, jacks, rails, flying-probe test, 2U\" gold, "
                 "approvals, C17/C18", needed="Recommended. Decision C1 of the ordering guide depends on "
                 "questions 1-3",
         text=MSG_PREORDER,
         intro="Attach `upload/stage1_iv_pcbway_upload.zip` (or its files). How to use the answers: "
               "`order_configuration.md` §9 (decision C1).",
         after="Reading the answer: if PCBWay confirms questions 2 and 3 as written, keep the "
               "\"Detailed information of assembly\" text as it is (it already says the same). If it cannot, the "
               "same text already tells it what to do instead (ship F1, F2, SW1, J1, J4-J7 loose); you then fit "
               "those eight positions yourself (`cleaning_and_setup/receipt_cleaning_and_setup.md`, variant L)."),
    dict(n=2, when="Right after ordering", title="After ordering: files and the key instructions",
         purpose="Gives PCBWay the files by e-mail if the order page did not take them, and repeats the four "
                 "instructions that matter most", needed="Recommended",
         text=MSG_AFTER_ORDER,
         intro="PCBWay asks for the order number in the subject: \"Files for order number <number>\". Attach the "
               "ODB++ archive only if Flying Probe Testing was ordered."),
    dict(n=3, when="When PCBWay sends an engineering question (EQ)", title="Reply to an engineering question",
         purpose="Answer, and keep everything else unchanged", needed="As needed", text=MSG_REPLY_EQ,
         intro="Typical questions and the right answers are in `order_configuration.md` §12."),
    dict(n=4, when="If PCBWay reports a part it cannot buy", title="Part shortage", purpose="No substitution "
         "without approval", needed="As needed", text=MSG_SHORTAGE),
    dict(n=5, when="Optional, before shipping", title="Photographs before shipping",
         purpose="Check the four things most likely to go wrong", needed="Optional", text=MSG_PHOTOS),
]
