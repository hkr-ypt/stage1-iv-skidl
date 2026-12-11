#!/usr/bin/env bash
#
# export_pcbway.sh - the PCBWay-specific files KiCad writes, from the board of record, without touching it.
#
#   manufacturing/pcbway/scripts/export_pcbway.sh
#
# Needs KiCad 10 (kicad-cli and the system python's pcbnew module).
#
# The Gerber archive is NOT re-plotted here: PCBWay gets the very same file the JLCPCB package made
# (manufacturing/jlcpcb/upload/stage1_iv_gerbers.zip, from manufacturing/jlcpcb/scripts/export_fab.sh),
# which the owner has already uploaded to PCBWay's quote page successfully. check_pcbway.py proves
# the copy in upload/ is byte-identical.
#
# On a temporary COPY of the project, prepared exactly as export_fab.sh prepares it (solder paste removed
# from the DNP footprint R14; copper pours refilled; DRC with schematic parity must be clean), this writes:
#   upload/stage1_iv_odb.tgz                     ODB++ in the .tgz form PCBWay's "Flying Probe Testing"
#                                                option asks for ("ODB++ (*.tgz)")
#   upload/stage1_iv_ipc356.ipc                  IPC-D-356 netlist (bare-board test reference)
#   assembly_drawings/assembly_top.pdf           F.Fab + F.Silkscreen + Edge.Cuts, as seen from the top
#   assembly_drawings/assembly_bottom_mirrored.pdf  B.Fab + B.Silkscreen + Edge.Cuts, as seen from the bottom
#   centroid/kicad_pos_reference.csv             KiCad's own position file (both sides), used by
#                                                check_pcbway.py to cross-check the centroid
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
PY

kicad-cli pcb drc --refill-zones --save-board --schematic-parity --all-track-errors \
    --severity-all --format json -o drc.json stage1_iv.kicad_pcb >/dev/null
"$PY" - <<'PY'
import json, sys
d = json.load(open("drc.json"))
err = [v for v in d.get("violations", []) if v["severity"] == "error"]
unc = d.get("unconnected_items", [])
par = d.get("schematic_parity", [])
print(f"DRC (zones refilled): {len(err)} errors, {len(unc)} unconnected, {len(par)} parity issues")
if err or unc or par:
    sys.exit("DRC is not clean: PCBWay files NOT written")
PY

mkdir -p "$OUT/upload" "$OUT/assembly_drawings" "$OUT/centroid"
rm -f "$OUT/upload/stage1_iv_odb.tgz"
kicad-cli pcb export odb --units mm --compression tgz -o "$WORK/stage1_iv_odb.tgz" stage1_iv.kicad_pcb >/dev/null
cp "$WORK/stage1_iv_odb.tgz" "$OUT/upload/stage1_iv_odb.tgz"
echo "wrote upload/stage1_iv_odb.tgz"

kicad-cli pcb export ipcd356 -o "$OUT/upload/stage1_iv_ipc356.ipc" stage1_iv.kicad_pcb >/dev/null
echo "wrote upload/stage1_iv_ipc356.ipc"

kicad-cli pcb export pdf --layers F.Fab,F.SilkS,Edge.Cuts --mode-single --black-and-white --scale 0 \
    --sketch-pads-on-fab-layers --crossout-DNP-footprints-on-fab-layers \
    -o "$OUT/assembly_drawings/assembly_top.pdf" stage1_iv.kicad_pcb >/dev/null
kicad-cli pcb export pdf --layers B.Fab,B.SilkS,Edge.Cuts --mode-single --black-and-white --mirror --scale 0 \
    --sketch-pads-on-fab-layers --crossout-DNP-footprints-on-fab-layers \
    -o "$OUT/assembly_drawings/assembly_bottom_mirrored.pdf" stage1_iv.kicad_pcb >/dev/null
echo "wrote assembly_drawings/ (top; bottom as seen from the bottom)"

kicad-cli pcb export pos --format csv --units mm --side both -o "$OUT/centroid/kicad_pos_reference.csv" \
    stage1_iv.kicad_pcb >/dev/null
echo "wrote centroid/kicad_pos_reference.csv"
echo "done"
