# JLCPCB manufacturing package: stage1-iv

Everything needed to order the board of record (`stage1_iv.kicad_pcb`) from
JLCPCB as PCB fabrication plus assembly, and to reproduce every file here.
Nothing in this directory changes the design sources, and nothing has been
submitted to JLCPCB.

**Start with [`order_configuration.md`](order_configuration.md).** It walks
the JLCPCB quote page field by field and says what to select, what to
upload and what to paste.

## What is here

| Path | What it is |
|---|---|
| `order_configuration.md` | The ordering guide: every field of the quote page, the two remark texts, the later steps, and the decisions left to you |
| `manufacturing_notes.md` | The remark texts again with the reason for each sentence, and the messages to send after ordering |
| `bringup_checklist_mapping.md` | Every item of `docs/bringup_checklist.md` mapped to who does it now |
| `reports/manufacturing_readiness.md` | Audit: fabrication limits, surface finish, cleaning, soldering, inspection, what was run |
| `reports/unresolved_issues.md` | Open decisions, things that cannot be verified from outside JLCPCB, accepted risks |
| `reports/kicad_drc.json` | KiCad 10 DRC of the fabrication copy (zones refilled, schematic parity) |
| `upload/` | **The files to upload**: `stage1_iv_gerbers.zip`, the BOM/CPL pairs, `stage1_iv_odb.zip`, and all of them in `stage1_iv_jlcpcb_upload.zip` |
| `gerbers/` | The same Gerber and drill files, unzipped, for a viewer |
| `bom/jlcpcb_bom.csv`, `cpl/jlcpcb_cpl.csv` | Strict pair: only exact or specification-meeting parts in JLCPCB stock (108 parts) |
| `bom/jlcpcb_bom_with_substitutions.csv`, `cpl/jlcpcb_cpl_with_substitutions.csv` | The same plus three proposed substitutions (111 parts): use only after approving them |
| `bom/customer_install*.csv` | The parts JLCPCB does not fit, per variant |
| `bom/bom_validation.md`, `cpl/cpl_validation.md` | Generated validation reports |
| `cpl/overlay_top.png`, `cpl/overlay_bottom.png` | JLCPCB's library footprints placed per the CPL, drawn over the board's pads |
| `cpl/rotation_db.json` | Per-part rotation and origin offsets, derived from JLCPCB's library |
| `component_sourcing/sourcing.py` | The sourcing table: which part number goes on which reference, and why |
| `component_sourcing/component_availability.md` | Generated: class, assembly mode and stock of every part, read live |
| `assembly_drawings/` | Fab-layer drawings with every reference designator (51 are not on the silkscreen) |
| `scripts/` | The tools below |

There are no separate "PCB settings" and "PCBA settings" files: both are
sections of `order_configuration.md`, so that there is one place to keep
right.

## Reproducing

```bash
manufacturing/jlcpcb/scripts/build_all.sh --live
```

runs, in order:

| Script | Needs | Does |
|---|---|---|
| `scripts/export_fab.sh` | KiCad 10 (`kicad-cli`, `pcbnew`), `zip` | On a temporary copy: strips paste from DNP pads, refills pours, runs DRC with parity, plots Gerbers and drill files with JLCPCB's settings, checks them, writes `gerbers/`, `upload/`, assembly drawings, ODB++ |
| `scripts/gen_bom_cpl.py` | Python 3 only | BOM and CPL in JLCPCB's formats from the board, `sourcing.py` and `rotation_db.json`. `--check` fails if the committed files are stale |
| `scripts/validate.py` | Python 3; `--live` needs network and matplotlib | Consistency checks; with `--live` re-reads every part on jlcpcb.com (part number, class, stock for `--qty` boards), simulates JLCPCB's placement and redraws the overlays; rewrites the generated reports |

Separately:

| Script | Does |
|---|---|
| `scripts/derive_rotation_db.py` | Rebuilds `cpl/rotation_db.json` from JLCPCB's library footprints (run after changing a part number). `--check` compares the committed table with the live library. |
| `scripts/jlc_part.py C12345 ...` | Prints what jlcpcb.com says about a part number |
| `scripts/kicad_board.py`, `scripts/write_reports.py` | Library modules used by the above |

To change a part: edit `component_sourcing/sourcing.py`, run
`derive_rotation_db.py`, then `build_all.sh --live`.

**Do not regenerate the CPL with a name-based tool** (KiCad's position
file, the Fabrication Toolkit, kicad-jlcpcb-tools). Their rotation tables
go by KiCad footprint name; JLCPCB's library draws several of the part
numbers used here the other way round, and eight polarised capacitors and
U10 would come out turned (`cpl/cpl_validation.md`).

## Sources of the JLCPCB facts

JLCPCB's help centre, capabilities page, price page and the quote page's
own tooltip texts, read on 2026-12-02; the page capture supplied on
2026-12-01. Footprint orientation data: JLCEDA/EasyEDA Official Library
(https://lceda.cn/ , https://easyeda.com), read at run time; only pad-centre
coordinates are used and none are stored here.
