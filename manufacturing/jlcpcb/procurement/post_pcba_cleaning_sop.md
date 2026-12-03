# Cleaning and post-assembly procedure

From the moment the boards arrive from JLCPCB to the point where
`docs/bringup_checklist.md` §2 begins. It fits together with
[`manual_installation_guide.md`](manual_installation_guide.md), which
describes the soldering; this document describes everything around it.

The reasons for the choices are in
[`cleaning_method_assessment.md`](cleaning_method_assessment.md). Maker's
statements are quoted with their source; everything else is marked as this
procedure's own practice. Sources, with URLs and access times:
[`sources/sources.md`](sources/sources.md).

## The procedure at a glance

| Step | What | Board state afterwards |
|---|---|---|
| 1 | JLCPCB: assembly; cleaning only as decided (C1) | 111 parts fitted |
| 2 | You: inspection on receipt, no power | accepted, or reported to JLCPCB |
| A | You: solder U6, U7, R10, R30 and the wire stubs (installation guide, stage A) | 115 parts |
| 3 | You: **wash** the analog section with isopropyl alcohol | wet |
| 4 | You: **dry**, 60-70 °C for 1 h | clean and dry |
| B | You: solder F1, F2, SW1, J1 (installation guide, stage B) | 119 parts |
| 6 | You: **local cleaning** of those twelve joints | |
| C | You: clamp the jacks J4-J7 | 123 parts, complete |
| 7 | You: electrical cleanliness checks, board unpowered | |
| 8 | Ready for `bringup_checklist.md` §2 | |

Parts that must **not** be on the board during the wash of step 3:

| Part | Why | Source |
|---|---|---|
| SW1 | "Standard Switches are not sealed, and cannot be washed" | Omron A205-E1-04; `bringup_checklist.md` §1 "Before the wash" |
| J1 | open clamp cavities and screw wells trap liquid | `bringup_checklist.md` §1 (Phoenix states nothing on washing) |
| J4-J7 | the same; and their pads must be clean and dry when clamped | `bringup_checklist.md` §1 |
| **F1, F2** (added here) | "Avoid contact of PTC device with chemical solvent. Prolonged contact may adversely impact the PTC performance." | Bel 0ZRM data sheet, note 3 |

No other hand-fitted part has to wait. U6 and U7 are moulded DIP parts
(the INA128 data sheet says nothing on cleaning; TI's OPA2277 data sheet
recommends cleaning precision boards after assembly and baking after any
aqueous clean). R30's maker warns that its red lacquer "is not resistant to
aggressive fluxes and cleaning solvents", but states that the encapsulant
"is resistant to cleaning solvent specified in IEC 60068-2-45" and tests it
with "Isopropyl alcohol ... +23 °C; toothbrush method" (Vishay doc. 28729):
room-temperature isopropyl alcohol, and nothing else, on R30. R10's data
sheet says nothing about cleaning (silicone-coated body; treated like R30:
alcohol, briefly). Of the
parts JLCPCB fits, **J3 must be kept dry** (open shell, no sealing stated by
GCT) and the wash must respect the makers' rules for C5-C8 and LED1 (step 3).

---

## Step 1. What JLCPCB does

Decision C1 of `order_configuration.md`:

- **Board Cleaning: No** (the default recommendation). JLCPCB does not clean.
  The Assembly remark says so. The boards arrive with untouched no-clean
  residue and tacky flux at the hand-soldered joints of U5, J2 and J3.
- **Board Cleaning: Caution for Special Parts**, only if JLCPCB has
  confirmed the four points in writing. Then JLCPCB cleans with dry ice (a
  dry, non-liquid process: no rinse and no solvent), keeping the jet off the
  crystals Y1 and Y2, with ESD protection, and delivers the boards dry.

In both cases: no ultrasonic cleaning (Y1, Y2), no solvent or liquid wash
(C5-C8, LED1, J3), no conformal coating. C17 and C18 need no protection
during cleaning; what they need from JLCPCB is reflow soldering only and no
hot pre-bake before reflow, which the Assembly remark states.

Still to be confirmed with JLCPCB: everything in the pre-order message of
[`jlcpcb_support_messages.md`](jlcpcb_support_messages.md). Nothing in the
steps below depends on the answers: the procedure assumes the worse case, a
board that was not cleaned at all.

## Step 2. Inspection on receipt

Do not power the board. ESD-safe bench, gloves or clean hands on the edges
only, 5x to 10x magnification, light from the side. Both faces.

| Look for | Where | Finding and action |
|---|---|---|
| Tacky, clear or amber flux | joints of U5 (and C19, R8, R9, C16 between and under its pins, bottom side), J2, J3 | **Expected** if Board Cleaning was "No". Not a defect. Removed in step 3 (U5 area) and by swab (J2, J3) |
| Thin amber or glassy residue around surface-mount joints | everywhere | Normal no-clean residue. Cosmetic on the digital side. In the analog section it is removed in step 3 |
| **White or grey film**, drying rings, a solvent smell | anywhere, also beside and under U8, U9, inside J3 | Somebody washed the board with a solvent and did not rinse. **Needs cleaning**: do step 3 twice. Film inside J3 or under ICs that will not come off: report to JLCPCB |
| Solder balls, splashes | between fine-pitch pins (U9, U8, U2, U4), at R18 (bottom, under U8: the +15 V track runs between its pads), around U5 | **Remove** each one (wooden pick, then brush). A ball that shorts pins or R18's pads: stop and report |
| Dust, fibres, particles | analog section, R14 pads | Brush off dry with an ESD-safe brush; they go in step 3 anyway |
| Liquid, moisture, frost marks | under tall parts, in J3, in the open holes | Should not be there. Bake as step 4 before anything else |
| Crystals Y1, Y2 | can and both leads | Dents, a tilted can, a cracked joint or lifted pad: report to JLCPCB. Remember 3.8 of `reports/unresolved_issues.md`: their pads are short, so look at the toe fillets |
| Damage from cleaning | markings wiped off, a lifted or tilted part, a cracked LED1 lens, a split sleeve on C5-C8, a bent U5 | Photograph and report to JLCPCB before doing anything else |
| J3 | inside the shell, and the 20 joints on the bottom | Shell clean and dry; joints may carry tacky flux (swab, step 3). Nothing liquid may be put into J3 |
| The holes you will use, and the R14 pads | U6, U7, R10, R30, F1, F2, SW1, J1, J4-J7; R14 on the bottom | Open, free of solder and paste. The jack pads bright and unscratched |
| **Leakage at the gain positions, measured now** (the only time it can be: once U6 and U7 are fitted, their internal resistor network is in parallel) | meter on U7's empty holes 1 and 8 (the R14 nets), and on U6's holes 1 and 8 | U7: over-range on the highest ohms range, both polarities. U6: 35.7 kΩ (R11). A finite U7 reading is a bridge or residue at the R14 pads: clean it before step A |
| The usual assembly checks | polarity of C1, C2, C5-C8, C17, C18, C29, D1-D4, D7, D8, D9, LED1; pin 1 of the ICs; U5 seated | `order_configuration.md` §12 lists them |

Needs additional cleaning: anything tacky or white in the analog section or
at U5; any solder ball; any film after a solvent. Cosmetic only: amber
no-clean residue on the digital side (U9, U10, U1, the area right of
x = 138 mm in the figure below), provided it is hard and not bridging pins.

## Step A. Solder the parts that can be washed

`manual_installation_guide.md` §3: U6, U7, R10, R30, and the bring-up wire
stubs (TP1-TP8, R38 pad 1, C48 pad 2). Rosin (ROL0) flux only.

## Step 3. The wash

Purpose: remove your own flux at U6, U7, R10, R30 and the stubs, JLCPCB's
hand-soldering flux at U5, and the no-clean residue around the
high-impedance nodes, **completely**. A partial clean is worse than none:
"With a no-clean residue, it is best to either leave the residue uncleaned
or insure that the residue is removed completely"; loaded alcohol that dries
on the board leaves a white film of flux and absorbed moisture
(process-expert panel, see sources). The same panel doubts that alcohol
alone can do it: "IPA is not capable of removing 'no-clean' flux residues
properly. Using IPA will result in leaving either partially cleaned (white
powder) or untouched flux residues"; "A simple wipe or 'squirt' of IPA is
unlikely to remove no-clean residues". It is used anyway because it is the
only cleaner that every relevant maker allows (Nichicon for C7, Lite-On for
LED1, Vishay's test for R30); dedicated no-clean flux removers of unstated
composition are excluded by those same makers' rules. The panel's own
mitigations are built into the method below: high-purity alcohol, flood,
scrub, and flush with fresh alcohol before anything dries, never re-using
the run-off, two passes. **Residual risk:** some no-clean residue may stay,
especially under IC bodies; the electrical checks of step 7 and the
measurement checks of the bring-up checklist are what reveal whether it
matters. No ionic-contamination test is available here.

### Materials

| Item | Requirement | Why |
|---|---|---|
| Isopropyl alcohol | **99 % or better, fresh, from a clean wash bottle** (laboratory or electronics grade). Not 70 % rubbing alcohol | 70 % is about 30 % water. Isopropyl alcohol is the one cleaner that Nichicon (C7: isopropyl alcohol or a few named water-based cleaners; its rule is applied to C5, C6 and C8, whose makers' texts could not be obtained), Lite-On (LED1: ethyl or isopropyl alcohol) and Vishay (R30: the solvent it tests) all accept |
| Not to be used | Any solvent other than isopropyl alcohol (acetone, flux removers of unstated composition, chlorinated or brominated solvents); water; water-based cleaners; ultrasonic baths; compressed air from an oiled compressor | Halogens corrode aluminium electrolytics from inside (Nichicon); "Ultrasonic cleaning should be avoided due to the risk of damage to the crystal blank" (Jauch, general rule for quartz crystals); water has to be baked out of every package |
| Brush | Soft, short-bristled, natural hair or ESD-dissipative | Ordinary nylon charges up |
| Wipes, swabs | Lint-free | |
| Tray, gloves, ventilation | Alcohol is flammable: no ignition source, no hot iron on the bench | |

### Where

![Wash zones](images/wash_zones.png)

- **Flood-and-flush zone**: the analog section, from the jack edge to about
  x = 138 mm, both faces. It contains every high-impedance node, Y1 and Y2
  (hermetic; alcohol does them no harm) and one electrolytic, C7.
- **Keep dry**: the strip from x = 152 mm to the J3 edge (J3, J2, LED1, C5,
  C6, and the open holes of SW1 and J1). Its only residue that matters is
  the tacky flux on the J2 and J3 joints on the bottom: take that off with
  a swab that is damp, not wet.

Priority areas inside the zone, **both faces**:

| Area | Parts |
|---|---|
| U5 and its current-limit node | U5's seven joints; R7, C14 (top); C19, R8, R9, C16 (bottom, between and under U5's pins) |
| U6 | its eight joints; R11 (bottom) |
| U7 and the Kelvin attenuator | its eight joints; the **empty R14 pads** and R13 (bottom); R12, R32, R33, D1-D4 (top) |
| DAC_VREF, DAC_ARM | R35, U11, U4; R37, C48 and its stub, D6 |
| Reference and summing nodes | U2, U3 and the chip parts around them |
| R10, R30 | their four joints |

### How

1. Hold the board over the tray tilted about 45°, **J3 edge up, jack edge
   down**, so that everything runs away from J3 and off the jack edge.
2. Work one area at a time, top to bottom of the tilted board. Flood the
   area with alcohol, scrub gently for 10-20 s, and **immediately flush it
   with fresh alcohol from the bottle** so that what was dissolved runs off
   the lower edge. Never let a scrubbed area dry before it is flushed.
   Never re-use what has run off.
3. Turn the board over (still J3 up) and do the bottom face the same way.
4. Second pass over the whole zone with fresh alcohol, both faces, ending
   with a final flush from the top of the zone downward. The last liquid to
   cross the high-impedance nodes must be clean.
5. Time limits from the makers: the whole wash **under five minutes**
   (Nichicon: "Total cleaning time shall be no greater than 5 minutes");
   LED1 is outside the zone and should not get wet at all (Lite-On allows
   alcohol "for less one minute").
6. J2 and J3 joints, bottom face: damp swab, then a fresh damp swab. No
   liquid toward the J3 shell.
7. Let the board drain on edge, jack edge down, on a lint-free wipe. Blow
   off gently with clean dry air if you have it. Go straight to step 4:
   evaporating alcohol chills the board and pulls moisture out of the room
   air.

A deionised-water rinse is **not** part of the procedure. With only chip,
gull-wing and through-hole parts in the zone, a generous alcohol flush
removes what the scrub dissolved, and water brings the moisture problem TI
describes ("moisture ingress into the plastic package"). Use water only if a
white film is still there after two full passes; then follow it with an
alcohol flush and extend step 4 to 2 h.

If the board arrived dry-ice-cleaned (C1 = Caution for Special Parts), the
wash is the same; there is simply less to remove.

## Step 4. Drying

**65 °C (anywhere from 60 to 70 °C, never above 70 °C), for 60 minutes**,
in an oven or a warm-air cabinet, with a thermometer beside the board (small
ovens overshoot). Let it cool in the room before touching it. This is the
checklist's own instruction ("bake it dry, for example 1 h at 60-70 °C").

Why this is safe now, with the parts on the board at this point:

| Part on the board | Lowest limit that applies to an unpowered bake | Source |
|---|---|---|
| C5-C8 (aluminium electrolytic) | **80 °C**: after cleaning, drying air "should not exceed softening temperature (80°C) of the sleeve" | Nichicon application guideline (taken as the rule for all four) |
| Y1 (Huiyuan) | **85 °C** storage | data sheet |
| LED1 (Lite-On) | **85 °C** storage | data sheet |
| J3 (GCT) | **85 °C** operating; no storage figure | drawing |
| Y2 (Abracon), U12, C17/C18, C1/C2/C29, U6, U7, the other ICs | 125 °C or more | data sheets |
| R30, R10 | 155 °C, 250 °C | Vishay |

65 °C is 15 K under the lowest of them. TI's suggestion for precision parts
after an aqueous clean, "85°C for 30 minutes" (OPA2277 data sheet), sits
exactly on the limit of Y1 and LED1 and above that of the electrolytics, so
it is not used; the lower temperature for longer does the same job after an
alcohol wash (the time is this procedure's judgment, not a maker's figure).

**C17 and C18 do not limit this bake.** Three different things carry a
temperature for them and they must not be mixed up:

| Situation | Rule | Applies to |
|---|---|---|
| Unsoldered parts, before reflow | MSL 3: "processed within 168 hours after opening, or dried at 40 °C for 168 hours prior to use" (Kyocera AVX polymer guidelines). The design's checklist asks for that instead of a hot bake ("not a hot bake"); Kyocera AVX itself gives the 40 °C condition and refers to the bag label, without forbidding other bakes | **JLCPCB**, at placement. This is the "no pre-bake above 40 C" of the Assembly remark, together with JLCPCB's option "Bake Components: No" |
| Soldering | Reflow, peak 260 °C or less; "hand soldering is not recommended" | JLCPCB; and you, if you ever rework them (hot air, not an iron) |
| Soldered part on the finished board | Operating temperature 125 °C; storage-life test at 125 °C for 2000 h | **This bake**: 65 °C is far inside it |

One caution from the same maker's physics: after a wash the capacitors have
taken up some moisture again. Do not hot-air rework anything next to C17 or
C18 on a board that has been washed and not yet baked.

After step 6 (the finished board) no bake is needed, because nothing was
made wet: air-drying for 30 minutes is the whole of it. If you want to warm
the board all the same, **60 °C at most, for 30 minutes**: J1 is specified
for storage only up to 70 °C (Phoenix Contact) and SW1 for operation up to
70 °C (Omron gives no storage figure); F1 and F2 are specified to 85 °C.

## Step B. Solder the parts that cannot be washed

`manual_installation_guide.md` §4: F1, F2, SW1, J1, on the clean dry board.
As little flux as will make the joint, all of it on the bottom face.

## Step 6. Local cleaning after stage B

The whole-board wash is no longer possible, and is not needed: the twelve
new joints are on low-impedance nets (supply inputs, reset, the force path),
and they are all on the bottom face while the part bodies are on the top.

| Joints | Position (bottom face) | Nearest sensitive node |
|---|---|---|
| F2 (2) | x 85.5-90.6, y 44.9-46.1 | TP3 and U6 pin 3 (ISENSE_HI, 10 Ω to ground: not sensitive); U6's gain pin 1 is about 8 mm away |
| F1 (2) | x 85.5-90.6, y 90.8-92.0 | TP5 (SENSE+) 4.6 mm, D2 about 9 mm |
| SW1 (4) | x 160-166.5, y 69-73.5 | none (digital) |
| J1 (4) | x 153.6-168.9, y 43.3 | none (supply input) |

Method, per joint, with the board **held on edge** (the joint being cleaned
lowest) or **bottom face down with the part bodies uppermost**, swabbing the
joints from below, so that any excess runs off the bottom face, away from
the holes and the part bodies. Never lay the board on its top face: it would
rest on U5 (the tallest part), J1, F1, F2, C5 and C6, and swab pressure
would load their leads.

1. Moisten a lint-free swab with alcohol and press it almost dry on a wipe.
2. Wipe the joint and the land around it; turn the swab; wipe again.
3. Repeat with a fresh damp swab until the swab comes away clean, then once
   more with a fresh one. This last pass is the "rinse".
4. Never flood. No alcohol may reach the top face through the holes: SW1
   ("the cleaning agent may be absorbed into the Switch"), J1's cavities,
   the bodies of F1 and F2.
5. At F1 and F2, work away from TP5 and from U6 so that nothing is pushed
   toward them; finish with one clean damp swab over TP5's and TP3's
   surroundings.
6. Let it air-dry for 30 minutes. No bake is needed (see step 4).

Then fit the jacks (installation guide §5). They are clamped dry onto pads
that were washed in step 3 and have not been touched with flux since. If a
jack pad was fingered, wipe it with a damp swab and let it dry first.

## Step 7. Electrical cleanliness checks

Board complete, unpowered, at room temperature and normal humidity, at
least an hour after the last alcohol. (The gain positions of U6 and U7
cannot be checked with a meter any more once the parts are in; their
leakage check was made on receipt, step 2, and their gains are measured
with power in checklist §8.) Use the ohms function of a handheld
meter. **Never use an insulation tester (megger)**: its 250 V or more would
destroy the ±15 V parts.

### Checks that are already in the bring-up checklist

These are the checklist's own values (§2); they are repeated here because
they are the ones that react to contamination. Polarity of the meter as the
checklist states.

| Check | Expected (checklist) | What a contaminated board shows |
|---|---|---|
| DAC_ARM (C48 pad 2 or R37) to DGND, meter + on DAC_ARM | ≈ 100 kΩ (R37) | Clearly less. A leak of 10 MΩ lowers the reading by 1 % |
| DAC_VREF (R35 pad 1) to AGND | between about 0.3 and 1 MΩ, not a short | Under 0.3 MΩ |
| J4 (FORCE+) to AGND | open, more than 10 MΩ | A finite reading |
| J5, J6 (SENSE±) to AGND | 30-50 kΩ, creeping upward | Under 1 kΩ is the checklist's STOP |
| J4 to R30 pad 2 (FORCE_SW) | more than 10 MΩ (U12 off) | A finite reading: residue across U12's output pins 4 and 6 |
| AGND to DGND | ≈ 0 Ω (R31) | - |

### Additional checks proposed here

These are **not** in the checklist. Each limit is derived below; none is a
manufacturer's figure.

| Check | Proposed criterion | Derivation |
|---|---|---|
| DAC_VREF to AGND again after breathing on the R35 / U11 area for a few seconds | no visible change, or a change that is gone within seconds | Qualitative: hygroscopic residue takes up the moisture and conducts. A reading that falls and recovers only slowly points to residue. Informal, not a pass limit |
| Visual, 10x, side light: U5 area both faces, U6/U7 pins, R14 pads, R35, R37/C48 | no film, no tackiness, no white haze | The U5 current-limit node (R7 = 348 kΩ) has no unpowered resistance check that isolates it; the checklist measures the limit itself in §7, where 1 µA of leakage is a 4.6 mA error |

What cannot be verified before power: leakage at the gigaohm level. It shows
up only as error or drift in the checklist's measurement checks (§6 arm
thresholds, §7 current limit, §8 gain, zero and thermal EMF). If one of
those is off and drifts with humidity, come back to step 3.

## Step 8. Ready for bring-up

All of these, before any supply is connected:

- [ ] Step 2 inspection passed; nothing reported to JLCPCB is still open.
- [ ] Stage A parts fitted; board washed (two passes) and baked 60 min at
      60-70 °C.
- [ ] Stage B parts fitted; their joints swab-cleaned; SW1 clicks; J1's
      openings face the board edge.
- [ ] Jacks clamped, 0.6 N·m, no metal on the solder mask.
- [ ] On receipt: U7 holes 1 to 8 over-range, U6 holes 1 to 8 = 35.7 kΩ;
      R14 pads still empty and clean.
- [ ] DAC_ARM to DGND ≈ 100 kΩ; DAC_VREF to AGND 0.3-1 MΩ.
- [ ] J4 to AGND open; J7 to AGND 13-17.5 Ω; J5, J6 to AGND 30-50 kΩ.
- [ ] No film, haze or tackiness anywhere in the analog section at 10x.

Then start `docs/bringup_checklist.md` at §2 "Unpowered checks" and work
through all of it; the rows above are a subset of that section, not a
replacement for it.

---

## How this relates to the bring-up checklist

| `bringup_checklist.md` §1 | This procedure |
|---|---|
| "Before the wash ... fit SW1, J1 and the jacks after the wash, or use a washable switch" | Kept. F1 and F2 are added to that group (Bel's solvent caution) |
| "J1, J3 and the jacks trap liquid" | J3 is fitted by JLCPCB, so it cannot wait: it is kept dry instead (wash zones) |
| "Flux removal (required). Wash the board with a cleaner suited to the flux used (IPA for rosin ...)" | Kept: rosin ROL0 flux and isopropyl alcohol. Made specific: grade, zones, flood-scrub-flush, two passes, five-minute limit |
| "then bake it dry (for example 1 h at 60-70 °C)" | Kept: 65 °C, 60 min, with the component limits that justify it |
| The list of high-impedance nodes | The priority areas of step 3 and the checks of step 7 are those nodes |
| "Order of assembly": bottom-side SMD, top side, through-hole | Done by JLCPCB; your order is stage A, wash, stage B, jacks |
| C17/C18: "dried at 40 °C for 168 hours first (not a hot bake)" | A rule for unsoldered parts before reflow: JLCPCB's concern. Explained in step 4 so that it is not mistaken for a limit on the finished board |

Not covered by the checklist and added here: the inspection on receipt
(step 2), what to do after the parts that cannot be washed are on (step 6),
the drying limits part by part (step 4), and the proposed checks of step 7.
Nothing in this procedure contradicts the checklist; where it goes further
it says why.
