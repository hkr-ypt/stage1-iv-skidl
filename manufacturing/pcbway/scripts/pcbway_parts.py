"""PCBWay view of the parts list: one record per manufacturer part number.

The part choices are NOT made here. They come from the JLCPCB package's
sourcing table (`manufacturing/jlcpcb/component_sourcing/sourcing.py`), which
is the order of record approved by the owner on 2026-12-02 (including the
three approved substitutions U3, D7 and Y1). This file only adds what a
PCBWay Turnkey BOM needs and the JLCPCB files did not carry: a distributor-
style description, the package, the PCBWay "Type" column (SMD / thru-hole /
DNS), per-line instructions, and a reference supplier for PCBWay's buyer.

Every position JLCPCB could not or would not fit (U6, U7, F1, F2, R10, R30,
SW1, J1, J4-J7) is now an ordinary BOM line: PCBWay buys and fits all 123
parts. R14 stays unfitted (DNS) by design.
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PCBWAY = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(PCBWAY))
JLC = os.path.join(REPO, "manufacturing", "jlcpcb")
sys.path.insert(0, os.path.join(JLC, "component_sourcing"))
sys.path.insert(0, os.path.join(JLC, "scripts"))
import sourcing  # noqa: E402  (the order of record)
import kicad_board  # noqa: E402

BOARD = os.path.join(REPO, "stage1_iv.kicad_pcb")

LCSC_URL = "https://www.lcsc.com/product-detail/{}.html"

# ---------------------------------------------------------------------------
# Per manufacturer part number: description, package, PCBWay type, notes,
# and a reference supplier (only links that were read during the JLCPCB work;
# PCBWay may buy anywhere authorised).
#   type: "SMD", "thru-hole", "DNS"
# ---------------------------------------------------------------------------
P = {}


def part(mpn, desc, package, typ="SMD", notes="", ref_supplier="", ref_url="", mfr=None, mpn_bom=None):
    P[mpn] = dict(desc=desc, package=package, type=typ, notes=notes, ref_supplier=ref_supplier, ref_url=ref_url,
                  mfr=mfr, mpn_bom=mpn_bom)


NO_SUB = "No substitute."
BRAND = " Maker as stated only: parts sold under the same number by other makers are not acceptable."
POL = "Polarised: + terminal to the + mark on the silkscreen."

# ---- polarised capacitors --------------------------------------------------
part("TAJB106K025RNJ", "Tantalum capacitor (MnO2) 10 uF 25 V +/-10 %", "EIA 3528-21 (case B)",
     notes=POL)
part("TAJB106K016RNJ", "Tantalum capacitor (MnO2) 10 uF 16 V +/-10 %", "EIA 3528-21 (case B)",
     notes=POL)
part("TCJB106M035R0200", "Polymer tantalum capacitor 10 uF 35 V +/-20 %, ESR 200 mOhm", "EIA 3528-21 (case B)",
     notes="Polarised. C18: + terminal is on the GND pad - correct as drawn, do not turn. MSL 3. REFLOW ONLY, no "
           "soldering iron (Kyocera AVX). If the parts need drying before placement: 40 C max. Same product as "
           "TCJB106M035R0200E (maker). " + NO_SUB)
part("50SGV100M8X10.5", "Aluminium electrolytic capacitor 100 uF 50 V +/-20 %, SMD", "SMD can 8 x 10.5 mm",
     notes="Polarised. C6: + terminal is on the GND pad - correct as drawn, do not turn. Cleaning: isopropyl "
           "alcohol only, no water wash, no ultrasonic, no other solvent (see assembly notes step 5).")
part("UWT1V101MCL1GS", "Aluminium electrolytic capacitor 100 uF 35 V +/-20 %, SMD", "SMD can 6.3 x 7.7 mm",
     notes=POL + " Cleaning: isopropyl alcohol only (Nichicon's list), no water wash, no ultrasonic, no other "
           "solvent; 5 min max in total.")
part("RVT1C101M0605", "Aluminium electrolytic capacitor 100 uF 16 V +/-20 %, SMD", "SMD can 6.3 x 5.4 mm",
     notes=POL + " Cleaning: isopropyl alcohol only, no water wash, no ultrasonic, no other solvent.")

# ---- MLCC ---------------------------------------------------------------------
part("CC0603KRX7R9BB104", "Ceramic capacitor 100 nF 50 V X7R +/-10 %", "0603 (1608 metric)")
part("CL10B474KA8NNNC", "Ceramic capacitor 470 nF 25 V X7R +/-10 %", "0603 (1608 metric)", notes="X7R required.")
part("GRM188Z71C475KE21D", "Ceramic capacitor 4.7 uF 16 V X7R +/-10 %", "0603 (1608 metric)")
part("CL10A475KO8NNNC", "Ceramic capacitor 4.7 uF 16 V X5R +/-10 %", "0603 (1608 metric)")
part("CL10A105KB8NNNC", "Ceramic capacitor 1 uF 50 V X5R +/-10 %", "0603 (1608 metric)")
part("CL21A475KAQNNNE", "Ceramic capacitor 4.7 uF 25 V X5R +/-10 %", "0805 (2012 metric)")
part("CC0805KRX7R9BB104", "Ceramic capacitor 100 nF 50 V X7R +/-10 %", "0805 (2012 metric)")
part("CL21B103KBANNNC", "Ceramic capacitor 10 nF 50 V X7R +/-10 %", "0805 (2012 metric)")
part("CL10C101JB8NNNC", "Ceramic capacitor 100 pF 50 V C0G +/-5 %", "0603 (1608 metric)", notes="C0G required.")
part("CL10C102JB8NNNC", "Ceramic capacitor 1 nF 50 V C0G +/-5 %", "0603 (1608 metric)", notes="C0G required.")
part("CL10C180JB8NNNC", "Ceramic capacitor 18 pF 50 V C0G +/-5 %", "0603 (1608 metric)", notes="C0G required.")
part("CL10C200JB8NNNC", "Ceramic capacitor 20 pF 50 V C0G +/-5 %", "0603 (1608 metric)", notes="C0G required.")
part("GRM2195C1H103JA01D", "Ceramic capacitor 10 nF 50 V C0G +/-5 %", "0805 (2012 metric)", notes="C0G required.")

# ---- resistors ----------------------------------------------------------------
TF = "Thin-film resistor {} +/-0.1 % 25 ppm/C"
TFN = "Precision thin film, 0.1 %, 25 ppm/C: " + NO_SUB
part("RT0603BRD0710KL", TF.format("10.0 kOhm"), "0603 (1608 metric)", notes=TFN)
part("RT0603BRD072K49L", TF.format("2.49 kOhm"), "0603 (1608 metric)", notes=TFN)
part("RT0603BRD0720KL", TF.format("20.0 kOhm"), "0603 (1608 metric)", notes=TFN)
part("RT0603BRD0735K7L", TF.format("35.7 kOhm"), "0603 (1608 metric)", notes=TFN)
part("RT0603BRD0740K2L", TF.format("40.2 kOhm"), "0603 (1608 metric)", notes=TFN)
part("ESR03EZPF1002", "Thick-film anti-surge resistor 10 kOhm +/-1 % 0.25 W", "0603 (1608 metric)",
     notes="0.25 W anti-surge part required (not a 0.1 W chip).")
part("0603WAF1002T5E", "Thick-film resistor 10 kOhm +/-1 % 0.1 W", "0603 (1608 metric)")
part("0603WAF1000T5E", "Thick-film resistor 100 Ohm +/-1 % 0.1 W", "0603 (1608 metric)")
part("0603WAF1001T5E", "Thick-film resistor 1 kOhm +/-1 % 0.1 W", "0603 (1608 metric)")
part("0603WAF5101T5E", "Thick-film resistor 5.1 kOhm +/-1 % 0.1 W", "0603 (1608 metric)")
part("0603WAF220JT5E", "Thick-film resistor 22 Ohm +/-1 % 0.1 W", "0603 (1608 metric)")
part("0603WAF1003T5E", "Thick-film resistor 100 kOhm +/-1 % 0.1 W", "0603 (1608 metric)")
part("0603WAF1004T5E", "Thick-film resistor 1 MOhm +/-1 % 0.1 W", "0603 (1608 metric)")
part("0805W8F0000T5E", "Thick-film jumper 0 Ohm", "0805 (2012 metric)")
part("CRCW0805100RFKEAHP", "Thick-film pulse-proof resistor 100 Ohm +/-1 % 0.5 W", "0805 (2012 metric)",
     notes="High-power (HP) 0.5 W part required.")
part("1206W4F3483T5E", "Thick-film resistor 348 kOhm +/-1 % 0.25 W", "1206 (3216 metric)")
part("CRCW120610R0FKEAHP", "Thick-film pulse-proof resistor 10 Ohm +/-1 % 0.75 W", "1206 (3216 metric)",
     notes="High-power (HP) part required.")
part("1206W4F6200T5E", "Thick-film resistor 620 Ohm +/-1 % 0.25 W", "1206 (3216 metric)")

# ---- diodes, LED, ferrites -------------------------------------------------------
CATH_TOP = "Polarised: cathode band to the bar on the silkscreen."
part("1N4148W", "Small-signal switching diode 75 V (VR) 150 mA", "SOD-123",
     notes=CATH_TOP + " MSL 3. The part listed is LCSC C81598 (maker shown by LCSC as ST(Semtech)). If it cannot be "
           "bought, ask me before buying another maker's 1N4148W.",
     mfr="Semtech Electronics (LCSC brand name: ST(Semtech))")
part("SMBJ15CA", "TVS diode 600 W, 15 V stand-off, bidirectional", "SMB (DO-214AA)",
     notes="Bidirectional: either orientation." + BRAND)
part("BAT54S,215", "Dual Schottky diode, series pair, 30 V", "SOT-23", notes="Pin 1 to the silkscreen pin-1 mark."
     + BRAND)
part("BZT52B24-TP", "Zener diode 24 V +/-2 % (B grade)", "SOD-123",
     notes="BOTTOM SIDE. Polarised: cathode on the pad nearer the board edge that has the four 6 mm jack holes "
           "(pin 1 in the centroid). MSL 3. Owner-approved part: MCC only. A +/-5 % BZT52C24 is NOT acceptable."
           + BRAND)
part("MBR0540T1G", "Schottky diode 40 V 0.5 A", "SOD-123",
     notes="D8 on top: cathode band to the silkscreen bar. D9 on the BOTTOM: cathode on the pad nearer the board "
           "edge that has the four 6 mm jack holes (pin 1 in the centroid). A reversed D9 shorts the -15 V rail."
           + BRAND)
part("LTST-C170KGKT", "LED yellow-green 571 nm, AlInGaP", "0805 (2012 metric)",
     notes="Polarised: cathode = pad 1 = Pad X/Y in the centroid, the end toward the jack edge (-X), at the "
           "silkscreen cathode mark. Cleaning: isopropyl alcohol only, room temperature, under 1 minute (Lite-On).")
part("BLM21PG221SN1D", "Ferrite bead 220 Ohm at 100 MHz", "0805 (2012 metric)")

# ---- ICs -------------------------------------------------------------------------------
PIN1 = "Pin 1 to the silkscreen pin-1 mark."
part("LD1117S33TR", "LDO regulator 3.3 V 800 mA", "SOT-223", notes="Tab as the silkscreen outline." + BRAND)
part("REF5025AIDGKT", "Voltage reference 2.5 V, A grade (0.1 %, 8 ppm/C max)", "VSSOP-8 (TI DGK)",
     notes=PIN1 + " REF5025AIDGKR is the same device on a larger reel and is equally acceptable.")
part("OPA2277U/2K5", "Dual precision operational amplifier (OPA2277, high grade)", "SOIC-8",
     notes=PIN1 + " MSL 3. Owner-approved part. OPA2277U (same device in a tube) is the only acceptable "
           "alternative; not the OPA2277UA grade. Texas Instruments only (no other maker's OPA2277).")
part("DAC8552IDGKR", "Dual 16-bit DAC, SPI", "VSSOP-8 (TI DGK)",
     notes=PIN1 + " DAC8552IDGKT is the same device on a small reel and is equally acceptable.")
part("ADS1256IDBR", "24-bit delta-sigma ADC", "SSOP-28 (TI DB)",
     notes=PIN1 + " ADS1256IDBT is the same device on a small reel and is equally acceptable.")
part("STM32F411RET6", "Microcontroller ARM Cortex-M4, 512 KB flash", "LQFP-64 10 x 10 mm, 0.5 mm pitch",
     notes=PIN1 + " MSL 3: bake per J-STD-033 if the floor life is exceeded. STM32F411RET6TR (tape and reel) "
           "is the same part and equally acceptable.")
part("USBLC6-2SC6", "USB ESD protection array", "SOT-23-6", notes=PIN1 + BRAND)
part("TMUX1101DBVR", "SPST analog switch, low leakage", "SOT-23-5 (TI DBV)",
     notes=PIN1 + " TMUX1101DBVRG4 is the same device (other packaging code) and is equally acceptable; not the DCK (SC70) package.")
part("TLP176AM(TPL,E", "Photorelay (MOSFET output), 4-pin", "SO6 (4 leads, pins 1-3-4-6)",
     notes=PIN1 + " The MPN is written with one opening parenthesis: TLP176AM(TPL,E. Distributor delivery "
           "suffixes such as (T or (O are the same part (Toshiba).")
part("ABLS-8.000MHZ-B2-T", "Quartz crystal 8.000 MHz, CL 18 pF, fundamental", "HC-49S SMD (HC-49/US SMD)",
     notes="NO ULTRASONIC CLEANING (quartz crystal).")
part("HY7680M49SSMDOB2R20", "Quartz crystal 7.68 MHz, CL 20 pF, ESR 60 Ohm", "HC-49S SMD",
     notes="NO ULTRASONIC CLEANING (quartz crystal). Owner-approved part. Listed only by LCSC (C5265772). If it "
           "cannot be bought, do not substitute: ask me.", mfr="Huiyuan (Zhongshan Huiyuan Crystal Electronic Technology Co., Ltd)")

# ---- through-hole parts ------------------------------------------------------------------
part("OPA547T", "High-voltage, high-current operational amplifier", "TO-220-7, staggered leads (TI KVT)",
     typ="thru-hole",
     notes="Vertical, tab side as the silkscreen outline. Insert as supplied: do not straighten or re-form the "
           "staggered leads. Not OPA547T-1 (straight leads), not OPA547F, not OPA548T. 300 C / 10 s max per lead. Tab "
           "is at -15 V: no heat sink. Bottom-side parts C19 and R8 sit between its pin rows and R9, C16 under it: "
           "do not disturb or bridge them.")
part("DZ254R-11-05-63", "Pin header 1 x 5, 2.54 mm, straight", "THT 1 x 5, 2.54 mm", typ="thru-hole",
     notes="Pin 3 is in a solid ground pour (no thermal relief): longer dwell, check hole fill. Only source found: "
           "LCSC C2935911. If unavailable, propose an equivalent 1 x 5 2.54 mm straight header for my approval.")
part("USB4085-GF-A", "USB Type-C receptacle, through-hole", "THT (GCT USB4085)", typ="thru-hole",
     notes="Opening toward the board edge. Shell pins in solid ground pour: check hole fill. Open shell: keep "
           "liquid out, dry fully if washed.")
part("INA128P", "Instrumentation amplifier, PDIP-8 (INA128P, the P grade)", "PDIP-8 (DIP-8, 7.62 mm)",
     typ="thru-hole", ref_supplier="Texas Instruments (ti.com)",
     ref_url="https://www.ti.com/product/INA128/part-details/INA128P",
     notes="Notch (pin 1, square pad) toward the board edge with R10. No socket. NOT INA128PA (lower grade). "
           "INA128PG4 and INA128P.A = same device. 300 C / 10 s max per lead. ESD sensitive. High-impedance pins: "
           "remove all flux residue around U6/U7 and the empty R14 pads. U6 pin 2 is in a solid ground pour.")
part("0ZRM0010FF1E", "PTC resettable fuse, 100 mA hold, radial", "Radial, 5.1 mm lead spacing", typ="thru-hole",
     ref_supplier="Mouser", ref_url="https://www.mouser.com/en/ProductDetail/Bel-Fuse/0ZRM0010FF1E?qs="
     "MvPYbBWWJytN2D0%252BVsJnFg%3D%3D",
     notes="Bel Fuse (the footprint name says Bourns: ignore). Exact part only: other 100 mA PTCs are NOT "
           "equivalent. Maker: avoid contact with chemical solvents; wave peak 260 C, 10 s. SOURCING: distributors "
           "sell it by the box of 3000 and showed no stock on 2026-12-11 (LCSC C3762076): if you cannot buy small "
           "quantities, ask me before doing anything else.")
part("RS02B10R00BE12", "Wirewound resistor 10.00 Ohm +/-0.1 % 3 W, axial", "Axial, 20.32 mm lead pitch",
     typ="thru-hole", mfr="Vishay Dale", ref_supplier="Mouser",
     ref_url="https://www.mouser.com/en/ProductDetail/Vishay-Dale/RS02B10R00BE12?qs=SpUj42xpVX6K3DDlFIeufg%3D%3D",
     notes="0.1 % (B) grade only; RS02B10R00FE12 (1 %) is NOT acceptable. Form the leads symmetrically and mount "
           "the body flat, 1 mm above the board (see assembly notes PDF). Pad 2 is in a solid ground pour. Stocked in "
           "single pieces at Digi-Key, Mouser, TTI.")
part("PR02000201000FA100", "Power metal-film resistor 100 Ohm +/-1 % 2 W, copper leads", "Axial, 12.70 mm lead pitch",
     typ="thru-hole", mfr="Vishay BCcomponents", ref_supplier="Mouser (reel code PR02000201000FR500)",
     ref_url="https://www.mouser.com/en/ProductDetail/Vishay-BC-Components/PR02000201000FR500?qs="
     "TQ%252BPkV%2FoKM8pvwn7qyszKQ%3D%3D",
     notes="PR02000201000FR500 is the same resistor on a reel (packaging code only) and is acceptable. NOT the 5 % "
           "parts (...JA100, ...JR500). Mount 3 mm above the board, leaning away from U12 (see assembly notes PDF). "
           "Lacquer not resistant to aggressive fluxes and solvents: rosin flux, isopropyl alcohol only. Solder "
           "260 C / 10 s max. Mouser stocks the reel code; the ammo code has no stock.")
part("B3F-1000", "Tactile switch 6 x 6 mm, through-hole", "THT 6 x 6 mm, 4 pins (6.5 x 4.5 mm)", typ="thru-hole",
     mfr="Omron / Aratas (formerly Omron Components)", ref_supplier="Sager",
     ref_url="https://www.sager.com/product/b3f-1000-aratas/44360",
     notes="NOT WASHABLE (Omron: 'Washing: Not possible'). Solder after any board cleaning, by hand, rosin-core "
           "wire: 350 C max at the tip, 3 s max per pin, at most 2 solderings including rework, 5 min apart; no flux "
           "on the top side; do not wash afterwards. Two pins in a solid ground pour.")
part("1715747", "PCB terminal block, 4-way, 5.08 mm, screw (MKDS 1,5/ 4-5,08)", "THT 4 x 5.08 mm", typ="thru-hole",
     ref_supplier="Sager", ref_url="https://www.sager.com/product/1715747-phoenix-contact/50942",
     notes="Wire openings toward the board edge (silkscreen +15V/-15V/+5V/GND). Solder after any board cleaning "
           "(open cavities hold liquid). Pin 4 is in a solid ground pour. Screws are tightened by me (0.5-0.6 N.m).")
part("930147000", "4 mm banana socket BU 10, M6 x 0.75 thread, with two nuts", "Panel socket in 6.1 mm plated hole",
     typ="thru-hole", ref_supplier="RS Americas", ref_url="https://us.rs-online.com/product/altech-corp/930147000/70975267/",
     notes="MECHANICAL, NO SOLDER. Fit last: socket from the top; on the bottom one M6 x 0.75 nut (8 mm A/F) and "
           "a second nut to lock it; NO washers; nuts by hand, then an AF 8 wrench while holding the socket, max "
           "0.6 N.m (Hirschmann BA403). Leave the solder tail free. Contact is by the clamped collar and nut on the "
           "pads. If the sockets come without nuts, ask me before fitting; never M6 x 1.0 nuts. Model BU 10 (also listed under Altech or Pulsotronic); not BU 10 Au "
           "(930147700).")

DNS_ROW = dict(refs=["R14"], mfr="-", mpn="DNS", desc="Not fitted (U7 gain resistor position, gain = 1)",
               package="0603 (1608 metric)", type="DNS",
               notes="DO NOT FIT. No solder paste, no solder, no flux on these pads; keep them clean (high-impedance "
                     "node next to U7's gain pins).", ref_supplier="", ref_url="", lcsc="")


def lines():
    """BOM lines grouped by manufacturer part number, in designator order."""
    by = {}
    order = []
    for ln in sourcing.LINES:
        mpn = ln["mpn"]
        if mpn not in P:
            raise SystemExit(f"pcbway_parts.py: no PCBWay record for {mpn}")
        if mpn not in by:
            by[mpn] = dict(refs=[], mfr=ln["mfr"], mpn=mpn, lcsc=ln["lcsc"], modes=set())
            order.append(mpn)
        by[mpn]["refs"] += ln["refs"]
        by[mpn]["modes"].add(ln["mode"])
    out = []
    for mpn in order:
        b = by[mpn]
        rec = P[mpn]
        refs = sorted(b["refs"], key=kicad_board.natural_key)
        lcsc = b["lcsc"]
        ref_supplier = rec["ref_supplier"] or (f"LCSC {lcsc}" if lcsc else "")
        ref_url = rec["ref_url"] or (LCSC_URL.format(lcsc) if lcsc else "")
        out.append(dict(refs=refs, mfr=rec["mfr"] or b["mfr"], mpn=rec["mpn_bom"] or mpn, desc=rec["desc"],
                        package=rec["package"], type=rec["type"], notes=rec["notes"], ref_supplier=ref_supplier,
                        ref_url=ref_url, lcsc=lcsc, jlc_modes=sorted(b["modes"])))
    unused = set(P) - set(by)
    if unused:
        raise SystemExit(f"pcbway_parts.py: records for parts not in the order of record: {sorted(unused)}")
    out.sort(key=lambda r: kicad_board.natural_key(r["refs"][0]))
    out.append(dict(DNS_ROW, jlc_modes=[]))
    return out


if __name__ == "__main__":
    for r in lines():
        print(f'{",".join(r["refs"]):40s} {r["type"]:9s} {r["mfr"]:30s} {r["mpn"]}')
