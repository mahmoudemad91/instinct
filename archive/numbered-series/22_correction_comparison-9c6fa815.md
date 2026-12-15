# The corrected book: what changed, and how much of it is the clock

Run 8 December 2026, 23:12, on `corrected_orb_2005_2025-26aac70c.csv` (10,808 rows) with the 2025
block from `corrected_2025_514_with_keep-3b7c7023.csv`. Working directory
`/downloads/systems_program/corrected_run/`; raw outputs `00_rowdiff.txt` through
`06_task2_strict.txt`. Method unchanged from the published run: same scripts, same 244 monthly
starts, same 179-business-day runway, same 95% bootstrap over start years with seed 7 and 10,000
reps.

## The finding that governs the rest: this is not the published book on a corrected clock

The published book was three different measurements stitched together. The corrected book is one
intraday replay across all twenty-one years. That shows up in the row diff by source:

| block | rows | published | corrected | delta |
|---|---|---|---|---|
| 2005-2014 (`hist_pairR`) | 5,142 | +300.25R | +453.19R | **+152.94** |
| 2015-2024 (`trade_list`) | 5,141 | +351.80R | +448.97R | **+97.17** |
| 2025 (`m1_2025`) | 512 | +12.64R | -12.64R | **-25.28** |
| total on common keys | 10,795 | +657.70R | +881.52R | +223.82 |

The 2005-2014 line is the one that matters. In the published book those rows carry `reason = 'na'`,
no entry time, no exit time and no gross R: they are a daily-bar approximation in which the clock
plays no part at all. In the corrected book all 5,142 of them carry an entry price, a stop, a risk
per unit and an exit reason (2,624 clock, 2,516 stop). That block is an intraday replay replacing a
daily-bar approximation, and it contributes +152.94R, **68% of the total improvement.**

The 2015-2024 block is the broker's own trade record in the published book and a replay in the
corrected book, which is the 36.3% entry-price reproduction the parent already reported. It adds
+97.17R.

So: the corrected numbers are the reconstruction, and the change from the published numbers is
mostly a change of measurement, not a change of clock. Nothing below should be read as "the clock
correction raised the pass probability".

## The baseline the corrected book gives

| | published | corrected |
|---|---|---|
| filtered trades | 3,740 | 3,715 |
| total net R | +1,521.90R | +1,657.88R |
| mean R per trade | +0.4069R | +0.4463R |
| share of trades positive | 40.7% | 49.4% |
| daily standard deviation | 1.7666R | **1.6682R** |
| one R as % of equity (0.75%/sd) | 0.4245% | **0.4496%** |

The corrected book is calmer, so the cap rises 5.9% and every position is that much larger. Some of
the improvement in the pass probabilities below is that, not the trades.

Twenty-five fewer filtered trades: 13 rows in the corrected book have no key in the published book
and therefore no `prior_R`, so they fall out of the filter. They are 1, 1, 4, 2, 3 and 2 across
2019, 2020, 2022, 2023, 2024 and 2025.

## The curve

One total clock covering both phases, firm's phase structure, 244 monthly starts:

| horizon | published | corrected | change |
|---|---|---|---|
| 60 d | 7.4% [4.0, 11.1] | **12.3% [7.8, 17.2]** | +4.9 pts |
| 90 d | 23.8% [18.0, 29.8] | 26.6% [20.6, 32.5] | +2.8 |
| 120 d | 36.5% [29.1, 43.9] | 39.3% [31.3, 46.8] | +2.8 |
| 180 d | 58.6% [52.0, 64.8] | 63.1% [53.3, 72.5] | +4.5 |
| 250 d | 81.1% [72.5, 88.9] | 82.4% [73.8, 90.5] | +1.3 |

30 of 244 starts pass at 60 days, against 18 before.

**What survives and what does not.** The 250-day figure survives comfortably: 81.1% sits well inside
the corrected interval. The 60-day figure does not survive unchanged: the published 7.4% is below
the corrected interval's lower bound of 7.8%, and 12.3% is above the published interval's upper
bound of 11.1%. The two intervals overlap only in the sliver between 7.8 and 11.1.

The other members, corrected: timeout 86.9 / 71.7 / 58.6 / 34.4 / 15.2%, inactivity 0.8 / 1.6 / 2.0 /
2.5 / 2.5%, daily breach 0.0% and static breach 0.0% at every horizon. Median business days to pass
34 / 45 / 54 / 70 / 89.

One clock per phase at 43 business days each: **25.0% [18.6, 31.3]** against 26.2% [19.8, 32.9].
Lower, and the intervals overlap heavily. This is the one place the correction moved a number down.

Continuous floor, upper bound: 15.2 / 31.6 / 43.9 / 66.8 / 84.8%.

## The ceiling table, pointwise reading

One R = 0.4496% of equity for every variant, no variant larger than baseline at any time:

| variant | pass | 95% CI | worst day | max drawdown |
|---|---|---|---|---|
| V0 baseline | 12.3% | [7.8, 17.2] | -2.47% | -6.14% |
| V1 | 7.8% | [4.2, 11.9] | -2.47% | -5.27% |
| V2 | 11.9% | [7.4, 16.8] | -2.47% | -6.13% |
| V3 | 1.6% | [0.0, 5.1] | -2.47% | -6.14% |
| V4 | 12.3% | [7.8, 17.2] | -2.47% | -6.14% |
| V5 | 2.9% | [0.4, 6.1] | -1.31% | -4.94% |
| V6 | 3.7% | [1.2, 6.8] | -1.85% | -4.60% |
| V7 | 6.6% | [3.3, 9.9] | -2.47% | -6.14% |

No variant beats baseline, and every daily and static breach is 0.0%.

**A defect found while running this.** `task2_strict.py` could not execute from the current source:
it `exec`s `task2_sizing.py` up to `def calibrate`, and `boot` is defined after `calibrate`, so the
strict table has been unreproducible from the source as it stands. The exec split is now fixed in
both the working copy and the source. The table above is from the fixed script. Any earlier strict
table should be treated as coming from an older build of `task2_sizing.py`.

## The 2025 line

+60.4610R on the same 144 keys, from +40.5282R. Verified independently here: the corrected book's
2025 rows filtered by the stored `prior_R` give 144 rows and +60.4610R, matching the running agent's
file to the fourth decimal.

The caveat travels with it and does not get separated from it: the paired per-trade delta has t of
+0.79, 44 trades improve against 53 that get worse, and one trade (2025-08-22 GBPUSD, a 9.0-pip
opening range against a 2025 median of 22.2) is +11.36R of the +19.93R. The concentration finding
also still applies: the median trade in the block is -1.0214R and the best five are 88.2% of the
total. In the whole book 2025 is 2.7% of the total R.

## Two numbers the parent should not lean on

The corrected unfiltered 2025 is -14.7870R against +10.9527R, which makes the filter look more
valuable after the correction. It rests on the same 144 rows and the same t of +0.79.

The rise in the 60-day figure is not attributable to the clock. It is attributable to the
reconstruction, and the largest single contributor to that reconstruction is the replacement of the
2005-2014 daily-bar block with an intraday replay.

## Provenance

Inputs: `/downloads/corrected_orb_2005_2025-26aac70c.csv`,
`/downloads/corrected_2025_514_with_keep-3b7c7023.csv`,
`/downloads/corrected_2025_filtered_144-ad4a14e3.csv`, `prior_R` merged from
`/downloads/systems_program/orb_regime_trades_plus2025.csv`, calendar from
`/downloads/orb_hist_daily-c86caa1d.csv`. Scripts run unmodified except the `task2_strict.py` exec
fix. Outputs: `corrected_run/00_rowdiff.txt`, `01_task1.txt`, `ci_methods_out.txt`,
`curve_ci_out.txt`, `0task2_sizing_out.txt`, `06_task2_strict.txt`.

---

# Validation of the 2005-2014 block, and the 2015-2025 slice

Added 8 December 2026, 23:14, in answer to the four questions.

## 1. What data backs the 2005-2014 intraday replay

The HistData M1 archives at `/downloads/data/hist/`, the same vendor files that sit under
2015-2025. Both pairs are present for every year 2005-2025, twenty-one files each, no missing year.
Bar counts per pair per year:

| year | GBPUSD bars | GBPJPY bars |
|---|---|---|
| 2005 | 311,285 | 351,749 |
| 2006 | 308,908 | 357,367 |
| 2007 | 306,749 | 361,037 |
| 2008 | 332,166 | 367,169 |
| 2009 | 354,177 | 365,748 |
| 2010 | 348,662 | 367,107 |
| 2011 | 349,322 | 364,068 |
| 2012 | 371,795 | 371,767 |
| 2013 | 370,761 | 371,326 |
| 2014 | 368,915 | 370,154 |
| 2015-2025 | 322k-373k | 322k-372k |

Coverage is continuous, not thinner in the early years: 2005-2007 run 306-361k bars, 2012 onwards
368-373k. The two dips are 2005 (311k GBPUSD) and 2023 (322k both pairs, a known archive gap that
year, and outside this block). Every year starts and ends with a normal session stamp, for example
2005 opening at 2005-01-03 01:48 and closing at 2005-12-29 16:57.

## 2. Does the block pass the clock checks

The Friday-close stamp test, run on the early years:

| year | last Friday bar in January | in July |
|---|---|---|
| 2008 | 16:57 | 16:59 |
| 2011 | 16:59 | 16:59 |
| 2014 | 16:59 | 16:59 |
| 2019 (control) | 16:59 | 16:59 |

Same signature as 2019: a stamp that does not move with the season, which a fixed UTC-5 frame cannot
produce. So the early archives carry the same New York-local-with-DST clock as the later ones, and
the same flat +5h step lands them on London local.

**2005 is the one exception and should not be leaned on:** its last Friday bar in January prints
23:56 and in July 16:30. Its bar count is normal, but its boundary stamps are not reliable, so the
season test cannot be run on that year.

## 3. What the replay was actually run on, proved from the book itself

A daily-bar row cannot be turned into an entry price, a stop and an exit reason without intraday
data. The corrected book's 2005-2014 rows were tested against the archives directly: for each row,
the high and low of the 08:00-09:00 London window were taken from the raw M1 bars, and the book's
entry price compared with them.

| year | pair | entry equals 08:00-09:00 London extreme | entry equals 07:00-08:00 London extreme |
|---|---|---|---|
| 2005 | GBPUSD | 220 of 253 (87%) | 7 of 253 (3%) |
| 2005 | GBPJPY | 237 of 255 (93%) | 12 of 255 (5%) |
| 2009 | GBPUSD | 221 of 258 (86%) | 2 of 258 (1%) |
| 2009 | GBPJPY | 230 of 257 (89%) | 3 of 257 (1%) |
| 2013 | GBPUSD | 230 of 257 (89%) | 0 of 257 (0%) |
| 2013 | GBPJPY | 231 of 256 (90%) | 0 of 256 (0%) |
| 2014 | GBPUSD | 228 of 258 (88%) | 0 of 258 (0%) |
| 2014 | GBPJPY | 225 of 258 (87%) | 0 of 258 (0%) |

Two conclusions. The 2005-2014 block is built from those archives, not from daily bars and not from
a different vendor. And it is on the **corrected** clock: the 08:00-09:00 London window, not the
07:00-08:00 window the old panel ran in summer. The 7-14% that do not match are the book's
gap-entry convention, where the entry is taken at the open when it is worse than the range extreme.

## 4. The 2015-2025 slice alone

Same corrected book, same method, same 179-business-day runway, window restricted to 2015-2025 so
the 2005-2014 block is excluded entirely. 124 monthly starts, 1,661 filtered trades, daily sd
1.6593R, cap 0.4520%.

| horizon | published book, 2015-2025 | corrected book, 2015-2025 | full corrected book, 2005-2025 |
|---|---|---|---|
| 60 d | 8.1% [4.0, 12.1] | **10.5% [4.5, 17.2]** | 12.3% [7.8, 17.2] |
| 90 d | 25.8% [16.9, 35.2] | 25.0% [17.2, 32.6] | 26.6% [20.6, 32.5] |
| 120 d | 38.7% [28.2, 48.2] | 40.3% [28.8, 51.5] | 39.3% [31.3, 46.8] |
| 180 d | 65.3% [58.9, 72.7] | 64.5% [49.1, 78.8] | 63.1% [53.3, 72.5] |
| 250 d | 84.7% [76.6, 92.2] | 83.9% [73.5, 93.5] | 82.4% [73.8, 90.5] |

The decomposition of the full-book 60-day move from 7.4% to 12.3%:

- the 2015-2025 slice accounts for 8.1% to 10.5%, **+2.4 points**, on an interval that spans
  [4.5, 17.2] against the published [4.0, 12.1], so not distinguishable from the published figure
- the 2005-2014 block accounts for the remaining **+1.8 points**

And on the slice, every horizon from 90 days out is essentially unchanged: 25.0 against 25.8,
40.3 against 38.7, 64.5 against 65.3, 83.9 against 84.7. Only the 60-day figure moves, and it moves
inside the noise.

If a 60-day figure is quoted from the corrected book, the defensible one is **10.5% [4.5, 17.2] on
2015-2025**, not 12.3%.
