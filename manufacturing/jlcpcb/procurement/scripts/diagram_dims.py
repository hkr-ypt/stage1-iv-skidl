"""Dimensions for make_diagrams.py.

Body and lead sizes are the makers' maxima (Vishay doc. 30204 for the RS02B,
Vishay doc. 28729 for the PR02); hole pitch and hole sizes are the board's;
the stand-off heights are the design's (docs/bringup_checklist.md section 1).
"""
AXIAL = [
    dict(name="r10_forming",
         title="R10, Vishay Dale RS02B10R00BE12: side view from the H2/H3 board edge, mm. Pad 1 (ISENSE_HI) left, pad 2 (AGND) right",
         pitch=20.32, body_len=15.80, body_dia=5.54, lead_dia=0.813, standoff=1.0, hole=1.4,
         extra=("Body length drawn is the maker's 'clean lead to clean lead' maximum (15.80); bend outside it.",
                "Both leads formed the same, body level and parallel to the board (thermal-EMF symmetry).",
                "Pad 2 is in the solid AGND pour: larger tip, longer dwell.")),
    dict(name="r30_forming",
         title="R30, Vishay PR02 100 ohm 1 % (PR02000201000FA100 / ...FR500): side view, mm",
         pitch=12.70, body_len=10.0, body_dia=3.9, lead_dia=0.78, standoff=3.0, hole=1.2,
         lean_text="body leaning away from U12, toward the jack edge",
         extra=("Body length drawn is the maker's maximum (10.0). The bend then starts 0.35 to 1.35 mm from the body:",
                "hold the lead with round-nose pliers between the end cap and the bend; reject a part whose lacquer cracks.",
                "The maker's own minimum height above the board is 1 mm; the design asks for a full 3 mm.")),
]
