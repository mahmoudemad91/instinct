# Cell-count inventory: what the files can and cannot support

**Read-only.** No test run, no cell added, no parameter searched, no register schema designed. This lists what
exists on disk that records a cell-level result, what each file sums to, and exactly where the files fail to
meet the documented counts. Sources: the 267 CSVs and the trade files under `/downloads`, the 764-row
`trial_ledger.csv`, and the decision record for the documented counts.

---

## Headline numbers

| quantity | number | what it is |
|---|---|---|
| files carrying cell-level results | 54 | 44 counted, 10 excluded as duplicates of cells counted elsewhere |
| cells evidenced on disk, deduplicated | **2,127** | distinct parameterisations across 44 families |
| cells if every cell-level row is counted with no dedupe | 2,785 | the number a naive row count produces |
| cells stated in the ledger prose, distinct families | 1,726 | 28 rows state a count; restatements and false positives removed |
| documented running counts | 5,771 -> 6,214 -> 6,654 | 8 Dec 04:32, 9 Dec 00:05, 9 Dec evening |
| documented cells with no on-disk evidence | **4,527** | 6,654 less the 2,127 evidenced |
| the inherited block, 7 to 8 December | **~4,540** | ~1,231 to 5,771, itemised nowhere, no files |

**The floor answer, stated plainly: the recoverable cells do not reach 5,854.** On-disk evidence supports
**2,127 cells**, so the files fix no floor under a recalibration above 4.30. The largest defensible count
from on-disk evidence is 2,127, which would give a bar of 4.0700. That number must not be used,
and the reason is in section 6: a missing file does not un-run a test.

---

## 1. What counts as a cell here, and four kinds of evidence

A cell is one distinct parameterisation inside a family that was run and reported: one instrument with one
lookback and one exit, not one trade. The files record cells in four shapes, and a count that does not
separate them goes wrong immediately.

1. **One row per cell.** A statistic table: `orb_grid_results2.csv` has 333 rows and 333 cells. Count the rows.
2. **Two rows per cell.** A table split by training and held-out halves: `xsec_rank_results.csv` has 8 rows and
   4 cells. Halve it.
3. **One file per cell.** `mirrorfix_*.csv` is 36 files and 36 cells; `fade_hour_H0..H11` is 12 files and 12
   cells. Count the files.
4. **Trade-level files.** These are the trap. A row is a trade, so the cell count is the number of distinct
   parameter tuples, and only if the columns you group on are parameters. `sr_gbpusd.csv` has 3,712 distinct
   values of `depth_bp`, but `depth_bp` is the measured depth of each trade, not a parameter, so that file
   holds 2 cells, not 3,712. `hist_step1_trades.csv` looks like 1,948 cells until you see `entry_sd` and
   `exit_sd` are dates. `sweep_trades.csv` really does hold a parameter grid, and gives 49 cells.

A second trap is re-analysis. `ordinary_day_cells.csv` (256 rows) and `audit_9dec_cells.csv` (278 rows, 139
cells) are the same cells measured again on a filter or in an audit. Counting them adds cells that were
never run twice. Both are listed and excluded.

---

## 2. Every file that carries cell-level results

| cells | file | how counted | family |
|---|---|---|---|
| 333 | `systems/orb_grid_results2.csv` | one row per cell | ORB extension, 37 instruments x 3 x 3 |
| 256 | `systems/ordinary_day_cells.csv` | one row per cell | Sweep, ordinary-day re-analysis (excluded: re-analysis of the sweep cells on an ordinary-day filter) |
| 189 | `systems/orb_fade_results.csv` | one row per cell | ORB fade, 21 instruments x 3 x 3 |
| 139 | `audit_9dec_cells.csv` | two rows per cell (train, held out) | 9 Dec re-audit of families A-E (excluded: re-audit of cells already counted in fam_*.csv) |
| 126 | `systems/orb_grid_results.csv` | one row per cell | ORB London grid, 14 instruments x 3 widths x 3 exits |
| 112 | `systems/ordinary_day_cells2.csv` | one row per cell | Sweep bracket, ordinary-day re-analysis (excluded: re-analysis of the bracket cells on an ordinary-day filter) |
| 108 | `systems/intraday_mom_results.csv` | one row per cell | Intraday momentum, pair x w1 x w2 x arm |
| 108 | `systems/fam_e_results.csv` | one row per cell | Family E |
| 96 | `systems/intraday_rev_results.csv` | one row per cell | Intraday reversion, pair x k x s x exit |
| 72 | `systems/daily_rev_results.csv` | one row per cell | Daily mean reversion, pair x k x hold |
| 72 | `systems/sweep_bracket_cells.csv` | one row per cell | Sweep bracket |
| 72 | `systems/sweep_fix4pm_cells.csv` | one row per cell | Sweep fix 4pm |
| 72 | `systems/sweep_reclaim_cells.csv` | one row per cell | Sweep reclaim |
| 72 | `systems/sweep_round_cells.csv` | one row per cell | Sweep round number |
| 72 | `systems/sweep_vwap_cells.csv` | one row per cell | Sweep VWAP |
| 72 | `systems/sweep_vwap2_cells.csv` | one row per cell | Sweep VWAP2 |
| 58 | `systems/elliott_results.csv` | one row per cell | Elliott wave count, pair x N |
| 54 | `systems/fix_reversal_cells.csv` | one row per cell | Fix reversal, pair x side x H x k |
| 54 | `systems/sweep_daily_fade_cells.csv` | one row per cell | Sweep daily fade |
| 49 | `systems/sweep_trades.csv` | 13,648 rows, 49 distinct cells | Sweep base grid, pair x k x side x skip x exit |
| 46 | `systems/fam_d_results.csv` | one row per cell | Family D |
| 36 | `systems/fam_a_results.csv` | one row per cell | Family A |
| 36 | `systems/fam_a2_results.csv` | one row per cell | Family A2 |
| 36 | `systems/mirror_grid_results.csv` | one row per cell | Mirror grid, 4 pairs x 3 widths x 3 exits |
| 36 | `systems/mirror_fixed_all36.csv` | one row per cell | Mirror grid, same 36 cells re-tabulated (excluded: duplicate of mirror_grid_results.csv) |
| 36 | `systems/mirrorfix_*.csv` | one file per cell | Mirror fix, one file per cell (excluded: duplicate of the mirror grid cells) |
| 32 | `systems/orb_atr_trades.csv` | 42,968 rows, 32 distinct cells | ORB ATR variant, pair x exit reason (excluded: trade-level re-cut of the ORB family, not separable from the grids) |
| 32 | `systems/hourly_cont_results.csv` | one row per cell | Hourly continuation, pair x k |
| 32 | `systems/overnight_split.csv` | one row per cell | Overnight and intraday session split |
| 30 | `systems/weekday_trades.csv` | 17,242 rows, 30 distinct cells | Weekday effect, name x day of week |
| 29 | `systems/donchian_20_10.csv` | one row per cell | Donchian 20/10 |
| 29 | `systems/donchian_55_20.csv` | one row per cell | Donchian 55/20 |
| 24 | `systems/intraday_rev_neighbours.csv` | one row per cell | Intraday reversion neighbours |
| 24 | `systems/fam_c_results.csv` | one row per cell | Family C |
| 14 | `systems/orb_gate.csv` | 30,235 rows, 14 distinct cells | ORB gate, pair x exit reason (excluded: gated re-analysis of the same ORB cells) |
| 12 | `systems/multipair_results.csv` | one row per cell | Multipair daily reversion |
| 12 | `systems/reclaim_multi_cells_drop2023.csv` | one row per cell | Reclaim multi, drop-2023 re-run (excluded: same cells re-run on a shorter window) |
| 12 | `systems/fade_hour_paired.csv` | one row per cell | Fade, hour of day |
| 12 | `systems/fade_hour_H*.csv` | one file per cell | Fade, per-hour trade files (excluded: duplicate of the 12 hour cells) |
| 10 | `systems/turn_of_month.csv` | 1,810 rows, 10 distinct cells | Turn of month, name x sym x kind |
| 9 | `systems/usdjpy_orb_nine_cells.csv` | 35,994 rows, 9 distinct cells | ORB, USDJPY nine cells (excluded: subset of the 126-cell London grid) |
| 9 | `systems/reclaim_multi_cells.csv` | one row per cell | Reclaim multi |
| 8 | `systems/fam_bc_results.csv` | one row per cell | Family B/C |
| 8 | `systems/weekend_gap_trades.csv` | 7,018 rows, 8 distinct cells | Weekend gap, pair x arm |
| 6 | `systems/mtf_formA.csv` | 25,788 rows, 6 distinct cells | MTF form A |
| 6 | `systems/pre2005_trades.csv` | 461 rows, 6 distinct cells | Pre-2005 replication, pair |
| 5 | `systems/gold_orb_trades.csv` | 18,963 rows, 5 distinct cells | Gold ORB variants |
| 4 | `systems/xsec_rank_results.csv` | two rows per cell (train, held out) | Cross-sectional rank reversion |
| 4 | `systems/eurusd_clock_results.csv` | two rows per cell (train, held out) | EURUSD clock |
| 4 | `systems/trades_intraday.csv` | 7,210 rows, 4 distinct cells | Intraday legs, leg x instrument |
| 2 | `harness/outputs/claim_C2_trades.csv` | 782 rows, 2 distinct cells | Claim C2 |
| 2 | `systems/multiday_rev_trades.csv` | 16,762 rows, 2 distinct cells | Multi-day reversal, arm |
| 1 | `systems/mtf_formB_16L.csv` | one row | MTF form B, 16L |
| 1 | `systems/mtf_formB_24h.csv` | one row | MTF form B, 24h |

Union of the counted files: **2,127 cells**. Excluded duplicates total 658 rows.

---

## 3. The counts the record states, and whether a file corroborates them

39 of the 764 ledger rows contain a cell-count phrase and 28 state a usable distinct count; the rest report
a verdict without saying how many cells it covers. That is the core of why the count is not auditable: the
ledger records outcomes, and the count lives in the prose of a minority of rows. Four phrases that look like
cell counts are not: a year, a trial id, a defect-check tally, and a restatement of the same grid in a later
row.

| trial | cells stated | family | corroboration | evidence |
|---|---|---|---|---|
| T543 | 126 | ORB London grid | **exact** | orb_grid_results.csv, 126 rows |
| T549 | 333 | ORB extension | **exact** | orb_grid_results2.csv, 333 rows |
| T550 | 189 | ORB fade | **exact** | orb_fade_results.csv, 189 rows |
| T548 | 108 | intraday momentum | **exact** | intraday_mom_results.csv, 108 rows |
| T559 | 96 | intraday reversion | **exact** | intraday_rev_results.csv, 96 rows |
| T558 | 72 | daily reversion | **exact** | daily_rev_results.csv, 72 rows |
| T605 | 54 | fix reversal | **exact** | fix_reversal_cells.csv, 54 rows |
| T564 | 32 | 8 pairs x 4 k | **exact** | hourly_cont_results.csv, 32 rows |
| T565 | 29 | 29 pairs, one cell each | **exact** | donchian_20_10.csv, 29 rows |
| T568 | 29 | 29 pairs, 20-day channel | **exact** | donchian_55_20.csv, 29 rows |
| T572 | 12 | multipair reversion | **exact** | multipair_results.csv, 12 rows |
| T567 | 116 | overnight/intraday split | **partial** | 32 of the 116 run; the row says only the 8 majors were run |
| T420 | 18 | sweep and reclaim prereg | **ambiguous** | nearest file reclaim_multi_cells.csv has 9 |
| T499 | 18 | 16:00-19:00 window family | **ambiguous** | no file with 18 cells |
| T566 | 74 | channel N 10 and 20 | **ambiguous** | no cell file with 74 rows |
| T562 | 24 | three crosses x 4 k | **ambiguous** | no cell file with 24 rows |
| T646 | 112 | cost-basis re-run | **ambiguous** | no cell file with 112 rows |
| T702 | 24 | ATR by hold | **ambiguous** | fam_a_results.csv has 36, not 24 |
| T704 | 24 | family A | **ambiguous** | fam_a_results.csv has 36, not 24 |
| T612 | 36 | reclaim continuation mirror | **ambiguous** | three files have 36 cells; cannot tell which |
| T619 | 36 | fix move reversion | **ambiguous** | as above |
| T620 | 36 | fix move continuation | **ambiguous** | as above |
| T634 | 36 | 4 pairs x 3 x 3 | **ambiguous** | as above |
| T551 | 20 | weights x risk grid | **absent** | simulation grid, no cell table |
| T553 | 25 | weights x risk, training only | **absent** | simulation grid, no cell table |
| T554 | 24 | three-arm grid | **absent** | simulation grid, no cell table |
| T557 | 8 | three-arm at two risks | **absent** | simulation grid, no cell table |
| T659 | 15 | risk ladder | **absent** | simulation grid, no cell table |

| status | families | cells |
|---|---|---|
| exact | 11 | 1,080 |
| partial | 1 | 116 |
| ambiguous | 11 | 438 |
| absent | 5 | 92 |
| **total** | **28** | **1,726** |

One caveat on the exact matches, because it is the point of the whole exercise. Where two files share the
same cell count the assignment is arithmetic only, and T565 and T568 are the case in point: two files of 29
rows (`donchian_20_10.csv`, `donchian_55_20.csv`), two ledger rows each stating 29 cells, and no key that
says which is which. A third family, `elliott_results.csv`, is also 29 pairs x 2 N. So even the eleven
"exact" rows are exact in the arithmetic and not in the attribution.

**1,080 of 1,726 record-stated cells are corroborated exactly by a file.** The other
646 are ambiguous, partial or absent. And even the exact ones were matched by
arithmetic, not by a link. No cell-level result file carries a trial id: the only files keyed to trial ids
are the ledger, its index, `gate_dependents.csv` and the 9 Dec audit extract, and none of them carries a
cell count per cell. The 126 matched because 14 x 3 x 3 is 126, not because anything connects T543 to
`orb_grid_results.csv`.

---

## 4. Where the totals fail to meet the documented counts

The documented count went 1,231 (7 Dec, last figure) -> 5,771 (8 Dec 04:32) -> 5,786 -> 5,804 -> 6,214
(9 Dec 00:05) -> 6,654 (9 Dec evening). Against that:

| step | cells | on-disk evidence | gap |
|---|---|---|---|
| documented by 7 Dec evening | ~1,231 | present in the files, but not separable by date | not attributable |
| the 7 to 8 December jump | **~4,540** | **none** | **the whole block** |
| added 8 to 9 December | 883 | ORB 126 + extension 333 + fade 189 = 648, plus the day's other families | small |
| documented total | 6,654 | 2,127 | **4,527** |

**The files cannot be dated.** Two of the 2,127 cells sit in a file last written on 7 December and 2,125 in
files last written on 9 December. File timestamps therefore cannot attribute a cell to a run date, so the
split above between cells run before and after 8 December comes from the record alone, not from the files.
A register has to carry the run date per cell, because the files never will.

**The unrecoverable block, marked as such.** Between the last count on 7 December (~1,231) and the first on
8 December (5,771) about 4,540 cells appear. The only explanation in the record is the phrase "before me":
the figure was inherited from a predecessor register. No document itemises those cells, no file on disk
contains them, and no family name survives for most of them. This is not an oversight in the inventory:
it is a real hole in the record, and it is the single largest component of the gap. Any register built from
today's files cannot recover it, so the count can be certified only downwards from the record, never upwards
from the files.

---

## 5. What the record states, family by family, against the files

The file side gives 2,127 cells. The prose side gives 1,726, of which 1,080 are
already inside the file count. The 646 that are not are the whole problem: they may be
inside the file count under a name I could not match, or they may be cells whose file is gone, or they may
be simulation cells that were never strategy cells at all (the five absent families, 92 cells, are
challenge-simulation grids rather than parameterisations of a rule). So the combined evidence base is
between 2,127 and 2,773 cells, and the width of that interval is itself the
finding: it is the amount of the record that cannot be checked.

---

## 6. The floor, and what it does not license

| count basis | cells | bar at 5 percent one-sided |
|---|---|---|
| cells evidenced on disk, deduplicated | 2,127 | 4.0700 |
| cells stated in the ledger prose | 1,726 | 4.0211 |
| every cell-level row, no dedupe | 2,785 | 4.1324 |
| 4.30 becomes the correct threshold at | 5,855 | 4.3000 |
| last documented count | 6,654 | 4.3283 |

Three statements, in order of importance.

1. **The files do not fix a floor above 4.30.** 2,127 auditable cells is below the 5,855 at which 4.30
   becomes the right number, so no recalibration can be anchored on file evidence alone.
2. **They also do not license a lower bar.** A missing file does not un-run a test. The count measures how
   many parameterisations were run, and the record says 6,654 were run; the files evidence 2,127 of them.
   Computing the bar on 2,127 would relax the threshold because the evidence was lost, which is the
   opposite of the direction a correction should ever run. A bar of 4.07 is available arithmetically and is
   not available as a defensible threshold.
3. **The count that governs is the count of tests run, and it is documented rather than auditable.** That is
   why the recalibration in T764 needs a register before it needs a number, and why the register has to
   record the tests that were run rather than only the files that survive.

---

## 7. What a register has to reconcile to

Targets, not a schema, since the schema is with the discovery agent.

| target | number | why it is the target |
|---|---|---|
| cells with a cell-level file | 2,127 | the part that can be rebuilt today without the record |
| cells the record states with an exact file match | 1,080 | the part where record and file already agree |
| cells the record states with no exact match | 646 | where the register has to make a decision, not a lookup |
| cells with neither a file nor a stated count | unknown | the largest part: most of the 764 rows state no count |
| cells in the inherited block | ~4,540 | unrecoverable from the files; the register must mark it, not guess it |

Three structural facts the designer needs. **No cell-level file is keyed to a trial id**, so every match
above was made by arithmetic on the parameter shape; a register that does not add that key will leave the
same gap. **No file carries a usable run date**: 2,125 of the 2,127 cells sit in files rewritten on
9 December. And **the row count is not the cell count**: the ledger held 482 rows when the trial count was
above 5,800.

---

## 8. Limits of this inventory

- Read-only and file-based. I counted what is on disk under `/downloads`; I did not search the cloud
  browser profile, mail attachments or any store outside this filesystem, so a file held elsewhere would
  not appear here.
- The 10 exclusions are judgement calls, each stated with its reason in section 2. The largest are the
  ordinary-day re-analysis (368 rows), the 9 Dec re-audit (139 cells) and the per-cell mirror files (36).
  Including all of them raises the total to 2,785 and changes no conclusion, because the
  question is whether the files reach 5,855 and the answer is the same either way.
- Cell counts for trade-level files depend on identifying which columns are parameters. Where that is
  genuinely ambiguous I excluded the file rather than guessing, and said so.

Counting and table generation: `/downloads/systems/make_cell_inventory_doc.py`, which reads every file it
lists and can be re-run to reproduce every number here. The earlier probe is `systems/cell_inventory.py`.
