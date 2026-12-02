# Manual installation guide: the twelve hand-fitted positions

For the stage1-iv board as delivered by JLCPCB (111 parts fitted, file
`upload/jlcpcb_bom_with_substitutions.csv`). This guide fits the remaining
twelve positions per board:

| Stage | Parts | Joints | When |
|---|---|---|---|
| A | U6, U7 (INA128P), R10, R30, and the bring-up wire stubs | 20 + 10 | before the board wash |
| | **wash and dry**, [`post_pcba_cleaning_sop.md`](post_pcba_cleaning_sop.md) steps 3 and 4 | | |
| B | F1, F2 (PTC), SW1, J1 | 12 | after the wash; cleaned locally |
| C | J4-J7 (4 mm sockets) | none (clamped) | last |

The order follows `docs/bringup_checklist.md` §1 ("Before the wash": SW1, J1
and the jacks go on after the wash). One thing is added to it: **F1 and F2
also go on after the wash**, because their maker says "Avoid contact of PTC
device with chemical solvent. Prolonged contact may adversely impact the PTC
performance" (Bel 0ZRM data sheet, cautionary note 3). This is stricter than
the checklist, not in conflict with it.

Where a number below is a manufacturer's limit, the manufacturer is named.
Everything else (iron temperature, dwell, solder alloy) is ordinary bench
practice and is marked *practice*. Positions are in KiCad board coordinates
(mm, y downward), as printed on the figures. All figures show the board
**from the top (component side)**; bottom-side parts in the two "bottom"
figures are drawn as seen through the board.

![All twelve positions](images/overview_top.png)

Orientation of the board in every figure: the four jack holes are on the
left edge, J1 in the top right corner, the USB-C connector J3 at the right
edge, R10 along the top edge.

---

## 1. Tools and materials

| Item | Recommendation (*practice* unless a maker is named) |
|---|---|
| Soldering iron | Temperature-controlled, 60 W or more. A 1.6-2.4 mm chisel tip for ordinary pads; a 3.2 mm chisel tip for the five pins that sit in the solid ground pours (below) |
| Tip temperature | 330-350 °C for lead-free solder, 310-330 °C for tin-lead. **Never above 350 °C for SW1** (Omron: "350°C max. at the tip of the soldering iron") |
| Solder wire | 0.5-0.8 mm, **rosin core, J-STD-004 type ROL0** (formerly "RMA"). Alloy Sn96.5/Ag3/Cu0.5 (SAC305), which matches JLCPCB's lead-free joints; Sn63/Pb37 is technically fine for these fresh through-hole joints if you do not need the board lead-free |
| Extra flux | A rosin ROL0 flux pen or gel, used sparingly and only on the pour pins. No water-soluble (organic-acid) flux: the board cannot be water-washed. No "no-clean" liquid flux of unknown chemistry near U6/U7: its residue is made to stay and smears into a film under IPA |
| Why rosin ROL0 | Its residue is non-corrosive and dissolves in isopropyl alcohol, the cleaner `docs/bringup_checklist.md` prescribes "for rosin"; R30's lacquer "is not resistant to aggressive fluxes and cleaning solvents" (Vishay doc. 28729) |
| ESD | Grounded mat and wrist strap. INA128P: charged-device model rating only ±50 V (TI SBOS051G §6.2), below the 250 V that a standard process is assumed to handle |
| Forming | Round-nose pliers, flat-nose pliers, flush cutters, a caliper, a 1 mm and a 3 mm spacer (card or a drill shank) |
| Jacks | Two thin 8 mm open-end spanners, or one spanner and an 8 mm hollow-shaft nut driver; a torque screwdriver or small torque wrench reading 0.6 N·m if you have one |
| J1 | Slotted screwdriver, about 3 mm blade; 0.5-0.6 N·m (Phoenix Contact) |
| Meter | Ohms and diode test; a four-wire ohms function or a relative/zero function for the low-ohm checks |
| Cleaning | See the SOP: 99 % isopropyl alcohol, lint-free swabs, a soft ESD-safe brush |

**Pins in solid ground copper** (no thermal relief; `bringup_checklist.md`
§1 "Ground pins in the pours"): U6 pin 2, R10 pad 2, J1 pin 4, and the two
DGND pins of SW1. For U6, R10 and J1: use the large tip, a drop of flux, and
hold until the solder flows into the hole and wets the pin all round,
typically 5-8 s (*practice*); do not raise the temperature instead.
**Exception, SW1:** Omron limits hand soldering to 350 °C at the tip and
3 s per pin, with at most two solderings five minutes apart. Never hold the
iron on SW1 for 5-8 s; follow the SW1 section. The joints JLCPCB made on J2
pin 3 and J3's shell are of the same kind: look at them too.

**Workmanship target for every soldered joint** (the usual IPC-A-610
criteria for plated through-holes, *practice*): solder on the bottom land
wets the lead for at least three quarters of the way round, the hole is at
least 75 % filled, the fillet is concave and bright or evenly satin, no
solder on the body of the part. All parts are soldered **from the bottom
side only**; the plated hole carries the solder up. Top-side soldering is
not needed and, for the DIP parts and SW1, not wanted. Trim R10, R30, F1 and
F2 leads about 1.5 mm above the bottom land after soldering, cutting the
lead and not the fillet. Do not trim the pins of U6, U7, SW1 or J1.

---

## 2. Before you start (each board)

1. Do the receipt inspection of `post_pcba_cleaning_sop.md` step 2 first.
2. Check that every hole you are going to use is open: U6, U7 (8 each),
   R10, R30, F1, F2 (2 each), SW1 (4), J1 (4), J4-J7. JLCPCB was told to
   keep them free of solder. If one is closed, clear it with solder wick,
   not with a drill (the holes are plated).
3. Check that the two R14 pads on the bottom, next to U7, are **empty and
   clean**. They stay empty.
4. Lay out the parts for one board and check each against the "Identify"
   rows of §3 and §4 and the jack dimensions in §5.

---

## 3. Stage A: before the wash

### U6 and U7: Texas Instruments INA128P

| | |
|---|---|
| Identify | Marking **INA128P**. A part marked "INA128P A" (order code INA128PA) is the lower grade and is **not** to be fitted. TI's orderable names INA128PG4 and INA128P.A are the same device as INA128P |
| Positions | U6 at (97.94, 43.44), between R10 and the middle of the board; U7 at (101.17, 76.92), right of R30. Coordinates are those of pin 1 |
| Footprint | `Package_DIP:DIP-8_W7.62mm`: 2.54 mm pin pitch, rows 7.62 mm apart, 0.8 mm holes; top side |
| Size | Body 9.0-10.2 x 6.1-6.6 mm, up to 5.08 mm high above the board, leads up to 0.53 x 0.25 mm (TI drawing 4040082, JEDEC MS-001 BA) |
| Data sheet | <https://www.ti.com/lit/ds/symlink/ina128.pdf> (SBOS051G) |

**Orientation.** Both parts the same way: the **notch (pin-1 end) toward
the top board edge**, the edge with R10. Pin 1 is the **square pad**. Pins
1-4 run down the row nearer the jacks; pins 5-8 run back up the row nearer
J1. The silkscreen outline has a notch at the same end. TI's pinout (Figure
5-1): 1 RG, 2 V−IN, 3 V+IN, 4 V−, 5 Ref, 6 VO, 7 V+, 8 RG.

| Pin | U6 net | U7 net |
|---|---|---|
| 1 | U6_RG1 | U7_RG1 |
| 2 | AGND (**solid pour**) | SENSE_M_AMP |
| 3 | ISENSE_HI | SENSE_P_AMP |
| 4 | −15VA | −15VA |
| 5 | VREF_2V5 | VREF_2V5 |
| 6 | I_SENSE_OUT | V_SENSE_OUT |
| 7 | +15VA | +15VA |
| 8 | U6_RG2 | U7_RG2 |

![U6, R10, F2, J7](images/u6_r10_f2_j7.png)
![U7, F1, J5](images/u7_f1_j5.png)

**No socket.** The design documents do not provide for one, and a socket
would add contacts and leakage paths at the gain pins and inputs. Solder the
parts directly.

**Preparation.** The leads leave the tube splayed (up to 10.92 mm across
the tips). Hold the part by the ends of the body and press one row at a time
against the ESD mat until the rows are parallel and enter the 7.62 mm holes
without force. Do not bend a lead at the body.

**Fitting.**
1. Insert; the part must sit on the shoulders of all eight leads (the body
   then stands at least 0.5 mm off the board).
2. Check the notch once more against the silkscreen and the square pad.
3. Turn the board over on a flat surface, tack two diagonal pins (4 and 8),
   check that the part is still flat, then solder the other six.
4. *Practice:* 2-3 s per pin, pins in a scattered order so the heat spreads.
   Maker's limit: lead temperature 300 °C for 10 s (TI absolute maximum).
   U6 pin 2 is a pour pin: large tip, longer dwell.

**What is next to the pins on the bottom side.**

![U6, bottom-side neighbours](images/u6_bottom.png)
![U7, bottom-side neighbours](images/u7_bottom.png)

- U6: R11, the gain resistor, lies between pins 1 and 8. Do not bridge or
  disturb it.
- U7: two bottom-side neighbours. **R13** (40.2 kΩ 0.1 %, the SENSE− leg
  of the Kelvin attenuator) lies between the two pin rows, about 3.2 mm
  from pin 3 and 3.6 mm from pins 2 and 4; the two **empty R14 pads** are
  about 3 mm from pins 1 and 8. Do not bridge to R13; keep solder and flux
  off R13 and the R14 pads. (R32, R33, D1 and D3, 2-3 mm from the pins, are
  on the top side.)

**Checks.**
- Visual: notch toward the top edge on both; eight bright fillets each; no
  bridge between neighbouring pins or to R11 / R13 / the R14 pads.
- **Before inserting the parts** (empty holes, board unpowered), measure the
  two gain positions, because once the INA128 is in, its internal resistor
  network (25 kΩ from each RG pin to an input amplifier's output, then the
  40 kΩ resistors of the output stage) lies in parallel and the reading no
  longer means anything:
  - U6 holes 1 to 8: 35.7 kΩ (R11, the gain resistor for 2.4006; nothing
    else is on these two nets).
  - U7 holes 1 to 8: over-range on the highest ohms range, both polarities
    (the R14 pads are empty, gain 1; nothing else is on these nets). A
    finite reading is a bridge or residue at the R14 pads that JLCPCB left:
    clean it now, before your own flux arrives.
- After soldering, board unpowered: U6 pin 2 to AGND (R10 pad 2) about
  0 Ω. U6 pin 4 to U7 pin 4, U6 pin 7 to U7 pin 7, U6 pin 5 to U7 pin 5:
  each about 0 Ω (−15VA, +15VA, VREF_2V5). The gains themselves are checked
  with power, in checklist §8.
- Checklist: §1 "Ground pins in the pours", "Flux removal"; first power §3.

### R10: Vishay Dale RS02B10R00BE12 (10.00 Ω, 0.1 %, 3 W)

| | |
|---|---|
| Identify | Body printed DALE, RS-2B, 3 W, 10 Ω, 0.1 %. **Not** the 1 % part (order code …FE12), which looks the same |
| Position | Pad 1 at (93.75, 37.00), pad 2 at (114.07, 37.00): along the top board edge, 4.2 mm inside it |
| Footprint | `R_Axial_DIN0614_L14.3mm_D5.7mm_P20.32mm_Horizontal`: 20.32 mm hole pitch, 1.4 mm holes; top side |
| Size | Body 14.22 ± 1.57 mm long, 4.75 ± 0.79 mm diameter; "clean lead to clean lead" 15.80 mm max; leads 0.813 ± 0.051 mm, at least 38 mm long (Vishay doc. 30204) |
| Data sheet | <https://www.vishay.com/docs/30204/rsns.pdf> |

![R10 lead form](images/r10_forming.png)

**Orientation.** Not polarised. Turn it so the marking reads from above.

**Forming.** The data sheet gives no bending rule; the only geometric fact
it gives is that the leads are clean (free of coating) outside 15.80 mm.
The design's own requirement (`bringup_checklist.md` §1): **both leads
formed identically, the body flat, parallel to the board, about 1 mm above
it**, so that the two terminations are at the same height and temperature.
R10 is the current shunt; a difference between its two ends shows up as a
thermal-EMF offset (measured in checklist §8).

1. The target: the vertical part of each lead 10.16 mm from the middle of
   the body (20.32 mm between the two, the hole pitch). A bend is not
   sharp, so the vertical part ends up outboard of the point where the
   bend starts by about the bend radius plus half the lead (0.8 mm lead):
   put the plier jaw edge about 0.8-1 mm **inside** that 10.16 mm point,
   i.e. about 9.2-9.4 mm from the middle of the body. That is still
   outside the maker's clean-lead zone (15.80 mm end to end, 7.90 mm from
   the middle).
2. Grip the lead with flat-nose pliers between the body and that point,
   and bend the free end 90° over the plier jaw. Never lever against the
   end cap. Same jaw position and radius both sides.
3. Check the formed pitch against the board before going further: both
   leads must drop into the 1.4 mm holes without being sprung. Adjust
   both sides equally if not.
4. Insert with a 1 mm spacer (card) under the body; check that the body is
   level and parallel to the board edge.
5. Solder pad 1 (ISENSE_HI) normally. **Pad 2 (AGND) is a pour pin**: large
   tip, flux, long dwell. No soldering condition is given by the maker.
6. Remove the spacer, trim the leads.

**Checks.**
- Visual: body level, 1 mm clear, both bends alike; full fillets, pad 2
  especially (checklist: "inspect R10 and U6 pin 2 in particular").
- Meter: across R10's leads 10.0 Ω (four-wire if available: 9.99-10.01 Ω).
  Later, with F2 fitted: TP3 to AGND ≈ 10.0 Ω (checklist §2).
- Checklist: §1 "R10", §2, §8 "R10 thermal EMF".

### R30: Vishay PR02, 100 Ω, 1 %, 2 W, copper leads

| | |
|---|---|
| Identify | Bought as **PR02000201000FR500** (the reel packaging of the design's PR02000201000FA100; same resistor, see `component_sourcing_report.md`). Colour code (Vishay: "four or five colored bands") ending in a **brown** tolerance band (1 %): brown-black-black-black-brown, or brown-black-brown-brown. A **gold** last band is the forbidden 5 % version. Leads 0.78 mm and **non-magnetic** (copper); a part whose leads a magnet attracts is the 1.3 W FeCu version |
| Position | Pad 1 at (87.75, 75.70), pad 2 at (87.75, 63.00): parallel to the jack edge, between the jacks and U12 |
| Footprint | `R_Axial_DIN0411_L9.9mm_D3.6mm_P12.70mm_Horizontal`: 12.70 mm hole pitch, 1.2 mm holes; top side |
| Size | Body up to 10.0 mm long and 3.9 mm diameter; leads Cu 0.78 ± 0.05 mm (Vishay doc. 28729) |
| Data sheet | <https://www.vishay.com/docs/28729/pr010203.pdf> |

![R30, U12, J4, J6](images/r30_u12_j4_j6.png)
![R30 lead form](images/r30_forming.png)

**Orientation.** Not polarised.

**Mounting requirement (design, `bringup_checklist.md` §1).** The body
**a full 3 mm above the board** and **leaning away from U12**, i.e. toward
the jack edge. U12 (the photorelay) is the SOIC-4 part about 1 mm from where
a centred R30 body would be. In the worst rail fault R30 dissipates up to
1.96 W. Vishay's own figure is only a minimum of 1 mm between body and
board; the 3 mm is the design's.

**Forming.** The holes are 12.70 mm apart and the body is up to 10.0 mm
long, so each bend starts 0.35-1.35 mm from the body. Vishay gives no
minimum bend distance; the precautions are the design's:

1. Hold the lead with round-nose pliers **between the end cap and the bend**,
   so that the cap takes no force, and bend the free end 90° round the
   plier nose.
2. Inspect the lacquer at both caps under magnification. **Reject the part
   if the lacquer has cracked** (this is what the spares are for).
3. Insert with a 3 mm spacer under the body. Tilt the body about the lead
   axis toward the jacks, so that the gap to U12 opens to 2 mm or more.
4. Solder both pads (ordinary pads, 2-3 s; maker's test condition for
   soldering heat is 260 °C for 10 s). Remove the spacer, trim.

**Checks.**
- Visual: 3 mm clear of the board, leaning toward the jacks, clear of U12
  and of D5 (3.5 mm beyond pad 2); lacquer intact.
- Meter: pad 1 to pad 2 ≈ 100 Ω (99-101 Ω). J4 to R30 pad 2 (FORCE_SW):
  open, more than 10 MΩ, with the board unpowered (U12 off).
- Checklist: §1 "R30", §2.

### Wire stubs for bring-up (optional, but do it now)

`bringup_checklist.md` "Preparation" asks for short wire stubs on TP1-TP8
(bottom side), on R38 pad 1 (VO_RAW, top side) and on C48 pad 2 (DAC_ARM).
Solder them in this stage, **before the wash**: C48 pad 2 is one of the
high-impedance nodes, and flux left there shifts the arm threshold.

**Now wash and dry the board:** `post_pcba_cleaning_sop.md` steps 3 and 4.

---

## 4. Stage B: after the wash

These four parts are soldered on a clean, dry board with as little flux as
will make the joint, and their joints are cleaned **locally, from the bottom
side**, as the SOP's step 6 describes. Nothing in this stage is washed.

### F1 and F2: Bel Fuse 0ZRM0010FF1E

| | |
|---|---|
| Identify | Bel Fuse (not Bourns: only the footprint name says Bourns). Disc marked "bel" or "b", the hold-current code and "RM" (Bel). **Measure each part before fitting: 3.0-7.5 Ω** |
| Positions | F1: pad 1 (90.60, 92.00), pad 2 (85.50, 90.80), at the bottom board edge next to J5. F2: pad 1 (85.50, 44.85), pad 2 (90.60, 46.05), between J7 and U6 |
| Footprint | `Fuse:Fuse_Bourns_MF-RG300`: two 1.0 mm holes, 5.1 mm apart along the board and offset 1.2 mm; top side |
| Size | 7.9 mm wide, 13.0 mm high, 3.8 mm thick (maxima); lead spacing 5.1 mm typical, leads 0.51 mm (24 AWG), front-to-back lead offset 2.2 mm typical (Bel 0ZRM data sheet, Fig. 1) |
| Data sheet | <https://www.belfuse.com/resources/datasheets/circuitprotection/ds-cp-0zrm-series.pdf> |

**Orientation.** Not polarised; either way round. The disc stands upright
across its two holes.

**Where they are in the circuit.** F1 is in the output path: U5 output
(VO_SENSE) → F1 → R30 → U12 → J4 (FORCE+). F2 is in the return path: J7
(FORCE−) → F2 → R10 → AGND. F1 is 14 mm from R30, body to body, by design
(a hot R30 must not trip it).

**Fitting.**
1. The holes are offset by 1.2 mm, the part's leads by about 2.2 mm: dress
   the leads gently so that both enter without strain. Do not bend sharply
   at the epoxy.
2. Seat the part on the kinks of its leads (Bel's Fig. 1 shows kinked
   leads). If the leads you receive are straight, leave about 2 mm between
   the epoxy and the board. **Never force the coated part of a lead into a
   hole.** Keep the disc upright and clear of its neighbours: F1 of J5's
   collar (8.9 mm from pad 2 to the jack centre), F2 of U6 and of the H1
   mounting hole (7.7 mm). On the bottom side F1's lead ends are 4.6 mm
   from the TP5 wire stub: keep them apart.
3. Solder from the bottom, 2-3 s per joint (*practice*; Bel gives only a
   wave profile: 260 °C peak, 10 s). Trim.
4. Leave the body free (*practice*). Bel's note 6 says that if potting is
   mandated, rigid compounds are to be avoided because the PTC must expand
   to trip.

Soldering raises a PTC's resistance; Bel specifies it as at most 7.5 Ω
(R1max) an hour afterwards. That is the upper limit of the check below.

**Checks** (wait an hour after soldering).
- F1: TP2 (VO_SENSE) to R30 pad 1 (F1_MID): 3.0-7.5 Ω.
- F2: J7 pad (FORCE−) to TP3 (ISENSE_HI): 3.0-7.5 Ω.
- Checklist: §1 "F2", §2 (both readings).

### SW1: Omron B3F-1000 (now sold under the name Aratas)

| | |
|---|---|
| Identify | 6 x 6 mm body, flat round plunger, four terminals, 4.3 mm high. Not the B3F-1100 (five terminals) |
| Position | Holes at (160.00, 69.04), (166.50, 69.04), (160.00, 73.54), (166.50, 73.54), left of the SWD header J2 |
| Footprint | `Button_Switch_THT:SW_PUSH_6mm`: 6.5 x 4.5 mm hole grid, 1.1 mm holes; top side |
| Data sheet | <https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf>; precautions <https://omronfs.omron.com/en_US/ecb/products/pdf/precautions_tactile.pdf> |

![SW1](images/sw1.png)

**Orientation.** The switch enters the 6.5 x 4.5 mm grid only two ways,
180° apart, and both are right: the two terminals 6.5 mm apart are joined
inside the switch, and the board connects each such pair together (upper
pair NRST, lower pair DGND).

**Maker's rules (Omron A205-E1-04).**
- "Manual Soldering: Soldering temperature: 350°C max. at the tip of the
  soldering iron. Soldering time: 3 s max. for a 1.6-mm thick, single-side
  PCB." (This board is 1.6 mm but double-sided with plated holes, which
  takes more heat: the limit is tight.)
- "Do not solder the Switch more than twice, including rectification
  soldering. An interval of five minutes is required between the first and
  the second soldering."
- "Standard Switches are not sealed, and cannot be washed."
- "make sure that there is no unnecessary space between the Switch and the
  PCB"; flux must not rise onto the mounting surface, or "it may enter the
  Switch".
- Omron designs the switch for a single-sided board and asks for a trial
  on plated-through boards. This board has plated holes, and the two DGND
  terminals are pour pins, so the 3 s limit is tight there.

**Fitting.**
1. Press the switch in until the body is flat on the board; the bowed
   terminals hold it.
2. Solder the two NRST terminals (upper pair) first, 2-3 s each.
3. DGND terminals (pour pins): large tip at 350 °C, a small drop of flux on
   the bottom land only, solder for **at most 3 s**. If the joint has not
   wetted, stop, wait five minutes and make the one further attempt Omron
   allows. If it still has not, replace the switch (spares).
4. No flux on the top side. Do not clean SW1's joints with running solvent:
   a barely damp swab on the bottom lands only.

**Checks.**
- Visual: body flat, four fillets.
- Meter, board unpowered: NRST pair to DGND pair, released: not a short
  (NRST also carries the 10 kΩ pull-up R21, the 100 nF capacitor C41 and
  the MCU's reset pin, so expect a kΩ-class reading that creeps as C41
  charges); pressed: under 1 Ω. The same two nets are J2 pin 5 (NRST) and
  J2 pin 3 (GND).
- Checklist: "Preparation" (a clip lead across SW1 holds the MCU in reset).

### J1: Phoenix Contact 1715747 (MKDS 1,5/ 4-5,08)

| | |
|---|---|
| Identify | Green, four screw positions, 5.08 mm pitch |
| Position | Pin 1 at (168.87, 43.33), pins 2-4 at 163.79, 158.71, 153.63: top right corner |
| Footprint | `TerminalBlock_Phoenix_MKDS-1,5-4-5.08_1x04_P5.08mm_Horizontal`: 1.3 mm holes; top side |
| Size | 20.32 mm long, 9.8 mm deep, 13.8 mm high; pins 3.5 mm; the pin row is 4.6 mm behind the wire-entry face (Phoenix Contact drawing) |
| Data | <https://www.phoenixcontact.com/us/products/1715747> |

![J1](images/j1.png)

**Orientation: the wire-entry face toward the top board edge.** The block
has a flat, vertical face with four square openings and a sloping back. The
openings must face the **top board edge**, toward the printed "BENCH SUPPLY
GND +5V −15V +15V" legend; the sloping back faces the middle of the board.
The four pins are in one line, so **the block also fits the wrong way
round**: check before soldering. Fitted correctly, the wire openings are
about 6 mm inside the board edge and the screws are reached from above.

| Pin | Net | Legend |
|---|---|---|
| 1 (square pad, nearest the corner) | +15VA | +15V |
| 2 | −15VA | −15V |
| 3 | +5V_RAW | +5V |
| 4 | DGND (**solid pour**) | GND |

**Fitting.**
1. Hold the housing flat on the board, tack pin 1, check that the block is
   flat and square to the edge, then solder pins 2 and 3.
2. Pin 4 is a pour pin: large tip, flux, long dwell. Phoenix rates the part
   for wave soldering and gives no hand-soldering limit; the tin-plated pins
   and polyamide housing tolerate ordinary hand soldering (*practice*).
3. Screws: 0.5-0.6 N·m, wire stripped 7 mm, 26-14 AWG (Phoenix). Support
   the housing with the other hand while tightening ("the terminal blocks
   must be supported during conductor connection"). The checklist wants the
   screws tightened before the board is mounted.

**Checks.**
- Visual: openings toward the top edge; housing flat; four fillets.
- Meter: pin 4 to SW1's DGND pair about 0 Ω; pins 1, 2, 3 to pin 4 not a
  short (kΩ-class, as checklist §2 describes; with the meter leads one way
  round D8 or D9 conducts, which is not a fault).
- Checklist: §1 "Ground pins in the pours", "Mechanical"; §2 (the harness
  is measured before it touches the board: the +5 V terminal is unprotected
  and next to −15 V).

### After the four stage B parts

Clean their twelve joints locally, `post_pcba_cleaning_sop.md` step 6,
**before** the jacks go on: the jacks are clamped dry onto clean pads, and
F1 and F2 sit next to J5 and J7.

---

## 5. Stage C: the jacks J4-J7

**Part: Hirschmann Test & Measurement BU 10, article 930147000** (in the
USA also under the Altech label). Bare nickel-plated brass 4 mm socket,
thread M6 x 0.75. The maker's drawing and photograph show two hexagon
nuts with the socket; the data sheet does not say so in words, so count
them on receipt. Data sheet:
<https://www.farnell.com/datasheets/4799193.pdf>; maker's instruction
BA403: <https://www.hirschmann-testmeasurement.com/tum.download_betriebsanleitung/BA403>.

| Jack | Net | Centre | Silkscreen |
|---|---|---|---|
| J7 | FORCE− | (77.50, 40.50) | FORCE- |
| J4 | FORCE+ | (77.75, 55.50) | FORCE+ |
| J6 | SENSE− | (77.50, 72.75) | SENSE- |
| J5 | SENSE+ | (77.75, 86.50) | SENSE+ |

Footprint `Connector:Banana_Jack_1Pin`: one 6.1 mm plated hole in a
10.16 mm round pad, bare (ENIG) on both faces. The AGND pour starts 0.3 mm
beyond the pad on both faces, under solder mask only.

### Why this part fits without washers

| | Drawing / instruction | Board | Result |
|---|---|---|---|
| Thread | M6 x 0.75; maker's mounting hole 6.0 mm | plated hole 6.1 mm nominal (6.02-6.23 mm with JLCPCB's tolerance) | passes |
| Top face | collar 7.5 mm diameter, 2.5 mm high, metal | pad 10.16 mm; metal limit 10 mm | 1.25 mm inside the limit all round |
| Bottom face | nut 8 mm across flats = 9.24 mm across corners | pad 10.16 mm; metal limit 10 mm; pour at 10.76 mm | 0.38 mm inside the limit, 0.76 mm from the pour |
| Panel thickness | up to 11 mm, no minimum | 1.6 mm | passes |
| Neighbours | | J5-J6 13.75 mm, J4-J7 15.0 mm centre to centre | nut corners at least 4.5 mm apart |

So every metal part that touches the board stays on the bare pad, and
**no insulating washer is needed**. A standard M6 washer (12 mm) must
**not** be added: it would reach over the pad onto the masked ground pour,
which is exactly what the checklist warns of.

![Jack mounting stack](images/jack_stack.png)

### The stack, top to bottom

1. Socket collar (7.5 mm) on the **top** pad, opening upward.
2. Board.
3. **First nut directly on the bottom pad.** No washer.
4. **Second nut locked against the first.**
5. The rest of the thread and the solder lug stay free; nothing is soldered.

The electrical joint is the clamped contact, nickel-plated brass on ENIG,
on both faces of the same plated pad: collar on top, nut below. This is the
arrangement the checklist calls a nut or flange bearing on the pad.

Why a clamped contact is enough here: FORCE+ and FORCE− carry at most
150 mA and are Kelvin-sensed at the separate SENSE jacks, so a few
milliohms at J4 or J7 do not enter the measurement; J5 and J6 feed 50 kΩ
dividers. The first nut turns on the bottom pad while it is tightened,
which wipes the contact surface. The check below (under 0.1 Ω) confirms it.
Soldering the nut to the pad is possible but not part of this procedure:
nickel-plated brass needs an active flux, which does not belong next to the
sense inputs.

### Fitting

Do this last, on the washed and dried board, dry: no flux, grease,
thread-locker or contact spray on the pad or collar.

1. Measure before fitting: collar 7.5 mm, nuts 8.0 mm across flats, two
   nuts per socket. A nut wider than 8.6 mm across flats would exceed 10 mm
   across corners: do not use it. The thread must enter the hole freely; if
   one hole is tight try another socket, never ream the plated hole.
2. Push the socket through from the top. Hold the collar with your fingers
   (the maker: tighten the nuts "and hold on the socket by hand"); it must
   not turn on the pad.
3. Run the first nut down and tighten it to **0.6 N·m at most** (maker's
   limit; a firm pinch with a small spanner, well short of what the spanner
   could do). About 16 mm of thread stands below the board, so use an
   open-end spanner or a hollow-shaft nut driver.
4. Hold the first nut and tighten the second against it, same torque.
5. Fit J7 before any standoff goes into H1 (10.6 mm away).
6. FR-4 relaxes under a clamp: re-check the nuts the next day and after the
   first warm run.

Height: 2.5 mm above the board, 17.9 mm below it. Standoffs under the board
must be longer than that (20 mm, for example).

### Checks

- Visual, both faces: collar and nut inside the bare pad everywhere, no
  metal on the green mask, no cut in the mask.
- Meter (four-wire or zeroed leads): socket bore to its own pad, on the
  face you can still reach, under 0.1 Ω.
- Then the checklist's §2 "Jacks to AGND, after the jack hardware is
  tightened", exactly as written there:
  - J4 (FORCE+) to AGND: open, more than 10 MΩ.
  - J7 (FORCE−) to AGND: 13-17.5 Ω (F2 + R10).
  - J5 and J6 (SENSE±) to AGND: 30-50 kΩ, creeping upward (50.2 kΩ at a
    test current of 1 µA or less).
  - **STOP** for J4 not open, J5 or J6 under 1 kΩ, or J7 under 12 Ω. A nut
    that has cut through the mask onto the pour reads under 100 Ω.
- And the checklist's "Sense clamps D1-D4" diode tests from J5 and J6.

### Things this socket does not do

- It is bare metal at circuit potential on both sides of the board. A metal
  panel or chassis touching the collars or tails shorts the terminals. The
  rails are ±15 V, so there is no touch hazard.
- No colour coding: the silkscreen names are the only marking.
- With its two nuts a socket clamps the board **or** a panel, not both. If
  the sockets are also to hold a front panel ("carry the front edge on the
  panel-mounted jacks", checklist §1 "Mechanical"), each needs a further
  M6 x 0.75 nut (8 mm across flats) or a spacer, the whole stack (panel,
  spacer, board, nuts) must fit the 17.5 mm thread, and a metal panel needs
  insulating bushings (or the insulated BUG 10 instead). No enclosure is
  defined in the design, so this arrangement is **not designed and not in
  the parts list**: it is an open decision for you
  (`reports/unresolved_issues.md` 1.9). It does not affect the PCB order or
  the electrical fit on the board.
- Fixed-shroud safety plugs generally do not mate with a bare socket that
  stands only 2.5 mm proud: use plain or retractable-sleeve 4 mm plugs.

---

## 6. After the last part

1. Electrical cleanliness checks: SOP step 7.
2. Then `docs/bringup_checklist.md` from §2.

(The local cleaning of the stage B joints, SOP step 6, comes before the
jacks: see the end of §4.)

## 7. Where each fact comes from

| Fact | Source |
|---|---|
| Positions, pads, nets, footprints | `stage1_iv.kicad_pcb`, read by `scripts/kicad_board.py`; compared again by `procurement/scripts/validate_procurement.py` |
| Mounting heights, lean, order of assembly, check values | `docs/bringup_checklist.md` §1 and §2 |
| INA128P drawing, pinout, 300 °C / 10 s, ESD ratings | TI SBOS051G (January 2026) |
| R10 dimensions | Vishay doc. 30204 (27-Apr-2026) |
| R30 dimensions, lacquer and solvent statements, 1 mm minimum height | Vishay doc. 28729 (08-Jul-2025) |
| F1/F2 dimensions, solvent caution, R1max | Bel Fuse 0ZRM data sheet (Apr 2023) |
| SW1 soldering and washing rules, terminal arrangement | Omron A070-E1-08 and A205-E1-04 |
| J1 dimensions, torque, wire range | Phoenix Contact catalogue sheet for 1715747 (Apr 20, 2023) |
| Jack dimensions, nut size, torque | Hirschmann T&M data sheet BU 10 (13 Nov 2025) and instruction BA403 (2026-04-22) |

All read on 2026-12-02; URLs and access times are in
[`sources/sources.md`](sources/sources.md).
