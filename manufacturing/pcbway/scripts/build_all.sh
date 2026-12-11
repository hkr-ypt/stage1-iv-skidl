#!/usr/bin/env bash
# build_all.sh - regenerate every PCBWay deliverable and the upload archive.
#
#   manufacturing/pcbway/scripts/build_all.sh
#   SKIP_FAB=1 manufacturing/pcbway/scripts/build_all.sh     # keep ODB++, netlist, drawings, KiCad position file
#                                                            # as they are (no KiCad needed)
#   RECALC=<path to a LibreOffice recalculation script> ...  # also store formula values in parts_to_order.xlsx
#
# Order: KiCad exports (ODB++ .tgz, IPC-D-356, assembly drawings, KiCad position file) -> the Gerber archive
# (the JLCPCB package's file, copied unchanged) -> BOM and centroid -> support messages and assembly-notes PDF
# -> owner's parts workbook -> upload archive -> checks.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$(dirname "$HERE")"
if [ "${SKIP_FAB:-0}" != "1" ]; then "$HERE/export_pcbway.sh"; fi
cp "$OUT/../jlcpcb/upload/stage1_iv_gerbers.zip" "$OUT/upload/stage1_iv_gerbers.zip"
python3 "$HERE/gen_pcbway_files.py"
python3 "$HERE/write_pcbway_docs.py"          # needs reportlab and pypdf
python3 "$HERE/build_parts_workbook.py"       # needs openpyxl
if [ -n "${RECALC:-}" ]; then
    python3 "$RECALC" "$OUT/parts/parts_to_order.xlsx" 60
else
    echo "note: open parts/parts_to_order.xlsx once in Excel or LibreOffice and save, so its formulas store values"
fi
cd "$OUT/upload"
rm -f pcbway_centroid.zip stage1_iv_pcbway_upload.zip
TZ=UTC zip -q -X pcbway_centroid.zip pcbway_centroid_top.csv pcbway_centroid_bottom.csv   # for a one-file upload slot
TZ=UTC zip -q -X stage1_iv_pcbway_upload.zip stage1_iv_gerbers.zip pcbway_bom.xlsx pcbway_centroid_top.csv \
    pcbway_centroid_bottom.csv stage1_iv_pcbway_assembly_notes.pdf stage1_iv_odb.tgz
echo "wrote upload/stage1_iv_pcbway_upload.zip:"; unzip -l stage1_iv_pcbway_upload.zip | sed -n '4,11p'
cd "$OUT"
python3 "$HERE/check_pcbway.py" --md
