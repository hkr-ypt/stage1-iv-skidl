#!/usr/bin/env bash
# build_all.sh - regenerate every JLCPCB deliverable and the upload archive.
#
#   manufacturing/jlcpcb/scripts/build_all.sh            # offline validation
#   manufacturing/jlcpcb/scripts/build_all.sh --live     # + live JLCPCB stock / part check,
#                                                        #   placement simulation, overlays
#
# Order: fabrication files (KiCad 10) -> BOM/CPL -> validation -> upload/.
# The rotation table cpl/rotation_db.json is NOT rebuilt here; refresh it with
# scripts/derive_rotation_db.py when a part number in sourcing.py changes.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$(dirname "$HERE")"
"$HERE/export_fab.sh"
python3 "$HERE/gen_bom_cpl.py"
python3 "$HERE/validate.py" "$@"
cd "$OUT"
cp bom/jlcpcb_bom.csv bom/jlcpcb_bom_with_substitutions.csv cpl/jlcpcb_cpl.csv cpl/jlcpcb_cpl_with_substitutions.csv upload/
rm -f upload/stage1_iv_jlcpcb_upload.zip
(cd upload && zip -q -X stage1_iv_jlcpcb_upload.zip stage1_iv_gerbers.zip stage1_iv_odb.zip \
    jlcpcb_bom.csv jlcpcb_cpl.csv jlcpcb_bom_with_substitutions.csv jlcpcb_cpl_with_substitutions.csv)
echo "wrote upload/stage1_iv_jlcpcb_upload.zip:"; unzip -l upload/stage1_iv_jlcpcb_upload.zip | sed -n '4,9p'
