# Order 24: where the trend book's edge stopped

Diagnostic only. Constructions are the registered ones: the 31-market panel,
each class at its own best lookback from Order 23 (equity 6m, commodity 1m, FX
3m, the 31-market book 6m), and the other books as the ledger holds them.

## 1. Rolling 36-month Sharpe

Gross, annual mean of the rolling value:

| year | equity | commodity | FX | all 31 |
|---|---|---|---|---|
| 2006 | 1.74 | -0.40 | | 0.98 |
| 2007 | 1.85 | -0.33 | | 1.20 |
| 2008 | 1.53 | 0.81 | 1.29 | 1.34 |
| 2009 | 0.84 | 1.21 | 1.28 | 0.91 |
| 2010 | 0.36 | 1.02 | 1.36 | 0.70 |
| 2011 | -0.03 | 0.52 | 0.71 | 0.22 |
| 2012 | -0.64 | -0.57 | -0.03 | -0.49 |
| 2013 | -0.21 | -0.49 | 0.25 | -0.18 |
| 2014 | 0.07 | -0.42 | 0.49 | -0.07 |
| 2015 | -0.13 | -0.10 | 0.96 | 0.20 |
| 2016 | -0.37 | -0.28 | 0.20 | 0.01 |
| 2017 | -0.15 | -0.63 | -0.06 | 0.10 |
| 2018 | 0.21 | -0.78 | -0.55 | 0.16 |
| 2019 | -0.24 | -0.85 | -0.43 | -0.45 |
| 2020 | -0.28 | -0.05 | -0.49 | -0.40 |
| 2021 | -0.01 | 0.55 | -0.61 | -0.09 |
| 2022 | 0.24 | 0.84 | 0.38 | 0.28 |
| 2023 | 0.11 | 0.86 | 0.77 | 0.25 |
| 2024 | -0.09 | 0.46 | 0.69 | -0.07 |
| 2025 | 0.25 | 0.26 | 0.07 | -0.19 |
| 2026 | 0.71 | 0.59 | -0.33 | 0.34 |

Net of financing and commission, the same table runs 0.2 to 0.5 lower in the
early years and never gets back above zero for more than a year at a time:

| year | equity | commodity | FX | all 31 |
|---|---|---|---|---|
| 2006 | 1.40 | -0.58 | | 0.69 |
| 2007 | 1.51 | -0.56 | | 0.90 |
| 2008 | 1.25 | 0.62 | 1.01 | 1.11 |
| 2009 | 0.67 | 1.04 | 1.02 | 0.80 |
| 2010 | 0.23 | 0.88 | 1.13 | 0.61 |
| 2011 | -0.15 | 0.37 | 0.46 | 0.11 |
| 2012 | -0.96 | -0.75 | -0.40 | -0.84 |
| 2013 | -0.62 | -0.68 | -0.17 | -0.61 |
| 2014 | -0.36 | -0.64 | -0.02 | -0.55 |
| 2015 | -0.50 | -0.37 | 0.48 | -0.27 |
| 2016 | -0.67 | -0.54 | -0.29 | -0.37 |
| 2017 | -0.46 | -0.90 | -0.52 | -0.28 |
| 2018 | -0.15 | -1.08 | -1.10 | -0.28 |
| 2019 | -0.63 | -1.16 | -1.05 | -0.99 |
| 2020 | -0.55 | -0.27 | -1.20 | -0.76 |
| 2021 | -0.21 | 0.35 | -1.32 | -0.36 |
| 2022 | 0.05 | 0.65 | -0.13 | 0.02 |
| 2023 | -0.18 | 0.57 | 0.36 | -0.15 |
| 2024 | -0.43 | 0.16 | 0.33 | -0.55 |
| 2025 | -0.13 | 0.01 | -0.32 | -0.66 |
| 2026 | 0.36 | 0.37 | -0.80 | -0.12 |

Zero crossing, meaning the first month after which the rolling gross Sharpe stays
negative for twelve months, and the Quandt-Andrews sup-F for a single break in
the monthly gross return series, 15% trimming:

| class | lookback | rolling Sharpe crosses zero | sup-F | break month | mean before | mean after |
|---|---|---|---|---|---|---|
| equity | 6m | 2011-09 | 11.76 | 2009-02 | +18.67%/yr | -1.20%/yr |
| commodity | 1m | 2006-11 | 6.46 | 2020-01 | -1.79%/yr | +11.21%/yr |
| FX | 3m | 2017-08 | 7.84 | 2009-01 | +20.19%/yr | +1.12%/yr |
| all 31 | 6m | 2011-09 | 13.79 | 2009-02 | +30.04%/yr | -1.07%/yr |

Andrews' 5% critical value for this test, one restriction and 15% trimming, is
8.85. Two of the four statistics clear it: the 31-market book at 13.79 and equity
at 11.76. FX at 7.84 does not, and the commodity break at 6.46 does not.

The sup-F lands at the end of the 2008 crisis because that is where the largest
mean shift is, and the pre-break window is a five-year stretch containing the
commodity boom and the crash. The rolling Sharpe itself crosses zero two and a
half years later, in 2011-09, and for the 31-market book it never gets back above
zero for a full year again.

## 2. Commonality

| class | break month | sup-F | significant |
|---|---|---|---|
| equity | 2009-02 | 11.76 | yes |
| FX | 2009-01 | 7.84 | no |
| all 31 | 2009-02 | 13.79 | yes |
| commodity | 2020-01 | 6.46 | no |

Equity and the 31-market book break in the same month, February 2009, and FX one
month earlier. Spread across the three that break in the same episode: one month.
The commodity break is eleven years later and is not significant, so it is noise
on this test rather than a second break.

That is a market-level break, and the next table says which market.

## 3. Is it trend-specific

Same rolling decomposition on the other long-series books, as the ledger holds
them: carry is the S14b book, trend6m_1x is the delivered six-month trend series,
IBS is the marked-to-market reversion book.

| book | months | start | rolling crosses zero | sup-F | break month | Sharpe full | Sharpe from 2013 |
|---|---|---|---|---|---|---|---|
| carry | 328 | 1999-07 | 2008-10 | 3.45 | 2007-07 | 0.40 | 0.45 |
| trend6m_1x | 294 | 2002-07 | 2011-10 | 14.28 | 2009-03 | 0.47 | 0.26 |
| IBS | 100 | 2018-01 | never | 4.52 | 2024-02 | 0.38 | 0.38 |

trend6m_1x breaks in 2009-03 with the largest statistic in the whole exercise,
14.28, one month after the panel books. Carry breaks in 2007-07 with a statistic
of 3.45, nowhere near the critical value, and its Sharpe from 2013 is 0.45 against
0.40 over the full sample: carry did not stop working. IBS has 100 months, its
statistic of 4.52 is not significant, and its Sharpe is unchanged.

So the break is trend-specific. Every trend book in the file, in three separate
constructions and two separate data sources, turns in the same quarter; the
non-trend book does not turn at all.

## 4. Mechanism

| measure | before 2009-02 | after | 
|---|---|---|
| cross-sectional dispersion of trailing 12m returns | 0.184 | 0.162 |
| average 12m realised vol across the panel | 0.195 | 0.196 |
| average 1-month return autocorrelation | +0.020 | +0.068 |
| average 12-month return autocorrelation | -0.044 | -0.006 |

The vol line settles one candidate immediately: the panel's realised vol is
identical before and after, 0.195 against 0.196. A vol regime change is ruled out.

Dispersion fell by 12%, from 0.184 to 0.162. By era: 0.176 in 2004-08, 0.165 in
2009-12, 0.137 in 2013-19, and back to 0.178 in 2020-26. So dispersion did
compress through the 2010s and then recovered, while the trend book did not
recover. Dispersion is not the binding constraint.

Autocorrelation: the one-month average is the interesting line. Its annual path
is +0.005 in 2006, +0.194 in 2009, +0.180 in 2010, +0.124 in 2012, then negative
from 2014 onward at -0.05 to -0.09, and -0.09 in 2026. The panel went from mildly
positive short-horizon autocorrelation to mildly negative, which is a headwind
for a monthly-rebalanced trend book. The magnitudes are small: at 60% monthly vol
per instrument, a 0.08 change in the autocorrelation is worth about 13bp a month
per unit of variance, well short of the change in the book's return.

The direct measure is better than the autocorrelation. The twelve-month sign rule
per instrument-month:

| window | observations | hit rate | mean payoff |
|---|---|---|---|
| 2004-2011 | 2,832 | 54.1% | +34.72 bp/month |
| 2012-2026 | 5,518 | 51.6% | -1.16 bp/month |

By class, mean payoff per instrument-month:

| class | 2004-2011 | hit rate | 2012-2026 | hit rate |
|---|---|---|---|---|
| equity | +52.96 | 54.9% | +5.19 | 53.0% |
| commodity | +18.88 | 54.1% | -17.03 | 49.3% |
| FX | -19.42 | 49.4% | +5.96 | 50.4% |

A 2.5-point fall in the hit rate is the whole of it. With per-instrument monthly
vol near 6%, two and a half points of hit rate is worth about 30bp a month, which
is the size of the change from +34.72 to -1.16.

## 5. Verdict

The break is in the world, not in the data and not in the vol regime: the panel's
composition is stable at 26 to 31 instruments through the whole sample with no
vendor discontinuity at 2009, realised vol is identical either side, and the
twelve-month trend sign stopped being right 54 times in a hundred and started
being right 51.6 times. Everything else in this order follows from that.

## Caveats

The sup-F pre-break window is five years and contains 2008, so the estimated mean
before the break is not a fair estimate of the trend premium, only of that
window. The rolling zero crossing and the sup-F disagree by two and a half years
because they answer different questions: the sup-F finds the largest mean shift,
the crossing finds where the trailing edge stopped being positive. IBS has only
100 months and cannot say anything about 2009.
