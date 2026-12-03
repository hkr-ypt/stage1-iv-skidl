#!/usr/bin/env bash
# build_all.sh - regenerate every JLCPCB deliverable and the upload archive.
#
#   manufacturing/jlcpcb/scripts/build_all.sh            # offline validation
#   manufacturing/jlcpcb/scripts/build_all.sh --live     # + live JLCPCB stock / part check,
#                                                        #   placement simulation, overlays
#
#   SKIP_FAB=1 manufacturing/jlcpcb/scripts/build_all.sh ...   # keep the Gerbers and the ODB++ as they are
#                                                              # (no KiCad needed; use when the board has not changed)
#
# Order: fabrication files (KiCad 10) -> BOM/CPL -> validation -> ODB++ check ->
# assembly-notes PDF and support messages -> upload/.
# The rotation table cpl/rotation_db.json is NOT rebuilt here; refresh it with
# scripts/derive_rotation_db.py when a part number in sourcing.py changes.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$(dirname "$HERE")"
if [ "${SKIP_FAB:-0}" != "1" ]; then "$HERE/export_fab.sh"; fi
python3 "$HERE/gen_bom_cpl.py"
python3 "$HERE/validate.py" "$@"
python3 "$HERE/check_odb.py"
python3 "$OUT/procurement/scripts/write_order_docs.py"     # needs reportlab for the PDF
cd "$OUT"
rm -f upload/jlcpcb_bom.csv upload/jlcpcb_cpl.csv
cp bom/jlcpcb_bom_with_substitutions.csv cpl/jlcpcb_cpl_with_substitutions.csv upload/
rm -f upload/stage1_iv_jlcpcb_upload.zip
(cd upload && TZ=UTC zip -q -X stage1_iv_jlcpcb_upload.zip stage1_iv_gerbers.zip stage1_iv_odb.zip \
    jlcpcb_bom_with_substitutions.csv jlcpcb_cpl_with_substitutions.csv stage1_iv_assembly_notes.pdf)
echo "wrote upload/stage1_iv_jlcpcb_upload.zip:"; unzip -l upload/stage1_iv_jlcpcb_upload.zip | sed -n '4,10p'
