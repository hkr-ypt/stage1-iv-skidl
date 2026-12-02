"""Sourcing table for the JLCPCB assembly BOM — the single source of truth
read by scripts/gen_bom_cpl.py and scripts/validate.py.

One entry per BOM line. Fields:
  refs      reference designators (must exist on the board, each exactly once)
  comment   text for the BOM "Comment" column (value + the spec that matters)
  package   short package name for the BOM "Footprint" column
  lcsc      JLCPCB / LCSC part number of the part to be placed
  mpn, mfr  what that number is (checked live by scripts/validate.py --live)
  mode      "jlcpcb"    in the assembly BOM/CPL: exact part or meets the
                        design's generic specification, in JLCPCB stock
            "subst"     an APPROVED SUBSTITUTION for an exact part that is
                        not in JLCPCB stock. The owner approved all three
                        on 2026-12-02; they are placed like any other part
            "customer"  not placed by JLCPCB; installed after delivery
  exact     LCSC code of the exact design part when `lcsc` is a substitute
            or the part is customer-installed (for pre-ordering), else None
  why       one line of reasoning
"""

def L(refs, comment, package, lcsc, mpn, mfr, mode="jlcpcb", exact=None, why=""):
    return dict(refs=refs.replace(" ", "").split(","), comment=comment,
                package=package, lcsc=lcsc, mpn=mpn, mfr=mfr, mode=mode,
                exact=exact, why=why)

LINES = [
    # ---- polarised capacitors -------------------------------------------
    L("C1", "10uF 25V tantalum", "CASE-B_3528", "C7194", "TAJB106K025RNJ", "Kyocera AVX",
      why="MnO2 tantalum 10 uF 25 V case B on +5V_RAW"),
    L("C2,C29", "10uF 16V tantalum", "CASE-B_3528", "C7193", "TAJB106K016RNJ", "Kyocera AVX",
      why="MnO2 tantalum (ESR 2.8 ohm keeps the LD1117 output stable); 3.3 V and 5 V rails"),
    L("C17,C18", "10uF 35V polymer tantalum TCJB106M035R0200E", "CASE-B_3528", "C6880185",
      "TCJB106M035R0200", "Kyocera AVX",
      why="exact part: maker's data sheet says the PN without the trailing E is the identical product; MSL 3, reflow only"),
    L("C5,C6", "100uF 50V electrolytic 8x10.5", "CP_Elec_8x10.5", "C700843", "50SGV100M8X10.5", "Rubycon",
      why="design asks >= 25 V on the +/-15 V rails; 50 V part in the same 8 x 10.5 mm can"),
    L("C7", "100uF 35V electrolytic 6.3x7.7", "CP_Elec_6.3x7.7", "C125975", "UWT1V101MCL1GS", "Nichicon",
      why="design asks >= 16 V on +5VA; same 6.3 x 7.7 mm can"),
    L("C8", "100uF 16V electrolytic 6.3x5.4", "CP_Elec_6.3x5.4", "C37308", "RVT1C101M0605", "Honor Elec",
      why="design asks >= 10 V on +3V3D; same 6.3 x 5.4 mm can"),
    # ---- MLCC -----------------------------------------------------------
    L("C11,C12,C20,C21,C22,C23", "100nF 50V X7R", "0603", "C14663", "CC0603KRX7R9BB104", "YAGEO",
      why="on the +/-15 V rails: 50 V X7R 10 %"),
    L("C10,C13,C28,C30,C31,C34,C35,C36,C37,C38,C41,C42,C44,C45,C46", "100nF", "0603", "C14663",
      "CC0603KRX7R9BB104", "YAGEO", why="unmarked 100 nF: X7R >= 16 V (C42 on VBUS >= 25 V); the 50 V part covers all"),
    L("C47", "100nF 16V X7R 10%", "0603", "C14663", "CC0603KRX7R9BB104", "YAGEO",
      why="heartbeat pump: X7R, 10 % required; 50 V 10 % part"),
    L("C48", "470nF 16V X7R 10%", "0603", "C1623", "CL10B474KA8NNNC", "Samsung Electro-Mechanics",
      why="heartbeat pump reservoir: X7R 10 %, 25 V"),
    L("C9", "4.7uF 10V X7R", "0603", "C389010", "GRM188Z71C475KE21D", "Murata Electronics",
      why="REF5025 output capacitor: X7R as specified, 16 V"),
    L("C43", "4.7uF 10V X5R", "0603", "C19666", "CL10A475KO8NNNC", "Samsung Electro-Mechanics",
      why="STM32 VCAP1: X5R 16 V"),
    L("C40", "1uF", "0603", "C15849", "CL10A105KB8NNNC", "Samsung Electro-Mechanics",
      why="VDDA (3.3 V logic rail, X5R allowed there): 50 V X5R"),
    L("C39", "4.7uF", "0805", "C1779", "CL21A475KAQNNNE", "Samsung Electro-Mechanics",
      why="+3V3D: 25 V X5R"),
    L("C3,C4", "100nF", "0805", "C49678", "CC0805KRX7R9BB104", "YAGEO", why="X7R 50 V"),
    L("C15,C16", "100nF 50V X7R", "0805", "C49678", "CC0805KRX7R9BB104", "YAGEO", why="+/-15 V at U5: 50 V X7R"),
    L("C14", "0.01uF", "0805", "C1710", "CL21B103KBANNNC", "Samsung Electro-Mechanics",
      why="U5 ILIM node to -15 V: 10 nF X7R 50 V"),
    L("C19", "100pF", "0603", "C14858", "CL10C101JB8NNNC", "Samsung Electro-Mechanics", why="C0G 50 V"),
    L("C24,C25", "1nF", "0603", "C163508", "CL10C102JB8NNNC", "Samsung Electro-Mechanics",
      why="ADC input filter: C0G required"),
    L("C26,C27", "18pF", "0603", "C1647", "CL10C180JB8NNNC", "Samsung Electro-Mechanics", why="crystal load: C0G 5 %"),
    L("C32,C33", "20pF", "0603", "C1648", "CL10C200JB8NNNC", "Samsung Electro-Mechanics", why="crystal load: C0G 5 %"),
    L("C49", "10nF 50V C0G 5%", "0805", "C97905", "GRM2195C1H103JA01D", "Murata Electronics",
      why="U5 output network: must be C0G"),
    # ---- precision resistors: one thin-film series ----------------------
    L("R1,R2,R32,R33", "10.0k 0.1%", "0603", "C95204", "RT0603BRD0710KL", "YAGEO", why="thin film 0.1 % 25 ppm/C"),
    L("R3,R5", "2.49k 0.1%", "0603", "C861299", "RT0603BRD072K49L", "YAGEO", why="thin film 0.1 % 25 ppm/C"),
    L("R4,R6", "20.0k 0.1%", "0603", "C723637", "RT0603BRD0720KL", "YAGEO", why="thin film 0.1 % 25 ppm/C"),
    L("R11", "35.7k 0.1%", "0603", "C861344", "RT0603BRD0735K7L", "YAGEO", why="thin film 0.1 % 25 ppm/C"),
    L("R12,R13", "40.2k 0.1%", "0603", "C723489", "RT0603BRD0740K2L", "YAGEO", why="thin film 0.1 % 25 ppm/C, 75 V"),
    # ---- general resistors ----------------------------------------------
    L("R8", "10k", "0603", "C510087", "ESR03EZPF1002", "ROHM Semiconductor",
      why="U5 E/S pull-up may carry 70-96 mW: 0.25 W anti-surge 0603 instead of a 0.1 W part at its limit"),
    L("R19,R20,R21,R22", "10k", "0603", "C25804", "0603WAF1002T5E", "UNI-ROYAL", why="1 % 0.1 W"),
    L("R15,R16,R17,R18", "100R", "0603", "C22775", "0603WAF1000T5E", "UNI-ROYAL", why="1 %"),
    L("R23,R36", "1k", "0603", "C21190", "0603WAF1001T5E", "UNI-ROYAL", why="1 %"),
    L("R24,R25", "5.1k", "0603", "C23186", "0603WAF5101T5E", "UNI-ROYAL", why="1 %"),
    L("R26,R27", "22R", "0603", "C23345", "0603WAF220JT5E", "UNI-ROYAL", why="1 %"),
    L("R28,R29,R34,R37", "100k", "0603", "C25803", "0603WAF1003T5E", "UNI-ROYAL", why="1 % (R37 needs 1 %)"),
    L("R35", "1M", "0603", "C22935", "0603WAF1004T5E", "UNI-ROYAL", why="1 %"),
    L("R31", "0R", "0805", "C17477", "0805W8F0000T5E", "UNI-ROYAL", why="thick-film jumper, AGND-DGND star link"),
    L("R38", "100R", "0805", "C844813", "CRCW0805100RFKEAHP", "Vishay",
      why="0.5 W pulse-proof 0805: 0.14 W in a sustained oscillation exceeds a standard 0.125 W part"),
    L("R7", "348k 1%", "1206", "C247288", "1206W4F3483T5E", "UNI-ROYAL", why="sets the U5 current limit: 1 %"),
    L("R9", "10R 1% 0.5W", "1206", "C511457", "CRCW120610R0FKEAHP", "Vishay", why="pulse-proof 1206 rated 0.75 W with good heat sinking; meets the 0.5 W requirement"),
    L("R39", "620R 1% 0.25W", "1206", "C17973", "1206W4F6200T5E", "UNI-ROYAL", why="U12 LED string resistor"),
    # ---- diodes, LED, ferrites ------------------------------------------
    L("D1,D2,D3,D4", "1N4148W", "SOD-123", "C81598", "1N4148W", "ST(Semtech)",
      why="sense clamps; maker is Semtech Electronics (Hong Kong), listed by JLCPCB as ST(Semtech)"),
    L("D5", "SMBJ15CA", "SMB", "C78809", "SMBJ15CA", "Littelfuse", why="bidirectional 600 W TVS"),
    L("D6", "BAT54S", "SOT-23", "C47546", "BAT54S,215", "Nexperia", why="heartbeat charge-pump diode pair"),
    L("D8,D9", "MBR0540", "SOD-123", "C21353", "MBR0540T1G", "onsemi", why="dead-rail clamps"),
    L("LED1", "LED yellow-green 571nm", "LED_0805", "C98221", "LTST-C170KGKT", "Lite-On",
      why="AlInGaP yellow-green, VF 1.9-2.4 V at 20 mA: lights from 3.3 V through 1 k (an InGaN green would not)"),
    L("FB1,FB2", "BLM21PG221SN1D", "0805", "C85840", "BLM21PG221SN1D", "Murata Electronics", why="exact part"),
    # ---- ICs ------------------------------------------------------------
    L("U1", "LD1117S33TR", "SOT-223", "C86781", "LD1117S33TR", "STMicroelectronics", why="exact part"),
    L("U2", "REF5025AIDGKT", "VSSOP-8", "C75881", "REF5025AIDGKT", "Texas Instruments",
      why="exact part (C2156492 REF5025AIDGKR is the same device on a larger reel if this code runs out)"),
    L("U4", "DAC8552IDGKR", "VSSOP-8", "C136020", "DAC8552IDGKR", "Texas Instruments", why="exact part"),
    L("U8", "ADS1256IDBR", "SSOP-28", "C28186", "ADS1256IDBR", "Texas Instruments", why="exact part"),
    L("U9", "STM32F411RET6", "LQFP-64", "C94355", "STM32F411RET6", "STMicroelectronics", why="exact part; MSL 3"),
    L("U10", "USBLC6-2SC6", "SOT-23-6", "C7519", "USBLC6-2SC6", "STMicroelectronics", why="exact part"),
    L("U11", "TMUX1101DBVR", "SOT-23-5", "C1852057", "TMUX1101DBVR", "Texas Instruments", why="exact part"),
    L("U12", "TLP176AM", "SO6-4", "C5370540", "TLP176AM(TPL,E", "TOSHIBA", why="exact part"),
    L("Y2", "8MHz 18pF HC-49S SMD", "HC-49S-SMD", "C596837", "ABLS-8.000MHZ-B2-T", "Abracon",
      why="fundamental, CL 18 pF, ESR <= 80 ohm: inside the design's 12-18 pF / 80 ohm window; +/-20 ppm at 25 C, +/-50 ppm over -20..+70 C"),
    # ---- through-hole parts JLCPCB hand-solders ---------------------------
    L("U5", "OPA547T", "TO-220-7", "C138711", "OPA547T", "Texas Instruments",
      why="exact part (stagger-formed leads); hand-soldered by JLCPCB"),
    L("J2", "Header 1x5 2.54mm", "PinHeader_1x05_P2.54", "C2935911", "DZ254R-11-05-63", "DEALON", why="generic 1x5 straight header"),
    L("J3", "USB4085-GF-A", "USB-C_GCT_USB4085", "C7095263", "USB4085-GF-A", "Global Connector Technology", why="exact part"),
    # ---- substitutions approved by the owner on 2026-12-02 ----------------
    L("U3", "OPA2277U (higher grade of OPA2277UA)", "SOIC-8", "C485984", "OPA2277U/2K5", "Texas Instruments",
      mode="subst", exact="C962986",
      why="OPA2277UA (C962986, C24460, C179908) has zero stock; OPA2277U is the same device in TI's tighter grade"),
    L("D7", "BZT52B24 2% (MCC)", "SOD-123", "C507293", "BZT52B24-TP", "MCC",
      mode="subst", exact="C3737372",
      why="Vishay BZT52B24-E3-08 (C3737372) has zero stock; MCC part is the same +/-2 % grade, 410 mW"),
    L("Y1", "7.68MHz 20pF HC-49S SMD", "HC-49S-SMD", "C5265772", "HY7680M49SSMDOB2R20", "Huiyuan",
      mode="subst", exact="C518086",
      why="every 7.68 MHz HC-49S SMD crystal with CL <= 18 pF that JLCPCB lists has zero stock; this one is CL 20 pF, ESR 60 ohm"),
    # ---- installed by the customer after delivery -----------------------
    L("U6,U7", "INA128P", "DIP-8", "", "INA128P", "Texas Instruments", mode="customer", exact="C1348601",
      why="exact part has zero JLCPCB stock (the lower-grade INA128PA is not an approved substitute)"),
    L("F1,F2", "0ZRM0010FF1E", "PTC radial 5.1mm", "", "0ZRM0010FF1E", "Bel Fuse", mode="customer", exact="C3762076",
      why="exact part has zero JLCPCB stock; other makers' 100 mA PTCs have a lower minimum resistance than the fault analysis assumes"),
    L("SW1", "Tact switch 6x6 mm (Omron B3F-1000 or sealed B3W-1000)", "SW_PUSH_6mm", "", "B3F-1000", "Omron Electronics",
      mode="customer", exact="C93157",
      why="not washable (Omron: 'Washing: Not possible'); fitted after the board has been cleaned, as the bring-up checklist requires; the sealed B3W-1000 has 1 in stock"),
    L("J1", "MKDS 1,5/4-5,08 (Phoenix 1715747)", "TerminalBlock_4P_5.08", "", "1715747", "Phoenix Contact",
      mode="customer", exact="C5443561",
      why="in stock at JLCPCB, but the bring-up checklist fits J1 after the wash (the terminal block traps liquid); four joints"),
    L("R10", "10.0R 0.1% 3W RS02B10R00BE12", "Axial P20.32", "", "RS02B10R00BE12", "Vishay Dale", mode="customer",
      why="not in the JLCPCB library; needs symmetric lead forming and flat mounting 1 mm above the board"),
    L("R30", "100R 1% 2W PR02000201000FA100", "Axial P12.7", "", "PR02000201000FA100", "Vishay", mode="customer",
      why="not in the JLCPCB library (only the forbidden 5 % version is); must be mounted 3 mm above the board, leaning away from "
          "U12; bought as PR02000201000FR500, the reel code of the same resistor (procurement/component_sourcing_report.md)"),
    L("J4,J5,J6,J7", "4 mm banana socket BU 10, M6 x 0.75", "panel jack", "", "930147000", "Hirschmann Test & Measurement",
      mode="customer",
      why="clamped socket, fitted last; the design names no part: chosen from the maker's drawing "
          "(procurement/component_sourcing_report.md), mounting stack in procurement/manual_installation_guide.md section 5"),
]

# On the board but never a BOM line: reason shown in the reports.
NOT_PARTS = {
    "R14": "DNP by design (U7 gain = 1); pads stay empty, solder paste removed from the stencil data",
    **{f"TP{i}": "bare test pad, no component" for i in range(1, 9)},
    **{f"H{i}": "mounting hole, no component" for i in range(1, 4)},
}

# Other JLCPCB listings the reports mention; re-read by `validate.py --live`.
ALSO_CHECK = {
    "C24460": "OPA2277UA/2K5 (exact U3 part, reel)",
    "C179908": "OPA2277UA/2K5E4 (exact U3 part)",
    "C24668": "OPA2277U (same device as the approved U3 part C485984, tube packaging; not in the BOM)",
    "C2156492": "REF5025AIDGKR (U2: same device as C75881 on another reel)",
    "C1348460": "INA128PG4 (U6/U7 exact device, other ordering code)",
    "C28937": "INA128PA (lower grade; not used)",
    "C1986495": "ABLS-7.680MHZ-D-4-Y-T (Y1: 18 pF, 100 ohm)",
    "C5729136": "HCM497680000BBET (Y1: 12 pF, 100 ohm)",
    "C469122": "B3W-1000 (sealed, washable 6 x 6 mm tact switch for SW1)",
    "C1365099": "PR02000201000JA100 (the 5 % PR02 the design forbids for R30)",
}
