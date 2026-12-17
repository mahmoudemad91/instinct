# COT-1, crowded positioning reversing: result

Registration **FX-COT1-2026-12-17**, sha256 `a643c81c15b3d8793d45085c007f10764172119670aa77a5c21b34b55138e5c6`,
10,987 bytes, frozen 2026-12-17T08:52:15Z, before any return was computed.
Run date 2026-12-17. Data: CFTC legacy COT 1986-2026, 41 files, plus Fed H.10 daily rates.

## Verdict

**Nothing.** The reversal prediction is refuted rather than unproven: pooled net expectancy is
-0.053R a trade at t -1.32 over 915 trades, the median cell is negative, the trimmed mean is negative,
the doubled-cost arm is negative, and both thresholds fail, so every pre-registered failure
condition is met.

## The lag, first, because it is the thing that manufactures fake edges in this literature

- Series: CFTC legacy futures-only annual files, `deacot1986.zip` to `deacot2026.zip`, 41 files, every
  one downloaded and hashed in this run (`data_manifest.csv`). Non-commercial long and short, total open
  interest, from the same report.
- Report-date convention: the `As of Date in Form YYYY-MM-DD` field, which is the Tuesday the positions
  describe. Publication is the Friday of that week at 15:30 America/New_York, resolved through the IANA
  tz database so the pre-2007 and post-2007 US daylight-saving rules are both handled.
- **Lag applied: entry is the first daily price observation whose date is strictly after the release's
  local New York date, which is the next business day after the Friday release.** With H.10 noon rates
  that is normally Monday's noon rate, so the effective gap from the Tuesday as-of date is 4 calendar
  days. The spec's M1 rule would have allowed 3 days 8 hours. This run uses more lag than the design
  asked for, never less.
- Checks: zero lookahead violations in 915 trades (entry date is after the release date in every one);
  795 of 915 entries are Mondays, the other 120 Tuesdays after a US Monday holiday. The spec's worked
  example reproduces exactly: the panel gives JPY 2024-01-16 open interest 213,309, long 44,180, short
  100,740, net share -0.2652, and the release for that week resolves to 2024-01-19 20:30 UTC.

## What was run

7 pairs x 2 thresholds = 14 cells, plus one pre-stated robustness variant at a 60-day hold = 21 cells,
all reported. Panel: JPY 1,948 weeks, CHF 1,946, CAD 1,948, GBP 1,948, AUD 1,811, MXN 1,649, EUR 1,459,
NZD 254 (excluded before the run, as the spec says). Prices: Federal Reserve H.10 daily noon rates from
FRED (DEXUSEU, DEXJPUS, DEXUSUK, DEXSZUS, DEXCAUS, DEXUSAL, DEXMXUS).

Signals are frequent and the one-position-at-a-time rule is binding: 3,240 signals at the primary
threshold produced 915 trades, 2,309 skipped while a position was open and 16 dropped at the end of the
price series. At the stricter threshold, 1,936 signals produced 623 trades. That is fewer than the 1,095
the spec counted, because it counted non-overlapping four-week windows per currency without the
cross-signal gate.

## Results

Pooled, net of cost, in R:

| arm | n | mean net R | t | mean ex top 1% | month-cluster bootstrap p | 95% CI |
|---|---|---|---|---|---|---|
| primary 10%, 20-day | 915 | -0.0531 | -1.32 | -0.0911 | 0.89 | -0.135 to +0.030 |
| stricter 5%, 20-day | 623 | -0.0541 | -1.10 | -0.0842 | 0.84 | -0.160 to +0.053 |
| variant 60-day, 10% | 484 | -0.1043 | -1.02 | -0.1888 | 0.82 | -0.322 to +0.119 |
| 2x cost, 10%, 20-day | 915 | -0.0570 | -1.41 | -0.0950 | 0.91 | -0.138 to +0.026 |

Win rates are 47.7 to 50.1 percent. The bootstrap resamples calendar months, so it does not assume the
cross-currency clustering away; it agrees with the naive t that the pooled mean is indistinguishable
from zero and, if anything, negative.

Per cell, mean net R a trade (t in brackets):

| pair | 10% threshold | 5% threshold |
|---|---|---|
| EURUSD | **-0.489** (-3.82), n 86 | **-0.575** (-3.60), n 59 |
| GBPUSD | +0.063 (0.61), n 139 | -0.076 (-0.64), n 97 |
| AUDUSD | -0.089 (-0.93), n 118 | -0.016 (-0.13), n 81 |
| USDJPY | -0.056 (-0.54), n 158 | -0.024 (-0.19), n 112 |
| USDCHF | +0.042 (0.42), n 155 | +0.082 (0.73), n 100 |
| USDCAD | -0.023 (-0.20), n 129 | -0.080 (-0.57), n 82 |
| USDMXN | +0.004 (0.03), n 130 | +0.108 (0.81), n 92 |

Sign consistency: 3 of 7 pairs positive at the primary threshold (sterling, franc, peso), 2 of 7 at the
stricter one (franc, peso). Median cell mean -0.023R. 5 of 14 cells positive.

By sample, pooled net R a trade:

| sample | 10% threshold | 5% threshold | 60-day variant |
|---|---|---|---|
| in-sample 1986-2016 | -0.1433 (t -3.04), n 654 | -0.1386 (t -2.33), n 444 | -0.2999 (t -2.62), n 352 |
| out-of-sample 2017-2025 | +0.1595 (t +2.02), n 241 | +0.1854 (t +2.10), n 168 | +0.4300 (t +1.94), n 124 |
| 2026, partial | +0.3364 (t +1.23), n 20 | -0.2986 (t -1.37), n 11 | +0.2199 (t 0.50), n 8 |

Five-year blocks at the primary threshold: 1990-94 -0.271, 1995-99 +0.001, 2000-04 -0.202, 2005-09
-0.147, 2010-14 -0.105, 2015-19 +0.032, 2020-24 +0.056, 2025-26 +0.412. That is a negative drift for
twenty-five years and a positive one for the last twelve, which is what noise looks like, not a
regime.

## The one significant cell is a refutation, not a discovery

EURUSD loses 0.489R a trade at t -3.82 (n 86, 29 percent win rate), and at the stricter threshold 0.575R
at t -3.60. It loses in both sub-periods (2002-08 -0.638R over 39 trades, 2009-26 -0.366R over 47) and in
both directions (crowded long -0.51R, crowded short -0.46R). A reversal trader losing on both legs means
the extreme is followed by continuation in both directions, which is momentum in EUR positioning, not
reversal.

It is reported as the refutation of the registered prediction. The registered prediction was one-sided
positive, so a large negative t is the hypothesis failing, and the opposite sign was not registered. A
momentum reading of EUR positioning would be a new registration with its own bar; nothing in this run
establishes it, and it is not offered as a lead beyond that one sentence.

## Out-of-sample is positive, and it is not a finding

Out-of-sample the pooled mean is +0.16R at t 2.02 (n 241), and six of the seven pairs are positive there
(sterling +0.45 at t 1.78, Canadian +0.33, franc +0.26, yen +0.15, Australian +0.07, peso +0.05, euro
-0.31). That is the one part of the result that is not dead, and it fails on four counts:

- the bar in force is 4.53 and the strongest out-of-sample t is 2.10; even the weaker Bonferroni
  reference for 21 cells, z 2.82, is not cleared;
- it is a subsample chosen after seeing that the full sample is negative, so it carries the selection
  that the whole pre-registration exists to prevent;
- the full sample it belongs to is negative, and the out-of-sample window is a tenth of the history;
- it inverts the pattern the programme found everywhere else. In the intraday drift work the effect was
  strong in the old sample and gone in the new one. Here the old sample is negative and the new one
  positive, which is more consistent with a 40-year noise series than with a mechanism that switched on
  in 2017.

It is recorded so that nobody later finds it and thinks it was missed. It is not a pass, and a
follow-up test on 2017-2025 alone would be a second look at the same data with a bar that no longer
means anything.

## Cost was not the binding constraint

Cost is 0.0024 to 0.0070R a trade, three to ten percent of the risk unit, because the hold is four
weeks. Break-even cost per cell, meaning the round-turn cost in basis points at which the cell's mean net
R reaches zero: EURUSD -103bp, AUDUSD -20.3bp, USDJPY -12.5bp, USDCAD -2.4bp (negative gross, so no
spread makes them work); GBPUSD +13.5bp, which is about 17 pips at the sample's average rate, USDCHF
+10.0bp, USDMXN +1.7bp. Against the 0.56 to 1.00bp actually charged, sterling and the franc clear their
cost by a factor of 17 and the peso by 1.7, so cost is not what kills them: they die on the bar, at t
0.61, 0.42 and 0.03. Doubling every cost figure moves the pooled mean from -0.0531 to -0.0570R, which is
the clearest statement available that this family is not cost-bound.

## The honest alternative: could the holding period and frequency produce anything useful in 60 days

No, independently of the statistics.

- The family generates 3.7 trades per 60 days pooled across seven pairs, 4.4 in the out-of-sample window.
  The programme's arithmetic needs 50.
- On the two pairs he actually trades it is thinner still: EURUSD 0.57 signals per 60 days, GBPUSD 0.67.
  Roughly one tradeable signal a month across both, at a 20-day hold.
- Even taking the out-of-sample edge at face value, 4.4 trades at 0.16R and 1 percent risk a trade is
  0.7 percent per 60 days. Fifty trades at the same edge would be 8 percent; that is the arithmetic the
  programme's 50-trade assumption encodes, and it needs both the frequency and the edge, neither of which
  this family has.
- At its actual frequency the family would need 1.8R a trade to make 8 percent per 60 days at 1 percent
  risk. The measured full-sample edge is negative.

So the answer to "is it slow but real" is that it is not real and it is also slow.

## Failure conditions, item by item

| condition | result | outcome |
|---|---|---|
| pooled t below 4.53 | -1.32 | fail |
| median cell mean positive | -0.023R | fail |
| pooled mean ex top 1% positive | -0.091R | fail |
| pooled mean in 2x cost arm positive | -0.057R | fail |
| pass at one threshold, fail at the other | both fail | fail |

## Deviations from the written specification

Registered in the frozen file before the run: daily H.10 bars replace the M1 entry, with one extra
business day of lag (D1); GBP coverage is 1,948 weeks from 1986, not the spec's 1,826, because the spec's
own note says its first pass missed the POUND STERLING years (D2); AUD has no ten-year hole, 1,811 weeks
from 1987, so the spec's stated reason for caution on the Australian dollar does not apply (D3); NZDUSD
excluded as specified (D4); the split is the parent's out-of-sample window 2017-2025 rather than the
spec's 1986-2005 / 2006-2015 development split (D5); one robustness variant only, a 60-day hold (D6);
cost carried in basis points with the measured pip figures pinned to it (D7).

One correction to the spec's own text that is not a deviation: its sample table gives 1,826 usable GBP
weeks and 1,809 AUD weeks. Both are artefacts of name matching, and the corrected counts are above.

## What a fail closes

By the spec's own rule, this closes the positioning data type for this programme, not just this
construction. Any second attempt on the same weekly series would be a refinement of a stopped family. A
reopening would need a different report (the TFF series rather than legacy) as its own registration with
its own bar, and that is the parent's decision, not this run's.

Also worth stating plainly: the claim in the notes file that positioning had already been "searched and
closed" was wrong in the opposite direction from what was assumed this morning. The CFTC series had
never been tested, and now it has been, and it is closed for a real reason.

## Files

- `registration_FX-COT1-2026-12-17.md` (frozen, sha256 above)
- `table1_cells.csv`: 14 cells, all-sample, in-sample, out-of-sample and 2026, with t, win rate, gross
  and break-even cost
- `table2_pooled.csv`: the four arms and their three sample splits
- `trades.csv`: every trade, 915 primary plus 623 stricter plus the 60-day and 2x-cost arms, with as-of
  date, release instant in UTC, entry and exit dates, entry price, R, gross and net in bp and in R
- `figure_cot1.png`
- `data_manifest.csv`: byte size and sha256 for all 41 COT files and all 7 price series
- `panel_raw.csv`: the parsed positioning panel
- `code.zip`: `build_panel.py`, `cot1_backtest.py`, `make_tables.py`
