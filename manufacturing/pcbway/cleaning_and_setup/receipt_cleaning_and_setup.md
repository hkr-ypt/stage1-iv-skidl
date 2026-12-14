# Receipt, cleaning and setup: stage1-iv boards from PCBWay

From the moment the boards arrive from PCBWay to the point where
`docs/bringup_checklist.md` §2 ("Unpowered checks") begins. It replaces, for
the PCBWay order, the JLCPCB package's installation guide and cleaning SOP,
and reuses their existing steps where the work is the same.

Why each choice was made: [`cleaning_method_assessment.md`](cleaning_method_assessment.md).
What PCBWay was asked to do: `../order_configuration.md` §9 and §12, and
the assembly-notes PDF in `../upload/`. Makers' statements are quoted with
their source in `../../jlcpcb/procurement/sources/sources.md`; everything
else is marked as this procedure's own practice.

## Which variant you have

PCBWay was asked (order texts, decision C1) to clean the board with
isopropyl alcohol, without ultrasonic, **before** soldering F1, F2, SW1 and
J1 and fitting the jacks J4-J7. If it cannot work that way it was asked to
fit all parts and **not clean the board at all**. (An earlier fallback,
shipping those eight parts loose, was withdrawn: PCBWay's sales reply of
2026-12-14 says it does not ship parts loose.) Either way all 123 parts
arrive fitted. Ask PCBWay which it did, and look at the board:

| You find | Variant | Go to |
|---|---|---|
| PCBWay cleaned: the analog section (U5, U6, U7, R14 pads) is free of flux; some flux only at F1, F2, SW1, J1 | **W** | Part W |
| PCBWay did not clean: amber or glassy rosin residue round the joints everywhere | **N** | Part N |
| Unclear (patchy residue; PCBWay's answer does not say) | treat it as **N** | Part N |
| Any part loose in the package after all (against PCBWay's stated policy) | first N2-N4 for the board, then fit the loose part: F1, F2, SW1, J1 by `../../jlcpcb/procurement/manual_installation_guide.md` §4 and the SOP's step 6; jacks by §N5 | Part N |

## The procedure at a glance

| Step | Variant W | Variant N |
|---|---|---|
| 1 | Inspection on receipt (§1), no power | the same |
| 2 | Swab clean of the F1/F2 joints; local touch-up where residue is found (§W2) | Bring-up wire stubs, if wanted (§N2) |
| 3 | Bring-up wire stubs, if wanted, with a swab clean (§W3) | Jacks off; alcohol clean of the analog section: swabs near F1, F2, SW1, J1, J3, flood-scrub-flush elsewhere (§N3) |
| 4 | Bake 60 °C, 1 h; re-check the jack nuts (§W4) | Bake 60 °C, 1 h (§N4) |
| 5 | Electrical cleanliness checks (§2) | Refit and torque the jacks (§N5) |
| 6 | Ready for bring-up (§3) | Electrical cleanliness checks (§2), ready for bring-up (§3) |

Handling throughout: ESD-safe bench, wrist strap, boards by their edges.
U6 and U7 (INA128P) are rated only ±50 V charged-device model (TI SBOS051G);
the STM32 250 V.

---

## 1. Inspection on receipt (both variants)

Do not power the board. Gloves or clean hands on the edges only, 5x to 10x
magnification, light from the side. Both faces. Photograph anything you
report; PCBWay handles complaints by e-mail to the sales representative.

### 1.1 What PCBWay fitted that you used to fit yourself

| Part | Check | Reject or report if |
|---|---|---|
| U6, U7 (INA128P) | Marking **INA128P** (no "A" after the P); notch toward the top board edge (the R10 edge); square pad = pin 1; body seated on the lead shoulders; all 8 joints filled on the bottom | "INA128P A" marking; turned; a lead not through; any bridge |
| R10 (RS02B, 10.00 Ω) | Body flat and parallel, about **1 mm** above the board; both leads formed alike; pad 2 (in the ground pour) fully wetted | Body touching the board or tilted; one lead formed differently from the other |
| R30 (PR02, 100 Ω) | Body **3 mm** above the board, leaning toward the jack edge, clear of U12 and D5; lacquer intact at both caps; last colour band **brown** (1 %), not gold | Body on the board, touching U12, cracked lacquer, a gold last band |
| U5 (OPA547T) | Upright, tab side as the outline; staggered leads; nothing bridged on the bottom between its pins (C19, R8) or under it (R9, C16) | Bridge; bent leads |
| J2, J3 | Joints filled; J3's shell joints on the bottom wetted (solid ground copper) | |
| F1, F2, SW1, J1, J4-J7 | see 1.3 | |

### 1.2 Cleanliness and soldering

| Look for | Where | Finding and action |
|---|---|---|
| Tacky, clear or amber flux | through-hole joints on the bottom: U6, U7 (critical), U5, R10, R30, J2, J3, F1, F2, SW1, J1 | In variant W PCBWay was to remove it at U6, U7 and U5 before soldering the last four parts: residue there is a finding (photograph it; clean it, §W2). At F1, F2, SW1, J1 (soldered after the cleaning) a little residue is expected. In variant N it is everywhere and expected: §N3 removes it |
| Thin amber or glassy residue round surface-mount joints | everywhere | Normal reflow residue if PCBWay did not clean (variant N); removed in §N3. In variant W it should be gone in the analog section |
| **White or grey film**, drying rings, a solvent smell | anywhere; also under and beside U8, U9, in J3 | A wash that was not rinsed or dried properly (or a wash PCBWay was asked not to do). Report it. Clean it with the §W2 swab method, or as §N3 if it is widespread |
| Solder balls, splashes | between fine-pitch pins (U9, U8, U2, U4), at R18 (bottom: a +15 V track runs between its pads), around U5, under the jacks' nuts | Remove each (wooden pick, then brush). A ball bridging pins or R18's pads: stop and report |
| **R14 pads (bottom, next to U7)** | must be **empty, flat and clean**: no solder, no paste, no flux, no fibres | Anything on them: clean (§W2) and report. This is now the only direct check of U7's gain node: see 1.4 |
| Crystals Y1, Y2 | can and both leads | Dents, tilt, cracked joint: report. Their pads are short at the outer ends (design note): look at the toe fillets |
| Damage from cleaning | markings wiped off; lifted or tilted parts; LED1 lens cracked; sleeves of C5-C8 split or shrunk; R30 lacquer damaged | Photograph and report before doing anything else |
| J3 | inside the shell, and its 20 joints on the bottom | Dry and clean inside; nothing liquid may be put into J3 |
| C17, C18 | joints and bodies | No iron marks; they must have been reflowed (Kyocera AVX: no hand soldering) |
| Polarity | C1, C2, C5-C8, C17, C18, C29, D1-D9, LED1, pin 1 of the ICs | The list in `../order_configuration.md` §14. **D7 and D9 (bottom): cathode band on the pad nearer the board edge with the four jack holes**; C6 and C18: + on the ground pad is correct |

### 1.3 The parts PCBWay fitted last (both variants)

| Part | Check |
|---|---|
| F1, F2 (Bel 0ZRM0010FF1E) | Seated, leads trimmed on the bottom; body unmarked by solvent (variant W: soldered after the cleaning) |
| SW1 (B3F-1000) | Seated flat, all four pins soldered; **clicks** when pressed; no flux on the top face or round the plunger (it is not sealed: "cannot be washed", Omron) |
| J1 (Phoenix 1715747) | Wire openings toward the board edge; four joints filled (pin 4 in solid ground copper); screws turn freely; no liquid or residue in the cavities |
| J4-J7 (Hirschmann BU 10) | Collar on the **top** ring; **one nut on the bottom ring and a lock nut**; **no washers anywhere** (an M6 washer would bridge to the ground pour); no solder, no flux on the rings; firm, not crushed. Do not re-tighten above 0.6 N·m (Hirschmann). If PCBWay had no torque tool it was told to leave nut and lock nut finger-tight: then tighten them yourself (nut, then lock nut; 0.6 N·m max; `../../jlcpcb/procurement/manual_installation_guide.md` §5); in variant N only after §N5. The stack is drawn in `../../jlcpcb/procurement/images/jack_stack.png` |

### 1.4 The leakage check that is no longer possible

With the JLCPCB order, U6 and U7 were fitted by you, so their empty holes
could be measured on receipt: U7's holes 1 and 8 (the R14 nets) had to read
over-range, U6's 35.7 kΩ (R11). PCBWay now delivers both fitted, and once
an INA128 is in, its internal gain network is across those pins: a meter
can no longer see a leak there.

What replaces it:

1. **Visual, 10x, side light:** the R14 pads, U7's pins 1 and 8 on the
   bottom and U6's pins 1 and 8: no film, no haze, no tackiness, no fibre.
   Clean anything you find (§W2) before power.
2. **The gain measurements of the bring-up checklist** (§8: zero, Kelvin
   common-mode term, gain against a 0.01 % 100 Ω reference). The INA128's
   gain is G = 1 + 50 kΩ/R_G (TI SBOS051G; the design uses it in
   `DESIGN_DOCUMENT.md`). U7 has no R_G (R14 not fitted), so G = 1
   nominal (TI states its gain error at G = 1); a leakage resistance R_L
   across the R14 pads makes G = 1 + 50 kΩ/R_L: 500 MΩ adds 0.01 % to the
   gain, 50 MΩ 0.1 %. On U6 (R_G = 35.7 kΩ) the same leak changes
   G = 2.4006 by about the same absolute amount [derived here, not a
   maker's figure].
3. **What the calibration hides, and how to see it anyway.** The bring-up
   calibration (`iv-cal`) measures the gain and absorbs a constant error,
   so a steady leak there is calibrated out; it shows only if it changes.
   Record the voltage-channel gain g_v from the calibration, and repeat
   the calibration on a day with clearly different humidity: a g_v that
   moves by more than the checklist's repeatability, in step with the
   humidity, points to residue at U7's (or U6's) gain pins. A direct gain
   check with a meter on the INA128 output is valid only with a meter of
   10 GΩ input or more (the sense node has an 8 kΩ source).

## Part W: complete boards

### W2. Local touch-up only where needed

PCBWay cleaned the board before soldering F1, F2, SW1 and J1. Do not wash
the whole board again: four parts on it now must not be washed (SW1, J1,
F1, F2) and the jacks are clamped on pads that must stay dry.

**Always**, even where §1 found nothing: swab-clean the bottom-side joints
of F1 and F2 (PCBWay soldered them after its cleaning, so their flux is
still there; they sit next to the FORCE path), as in the JLCPCB SOP's
step 6: work away from TP5 and from U6, not toward them, and finish with
one clean damp swab over the surroundings of TP5 and TP3.

Where §1 found residue elsewhere, clean it locally with the same swab
method, which is made for a board with these parts on it:

1. Board **held on edge** (the area being cleaned lowest) or **bottom face
   down with the part bodies uppermost**, swabbing from below. Never lay it
   on its top face (it would rest on U5, J1, F1, F2, C5, C6).
2. Lint-free swab moistened with **99 % isopropyl alcohol**, pressed almost
   dry; wipe, turn, wipe; repeat with fresh swabs until a swab comes away
   clean, then once more with a fresh one.
3. **Never flood.** No alcohol into SW1, J1's cavities, under the jack nuts
   or onto the bodies of F1 and F2. Nothing liquid into J3.
4. Air-dry 30 minutes before W3 or W4.

If residue is widespread in the analog section (PCBWay evidently did not
clean), photograph it, tell PCBWay, and treat the board as **variant N**
(Part N) from §N2 on.

### W3. Wire stubs for bring-up (optional)

`bringup_checklist.md` "Preparation" asks for short wire stubs on TP1-TP8
(bottom side), R38 pad 1 and C48 pad 2. Solder them now, **before the W4
bake**, with rosin (ROL0) wire and as little flux as possible. Then
swab-clean, with the method of W2, the joints at C48 pad 2 (DAC_ARM, a
high-impedance node), TP5 and TP6 (SENSE+ and SENSE-, the voltage-sense
inputs) and TP8 (VREF_2V5), and let them air-dry for 30 minutes; the other
stubs are on low-impedance nets, but a quick swab does no harm.

### W4. Bake: 60 °C for 1 hour

The design's checklist asks for a bake after flux removal ("for example
1 h at 60-70 °C"). With J1 and SW1 now fitted, use **60 °C** (oven or
warm-air cabinet, thermometer beside the board), then let it cool before
touching it:

| Part on the board | Limit that applies | Source |
|---|---|---|
| J1 (Phoenix) | 70 °C storage | Phoenix Contact |
| SW1 (Omron B3F) | 70 °C operating (no storage figure) | Omron |
| C5-C8 | 80 °C: drying air not above the sleeve's softening temperature | Nichicon application guideline |
| F1, F2; Y1; LED1; J3 | 85 °C | Bel, Huiyuan, Lite-On, GCT |
| J4-J7 (Hirschmann BU 10) | 100 °C | Hirschmann |
| everything else | 125 °C or more | data sheets |

60 °C is 10 K under the lowest. C17 and C18 do not limit it: their 40 °C
rule is for drying unsoldered parts before reflow (Kyocera AVX), PCBWay's
concern, not the finished board's.

After the bake and the cool-down, and again the next day: check that the
jack nuts are still firm (by hand on the lock nut; re-tighten at most to
0.6 N·m), and that each jack contacts its pad: socket bore to the jack's
pad on the bottom face, under 0.1 Ω on the meter's lowest range.

Then §2.

## Part N: everything fitted, PCBWay did not clean

PCBWay could not clean before the last parts went on, so, as asked, it
fitted all 123 parts and did not clean or wash the board. Rosin flux is on
every joint, including the high-impedance nodes. Four parts on the board
must not be washed (SW1 and J1: not washable or hold liquid; F1, F2: Bel,
"Avoid contact of PTC device with chemical solvent"), so the whole-board
wash of the JLCPCB SOP is not allowed as it stands: you clean round them.

### N2. Wire stubs (optional, before the cleaning)

As W3 (same stubs), but before N3, so that the cleaning also removes their
flux; no separate swab clean is needed.

### N3. Clean the analog section with isopropyl alcohol

Materials, zones (figure `wash_zones.png`) and the flood-scrub-flush method
are those of `../../jlcpcb/procurement/post_pcba_cleaning_sop.md`
**step 3**, with these changes because F1, F2, SW1, J1 and the jacks are on
the board:

1. **Remove the four jacks** first (lock nut, then nut, from the bottom;
   keep each socket with its two nuts). Their rings must end up clean and
   dry.
2. **Swab method only** (§W2) within about 10 mm of F1 and F2 (the PTCs by
   the jack edge), and on the whole right-hand strip with SW1, J1 and J3.
   No liquid into SW1, J1's cavities or J3; no alcohol on the bodies of F1
   and F2. Inside this zone lie U6 pins 1-4 (pin 1 is U6's gain pin), D9,
   R10 pad 1, D2 and TP5 (SENSE+). Clean them on both faces with the §W2
   swab method, working away from F1 and F2: repeat with fresh swabs until
   a swab comes away clean, then once more with a fresh one, and check at
   10x for film or haze.
3. **Everywhere else in the analog section**: flood-scrub-flush, **one area
   at a time**, with the board tilted so that the run-off leaves by the
   nearest board edge **without crossing F1 or F2** and nowhere near the
   right-hand strip; a fresh-alcohol flush last. The critical places: U6
   pins 5-8 (pins 1-4: item 2), U7 and the R14 pads, U5 (both faces), R35,
   R37/C48, U11, D7 (D9: item 2).
4. Limits that apply to the whole cleaning (makers): C5-C8 (Nichicon)
   5 minutes in total, LED1 (Lite-On) wet for under 1 minute, isopropyl
   alcohol only, room temperature.
5. Air-dry 30 minutes, board on edge.

### N4. Bake: 60 °C for 1 hour

As W4 (J1 and SW1 are on the board: 60 °C, not the 65 °C of the JLCPCB
SOP), jacks still off.

### N5. Refit the jacks

`../../jlcpcb/procurement/manual_installation_guide.md` **§5 (stage C)**:
socket from the top, collar on the top ring; nut, then lock nut, on the
bottom ring; **no washers**; 0.6 N·m at most. Check each bore to its bottom
pad (under 0.1 Ω) and re-check the nuts the next day, as after W4.

Then §2.

---

## 2. Electrical cleanliness checks (both variants)

Board complete, unpowered, at room temperature and normal humidity, at
least an hour after the last alcohol. Ohms function of a handheld meter.
**Never an insulation tester (megger)**: its 250 V or more would destroy
the ±15 V parts.

From `bringup_checklist.md` §2 (its values; repeated here because they are
the ones that react to contamination):

| Check | Expected | A contaminated board shows |
|---|---|---|
| DAC_ARM (C48 pad 2 or R37) to DGND, meter + on DAC_ARM | ≈ 100 kΩ (R37) | Clearly less: a 10 MΩ leak lowers the reading by 1 % |
| DAC_VREF (R35 pad 1) to AGND | between about 0.3 and 1 MΩ, not a short | Under 0.3 MΩ |
| J4 (FORCE+) to AGND | open, more than 10 MΩ | A finite reading |
| J5, J6 (SENSE±) to AGND | 30-50 kΩ, creeping upward | Under 1 kΩ is the checklist's STOP |
| J4 to R30 pad 2 (FORCE_SW) | more than 10 MΩ (U12 off) | A finite reading: residue across U12's output pins |
| J7 (FORCE-) to AGND (from the JLCPCB SOP's final list) | 13-17.5 Ω (R10 + F2): confirms the J7 jack's clamped contact and F2 | Under 12 Ω: **STOP**, a short around R10 or F2. Over 17.5 Ω: a poor jack contact or a bad F2 joint |
| AGND to DGND | ≈ 0 Ω (R31) | - |

Proposed here (not in the checklist; informal):

| Check | Criterion |
|---|---|
| DAC_VREF to AGND again after breathing on the R35 / U11 area for a few seconds | No visible change, or a change that is gone within seconds. A reading that falls and recovers slowly points to hygroscopic residue |
| Each jack J4-J7: socket bore to its pad on the bottom face | Under 0.1 Ω (meter's lowest range, leads zeroed) |
| Visual, 10x: U5 area both faces, U6/U7 pins, R14 pads, R35, R37/C48 | No film, no tackiness, no white haze |

What cannot be checked before power is leakage at the gigaohm level. It
shows up as error or drift in the checklist's §6 arm thresholds, §7 current
limit (1 µA at U5's current-limit node is 4.6 mA of limit) and §8 gain and
zero (see 1.4).

If one of those is off and drifts with humidity, after bring-up (every part
fitted, jacks clamped): clean the area concerned **only by the swab method
of §W2**, whichever variant the board started as (for a larger area, the
§N3 method with the jacks removed); then bake 1 h at
**60 °C** (never 65 °C with J1 and SW1 fitted) and re-check the jack nuts
as after W4.

## 3. Ready for bring-up

All of these, before any supply is connected:

- [ ] Inspection §1 passed; anything reported to PCBWay is settled.
- [ ] Variant W: F1/F2 joints swab-cleaned, touch-up done where needed,
      baked 1 h at 60 °C.
      Variant N: jacks removed, analog section cleaned (swabs near F1, F2,
      SW1, J1, J3; flood-scrub-flush elsewhere), baked 1 h at 60 °C, jacks
      refitted and torqued.
- [ ] R10 1 mm above the board and flat; R30 3 mm above, leaning toward the
      jacks; U6, U7 marked INA128P.
- [ ] Jacks: collar on top, nut + lock nut below, no washers, 0.6 N·m max;
      nuts re-checked after the bake and the next day; each bore to its
      bottom pad under 0.1 Ω.
- [ ] R14 pads empty and clean at 10x.
- [ ] SW1 clicks; J1's openings face the board edge.
- [ ] §2 values as expected.

Then start `docs/bringup_checklist.md` at §2 "Unpowered checks" and work
through all of it; the rows above are a subset of that section, not a
replacement for it.

## 4. How this relates to the bring-up checklist

| `bringup_checklist.md` §1 | For the PCBWay order |
|---|---|
| "Order of assembly": bottom-side SMD, top side, through-hole | PCBWay: bottom side first, top last (also TI's wish for U2), then through-hole by hand |
| "Before the wash ... fit SW1, J1 and the jacks after the wash, or use a washable switch" | Kept where PCBWay can: it cleans before fitting SW1, J1, F1, F2 and the jacks (W). If it cannot, it fits everything without cleaning and you clean round those parts with the jacks removed (N); PCBWay does not ship parts loose. F1 and F2 are added to that group (Bel's solvent caution), as in the JLCPCB package |
| "Flux removal (required)" with IPA for rosin; "then bake it dry (1 h at 60-70 °C)" | W: PCBWay's alcohol clean, your touch-up and 60 °C bake. N: your alcohol clean (swabs near the non-washable parts) and 60 °C bake |
| R30 "a full 3 mm above the board, leaning away from U12"; R10 flat, symmetric leads | In PCBWay's instructions (BOM notes, notes PDF with drawings); checked in §1.1 |
| C17/C18 dried at 40 °C, not a hot bake, before reflow | In PCBWay's "sensitive parts" text; it concerns PCBWay, not the finished board |
| The list of high-impedance nodes | The inspection of §1.2, the touch-up of W2 and the checks of §2 |
| (JLCPCB package) receipt check of U6/U7's empty holes | Not possible any more: §1.4 |
