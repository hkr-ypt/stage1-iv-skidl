#!/usr/bin/env bash
#
# export_fab.sh - produce the fabrication files JLCPCB needs from the board of
# record, without touching it.
#
#   manufacturing/jlcpcb/scripts/export_fab.sh
#
# Needs KiCad 10 (kicad-cli and the system python's pcbnew module) and `zip`.
#
# What it does, on a temporary COPY of the project:
#   1. removes solder paste from the pads of every DNP footprint (R14), so the
#      stencil leaves those pads bare;
#   2. refills the copper pours and runs KiCad's DRC with schematic parity;
#      stops unless there are 0 errors, 0 unconnected items, 0 parity issues;
#   3. plots the nine layers JLCPCB asks for, with the settings of JLCPCB's
#      KiCad guide (RS-274X, Protel extensions, X2 + netlist attributes, 4.6 mm);
#   4. writes Excellon drill files, PTH and NPTH separate, oval holes in
#      alternate mode, millimetres, decimal, absolute origin;
#   5. checks the result (pours present, no paste on DNP pads, drill counts);
#   6. writes gerbers/, upload/stage1_iv_gerbers.zip, assembly drawings and an
#      ODB++ archive (only needed if PCBA flying-probe testing is ordered).
#
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$(dirname "$HERE")"
REPO="$(cd "$OUT/../.." && pwd)"
PY="${KICAD_PYTHON:-/usr/bin/python3}"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

command -v kicad-cli >/dev/null || { echo "kicad-cli not found (KiCad 10 required)"; exit 2; }
"$PY" -c "import pcbnew" 2>/dev/null || { echo "$PY has no pcbnew module; set KICAD_PYTHON"; exit 2; }
echo "KiCad $(kicad-cli version)"

cd "$REPO"
cp stage1_iv.kicad_pcb stage1_iv.kicad_pro stage1_iv.kicad_dru ./*.kicad_sch fp-lib-table sym-lib-table "$WORK/"
cp -r libraries "$WORK/"
cd "$WORK"

# 1. no solder paste on DNP footprints -------------------------------------
"$PY" - <<'PY'
import pcbnew
b = pcbnew.LoadBoard("stage1_iv.kicad_pcb")
done = []
for fp in b.GetFootprints():
    if not fp.IsDNP():
        continue
    for pad in fp.Pads():
        ls = pad.GetLayerSet()
        for layer in (pcbnew.F_Paste, pcbnew.B_Paste):
            if ls.Contains(layer):
                ls.RemoveLayer(layer)
        pad.SetLayerSet(ls)
    done.append(fp.GetReference())
pcbnew.SaveBoard("stage1_iv.kicad_pcb", b)
print("solder paste removed from DNP footprints:", ", ".join(sorted(done)) or "none")
open("dnp_refs.txt", "w").write("\n".join(sorted(done)))
PY

# 2. refill + DRC -----------------------------------------------------------
kicad-cli pcb drc --refill-zones --save-board --schematic-parity --all-track-errors \
    --severity-all --format json -o drc.json stage1_iv.kicad_pcb >/dev/null
"$PY" - <<'PY'
import json, sys
d = json.load(open("drc.json"))
err = [v for v in d.get("violations", []) if v["severity"] == "error"]
warn = [v for v in d.get("violations", []) if v["severity"] != "error"]
unc = d.get("unconnected_items", [])
par = d.get("schematic_parity", [])
print(f"DRC (KiCad {d['kicad_version']}, zones refilled): {len(err)} errors, {len(warn)} warnings, "
      f"{len(unc)} unconnected, {len(par)} schematic-parity issues")
for v in warn:
    print("   warning:", v["type"], "-", v["description"], "-", "; ".join(i["description"] for i in v["items"]),
          "(expected: this copy's DNP pads have no paste)" if v["type"] == "lib_footprint_mismatch" else "")
if err or unc or par:
    for v in err:
        print("   ERROR:", v["type"], v["description"])
    sys.exit("DRC is not clean: fabrication files NOT written")
PY

# 3 + 4. Gerbers and drill files -------------------------------------------
G="$WORK/gerbers"; mkdir -p "$G"
kicad-cli pcb export gerbers --check-zones \
    -l F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts \
    -o "$G/" stage1_iv.kicad_pcb >/dev/null
kicad-cli pcb export drill --format excellon --excellon-units mm --excellon-zeros-format decimal \
    --excellon-oval-format alternate --excellon-separate-th --drill-origin absolute \
    -o "$G/" stage1_iv.kicad_pcb >/dev/null
rm -f "$G"/*.gbrjob

# 5. checks -------------------------------------------------------------------
"$PY" - "$G" <<'PY'
import glob, os, re, sys
g = sys.argv[1]
need = ["F_Cu.gtl", "B_Cu.gbl", "F_Mask.gts", "B_Mask.gbs", "F_Paste.gtp", "B_Paste.gbp",
        "F_Silkscreen.gto", "B_Silkscreen.gbo", "Edge_Cuts.gm1", "-PTH.drl", "-NPTH.drl"]
have = sorted(os.path.basename(f) for f in glob.glob(g + "/*"))
miss = [n for n in need if not any(h.endswith(n) for h in have)]
if miss or len(have) != len(need):
    sys.exit(f"unexpected file set: missing {miss}, have {have}")
txt = lambda n: open(glob.glob(g + "/*" + n)[0]).read()
for n in ("F_Cu.gtl", "B_Cu.gbl"):
    regions = txt(n).count("G36*")
    print(f"{n}: {regions} filled copper regions")
    if regions < 5:
        sys.exit(f"{n} has no copper pours: zones were not filled")
dnp = [l for l in open("dnp_refs.txt").read().split() if l]
for n in ("F_Paste.gtp", "B_Paste.gbp"):
    t = txt(n)
    for ref in dnp:
        if f"TO.C,{ref}*" in t:
            sys.exit(f"{n} still has paste apertures for DNP part {ref}")
    print(f"{n}: {len(re.findall('D03[*]', t))} paste apertures, none on DNP parts {dnp}")
pth, npth = txt("-PTH.drl"), txt("-NPTH.drl")
print("PTH tools:", ", ".join(re.findall(r"T\d+C([\d.]+)", pth)))
print("PTH hits:", len(re.findall(r"^X", pth, re.M)), " NPTH tools:", ", ".join(re.findall(r"T\d+C([\d.]+)", npth)),
      " NPTH hits:", len(re.findall(r"^X", npth, re.M)))
if "TF.FileFunction,NonPlated" not in npth or "TF.FileFunction,Plated" not in pth:
    sys.exit("drill files are not marked plated / non-plated")
PY

# 6. deliverables -------------------------------------------------------------
rm -rf "$OUT/gerbers"; mkdir -p "$OUT/gerbers" "$OUT/upload" "$OUT/assembly_drawings"
cp "$G"/* "$OUT/gerbers/"
rm -f "$OUT/upload/stage1_iv_gerbers.zip"
(cd "$G" && zip -q -X "$OUT/upload/stage1_iv_gerbers.zip" ./*)
echo "wrote upload/stage1_iv_gerbers.zip ($(unzip -l "$OUT/upload/stage1_iv_gerbers.zip" | tail -1 | awk '{print $2}') files)"

kicad-cli pcb export pdf --layers F.Fab,F.SilkS,Edge.Cuts --mode-single --black-and-white \
    -o "$OUT/assembly_drawings/assembly_top.pdf" stage1_iv.kicad_pcb >/dev/null
kicad-cli pcb export pdf --layers B.Fab,B.SilkS,Edge.Cuts --mode-single --black-and-white --mirror \
    -o "$OUT/assembly_drawings/assembly_bottom_mirrored.pdf" stage1_iv.kicad_pcb >/dev/null
echo "wrote assembly_drawings/ (top; bottom as seen from the bottom)"

if kicad-cli pcb export odb --help >/dev/null 2>&1; then
    kicad-cli pcb export odb --units mm -o "$OUT/upload/stage1_iv_odb.zip" stage1_iv.kicad_pcb >/dev/null \
        && echo "wrote upload/stage1_iv_odb.zip (ODB++, for the optional PCBA flying-probe test)"
fi
cp drc.json "$OUT/reports/kicad_drc.json" 2>/dev/null || { mkdir -p "$OUT/reports"; cp drc.json "$OUT/reports/kicad_drc.json"; }
echo "done"
