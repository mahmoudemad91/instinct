# Post-entry behaviour of the frozen USDJPY opening-range cell

Measurement of what the price path does after this rule's entries. 12 December 2026.

**Every figure here is conditional on the rule having fired.** The population is the sessions and
directions this cell chose, so these are properties of the rule's entries, not of USDJPY. A random
entry at the same time and in the same direction is a different object and is not described here.

Nothing in this document is a strategy, a variant, or a selection. No exit rule is evaluated and no
rule is derived. Where the path implies something about holding or taking profit, it is stated as an
implication and left there.

A figure carrying the three headline distributions is attached separately as
post_entry_fig_12dec.png: excursions by horizon, time to peak, and the barrier ladder with its check.

## 1. Population, data, conventions

- Legs in the register: 5,347. Measured: 5,347. Excluded: none.
- Design decade 2005-2015: 2,788 legs, where orb=90 and eh=16 were chosen. Held-out decade
  2016-2025: 2,559 legs, the only decade no parameter of this cell was chosen on.
- Two axes that are easy to confuse, kept apart here. A family's held-out decade is where its own
  parameters were not fitted, which for this cell is 2016-2025. The programme's cumulative look
  count is a different axis: 2016-2025 is spent at programme level because many families have read
  it. Neither can be derived from the other, and this document labels the first axis only.
- Price panel, two sources and no overlap between them. 2000-05-30 to 2025-03-21: HistData one-minute
  USDJPY from a public mirror, 8,393,156 bars. 2025-03-24 to 2025-12-31: the search loop's slice,
  289,743 bars, already London wall clock. Zero-range bars inside the London session 2.1 percent on the
  HistData leg and 1.0 percent on the slice, against this programme's 15 percent rejection threshold.
  The oldest years are the weakest: 6 to 10 percent zero-range in 2005-2011, under 0.5 percent from 2012.
- Clock: the panel's stamps are naive New York plus five hours, not UTC. Chain used: naive = stamp
  minus 5h, localise America/New_York, convert Europe/London. Equivalent to shifting the session
  window by (NY DST minus London DST) hours, which is +1 in the March and late-October mismatch
  windows and -1 in the years when London changes before New York.
- Reconciliation against the cell's own output, in three parts. The 90-minute range recomputed from
  the panel reproduces the logged stop price on 5,347 of 5,347 legs. The last bar's close reproduces
  the logged exit price on all clock-exit legs within 1e-5. The exit reason reproduces on 5,344 of
  5,347; the three exceptions are legs whose low or high sits exactly on the stop, so the touch is a
  tie. On the 199 legs that come from the 2025 slice the figures are 199 of 199 stops, 199 of 199 exit
  reasons and 135 of 135 clock-exit prices within 1e-5. The panel, the clock and this engine are
  confirmed against the engine that produced the register.
- A third path, independent of both implementations: three legs, one from each end of the sample and
  one in the middle, were recomputed by hand from the raw bars, outside both engines. Excursions, peak
  time and peak value matched the per-trade file exactly on all three, including the leg whose peak
  falls on the final bar of its session. Two implementations can share a misunderstanding; a hand
  computation on the raw data cannot.
- One difference worth stating rather than hiding: the register fills a stop exactly at the stop
  price, while the frozen spec's section 6 fills at the worse of the stop and that bar's open. My
  panel is sparser than the one the register was built on (25.7 percent of these legs have fewer
  than 470 minutes in the session, against 0 by the cell's own coverage rule), so on 91 legs my first
  touching bar opens beyond the stop and fills worse. Taken literally that is 0.0037R per leg less,
  19.6R over the sample. I do not read it as a defect in the register: a denser panel usually has a
  bar that touches the stop without opening through it. No distribution in this document uses a fill
  price. Entry, stop, risk and exit are the register's own; only the path between them is measured.
- R is the leg's own risk, entry to stop. Horizons are measured from the entry minute, window
  truncated at the 15:59 close with the truncated count reported. The entry bar is included; the
  variant excluding it moves the median full-path MFE by 0.000R and the MAE by
  0.003R, so the convention is immaterial here.
- Stop-first on ambiguous bars. Ambiguous bars are counted in table 3 and are 4 to 7 across the
  whole sample, so the convention is not carrying any of the result.
- Two independent implementations of every field agree to 1e-9 on all 5,347 legs.

## 2. Excursions after entry

Median and quartiles of the maximum favourable excursion (MFE) and maximum adverse excursion (MAE),
in R, measured from entry. Full path means to the 15:59 close.

| horizon | legs | MFE p25 | MFE p50 | MFE p75 | MFE p90 | MAE p10 | MAE p25 | MAE p50 | MAE p75 | censored |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 min | 5,347 | 0.09 | 0.19 | 0.35 | 0.57 | -0.42 | -0.27 | -0.16 | -0.09 | 15 |
| 30 min | 5,347 | 0.12 | 0.26 | 0.47 | 0.78 | -0.54 | -0.37 | -0.21 | -0.11 | 27 |
| 1 hour | 5,347 | 0.16 | 0.34 | 0.63 | 1.03 | -0.75 | -0.49 | -0.28 | -0.14 | 61 |
| 2 hours | 5,347 | 0.22 | 0.47 | 0.86 | 1.43 | -1.07 | -0.70 | -0.39 | -0.19 | 159 |
| 4 hours | 5,347 | 0.33 | 0.72 | 1.33 | 2.26 | -2.00 | -1.16 | -0.61 | -0.29 | 881 |
| full path | 5,347 | 0.42 | 0.91 | 1.70 | 2.87 | -2.69 | -1.57 | -0.79 | -0.36 | - |

Per decade, medians only, because the question is whether the distribution transfers out of the
decade the parameters were chosen on:

| horizon | MFE p50 design | MFE p50 held out | MAE p50 design | MAE p50 held out |
|---|---|---|---|---|
| 15 min | 0.20 | 0.18 | -0.17 | -0.15 |
| 30 min | 0.27 | 0.24 | -0.22 | -0.20 |
| 1 hour | 0.36 | 0.32 | -0.29 | -0.27 |
| 2 hours | 0.49 | 0.44 | -0.40 | -0.38 |
| 4 hours | 0.73 | 0.71 | -0.62 | -0.60 |
| full path | 0.89 | 0.92 | -0.78 | -0.79 |

Alive-path medians are close to the full-path ones (MFE 0.81 against 0.91, MAE
-0.79 against -0.79), so the stop is not truncating the distribution much: in
most legs the decisive move happens before the stop or not at all.

## 3. Time to the favourable peak

Minutes from entry to the first attainment of the leg's maximum favourable excursion, measured on the
path while the trade was alive.

| | pooled | design 2005-2015 | held out 2016-2025 |
|---|---|---|---|
| p25 | 24 min | 19 min | 30 min |
| median | 126 min | 113 min | 142 min |
| p75 | 250 min | 238 min | 260 min |
| p90 | 329 min | 323 min | 335 min |
| median 95% CI | 120 to 134 | 105 to 122 | 131 to 152 |
| peak inside 15 min | 21.4% | 22.9% | 19.7% |
| peak inside 30 min | 27.4% | 29.4% | 25.2% |
| peak inside 1 hour | 35.5% | 37.7% | 33.1% |
| peak inside 2 hours | 48.9% | 51.7% | 45.8% |
| median peak size, R | 0.81 | 0.80 | 0.81 |

Peak after the stop: 8.5 percent of legs make their best favourable price after the stop
would have taken them out.

## 4. First passage: target before -1R

Competing barriers, computed as first passage on the one-minute path, not as separate hit rates.
-1R is the leg's own stop. Stop-first on ambiguous bars. The last column is the check: a first-passage
rate can never exceed the share of legs whose path ever reaches that level.

| barrier | hit before -1R | 95% CI | ever touched | gap | ambiguous bars |
|---|---|---|---|---|---|
| +0.5R | 65.5% | 64.2 to 66.8% | 70.5% | 4.9 pts | 4 |
| +1.0R | 41.7% | 40.4 to 43.1% | 45.9% | 4.2 pts | 5 |
| +1.5R | 26.4% | 25.3 to 27.6% | 29.6% | 3.1 pts | 6 |
| +2.0R | 16.8% | 15.8 to 17.8% | 19.2% | 2.4 pts | 7 |

| barrier | design hit | held-out hit |
|---|---|---|
| +0.5R | 65.5% | 65.6% |
| +1.0R | 41.4% | 42.1% |
| +1.5R | 25.7% | 27.2% |
| +2.0R | 16.4% | 17.2% |

## 5. What happens after +1R

Among legs that reached +1R before -1R, the first thing that happened next. The three shares are
exclusive and exhaustive: back to entry, on to +2R, or neither (the leg ended between entry and +2R).
Same-bar ties are assigned to the adverse event and counted.

| | pooled | design 2005-2015 | held out 2016-2025 |
|---|---|---|---|
| legs reaching +1R | 2,231 | 1,154 | 1,077 |
| back to entry | 34.8% | 36.7% | 32.8% |
| on to +2R | 36.0% | 35.2% | 36.9% |
| ended between | 29.2% | 28.2% | 30.4% |
| 95% CI on back to entry | 32.8 to 36.8% | | |
| mean exit R, back to entry | 0.00 | -0.02 | 0.03 |
| mean exit R, on to +2R | 2.30 | 2.34 | 2.27 |
| mean exit R, ended between | 1.02 | 1.01 | 1.02 |

## 6. Giveback from the peak

For legs whose peak reached at least +1R (n = 2,236): peak excursion minus final exit R, in R.

| p10 | p25 | median | p75 | p90 | share above zero |
|---|---|---|---|---|---|
| 0.13 | 0.35 | 0.81 | 1.75 | 2.48 | 99.4% |

Median giveback 95% CI 0.77 to 0.88R.

## 7. Recurrence by year

| year | legs | mean gross R | stop share | MFE p50 | MAE p50 | peak p50 min | +1R hit |
|---|---|---|---|---|---|---|---|
| 2005 | 253 | 0.130 | 38.3% | 0.85 | -0.77 | 133 | 38.3% |
| 2006 | 248 | -0.017 | 41.9% | 0.89 | -0.79 | 121 | 41.9% |
| 2007 | 256 | 0.053 | 37.5% | 0.94 | -0.71 | 114 | 44.1% |
| 2008 | 257 | 0.088 | 45.1% | 0.83 | -0.86 | 103 | 37.0% |
| 2009 | 252 | 0.286 | 32.5% | 0.91 | -0.62 | 132 | 44.8% |
| 2010 | 255 | 0.226 | 41.6% | 0.96 | -0.78 | 113 | 46.7% |
| 2011 | 250 | 0.094 | 41.6% | 0.87 | -0.85 | 96 | 40.8% |
| 2012 | 255 | 0.206 | 40.4% | 0.82 | -0.75 | 106 | 38.8% |
| 2013 | 253 | 0.018 | 39.9% | 0.85 | -0.80 | 99 | 38.3% |
| 2014 | 256 | 0.137 | 41.8% | 1.09 | -0.82 | 118 | 46.5% |
| 2015 | 253 | 0.077 | 43.9% | 0.88 | -0.83 | 123 | 37.9% |
| 2016 | 254 | 0.029 | 39.0% | 0.78 | -0.73 | 117 | 37.4% |
| 2017 | 256 | 0.042 | 46.9% | 0.91 | -0.92 | 152 | 41.0% |
| 2018 | 256 | 0.137 | 43.0% | 0.91 | -0.83 | 151 | 43.4% |
| 2019 | 257 | 0.120 | 46.3% | 0.93 | -0.87 | 126 | 40.9% |
| 2020 | 257 | 0.194 | 43.6% | 1.04 | -0.83 | 148 | 46.7% |
| 2021 | 254 | 0.174 | 38.6% | 0.94 | -0.74 | 135 | 42.9% |
| 2022 | 257 | 0.142 | 38.5% | 0.90 | -0.75 | 136 | 41.6% |
| 2023 | 254 | 0.116 | 43.3% | 0.88 | -0.84 | 127 | 41.3% |
| 2024 | 258 | 0.277 | 43.4% | 0.95 | -0.70 | 170 | 42.6% |
| 2025 | 256 | 0.186 | 33.6% | 0.93 | -0.70 | 180 | 43.0% |

## 8. Reading of the distributions

Six observations, all descriptive, none of them a rule.

1. The path is roughly symmetric around entry at every horizon: the median favourable excursion is
   0.91R and the median adverse -0.79R over the full path, and the quartiles sit at
   0.42 and -1.57. There is no strong drift away from the entry in either direction,
   which is what a breakout rule on a mean-reverting pair would look like.
2. The favourable move is largely complete inside two hours: the peak time median is 126 minutes,
   35.5 percent of legs peak inside the first hour, and 48.9 percent inside two. After that the
   path is mostly noise around a settled level, which is why the giveback is as large as it is.
3. A third of the good trades come back through entry. Of the legs that reach +1R, 34.8
   percent touch entry again before anything else, 36.0 percent go on to +2R, and
   29.2 percent end between. That is close to even three ways, and it is the reason
   taking profit at +1R and holding are not separable on the path alone: the same population contains
   both a third that would have been protected and a third that would have been cut short.
4. Nearly every leg that gets ahead gives some of it back: of the 2,236 legs whose peak reached +1R,
   99.4 percent ended below their peak and the median gave back 0.81R.
5. The distributions transfer. Across two decades and twenty-one separate years the medians barely
   move: full-path MFE between 0.78 and 1.11R in every year, peak time between 96 and 178 minutes,
   +1R hit rate between 37 and 49 percent. Unlike the management map's return ranking, nothing here
   reverses between decades.
6. The ladder is steep: +0.5R is reached before the stop in two legs out of three, +1R in two out of
   five, +2R in one out of six. Each extra half-R costs roughly 15 points of reach.

## 9. What this does not say

- It does not say the cell has an edge. The mean gross R of the measured population is
  0.130R before costs; the register's net figure is a separate document and costs are not
  applied here.
- It does not rank exits. The split in section 5 is a description of paths, not a comparison of rules.
  The exits axis already tested exit rules and its finding stands.
- It says nothing about a random entry, or about USDJPY outside this rule's sessions and directions.
- The 2005-2011 leg of the panel is the weakest in the sample, at 6 to 10 percent zero-range bars.
- R is gross of spread, commission and slippage throughout. The frozen spec's cost basis is 0.0760R
  per leg on the 2016-2025 sessions, which is the held-out decade here.
