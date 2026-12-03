#!/usr/bin/env bash
# make_pdfs.sh - printable PDFs of the installation guide and the cleaning SOP.
#
#   manufacturing/jlcpcb/procurement/scripts/make_pdfs.sh
#
# Needs pandoc and Node with Playwright's Chromium. The Markdown files stay the
# originals; the PDFs are convenience copies written next to them. Run again
# after editing either Markdown file.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROC="$(dirname "$HERE")"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cat > "$TMP/style.css" <<'CSS'
@page { size: A4; margin: 14mm 13mm 16mm 13mm; }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 9.6pt; line-height: 1.38; color: #111; }
h1 { font-size: 17pt; border-bottom: 2px solid #305496; padding-bottom: 3px; }
h2 { font-size: 13pt; margin-top: 18px; border-bottom: 1px solid #bbb; page-break-after: avoid; }
h3 { font-size: 11pt; margin-top: 14px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 8.6pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #bfbfbf; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #305496; color: #fff; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.6pt; background: #f2f2f2; padding: 0 2px; }
pre { background: #f2f2f2; padding: 6px; white-space: pre-wrap; font-size: 8.4pt; }
img { max-width: 100%; page-break-inside: avoid; display: block; margin: 6px auto; }
li { margin: 2px 0; }
a { color: #0563c1; text-decoration: none; }
CSS
for name in manual_installation_guide post_pcba_cleaning_sop; do
  pandoc "$PROC/$name.md" -f gfm -t html5 --standalone --embed-resources \
    --resource-path="$PROC" --css "$TMP/style.css" --metadata title="$name" \
    -V pagetitle="$(head -1 "$PROC/$name.md" | sed 's/^# //')" -o "$TMP/$name.html"
  # pandoc adds a title block from --metadata title; hide it, the document has its own heading
  sed -i 's#<header id="title-block-header">#<header id="title-block-header" style="display:none">#' "$TMP/$name.html"
done
cat > "$TMP/print.js" <<'JS'
const { chromium } = require('playwright');
(async () => {
  const [dir, out, ...names] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const n of names) {
    await page.goto('file://' + dir + '/' + n + '.html', { waitUntil: 'load' });
    await page.pdf({ path: out + '/' + n + '.pdf', format: 'A4', printBackground: true,
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: '<div style="font-size:7pt;width:100%;text-align:center;color:#666">stage1-iv &middot; ' + n +
        ' &middot; page <span class="pageNumber"></span> of <span class="totalPages"></span></div>',
      margin: { top: '14mm', bottom: '16mm', left: '13mm', right: '13mm' } });
    console.log('wrote ' + n + '.pdf');
  }
  await browser.close();
})();
JS
(cd "$TMP" && NODE_PATH="$(npm root -g 2>/dev/null)" node print.js "$TMP" "$PROC" manual_installation_guide post_pcba_cleaning_sop)
