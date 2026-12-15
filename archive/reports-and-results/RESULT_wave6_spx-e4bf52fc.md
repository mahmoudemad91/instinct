# RESULT - wave six: S&P 500 primary, Nasdaq 100 replication

Register `fresh/REGISTER_wave6_spx.md` sha256 `eaa32ef27ac36a80002366e2fa84839944bf40f2f082ac575a92569a121658f7`, frozen 07:37 before any return was computed.
In-sample table `fresh/wave6_insample.csv` sha256 `3dc91f8387aa08198cfde9a4f513fe69143d37d681630de484ab4ddf1f7dc7ca`, closed and printed before the holdout was considered.

## 1. Panels as built, and two corrections to the register

SPX 9,809 sessions 1988-01-04 to 2026-12-10, as registered. Search 6,539 to 2013-12-09, holdout 3,270 from 2013-12-10, boundaries verified against the panel dates.
NDX 10,196 sessions 1986-01-02 to 2026-12-10. The register said 10,194 and an end of 2026-12-09; both were written from expectation before the file existed. The file says 10,196 and 2026-12-10, and the file wins. Search 6,797 to 2013-06-06, holdout 3,399 from 2013-06-07.
119 NDX sessions dropped by the registered 100bp rule, 1.15%.
SPX implied yield mean 0.82bp per session, 2.08% a year, 11 days clipped at plus or minus 20bp.

A first in-sample table (`wave6_insample_DISCARDED_ndx_start.csv`, sha256 b61378cd90fb79e65960e16e9f8e11a54b3f26cd04a6612f06e4961cf1ad1f46) was discarded, not reported: the NDX panel builder left in 64 sessions from 1985-10-01 to 1985-12-31 that the register's start date excludes and the FRED validation tape does not cover, so those sessions carried no validation at all. The holdout had not been opened at that point. Everything below is the corrected run.

## 2. The in-sample table

144 cells: 8 definitions x 3 holds x 3 sides x 2 venues. Bar 4.53 from 8,238 trials at 5% family-wise.
Cells with at least 200 non-overlapping windows: 26. Below 200: 118, of which 30 have no trades at all.
Cells at or above the bar with at least 200 windows: 0.
Best net excess t among cells with at least 200 windows: 2.54 (SPX F2_n10_k1.5|both|h5).
Best plain net t among cells with at least 200 windows: 3.55.

### Every cell with at least 200 windows

| venue | cell | n | long share | gross | div | cost | net | t net | control net | excess | t excess |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NDX | F1_200|both|h21 | 313 | 0.72 | 55.38 | 0.00 | 36.61 | 18.77 | 0.43 | -39.72 | 58.49 | 1.11 |
| NDX | F1_200|both|h5 | 1319 | 0.72 | 15.97 | 0.00 | 36.64 | -20.67 | -1.95 | -39.59 | 18.92 | 1.47 |
| NDX | F1_200|long|h21 | 226 | 1.00 | 125.79 | 0.00 | 35.77 | 90.02 | 2.15 | 86.22 | 3.79 | 0.06 |
| NDX | F1_200|long|h5 | 946 | 1.00 | 32.27 | 0.00 | 34.76 | -2.49 | -0.23 | -9.47 | 6.98 | 0.47 |
| NDX | F1_200|short|h5 | 373 | 0.00 | -25.37 | 0.00 | 41.42 | -66.78 | -2.58 | -69.71 | 2.92 | 0.10 |
| NDX | F1_50|both|h21 | 320 | 0.65 | 71.32 | 0.00 | 38.70 | 32.62 | 0.77 | -39.72 | 72.34 | 1.39 |
| NDX | F1_50|both|h5 | 1349 | 0.63 | 7.17 | 0.00 | 38.78 | -31.61 | -3.04 | -39.59 | 7.98 | 0.63 |
| NDX | F1_50|long|h21 | 208 | 1.00 | 149.57 | 0.00 | 40.55 | 109.01 | 2.38 | 86.22 | 22.79 | 0.37 |
| NDX | F1_50|long|h5 | 844 | 1.00 | 29.29 | 0.00 | 38.49 | -9.20 | -0.83 | -9.47 | 0.27 | 0.02 |
| NDX | F1_50|short|h5 | 505 | 0.00 | -29.79 | 0.00 | 39.28 | -69.08 | -3.35 | -69.71 | 0.63 | 0.03 |
| NDX | F2_n10_k1.5|both|h5 | 341 | 0.42 | 18.60 | 0.00 | 43.86 | -25.26 | -1.19 | -39.59 | 14.33 | 0.64 |
| NDX | F2_n21_k1.5|both|h5 | 421 | 0.36 | 21.54 | 0.00 | 38.39 | -16.85 | -0.95 | -39.59 | 22.74 | 1.19 |
| NDX | F2_n21_k1.5|short|h5 | 268 | 0.00 | -11.40 | 0.00 | 38.14 | -49.54 | -2.59 | -69.71 | 20.16 | 0.93 |
| NDX | F4b_n21_b0.5|both|h5 | 236 | 0.64 | -26.72 | 0.00 | 39.19 | -65.91 | -2.52 | -39.59 | -26.32 | -0.97 |
| SPX | F1_200|both|h21 | 301 | 0.72 | 41.55 | 13.90 | 27.27 | 28.18 | 1.04 | -28.83 | 57.01 | 1.74 |
| SPX | F1_200|both|h5 | 1267 | 0.73 | 11.26 | 3.06 | 27.23 | -12.92 | -1.95 | -28.72 | 15.80 | 1.95 |
| SPX | F1_200|long|h21 | 216 | 1.00 | 80.00 | 29.01 | 28.03 | 80.98 | 3.55 | 73.64 | 7.34 | 0.21 |
| SPX | F1_200|long|h5 | 931 | 1.00 | 19.60 | 6.33 | 27.92 | -1.99 | -0.32 | -4.60 | 2.62 | 0.29 |
| SPX | F1_200|short|h5 | 336 | 0.00 | -11.87 | -6.02 | 25.33 | -43.21 | -2.40 | -52.84 | 9.63 | 0.50 |
| SPX | F1_50|both|h21 | 308 | 0.65 | 2.17 | 7.96 | 28.36 | -18.23 | -0.68 | -28.83 | 10.60 | 0.33 |
| SPX | F1_50|both|h5 | 1297 | 0.66 | -3.80 | 1.93 | 28.34 | -30.22 | -4.60 | -28.72 | -1.49 | -0.19 |
| SPX | F1_50|long|h5 | 849 | 1.00 | 10.46 | 6.29 | 28.64 | -11.89 | -1.92 | -4.60 | -7.29 | -0.81 |
| SPX | F1_50|short|h5 | 448 | 0.00 | -30.83 | -6.33 | 27.78 | -64.94 | -4.37 | -52.84 | -12.10 | -0.75 |
| SPX | F2_n10_k1.5|both|h5 | 305 | 0.46 | 37.70 | 0.14 | 29.54 | 8.30 | 0.60 | -28.72 | 37.02 | 2.54 |
| SPX | F2_n21_k1.5|both|h5 | 367 | 0.38 | -0.14 | -1.47 | 29.18 | -30.79 | -2.68 | -28.72 | -2.07 | -0.17 |
| SPX | F2_n21_k1.5|short|h5 | 228 | 0.00 | -20.65 | -6.58 | 30.08 | -57.31 | -5.49 | -52.84 | -4.47 | -0.36 |

### The two highest excess t in the whole table, and why neither is a qualifier

- NDX F3_n21_r0.5|short|h5: n=4 windows, long share 0.00, net 416.40bp, excess 486.11bp, excess t 2.80.
- NDX F3_n21_r0.5|both|h5: n=4 windows, long share 0.00, net 416.40bp, excess 455.99bp, excess t 2.63.

Both are F3 cells with four windows. The register has no minimum-window clause, which is a defect in it: a t of 2.8 on four trades is not evidence of anything. Every cell below 200 windows is flagged weak, matching the convention already used in the walls table, and no cell below 200 windows is a qualifier. That restriction was applied after the table was seen and can only reject, never promote, so it cannot manufacture a result.

## 3. F3 was never exercised: the frozen threshold is unreachable

Compression ratio = n-session mean true range / 252-session mean true range, measured on the search segments before any cell ran:

- SPX n=21: ratio percentiles 1/5/10/50 = 0.53 / 0.65 / 0.71 / 0.97; below 0.5 on 0.44% of sessions; signal fires on 0.5% (27 long, 2 short in 6,539).
- SPX n=63: 1st percentile 0.63; below 0.5 on 0.00% of sessions; never fires.
- NDX n=21: 0.56 / 0.65 / 0.72 / 1.00; below 0.5 on 0.22% of sessions (2 long, 19 short in 6,797).
- NDX n=63: never fires.

12 of the 144 cells are F3 and 11 of those are empty or near-empty. The threshold 0.5 sits below the first percentile of the distribution it selects from, and with non-overlapping entry sampling a 0.4% condition yields single-digit trades in 26 years. F3 as registered is not a failed family, it is an untestable one. The threshold is not moved: the register froze it, and searching it now would be a new family with a new trial count. If it is to be tested, the honest version registers the threshold from the measured distribution, the 5th percentile being about 0.65, before the run, and the parent authorises that.

## 4. Walls, with window counts

Long side, three spreads in index points per fill. A wall is the shortest hold whose net is positive.

| venue | spread | wall, net>0 | wall, t>=2 | windows at wall |
|---|---|---|---|---|
| SPX | 0.5 | 5s | 5s | 1961 |
| SPX | 1.0 | 5s | 21s | 1961 |
| SPX | 2.0 | 21s | 21s | 467 |
| NDX | 0.5 | 5s | 5s | 2039 |
| NDX | 1.0 | 5s | 21s | 2039 |
| NDX | 2.0 | 21s | 21s | 485 |

Short side, same spreads: no horizon pays on either venue. SPX short net at 5s is -36.32bp at half a point; NDX short net at 5s is -45.70bp. Both indices rose over the panels and an unconditional short pays the spread and the dividend for nothing.

For the grid: an unconditional short cannot produce a positive net on either venue, so a short cell's net says nothing on its own; only its excess over the unconditional short control, which is itself deeply negative, is informative. No short cell reached 3.0 excess t, and the only short cells above 2.0 are the four-window F3 cells.

## 5. Qualification

Zero qualifiers. Nothing on either venue reached 4.53 net excess t in sample, on any side, at any hold, with at least 200 windows.

## 6. The holdout was not opened

Both holdouts are untouched. The register opens the holdout to confirm an in-sample qualifier and there is none, so opening it would spend tape to produce a number that cannot qualify anything and would itself be a new trial. The SPX tape is the only virgin daily history left in this programme and it stays that way. If the parent wants it read anyway, it is one command, and the read goes into the count.

## 7. SPX and NDX are one fact seen twice

Recorded in the row as instructed: the two venues are views of nearly the same market. NDX agreeing with SPX is not independent replication in the sense the five currency pairs were. Nothing here was confirmed by their agreement because nothing qualified on either.

## 8. Two tooling defects found while running this

`wall.py --side short` never negated the price return or the carry: the flag reached the cost object and stopped. Every wall printed with `--side short` before tonight was a long wall wearing a short label. Fixed, with `wall_v2_backup.py` as the pre-change copy, and the short walls above are the first correct ones. No delivered artefact is affected: `wave3/wave3_walls_with_counts.csv` has no side column and was measured long-only, and `fx5/walls_carry.csv` and `fx5/walls_carry_O.csv` carry short rows that differ from their long rows, so they came from a path that applied the sign. The fix changes nothing already reported and stops the trap from biting later.

The second: the NDX panel builder ignored the register's start date on its first run, section 1. The guard is the register's own date line checked against the panel before the run, and it is now checked in code rather than by eye.

## 9. Holdout-read counts for the carry wave

Modern FX panel: 3 reads. `fx5/A_carry_holdout.csv`, `fx5/B_carry_holdout.csv`, and the walls-with-carry measurement, which ran on the full panel rather than the search window and therefore included the holdout period.

Old FX panel: 2 reads. `fx5/O_B_carry_holdout.csv` and the old-panel walls measurement on the full tape. The old panel has no Block A.

Counting basis: a read is any evaluation whose output I looked at, including a wall measurement over the full tape. The wave-three reads of the four majors belong to wave three's register and are not counted here. These counts are read from the file list and the run record, not from memory.

## 10. Files

- `fresh/REGISTER_wave6_spx.md` eaa32ef27ac36a80002366e2fa84839944bf40f2f082ac575a92569a121658f7
- `fresh/wave6_insample.csv` 3dc91f8387aa08198cfde9a4f513fe69143d37d681630de484ab4ddf1f7dc7ca
- `fresh/panels/SPX.csv`, `fresh/panels/NDX.csv`, `fresh/panels/SPX_carry_annual.csv`
- `fresh/panels/wall_<venue>_<side>_<spread>.json`, 12 files
- `fresh/wave6_insample_DISCARDED_ndx_start.csv`, the discarded first table
- `wave6.py`, `wall.py` patched, `wall_v2_backup.py`
