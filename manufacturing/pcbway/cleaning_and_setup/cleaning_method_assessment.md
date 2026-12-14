# Cleaning method assessment: what to ask of PCBWay

Question: for the stage1-iv board assembled by PCBWay with all 123 parts,
how should flux be removed, by whom, and in what order relative to the
parts that must not be washed?

PCBWay pages were read on 2026-12-11 (`../sources.md`); makers' statements
come from the JLCPCB package's sources (`../../jlcpcb/procurement/sources/sources.md`).
Nothing was sent to PCBWay.

## 1. Result

| Question | Answer |
|---|---|
| What to ask PCBWay | Clean the board **by alcohol brushing with isopropyl alcohol only, no ultrasonic, no water wash**, after the through-hole group U5, J2, J3, U6, U7, R10, R30, and dry at 60-70 °C; **then** hand-solder F1, F2, SW1, J1 without washing, and fit the jacks last (variant W) |
| If PCBWay cannot | Fit **all** parts and **do not clean or wash at all** (variant N); you then clean the analog section yourself, with the jacks removed and only swabs near F1, F2, SW1, J1 and J3. (The first fallback, shipping those eight parts loose, is not available: PCBWay's sales reply of 2026-12-14 says it does not ship parts loose and buys only the parts it assembles.) |
| Why not PCBWay's standard washing | Its method for this order is not known in advance; PCBWay names **ultrasonic cleaning** as one of its two main methods, and its ultrasonic procedure includes a deionised-water rinse. Ultrasonic is ruled out by the crystals. Plain water is ruled out by the open parts (J1, J3, SW1), which would hold it; the electrolytics' maker (Nichicon) allows only isopropyl alcohol or a few named water-based cleaners, and Lite-On (LED1) names alcohol only |
| Why not clean after everything is fitted | SW1 cannot be washed (Omron), F1/F2 must avoid solvents (Bel), J1's cavities and the jack nuts trap liquid |
| Is the owner's own cleaning still needed | **Not as a whole-board wash in variant W**: an inspection, a swab of the F1/F2 joints, a local touch-up where residue is found, and a 60 °C bake. In variant N: yes, the JLCPCB package's alcohol method on the analog section, adapted to the parts that are now on the board (`receipt_cleaning_and_setup.md` Part N) |
| Is there a measurement that proves cleanliness | No. PCBWay offers no ionic-contamination test for assembled boards [not found]; the unpowered checks and the bring-up measurements are the evidence |

## 2. What the board needs

The nodes where residue becomes measurement error (`docs/bringup_checklist.md`
§1 "Flux removal"), and who solders next to them in this order:

| Node | Parts | Soldered by |
|---|---|---|
| U7 inputs and the Kelvin attenuator (about 8 kΩ Thevenin) | R12, R13, R32, R33, D1-D4, U7 | PCBWay: reflow; U7 by hand |
| U6 and U7 gain pins, including the empty R14 pads | R11, R14 pads, U6, U7 | PCBWay: U6, U7 by hand |
| U5 current-limit node (R7 348 kΩ: 1 µA is 4.6 mA of limit) | R7, C14; C19, R8, R9, C16 under U5 | PCBWay: reflow; U5 by hand |
| DAC_VREF (R35 1 MΩ), DAC_ARM (R37 100 kΩ, C48) | R35, R37, C48, U11, U4, D6 | PCBWay: reflow |
| VREF_2V5, U3 summing nodes | U2, U3 and their networks | PCBWay: reflow |

What changes against the JLCPCB order: the most sensitive joints (U6, U7,
R10, R30) are now made by PCBWay, with PCBWay's flux, before delivery. A
factory clean is therefore no longer a nicety: in variant W it is the clean
that matters, and the owner can only inspect and touch up.

## 3. What is known about PCBWay's process

| Item | Finding | Source |
|---|---|---|
| Solder paste | PCBWay publishes, as its assembly materials, Senju M705 (lead-free) and ALPHA OM-340 SAC305, which its maker calls "a lead-free, no-clean solder paste" whose "residue is designed to remain on the board". Which is used by default is not stated | PCBWay quality page; MacDermid Alpha data sheet |
| Flux for soldering | "Currently, our factory primarily uses rosin-based flux in the soldering process"; rosin flux "requires cleaning with solvents (such as isopropyl alcohol)" | PCBWay blog, 2024 |
| Through-hole method | "For prototypes or assembly with few components totally, we usually solder manually"; special requests go in the order notes | PCBWay help centre |
| Washing step | "12. Washing and Drying" is a step of the published assembly process; no method named there | PCBWay assembly process page |
| Cleaning methods | "The main cleaning methods include ultrasonic cleaning and alcohol brushing." The ultrasonic procedure described ends with a multi-stage deionised-water rinse, compressed air and a hot-air dryer (no temperatures) | PCBWay blog, 2024 |
| Customer restrictions | PCBWay's own list of special BOM requirements includes "PCB can't be washed by ultrasonic due to some sensitive components", "Components should be purchased but no need to be soldered to PCB", and "Leave some gap between components and PCB surface". The quote page's sensitive-parts box gives "it is forbidden to use plate washer water" as an example line | PCBWay help centre; quote page |
| Hand-soldering after washing | Not described as a service [not found]; it has to be requested and confirmed (message 1, question 3) | |
| Ionic contamination test for assembled boards | Not found; an "Ion Pollution Tester" is listed only for bare PCBs | PCBWay pages |
| Sample photos | Through-hole parts are placed but not soldered when the photos are taken, so mistakes can be corrected | PCBWay help centre |

So the request in the order texts, alcohol brushing and no ultrasonic, is
one of PCBWay's own two methods, restricted in a way PCBWay itself lists as
a normal customer requirement. The part that is not a published service is
the sequence (clean, then hand-solder four parts); if it cannot, the texts
ask it to fit all parts and not clean at all (variant N). The published
alternative "purchased but no need to be soldered" (parts shipped loose)
is no longer available: PCBWay's sales reply of 2026-12-14 says it does
not ship parts loose.

## 4. The parts against cleaning

Makers' statements, as gathered for the JLCPCB package (`../../jlcpcb/procurement/cleaning_method_assessment.md`
§4 has the full table with sources), plus the parts PCBWay now fits:

| Part | Cleaning | Consequence for PCBWay |
|---|---|---|
| Y1, Y2 (HC-49S crystals) | General rule for quartz crystals: no ultrasonic ("risk of damage to the crystal blank") | No ultrasonic anywhere in the process |
| C5-C8 (aluminium electrolytics) | Nichicon (C7, applied to all four): isopropyl alcohol or a few named water-based cleaners, 5 minutes in total, 60 °C max; drying air not above 80 °C; halogens corrode from inside | Alcohol only; dry at 80 °C or less |
| LED1 (Lite-On) | "Do not use unspecified chemical liquid"; ethyl or isopropyl alcohol, room temperature, under one minute | Alcohol only, brief |
| R30 (Vishay PR02) | Lacquer "not resistant to aggressive fluxes and cleaning solvents"; tested with isopropyl alcohol | Alcohol only |
| R10 (Vishay RS02B) | Nothing stated | Alcohol, as R30 |
| U6, U7 (TI INA128P) | Nothing stated; CDM rating 50 V | ESD care while brushing (brushing charges) |
| U3 (TI OPA2277) | TI recommends cleaning after assembly and a bake after any aqueous clean | Clean; no water, so no aqueous bake needed at PCBWay; owner bakes at 60 °C |
| C17, C18 (Kyocera AVX TCJ) | "compatible with most PCB board cleaning systems"; MSL 3, dry unsoldered parts at 40 °C only | No restriction on cleaning; the 40 °C rule is about the loose parts before reflow |
| J3 (GCT USB4085) | Nothing stated; open shell | Keep liquid out; dry fully |
| **SW1** (Omron B3F-1000) | "Standard Switches are not sealed, and cannot be washed" | Soldered **after** cleaning |
| **J1** (Phoenix 1715747) | Nothing stated; open clamp cavities and screw wells trap liquid | Soldered after cleaning |
| **F1, F2** (Bel 0ZRM) | "Avoid contact of PTC device with chemical solvent. Prolonged contact may adversely impact the PTC performance." | Soldered after cleaning |
| **J4-J7** (Hirschmann BU 10) | Mechanical; their contact is the clamped collar and nut on gold rings | Fitted last, rings clean and dry |

## 5. The options

| Option | For | Against | Verdict |
|---|---|---|---|
| A. PCBWay's standard washing, after everything is fitted | No special request | Method unknown and possibly ultrasonic with a water rinse; SW1, F1, F2, J1, jacks washed | **Rejected** |
| **N. No cleaning by PCBWay, everything fitted** (was option B) | Simple for PCBWay; nothing is washed by an unknown method; the jacks can be taken off again | Rosin residue at U6, U7, U5 stays until the owner cleans; the owner can no longer flood the area round F1 and F2 (swabs only there) and must keep the run-off away from SW1, J1 and J3 | **Fallback, written into the order text** (it replaced L once PCBWay said it does not ship parts loose) |
| **W. Alcohol brushing, no ultrasonic, after the first through-hole group; then F1, F2, SW1, J1 by hand; jacks last** | The clean happens where the flux is made, before the parts that cannot be washed; it is one of PCBWay's own methods | Needs PCBWay to agree to the sequence; brushing quality is PCBWay's | **Requested** |
| L. As W but without the clean and without the last eight parts, which come loose | Leads to the state the JLCPCB procedure was written for | PCBWay does not ship parts loose (sales reply, 2026-12-14) | **Not available** |
| D. As L, but the eight parts are left out of PCBWay's order (DNP) and bought by the owner | Allows the JLCPCB package's full wash | PCBWay then does not buy them; F1/F2 were found only in boxes of 3000 at distributors, while PCBWay quoted them; eight more parts for the owner to buy and fit | Not proposed (keep in reserve if PCBWay cannot even leave the board uncleaned) |
| Sealed switch instead of SW1 (Omron B3W-1000) | Would remove SW1 from the problem | Not one of the approved parts; does not solve F1, F2, J1 or the jacks, so the sequence is needed anyway | Not proposed |

## 6. Residual risks

- PCBWay's brushing may not remove all no-clean residue under IC bodies.
  An expert panel quoted in the JLCPCB assessment warns that a partial
  clean of no-clean residue can leave a white film; the order text asks for
  a final flush with clean alcohol, and the receipt inspection looks for
  white film. What remains is found, if at all, by the bring-up
  measurements (§1.4 and §2 of `receipt_cleaning_and_setup.md`).
- Brushing charges the board; the INA128P's CDM rating is only 50 V. PCBWay
  is told the parts are ESD sensitive; nothing more can be verified.
- In variant N, U6's gain pin 1, TP5 (SENSE+), D2, D9 and R10 pad 1 lie
  within the swab-only zone round F1 and F2, so their flux is removed by
  swabbing alone, without a flood and flush. What remains shows only in
  the §1.4 humidity check of the gain and in the bring-up measurements.
- In both variants the owner cannot measure the U6/U7 gain-pin leakage on
  receipt any more (`receipt_cleaning_and_setup.md` §1.4).
