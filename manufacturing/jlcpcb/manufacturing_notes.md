# Text for JLCPCB's free-text fields

The quote page in the capture has two free-text fields. The exact text to
paste is in `order_configuration.md` §6 (PCB Remark) and §9 (Assembly
remark); it is repeated here with the reason for every sentence, what was
deliberately left out, and the messages to send after ordering.

## Field 1: PCB Remark (limit 200 characters; the text is 194)

```
J3 USB-C: keep the 0.40 mm plated pin holes and the four 0.6 mm plated slots exactly as drawn (connector GCT USB4085), do not reduce. The three 3.2 mm holes are NPTH. All vias tented both sides.
```

| Sentence | Why |
|---|---|
| Keep J3's holes and slots | Its pads have a 0.15 mm ring, below JLCPCB's stated 0.18 mm; a smaller drill "to fix it" would not accept the connector |
| 3.2 mm holes are NPTH | They are in a separate NPTH drill file; said again because a plated mounting hole would connect hardware to nothing useful and change the keep-out |
| Vias tented | Matches the "Via Covering: Tented" choice and the Gerbers; avoids a query |

Left out: surface finish, colour, thickness (they are options, not remarks);
anything about assembly (JLCPCB asks for those in the assembly field).

## Field 2: Assembly remark (limit not visible in the capture)

Full text (1184 characters):

```
Precision analog board - please read.
1) CLEANING: after all soldering, wash both sides to remove flux residue (high-impedance circuits around U2-U7, U11, R7, C14, R11-R14, R32, R33, R35, R37, C48). Rinse and dry fully (bake about 65 C). No ultrasonic cleaning (crystals Y1, Y2). No conformal coating.
2) UNPOPULATED PADS: no solder paste and no solder on R14 (DNP) or on any pad or hole not in the BOM (U6, U7, R10, R30, F1, F2, SW1, J4-J7). Keep those holes open.
3) POLARITY: follow the silkscreen marks. C6 and C18 have + on GND and - on -15 V: this is correct. D7 and D9 are on the bottom side.
4) C17, C18 (TCJB106M035R0200, polymer tantalum, MSL 3): reflow only, no soldering iron, peak 260 C max, do not bake above 40 C.
5) U5 (OPA547T, TO-220-7): hand solder. Bottom parts C19 and R8 lie between its pin rows, R9 and C16 under its body: do not move or bridge them. Trim leads carefully.
6) J1 pin 4, J2 pin 3 and the J3 shell tabs sit in solid ground copper: use enough heat for full hole fill. J3 seated flush, all 20 joints soldered.
7) R18 (bottom): a +15 V track runs between its pads; check there is no solder bridge.
8) No part substitution without my written approval.
```

Short text (405 characters), if the box is smaller:

```
Precision analog board. 1) Wash both sides after soldering to remove flux, rinse, dry fully; no ultrasonic. 2) No paste/solder on R14 or any pad/hole not in BOM; keep holes open. 3) Polarity per silkscreen; C6, C18 have + on GND (correct). 4) C17, C18: reflow only, no iron, do not bake above 40 C. 5) U5: hand solder, do not disturb C19, R8, R9, C16 beside/under it. 6) No substitutions without approval.
```

With the strict BOM (substitutions refused), item 2 must also name
`U3, D7, Y1`.

| Item | Why it is there | Can JLCPCB be held to it? |
|---|---|---|
| 1 Cleaning | The checklist requires flux removal and a dry bake; the nodes named are the ones where residue becomes measurement error. Ultrasonic is excluded for the crystals | A request. JLCPCB offers cleaning but publishes no method or level |
| 2 Unpopulated pads | JLCPCB's own hint for this box lists "unpopulated pads". Paste on the empty R14 pads would leave solder and flux across U7's gain pins; solder in the open through-holes would have to be removed before you fit your parts | Yes, ordinary instruction |
| 3 Polarity | C6 and C18 are the two capacitors whose + is on ground (they bypass the −15 V rail); an inspector could "correct" them. D7/D9 flagged because bottom-side diodes are the classic reversal | Yes; JLCPCB places by silkscreen when it disagrees with the CPL |
| 4 C17/C18 | Maker: no hand soldering, rework by hot air, 40 °C drying only | Yes |
| 5 U5 | Four bottom-side chips sit inside U5's hole pattern | Yes, as far as care goes: inspect on arrival |
| 6 Ground joints | No thermal relief on the pours | Yes, as far as care goes |
| 7 R18 | +15 V between the pads of an ADC input resistor | Yes |
| 8 No substitution | JLCPCB sometimes offers alternatives for shortages | Yes |

Left out on purpose: mounting instructions for R10, R30, F1, F2 (not fitted
by JLCPCB); any electrical test; ESD or packaging demands beyond the default;
"IPC class 3" (not an option on this order type).

## After the order is placed

JLCPCB's terms say cleaning requirements should also go to support after
ordering. Message to send through the order's support chat or e-mail:

```
Order <number>: this is a precision analog measurement board. Please confirm that board cleaning (flux removal on both sides, rinse, complete drying) will be done after all soldering, and that no ultrasonic cleaning is used. Please tell me which cleaning method you use. The full assembly remark is: <paste the full text above>
```

If the PCBA flying-probe test is ordered, attach
`upload/stage1_iv_odb.zip` to the same message.

Replies you will be asked for, each of which holds the order until given:

| JLCPCB asks | Check | Reply |
|---|---|---|
| Confirm production file | Both pours present; J3 holes 0.40 mm, slots 0.6 mm; three 3.2 mm NPTH; outline 107.25 x 62.25 mm plus rails | approve, or describe the difference |
| Confirm parts placement | Every part of `order_configuration.md` §11 step 4 against `cpl/overlay_top.png` / `overlay_bottom.png` | approve, or name the part and the correct pin-1 position |
| Photo confirmation | Polarity of the same parts; R14 pads empty; open holes free of solder | approve |
| A part is short | No alternative unless it is in `component_sourcing/component_availability.md` | "leave unplaced" |
