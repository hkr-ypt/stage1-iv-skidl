# Cleaning method assessment: what to order from JLCPCB

Question: for the stage1-iv board, which of JLCPCB's "Board Cleaning"
choices (dry-ice cleaning, solvent-based cleaning, "Caution for Special
Parts") should be ordered, and what must JLCPCB be told?

All sources were read on 2026-12-02 (UTC); the list with URLs and times is
in [`sources/sources.md`](sources/sources.md). Where something could not be
established it says so. Nothing was sent to JLCPCB.

## 1. Result

| Question | Answer |
|---|---|
| Is one of the two methods known to be safe and effective for this board? | **No.** JLCPCB publishes no process data for either (section 3). This is therefore a decision to settle before paying, not a fact that can be looked up |
| What to select if you order today, without an answer from JLCPCB | **Board Cleaning: No**, with the "do not clean" sentence in the Assembly remark. It is the only choice whose result is known, and it costs nothing: the clean that decides the instrument's accuracy is yours in any case (section 2) |
| What to select if JLCPCB confirms the four points of section 7 in writing | **Board Cleaning: Caution for Special Parts**, with the remark text of section 6, which restricts the cleaning to dry ice and names Y1 and Y2 |
| "Solvent-based cleaning" | **Do not select.** Unknown solvent on parts whose makers allow alcohol only; a wash without a proper rinse can leave the board electrically worse than untouched (section 4) |
| "Dry-ice cleaning" on its own | **Do not select** without the special-parts declaration: JLCPCB itself names crystal oscillators as parts that need it |
| Is "Caution for Special Parts" independent of the method? | **Almost certainly not.** The quote page builds every PCBA advanced option as one single-choice list, so a third entry in the Board Cleaning list excludes the other two (section 5). Look at the page: one list or two |
| Do C17/C18 belong in the special-parts remark? | **No** (section 6) |
| Send JLCPCB a message first? | **Yes**, the pre-order message in [`jlcpcb_support_messages.md`](jlcpcb_support_messages.md). If the answer is incomplete or does not come, order with "No" |

Why not simply the stronger-sounding option: JLCPCB describes this service
as cosmetic ("If your board includes through-hole components and has strict
appearance requirements, we recommend selecting our cleaning service").
Removing what can be seen is not the same as leaving megohm nodes clean,
and neither process comes with a cleanliness figure.

## 2. What the board needs, and who can provide it

The nodes where residue becomes measurement error
(`docs/bringup_checklist.md` §1 "Flux removal"):

| Node | Parts | Fitted by |
|---|---|---|
| U7 inputs and the Kelvin attenuator (about 8 kΩ Thevenin) | R12, R13, R32, R33, D1-D4, **U7** | JLCPCB, **U7 by you** |
| U6 and U7 gain pins, including the empty R14 pads | R11, R14 pads, **U6, U7** | **you** (R11 by JLCPCB) |
| U5 current-limit node | R7 (348 kΩ), C14, and C19/R8/R9/C16 under U5 | JLCPCB; U5 is hand-soldered by JLCPCB right next to them |
| DAC_VREF, DAC_ARM | R35 (1 MΩ), R37 (100 kΩ), C48, U11, U4, D6 | JLCPCB (reflow) |
| VREF_2V5, U3 summing nodes | U2, U3 and their networks | JLCPCB (reflow) |

Three facts follow.

1. **The most sensitive joints are made after JLCPCB has finished.** U6 and
   U7 (gain pins, inputs) and the two resistors R10 and R30 are soldered by
   you, with flux, after delivery. Whatever JLCPCB does, the board must be
   cleaned again by you, at exactly these nodes. A factory clean cannot
   replace that; it can only reduce how much residue you start with.
2. **What JLCPCB leaves behind is of two kinds.** Reflowed no-clean paste
   residue around the surface-mount parts (hard, thin, benign while
   undisturbed), and what JLCPCB calls "a small amount of transparent,
   slightly tacky flux residue" from the hand soldering of U5, J2 and J3.
   The second kind sits at U5, beside the current-limit node.
3. **The board has no part that hides its joints.** No BGA or QFN; every
   joint near a high-impedance node is a chip part, a gull-wing lead or a
   through-hole pin and can be reached with a brush. Residue under the
   bodies of U8 and U9 cannot be reached by anyone short of an immersion
   process, and lies between low-impedance pins.

## 3. What is known about JLCPCB's two processes

Published by JLCPCB (the quote page's help text, as supplied by the owner;
JLCPCB's assembly terms; its help-centre pages):

- No-clean solder paste; "SMD solder joints are not cleaned by default".
- Two options, "dry-ice cleaning and solvent-based cleaning, which can
  flexibly remove flux residues, solder balls, fingerprints, dust, and
  other contaminants"; about USD 0.16 and USD 0.25 per piece; one more day.
- "If your order contains sensitive components such as temperature sensors,
  microphones, crystal oscillators, cameras, or other sensitive devices, we
  recommend that you select 'Caution for Special Parts' and clearly
  indicate the designators or part number in the remarks."
- Terms of the assembly service: "by default we do not wash the boards
  after soldering is complete. If you have strict requirements for this
  and need us to provide board cleaning services, please contact Support
  after placing your order."
- The conformal-coating page prices "Board cleaning: $0.16/pc", the same
  figure as the dry-ice option. (Inference, not a JLCPCB statement: dry ice
  is probably its standard method.)

**Not published, anywhere that could be found:**

| | Dry-ice | Solvent |
|---|---|---|
| Medium | pellets or snow, particle size, air pressure | **which solvent** |
| Application | hand gun or machine; whole board or only the through-hole joints; one side or both | brush, spray, immersion or ultrasonic |
| Protection | any ESD measure (ionised air, grounded fixture); masking of sensitive parts | rinse with fresh solvent or none |
| Afterwards | condensation control, drying | drying method, temperature, time |
| Result | no cleanliness level (ionic contamination, surface insulation resistance), no inspection | the same |

What "Caution for Special Parts" changes in the process, and what it costs,
is not published either.

One customer's account, found only as a search-engine summary and **not
verified** (the page itself could not be opened): JLCPCB's dry-ice cleaning
after manual soldering destroyed MEMS microphones, was sometimes applied
without being ordered, and a written no-dry-ice note was once not followed
by the operator. If true, it is the kind of damage the "Caution for Special
Parts" entry exists for. It is the reason the Assembly remark says what is
and is not wanted whichever entry is selected.

## 4. The two processes against this board

### Dry-ice (CO2) blasting

| Aspect | Finding | Basis |
|---|---|---|
| How it works | Solid CO2 particles at −78.5 °C in compressed air: impact, local chilling of the residue, sublimation | cleaning-equipment makers' descriptions |
| Removes no-clean flux? | In the open, by the vendors' account, yes. It dissolves nothing, so it cannot smear residue into a film | vendor claims; no independent measurement found |
| Under low-stand-off parts | A line-of-sight jet: around leads yes, under chip parts and IC bodies at best partly. **Unproven** | reasoning |
| Leaves residue? | No liquid, no solid. The dislodged flux goes where the air carries it | vendor claim; reasoning |
| Liquid trapped in J3 or under ICs | None: the process is dry | |
| Electrostatic charge | "CO2 cleaning usually results in electrostatic discharge (ESD), a serious problem", from particles striking the board (US patent 5,651,834, which exists to mitigate it). Controlled in practice by ionised air and grounded fixtures. **JLCPCB states no measure** | patent text |
| Thermal shock, condensation | No authoritative source found. A surface chilled below the dew point collects water from room air; a careful process dries the board afterwards. **JLCPCB states nothing** | reasoning |
| Mechanical | A stream of solid particles. JLCPCB lists microphones, cameras, temperature sensors and crystal oscillators as sensitive | JLCPCB's own text |
| Crystals Y1, Y2 | Hermetic metal-can quartz crystals. Neither maker's data sheet has a cleaning rule. Huiyuan's handling note asks not to squeeze or drop the part; the general rule for quartz crystals is to avoid shock and vibration (Jauch handling notes). Keep the jet off them | data sheets, Jauch |
| Polymer tantalum C17, C18 | No restriction: solid moulded parts; the maker calls tantalum chips "compatible with most PCB board cleaning systems" | Kyocera AVX |
| Suitable for high-impedance circuits? | In principle the better of the two: dry, no film. In practice unknown without the ESD and drying answers | |

### Solvent-based cleaning

| Aspect | Finding | Basis |
|---|---|---|
| Solvent | **Not named.** | |
| Electrolytic capacitors C5-C8 | Nichicon allows isopropyl alcohol and a short list of named water-based cleaners, at most 5 minutes in total, cleaner at 60 °C or below, then hot-air drying at no more than 80 °C; "Consult Nichicon before using a cleaning method or a cleaning agent other than those recommended". Halogenated solvents that enter a capacitor corrode it from inside | Nichicon application guideline (C7). Rubycon's own text (C5, C6) could not be retrieved |
| LED1 | "Do not use unspecified chemical liquid to clean LED they could harm the package"; alcohol at room temperature, under one minute | Lite-On data sheet |
| Photorelay U12 | The data sheet has no cleaning section; Toshiba's general guidance was seen only as a search summary | not verified |
| Crystals | "Ultrasonic cleaning should be avoided due to the risk of damage to the crystal blank" | Jauch handling notes (class guidance; not Huiyuan's or Abracon's own statement) |
| Partial cleaning of no-clean residue | "With a no-clean residue, it is best to either leave the residue uncleaned or insure that the residue is removed completely." A solvent that strips part of the residue "could ... leave active material exposed. This then would reduce the SIR values"; loaded solvent redeposits as a white film unless rinsed with fresh solvent | process-expert panel (CircuitNet); opinion, not a standard |
| Trapped liquid | A low-surface-tension solvent wicks under U8/U9 and into the open shell of J3 (GCT states no sealing) and leaves the dissolved flux there when it evaporates | reasoning |
| Rinse and drying | Needed, and not described by JLCPCB | |
| Suitable for high-impedance circuits? | Only as a controlled process (known solvent, flowing rinse, bake). As an undocumented one it is the single option that can make the board worse, in places you cannot reach afterwards | |

### No factory cleaning

The board arrives as soldered: untouched no-clean residue plus tacky flux at
the U5, J2 and J3 joints. Unpowered and bagged, nothing migrates. You then
fit your own parts and clean once, properly
([`post_pcba_cleaning_sop.md`](post_pcba_cleaning_sop.md)). No ESD exposure,
no unknown chemistry, no extra day, no fee. The cost is yours: the wash has
to remove JLCPCB's hand-soldering flux at U5 as well as your own.

### Comparison

| | No factory cleaning | Dry-ice with special parts declared | Solvent |
|---|---|---|---|
| Removes the tacky flux at U5 / J2 / J3 | no (you do) | probably | probably |
| Can spread residue as a film | no | no | **yes** |
| Liquid under ICs or in J3 | no | no | **yes** |
| Undocumented ESD exposure of U2, U3, U4, U8, U11 | no | **yes** | no |
| Undocumented chemistry on C5-C8, LED1, U12 | no | no | **yes** |
| Risk to Y1, Y2 | none | low if the jet is kept off them | high if ultrasonic is used |
| Removes the need for your own clean | no | no | no |
| Outcome known in advance | yes | no | no |

## 5. Is "Caution for Special Parts" a separate option?

What could be read: the quote page's own program code (public script files,
2026-12-02). Every PCBA advanced option is drawn by one component as **one
single-choice drop-down** whose entries are that option's values; an entry
can carry a "Remark" link that opens a text box. There is no checkbox or
multi-select path. The entries themselves ("Dry-ice", "Solvent", "Special
Parts") are not in the page's files; they are delivered when the page is
used, and could not be read by script.

So: if the three choices appear in **one** Board Cleaning list, as JLCPCB's
description suggests, they exclude each other, and "Caution for Special
Parts" is a third way of ordering cleaning (method left to JLCPCB, guided by
your remark), not an add-on to dry-ice or solvent. If the page shows it as a
**separate** control, select it in addition to whatever Board Cleaning is
set to, and paste the same remark: flagging the crystals costs nothing.

## 6. The special-parts remark

Limit of the box: **500 characters** (the text area of an advanced option's
remark dialog has `maxlength:"500"` in the page code).

Text (plain ASCII, 429 characters):

```
Y1 (Huiyuan HY7680M49SSMDOB2R20) and Y2 (Abracon ABLS-8.000MHZ-B2-T) are HC-49S quartz crystals (crystal oscillator parts): no ultrasonic cleaning, and do not aim the dry-ice jet at them. Please clean with dry ice only, with ESD protection (grounded fixture, ionizer). No solvent or liquid cleaning: aluminium electrolytics C5-C8, LED1 and the open USB connector J3. If this cannot be done, do not clean the boards and e-mail me.
```

| Sentence | Basis |
|---|---|
| Y1, Y2 by designator, part number and kind | The BOM (`upload/jlcpcb_bom_with_substitutions.csv`). "Crystal oscillator" is JLCPCB's own category word; the parts are quartz crystal units in the oscillator circuits of U8 and U9 |
| No ultrasonic | General rule for quartz crystals (Jauch); neither Huiyuan nor Abracon states a cleaning rule of its own |
| Keep the dry-ice jet off them | JLCPCB names crystal oscillators as sensitive to its cleaning; Huiyuan's handling note and the general rule both ask to avoid shock |
| Dry ice only, no solvent | A choice of method that JLCPCB offers, made for the reasons of section 4; the parts named are those whose makers restrict solvents (Nichicon, Lite-On) or that are unsealed (GCT drawing: no sealing stated) |
| ESD protection | CO2 blasting charges the board; JLCPCB states no control. Asked as a request: whether JLCPCB can do it is question 3 of the pre-order message |
| "If this cannot be done, do not clean" | Makes the untouched board the fallback, which is a known state |

**C17 and C18 are not named, on purpose.** Their maker says tantalum chip
capacitors "are compatible with most PCB board cleaning systems"; the only
conditions are drying before test after an aqueous clean and under 10 W per
litre if ultrasonics were used. The 40 °C figure in the Assembly remark is
Kyocera AVX's condition for drying **unsoldered** parts before reflow ("dried
at 40 °C for 168 hours prior to use") and concerns JLCPCB's placement, not
cleaning. Once soldered the part is rated for 125 °C. Naming them here would
spend characters on a non-risk.

## 7. What JLCPCB has to confirm before "Caution for Special Parts" is chosen

1. That "Caution for Special Parts" means the board is still cleaned, with
   the parts named in the remark protected or avoided, and that the remark
   reaches the person who does the cleaning.
2. That the cleaning can be restricted to dry ice (no solvent, no
   ultrasonic bath) for this order.
3. That ESD control is used during dry-ice cleaning (ionised air or a
   grounded fixture).
4. That the boards are dry afterwards (no condensation left; how).

Also asked, for information: the price of the option, whether both sides are
cleaned, and whether a board with Board Cleaning set to "No" is really left
uncleaned after the hand soldering of U5, J2 and J3.

Decision rule: four clear "yes" answers, in writing, and you may choose
"Caution for Special Parts". Anything less: "No".

## 8. Consequences elsewhere in the package

- `order_configuration.md` §8 and §9: Board Cleaning is decision C1 with
  this rule; the Assembly remark carries one cleaning sentence that is valid
  for both outcomes.
- `post_pcba_cleaning_sop.md`: written so that it works for a board that
  arrives uncleaned; a dry-ice-cleaned board simply has less to remove.
- `reports/manufacturing_readiness.md` §C previously read the 40 °C figure
  for C17/C18 as a limit on drying the finished board. It is not: corrected
  there and in the SOP (drying temperatures are set by Y1, LED1, J3 and the
  electrolytics, not by C17/C18).
