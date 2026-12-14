#!/usr/bin/env python3
"""Fill the "Customer Reply" column of PCBWay's BOM quotation and check that nothing else changed.

PCBWay e-mails its component quotation as an .xls (columns A-Q; "Customer Reply" is column P) and asks
for answers in that column. This script:
  1. converts the received .xls to .xlsx with LibreOffice (headless),
  2. writes order_texts.QUOTE_REPLIES into column P of the row whose *Designator matches, wraps the text
     and marks the cell light green,
  3. converts the result back to .xls (PCBWay's own format),
  4. reads both .xls files with xlrd and fails unless every cell outside column P is unchanged and every
     reply sits in its row word for word.

Usage:  python3 scripts/make_quote_reply.py [--check]
        --check: only step 4, on the files already in quote_reply/ (needs xlrd, not LibreOffice).
Needs: LibreOffice (soffice) on PATH, openpyxl, xlrd (pip install xlrd).
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import order_texts as T  # noqa: E402

DIR = os.path.join(ROOT, "quote_reply")
RECEIVED = os.path.join(DIR, T.QUOTE_RECEIVED_FILE)
REPLY = os.path.join(DIR, T.QUOTE_REPLY_FILE)
COL_DESIGNATOR, COL_REPLY = 1, 15          # B, P (0-based)
FIRST_ROW = 2                               # row 3 in Excel terms (0-based 2); row 2 is the header


def soffice(args, cwd):
    profile = tempfile.mkdtemp(prefix="lo_profile_")
    try:
        env = dict(os.environ, SAL_USE_VCLPLUGIN="svp")
        r = subprocess.run(["soffice", f"-env:UserInstallation=file://{profile}", "--headless", *args],
                           cwd=cwd, env=env, capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            raise SystemExit(f"soffice failed: {r.stderr[-500:]}")
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def build():
    from openpyxl import load_workbook
    from openpyxl.styles import Alignment, PatternFill
    work = tempfile.mkdtemp(prefix="pcbway_reply_")
    try:
        src = os.path.join(work, "quotation.xls")
        shutil.copyfile(RECEIVED, src)
        soffice(["--convert-to", "xlsx", "--outdir", work, src], work)
        wb = load_workbook(os.path.join(work, "quotation.xlsx"), rich_text=True)   # keep the red asterisks
        ws = wb.worksheets[0]
        if (ws.cell(2, COL_REPLY + 1).value or "").strip() != "Customer Reply":
            raise SystemExit("column P of the received file is not 'Customer Reply'")
        rows = {}
        for r in range(FIRST_ROW + 1, ws.max_row + 1):
            d = ws.cell(r, COL_DESIGNATOR + 1).value
            if d:
                rows[str(d).strip()] = r
        green = PatternFill("solid", fgColor="FFC6EFCE")
        for des, text in T.QUOTE_REPLIES.items():
            if des not in rows:
                raise SystemExit(f"no row with *Designator {des!r} in the received file")
            c = ws.cell(rows[des], COL_REPLY + 1)
            c.value = text
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.fill = green
        # LibreOffice writes columns O-Q as one width record; split it so that only P gets wider
        o = ws.column_dimensions["O"]
        if o.max and o.max > 15:
            q_width, o.max = o.width, 15
            ws.column_dimensions["Q"].width = q_width
        ws.column_dimensions["P"].width = 70
        for des, text in T.QUOTE_REPLIES.items():   # grow a row only if the answer needs more lines than it has
            r = rows[des]
            need = 13.0 * (len(text) // 78 + 1) + 4
            have = ws.row_dimensions[r].height or 15
            if need > have:
                ws.row_dimensions[r].height = need
        mid = os.path.join(work, "reply.xlsx")
        wb.save(mid)
        soffice(["--convert-to", "xls:MS Excel 97", "--outdir", work, mid], work)
        shutil.copyfile(os.path.join(work, "reply.xls"), REPLY)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(f"wrote quote_reply/{T.QUOTE_REPLY_FILE}")


def _looks(book, sh, r, c):
    """What a reader sees of a cell apart from its text: fill colour and which characters are red/bold."""
    if r >= sh.nrows or c >= sh.ncols:
        return (None, frozenset(), frozenset())
    xf = book.xf_list[sh.cell_xf_index(r, c)]
    fill = book.colour_map.get(xf.background.pattern_colour_index)
    v = sh.cell_value(r, c)
    text = v if isinstance(v, str) else "#"   # a number counts as one character (its digits may differ in float noise)
    runs = sh.rich_text_runlist_map.get((r, c)) or [(0, xf.font_index)]
    red, bold = set(), set()
    for k, (start, fi) in enumerate(runs):
        end = runs[k + 1][0] if k + 1 < len(runs) else len(text)
        f = book.font_list[fi]
        rng = range(start, end)
        if book.colour_map.get(f.colour_index) == (255, 0, 0):
            red.update(rng)
        if f.bold:
            bold.update(rng)
    return (fill if fill not in ((255, 255, 255),) else None, frozenset(red), frozenset(bold))


def check():
    import xlrd
    ba = xlrd.open_workbook(RECEIVED, formatting_info=True)
    bb = xlrd.open_workbook(REPLY, formatting_info=True)
    a, b = ba.sheet_by_index(0), bb.sheet_by_index(0)
    merged_hidden = {(r, c) for r0, r1, c0, c1 in a.merged_cells for r in range(r0, r1) for c in range(c0, c1)
                     if (r, c) != (r0, c0)}
    problems = []
    nrows = max(a.nrows, b.nrows)
    ncols = max(a.ncols, b.ncols)

    def val(sh, r, c):
        return sh.cell_value(r, c) if r < sh.nrows and c < sh.ncols else ""

    replied = {}
    for r in range(nrows):
        for c in range(ncols):
            va, vb = val(a, r, c), val(b, r, c)
            if c == COL_REPLY and r >= FIRST_ROW:
                if vb != "":
                    replied[str(val(b, r, COL_DESIGNATOR)).strip()] = vb
                if va not in ("", vb):
                    problems.append(f"row {r + 1}: PCBWay's own text in Customer Reply was overwritten")
                continue
            same = va == vb or (isinstance(va, float) and isinstance(vb, float) and abs(va - vb) < 1e-6)
            if not same:   # (LibreOffice recalculates PCBWay's total formulas: float noise only)
                problems.append(f"{xlrd.colname(c)}{r + 1}: {va!r} -> {vb!r}")
            if (r, c) not in merged_hidden and _looks(ba, a, r, c) != _looks(bb, b, r, c):
                problems.append(f"{xlrd.colname(c)}{r + 1}: highlight or red/bold text changed")
    if replied != T.QUOTE_REPLIES:
        missing = set(T.QUOTE_REPLIES) ^ set(replied)
        differ = [d for d in set(T.QUOTE_REPLIES) & set(replied) if T.QUOTE_REPLIES[d] != replied[d]]
        problems.append(f"replies differ from order_texts.QUOTE_REPLIES: missing/extra {sorted(missing)}, "
                        f"text differs {sorted(differ)}")
    if problems:
        print("FAIL\n  " + "\n  ".join(problems[:30]))
        return False
    print(f"PASS  reply file = received file except column P (values, fills, red and bold text); {len(replied)} replies "
          f"({', '.join(sorted(replied))}) as in order_texts.QUOTE_REPLIES")
    return True


if __name__ == "__main__":
    if "--check" not in sys.argv:
        build()
    sys.exit(0 if check() else 1)
