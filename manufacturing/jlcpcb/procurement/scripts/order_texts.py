"""The exact texts for JLCPCB's text boxes and for messages to its support.

One place, so that the ordering guide, the notes, the support-message file and
the attached PDF cannot drift apart: validate_procurement.py checks that each
text appears verbatim in every document listed under "in", that it is plain
ASCII and that it fits its box. write_order_docs.py generates
jlcpcb_support_messages.md and the notes PDF from this file.

Limits (read from the quote page's own program code on 2026-12-02):
  PCB Remark                       maxlength 200
  remark dialog of any PCBA
  advanced option (Assembly
  remark, Board Cleaning, ...)     maxlength 500; up to 3 attachments of
                                   10 MB each (jpg, png, pdf, zip, rar)
"""

PCB_REMARK = ("J3 USB-C: keep the 0.40 mm plated pin holes and four 0.6 mm plated slots as drawn (GCT USB4085), do not reduce. "
              "The three 3.2 mm holes are NPTH. Keep solder mask bridges between IC and J3 pads.")

ASSEMBLY_REMARK = (
    "1) No paste/solder on R14 or any pad/hole not in BOM; keep holes open. "
    "2) C6, C18: + on GND is correct. D7, D9 (bottom): cathode on the pad nearer the edge with four 6 mm holes. "
    "3) C17, C18: reflow only, no iron, no pre-bake above 40 C. "
    "4) U5: do not disturb C19, R8 (between its pins), R9, C16 (under it). R18 (bottom): no bridge to its inner track. "
    "5) Clean only if Board Cleaning is ordered, dry ice only; no ultrasonic, no solvent (crystals Y1, Y2). "
    "6) No substitutions. See attached PDF.")

SPECIAL_PARTS_REMARK = (
    "Y1 (Huiyuan HY7680M49SSMDOB2R20) and Y2 (Abracon ABLS-8.000MHZ-B2-T) are HC-49S quartz crystals (crystal oscillator "
    "parts): no ultrasonic cleaning, and do not aim the dry-ice jet at them. Please clean with dry ice only, with ESD "
    "protection if you have it. No solvent or liquid cleaning: the makers of the electrolytics C5-C8 and of LED1 restrict "
    "cleaning agents, and USB connector J3 is open. If this cannot be done, do not clean the boards and e-mail me.")

FLYING_PROBE_NOTE = (
    "Flying probe test: the design was made in KiCad (not EasyEDA). ODB++ job: stage1_iv_odb.zip (KiCad 10 export, units mm, "
    "step pcb, component layers top and bottom, CAD netlist). Please test against the BOM as ordered: R14 is not fitted; U6, "
    "U7, R10, R30, F1, F2, SW1, J1, J4-J7 are fitted by me later; TP1-TP8 are bare test pads, H1-H3 are holes. Please tell me "
    "the fee before testing.")

# The attached PDF (upload/stage1_iv_assembly_notes.pdf): the six points of the Assembly remark in full,
# numbered as in the box, followed by notes that did not fit (A, B).
FULL_NOTES_TITLE = "stage1-iv: assembly notes (attachment to the Assembly remark)"
FULL_NOTES = [
    ("Unpopulated pads",
     "No solder paste and no solder on R14 (not fitted by design) or on any pad or hole that is not in the BOM: U6, U7, R10, "
     "R30, F1, F2, SW1, J1, J4-J7 and the test pads TP1-TP8. Keep those holes open and those pads clean. I fit these parts "
     "myself."),
    ("Polarity",
     "Follow the silkscreen marks. C6 and C18 have their + terminal on GND and their - terminal on the -15 V rail: this is "
     "correct. D7 and D9 are on the BOTTOM side and are not labelled on the board (position per CPL): cathode at the "
     "silkscreen bar, which is the pad nearer the board edge that carries the four 6 mm holes."),
    ("C17, C18 (Kyocera AVX TCJB106M035R0200, polymer tantalum, MSL 3)",
     "Reflow only, peak 260 C or less. No soldering iron on these two parts (rework by hot air only). No component pre-bake "
     "above 40 C before reflow."),
    ("U5 (OPA547T, TO-220-7, hand-soldered) and R18",
     "On the bottom side, C19 and R8 lie between U5's pin rows and R9 and C16 under its body. Do not move or bridge them. "
     "Trim U5's leads with care. R18 (bottom side, under U8, not labelled on the board): a +15 V track runs between its two "
     "pads; there must be no solder bridge to it."),
    ("Cleaning",
     "Clean the boards only if Board Cleaning is ordered on this order, and then by dry ice only, keeping the jet off the "
     "quartz crystals Y1 and Y2. If Board Cleaning is not ordered, do not clean the boards by any method: flux residue is "
     "accepted and I clean the boards myself. In no case ultrasonic cleaning, solvent or liquid washing: Y1 and Y2 are "
     "quartz crystals; the makers of the aluminium electrolytic capacitors C5-C8 and of LED1 restrict cleaning agents; J3 "
     "is an open USB-C connector. No conformal coating."),
    ("Substitutions", "No part substitution without my written approval. If a part is short, leave it unplaced and tell me."),
]
# Notes that are not points of the remark box; printed after the six points as A, B.
EXTRA_NOTES = [
    ("Ground joints",
     "J2 pin 3 and the shell tabs of J3 sit in solid ground copper without thermal relief: use enough heat for full hole "
     "fill. J3 seated flush, all 20 joints soldered."),
    ("Flying probe test (if ordered)", None),   # filled with FLYING_PROBE_NOTE below
]

# ---------------------------------------------------------------------------
# Messages to JLCPCB support. <...> marks what you fill in.
MSG_PREORDER = """Hello,

I am preparing a PCB + Standard PCBA order: 2-layer board, 107 x 62 mm, 5 pieces, assembly on both sides, three hand-soldered through-hole parts. It is a precision analog measurement board. It carries two HC-49S quartz crystals (Y1 Huiyuan HY7680M49SSMDOB2R20, Y2 Abracon ABLS-8.000MHZ-B2-T), four aluminium electrolytic capacitors (C5-C8), an LED and an open USB-C connector (J3). Before I choose the options, could you please answer these questions:

Board Cleaning
1. Is "Caution for Special Parts" one of the choices of Board Cleaning, next to "Dry-ice cleaning" and "Solvent-based cleaning", or a separate option? If I choose it, are the boards still cleaned, by which method, and at what price?
2. Does the person who does the cleaning see the remark I write for "Caution for Special Parts"?
3. Can the cleaning for this order be done by dry ice only (no solvent, no ultrasonic bath), keeping the dry-ice jet away from Y1 and Y2? Do you consider your dry-ice process safe for HC-49S quartz crystals?
4. Do you use ESD protection during dry-ice cleaning (ionized air, grounded fixture)? Which?
5. How are the boards dried after dry-ice cleaning (condensation), and are they completely dry when packed?
6. Do you apply any component-specific precautions during cleaning that I should know about?
7. For my records: are both sides cleaned? Which solvent does "Solvent-based cleaning" use, how is it applied (brush, spray, immersion, ultrasonic), and is there a rinse and a drying step?
8. If I choose Board Cleaning "No", are the boards left uncleaned after the hand soldering (no dry-ice or solvent step at all)?

Flying Probe Test
9. The design is made in KiCad, not EasyEDA. I plan to choose "Yes (Other Design)" and provide an ODB++ file (zip). Do I upload it on the quote page under that option, or send it to you after ordering? Do you need anything else?
10. What does the test cover on the assembled board (opens, shorts, component values, diode polarity), and are all pins of the 0.5 mm-pitch LQFP-64 (U9) probed?

Gold thickness
11. Can I order ENIG with 2 U" gold together with Standard PCB Assembly?

Thank you."""

MSG_ORDER_NO_CLEANING = """Order <order number>.

Board Cleaning is not ordered for this order. Please confirm that the boards will not be cleaned by any method after soldering (no dry-ice blasting, no solvent wash, no ultrasonic cleaning). Flux residue is accepted; I clean the boards myself. Y1 and Y2 are quartz crystals.

<My assembly notes are attached to the Assembly remark as a PDF (stage1_iv_assembly_notes.pdf); I attach them here again. / The Assembly remark box had no attachment option: my assembly notes are attached here (stage1_iv_assembly_notes.pdf); please pass them to assembly.>"""

MSG_ORDER_SPECIAL_PARTS = """Order <order number>.

Board Cleaning: <Dry-ice cleaning with> Caution for Special Parts. As agreed in your message of <date>, please confirm for this order:

1. My special-parts remark has been passed to the person who does the cleaning.
2. Y1 (Huiyuan HY7680M49SSMDOB2R20) and Y2 (Abracon ABLS-8.000MHZ-B2-T), HC-49S quartz crystals, are not cleaned ultrasonically and the dry-ice jet is kept off them.
3. Cleaning is by dry ice only; no solvent or liquid cleaning (aluminium electrolytics C5-C8, LED1, open USB connector J3).
4. The boards are dry when packed.

If any of this cannot be done, please do not clean the boards and tell me.

<My assembly notes are attached to the Assembly remark as a PDF (stage1_iv_assembly_notes.pdf); I attach them here again. / The Assembly remark box had no attachment option: my assembly notes are attached here (stage1_iv_assembly_notes.pdf); please pass them to assembly.>"""

MSG_FLYING_PROBE = """Order <order number>.

Flying Probe Test: Yes (Other Design). The board was designed in KiCad, not in EasyEDA. The ODB++ job is stage1_iv_odb.zip <uploaded with the order / attached to this message>. It is exported from the same board as the Gerber files (KiCad 10, ODB++ version 8.1, units mm, one step "pcb", component layers for top and bottom, CAD netlist, board profile 107.25 x 62.25 mm).

Please confirm:
1. That this file is what you need, and whether you need anything else. The archive has the job folders (matrix, steps, misc, ...) at its top level; if you need them inside one folder, tell me and I will re-pack it.
2. The fee for the test, before it is carried out.
3. What the test covers on the assembled board (opens, shorts, component values, diode polarity), whether all pins of U9 (LQFP-64, 0.5 mm pitch) are probed, and whether the through-hole parts U5, J2 and J3 are included.

Please test against the BOM as ordered: R14 is not fitted; U6, U7, R10, R30, F1, F2, SW1, J1 and J4-J7 are fitted by me later and are not in the BOM; TP1-TP8 are bare test pads and H1-H3 are mounting holes."""

MSG_GOLD = """Hello,

On the quote page I want Surface Finish ENIG with Gold Thickness 2 U" together with Standard PCB Assembly (both sides). <The page does not show the Gold Thickness choice / The page says "2 U" gold thickness is not supported." for assembly.> Can this order be made with 2 U" gold and assembled? If yes, how do I select it, and what does it cost?

Thank you."""

MSG_PRODUCTION_FILE = """Order <order number>, production file.

<Approved. / Please correct the following before production:>
- J3 (USB-C, GCT USB4085): the pin holes must be 0.40 mm plated and the four slots 0.6 mm plated, as in my drill file.
- The three 3.2 mm holes are non-plated.
- Solder mask bridges between the pads of U2, U4, U9 and J3 must be kept.
- Both copper layers must show the ground pours."""

MSG_PLACEMENT = """Order <order number>, parts placement.

<Approved. / Please correct the following before assembly:>
- <designator>: <pin 1 / cathode / + terminal> belongs at <the silkscreen mark / the pad nearer the board edge with the four 6 mm holes>.

For reference: D7 and D9 (bottom side) have their cathode on the pad nearer the board edge with the four 6 mm holes. C6 and C18 have + on GND, which is correct."""

MSG_SHORTAGE = """Order <order number>.

Please do not substitute <designator> (<part number>). Leave it unplaced and continue with the rest of the order; I will fit it myself."""

TEXTS = [
    dict(field="PCB Remark", text=PCB_REMARK, limit=200,
         limit_basis="maxlength 200 in the page code; the capture also shows a 200-character box",
         **{"in": ["order_configuration.md", "manufacturing_notes.md"]}),
    dict(field="Assembly remark", text=ASSEMBLY_REMARK, limit=500, limit_basis="maxlength 500 in the page code",
         **{"in": ["order_configuration.md", "manufacturing_notes.md"]}),
    dict(field="Board Cleaning remark (Caution for Special Parts)", text=SPECIAL_PARTS_REMARK, limit=500,
         limit_basis="the same remark dialog serves every PCBA advanced option: maxlength 500",
         **{"in": ["order_configuration.md", "manufacturing_notes.md", "procurement/jlcpcb_support_messages.md"]}),
    dict(field="Flying Probe Test note (its remark dialog, if one opens)", text=FLYING_PROBE_NOTE, limit=500,
         limit_basis="the same remark dialog: maxlength 500",
         **{"in": ["order_configuration.md", "procurement/jlcpcb_support_messages.md"]}),
    dict(field="Support message: before ordering (cleaning)", text=MSG_PREORDER, limit=None, limit_basis="chat or e-mail",
         **{"in": ["procurement/jlcpcb_support_messages.md"]}),
    dict(field="Support message: after ordering, no cleaning", text=MSG_ORDER_NO_CLEANING, limit=None,
         limit_basis="chat or e-mail", **{"in": ["procurement/jlcpcb_support_messages.md"]}),
    dict(field="Support message: after ordering, special parts", text=MSG_ORDER_SPECIAL_PARTS, limit=None,
         limit_basis="chat or e-mail", **{"in": ["procurement/jlcpcb_support_messages.md"]}),
    dict(field="Support message: flying probe and ODB++", text=MSG_FLYING_PROBE, limit=None, limit_basis="chat or e-mail",
         **{"in": ["procurement/jlcpcb_support_messages.md"]}),
    dict(field="Support message: 2 U\" gold", text=MSG_GOLD, limit=None, limit_basis="chat or e-mail",
         **{"in": ["procurement/jlcpcb_support_messages.md"]}),
]

# ---------------------------------------------------------------------------
# Notes for the two checks a script cannot decide (validate_procurement.py, checks 12 and 13).
ENIG_BASIS = (
    "Gold Thickness 2 U\" recommended. Basis: JLCPCB's help centre gives its ENIG as nickel about 3-6 um with gold of 1 or 2 "
    "microinches (0.025-0.05 um), so the figure is the gold layer only. IPC-4552 asks for at least 0.05 um of immersion gold "
    "(2002, at -4 sigma), 0.04 um only by documented exception under Amendments 1 and 2, and 0.04-0.10 um from Rev A: 1 U\" "
    "(0.0254 um) is below every edition's minimum; 2 U\" (0.0508 um) is at the 2002 minimum and inside the Rev A/B window "
    "if JLCPCB's figure is nominal (no tolerance is published). Use on this board: about a dozen pad groups per board (the holes of "
    "the 12 hand-fitted positions, 8 test pads, the R14 pads, 4 jack pads) pass two reflow cycles bare and are soldered or "
    "clamped after storage; a supplier study found thin gold porous, with nickel oxide on the surface growing with heat "
    "exposure, and 0.05 um the thickness at which the layer is dense. Downsides checked: nickel corrosion is limited by the "
    "0.10 um ceiling (2 U\" is at half of it); gold in the joint is 0.1-0.7 % by weight at 2 U\" against the 3 % embrittlement "
    "threshold. Not verified: the price of the option and that the page accepts it with Standard PCBA (a notice in the page "
    "code lists '2 U\" gold thickness is not supported.' among the limits of Economic assembly); the guide gives the "
    "fallback.")
FLYING_PROBE_BASIS = (
    "'Yes (Other Design)'. Basis: JLCPCB's help article on personalized services, item 14: 'If designed with EDA, a PCBDOC "
    "file is needed ... If designed with other software, an ODB++ file is needed.' EDA is JLCPCB's EasyEDA; a KiCad/SKiDL "
    "design is 'other software' (by exclusion: the article names Altium and Fusion 360, not KiCad). The file is "
    "upload/stage1_iv_odb.zip (check 14). The page code shows a one-file upload control for advanced options (zip or rar, "
    "under 50 MB) that blocks 'Save to cart' until a required file is given; which choice shows it is decided when the page "
    "runs and was not observed. The test is the assembled-board test ('typically performed after SMT placement and before "
    "through-hole assembly'), distinct from the bare-board 'Electrical Test: Flying Probe Fully Test'. Fee and added time "
    "are not published.")
LEFT_TO_OWNER = [
    "Mouser: read the price AND the minimum quantity of RS02B10R00BE12, PR02000201000FR500 and 0ZRM0010FF1E on its pages; "
    "they could not be read by script. Above all: is PR02000201000FR500 sold in pieces, or only as a 5000 reel? If only "
    "by the reel, use the 1000-piece back-order of PR02000201000FA100 (Avnet, about USD 104).",
    "ti.com: log in and check that the quantity of INA128P you want is inside the purchase limit shown there.",
    "Jacks: on RS's page check that the item is Hirschmann / Altech 930147000 BU 10, sold per piece; otherwise buy from "
    "Newark or TME. On receipt: two nuts per socket, collar 7.5 mm, nuts 8.0 mm across flats.",
    "Quote page: after choosing ENIG, click Gold Thickness 2 U\" and check that PCB Assembly (Standard) stays available. If "
    "the page refuses, use 1 U\" and the handling rules of order_configuration.md section 3.",
    "Quote page: look at Board Cleaning. One list with the three choices, or a separate control for 'Caution for Special "
    "Parts'? Then decision C1.",
    "JLCPCB support: send the pre-order message (procurement/jlcpcb_support_messages.md, message 1). Without five clear "
    "written confirmations on cleaning, choose Board Cleaning 'No'.",
    "Quote page: Flying Probe Test 'Yes (Other Design)': check that the choice is not greyed out for a double-sided order and "
    "that an upload control appears; the fee is shown at review (choose 'Review Before Payment').",
    "Enclosure: if the jacks are also to hold a front panel, design that stack before buying the jack hardware "
    "(reports/unresolved_issues.md 1.9).",
]

if __name__ == "__main__":
    for t in TEXTS:
        n = len(t["text"])
        lim = t["limit"]
        ok = lim is None or n <= lim
        ascii_ok = all(32 <= ord(c) < 127 or c == "\n" for c in t["text"])
        print(f'{"OK " if ok and ascii_ok else "BAD"} {n:5d} / {lim if lim else "-":>4}  {t["field"]}')
