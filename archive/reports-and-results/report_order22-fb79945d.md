# Order 22: CFTC positioning as a stream

## The lag, settled first

The report covers Tuesday's positions and is published Friday 15:30 ET. The
primary book takes its position at the Monday close after the release and holds
seven days. Two alternatives bracket it: entry at the Friday close of the release
week (same day as publication, the most generous reading), and entry one week
later (the most conservative). Every book below is at 100% gross notional, half
long and half short, so basis points are per unit of capital.

## The panel

CFTC TFF, 622 weekly reports, 2015-01-06 to 2026-12-01, for AUD, CAD, CHF, EUR,
GBP, JPY, MXN, plus gold from the disaggregated report. Positioning is measured
as (long - short) / open interest, so it is a share of the market and comparable
across instruments. Gold has no asset manager line: managed money stands in for
leveraged money, producer plus swap for dealers, and gold is dropped from the
asset manager cell.

One data limit: GBP only appears from 2022-02-08, 252 of the 622 reports, so the
panel is six FX names in the early years and seven later. The z-score window is
156 weeks, three years.

## 1. Contrarian at extremes and 2. positioning momentum

Contrarian: fade the extreme tercile of the z-score against its own trailing
three-year range. Momentum: follow the change in net positioning over 13 weeks.
Both are cross-sectional, dollar-neutral, equal weight inside each leg, weekly.

Net of 1.50% nominal financing on the 364-day basis (4.17 bp a week on 100%
gross) and $10 a lot commission (1 bp per unit of notional traded):

| family | category | gross bp/wk | commission | financing | net bp/wk | t | vol | Sharpe | annual | notional traded |
|---|---|---|---|---|---|---|---|---|---|---|
| contrarian | asset managers | -2.38 | 0.26 | 4.17 | -6.81 | -3.18 | 3.44% | -1.03 | -3.54% | 65x |
| momentum | asset managers | -1.47 | 0.42 | 4.17 | -6.06 | -3.11 | 3.46% | -0.91 | -3.15% | 128x |
| contrarian | dealers | +1.76 | 0.26 | 4.17 | -2.66 | -1.03 | 4.16% | -0.33 | -1.38% | 63x |
| momentum | dealers | +5.64 | 0.36 | 4.17 | +1.12 | 0.48 | 4.11% | +0.14 | +0.58% | 108x |
| contrarian | leveraged money | +1.01 | 0.33 | 4.17 | -3.48 | -1.42 | 3.95% | -0.46 | -1.81% | 80x |
| momentum | leveraged money | -1.33 | 0.50 | 4.17 | -5.99 | -2.42 | 4.40% | -0.71 | -3.12% | 151x |

Each book rebalances weekly for 619 weeks, holds two names long and two short.

The financing line is the whole story. Gross positioning carries an edge of one
to six basis points a week and holding the book costs 4.17. Only one cell clears
its own financing: momentum on dealers, at +1.12 bp a week net, t 0.48.

## 3. How much of it is lag

Net Sharpe under the three entry conventions:

| family | category | Friday of release | Monday after release (primary) | one week later |
|---|---|---|---|---|
| contrarian | asset managers | -0.94 | -1.03 | -1.09 |
| momentum | asset managers | -0.82 | -0.91 | -0.65 |
| contrarian | dealers | -0.14 | -0.33 | -0.31 |
| momentum | dealers | +0.12 | +0.14 | -0.09 |
| contrarian | leveraged money | -0.52 | -0.46 | -0.43 |
| momentum | leveraged money | -0.50 | -0.71 | -0.60 |

Entering at the release itself is worth about 0.1 to 0.2 of Sharpe on the two
dealer cells and does not change any sign except the best one, which goes from
+0.12 to -0.09 when entry slips a week. A book whose only positive cell dies at
a one-week delay has no edge to protect.

## 4. Halves and thirds, net bp per week

| family | category | 1st half | t | 2nd half | t | 1st third | 2nd third | 3rd third |
|---|---|---|---|---|---|---|---|---|
| contrarian | asset managers | -6.42 | -1.65 | -7.04 | -2.80 | -0.49 | -6.51 | -9.68 |
| momentum | asset managers | -8.92 | -2.85 | -3.33 | -1.41 | -11.66 | -3.21 | -3.65 |
| contrarian | dealers | +1.15 | 0.28 | -4.95 | -1.50 | +1.84 | -4.52 | -2.64 |
| momentum | dealers | +8.00 | 2.41 | -5.46 | -1.71 | +9.77 | -0.24 | -5.69 |
| contrarian | leveraged money | -8.16 | -2.05 | -0.67 | -0.22 | -7.76 | -5.65 | +0.43 |
| momentum | leveraged money | -8.78 | -2.43 | -3.33 | -0.98 | -7.26 | -9.61 | -1.18 |

The one positive cell, momentum on dealers, is +9.77 in the first third, -0.24
in the second and -5.69 in the third. It is a decay, not a stream.

## 5. Matched null

400 draws, the positioning panel's dates permuted jointly across instruments, so
every cross-section survives intact and only the timing against returns is
destroyed.

| family | category | observed Sharpe | null mean | null sd | null 95th | percentile |
|---|---|---|---|---|---|---|
| contrarian | asset managers | -1.03 | -0.84 | 0.31 | -0.34 | 28.8% |
| momentum | asset managers | -0.91 | -0.78 | 0.31 | -0.29 | 35.5% |
| contrarian | dealers | -0.33 | -0.71 | 0.33 | -0.08 | 86.8% |
| momentum | dealers | +0.14 | -0.69 | 0.31 | -0.19 | 100.0% |
| contrarian | leveraged money | -0.46 | -0.65 | 0.33 | -0.16 | 70.8% |
| momentum | leveraged money | -0.71 | -0.68 | 0.30 | -0.19 | 45.3% |

The null is centred at -0.7 rather than zero because financing is a fixed charge
and, with the timing destroyed, there is no drift to pay it. Read the percentile,
not the raw number: the best cell is the best of 400 draws on a distribution
0.83 wide, which is what the top of any 400-draw null looks like.

## 6. Does positioning predict the pair's two legs

411 weeks from 2018-06 to 2026-04, the window where the z-score exists and both
books are live. Correlations of the positioning signal with the following week's
return:

| signal | carry | IBS | pair |
|---|---|---|---|
| dealer z | +0.023 (t 0.46) | -0.032 (t -0.65) | -0.006 (t -0.13) |
| leveraged money z | +0.001 (t 0.03) | -0.008 (t -0.16) | -0.004 (t -0.08) |

Conditional means, split at the signal median:

| signal | carry high | carry low | diff | t | IBS high | IBS low | diff | t |
|---|---|---|---|---|---|---|---|---|
| dealer z | 9.41 | 2.73 | +6.67 | 1.10 | 3.35 | 15.17 | -11.82 | -0.73 |
| leveraged money z | 4.41 | 7.70 | -3.29 | -0.54 | 15.49 | 3.08 | +12.40 | 0.77 |

Out of sample, direction fixed on 2018-06 to 2022-06 and tested on 2022-07 to
2026-04:

| book | Sharpe OOS |
|---|---|
| pair, always on | 1.09 |
| pair gated on the dealer sign | 0.42 |
| pair gated on the leveraged money sign | 0.43 |
| carry, always on | 1.04 |
| carry gated on the leveraged money sign | 0.66 |

Conditioning hurts in every case. The two conditional means that look
economically sensible, dealers long the foreign currency helping carry and
leveraged money long helping IBS, are inside one standard error, and the
out-of-sample test rejects both.

## Verdict

No family clears 0.3 standalone, so the combination test is not run. Best cell
is momentum on dealers at 0.14, which is one half of one standard error from
zero, decays across thirds, and dies at a one-week lag. The data is dead as a
stream and dead as a conditioner for the pair.

## Caveats

575 weekly observations is a small sample for a signal of this size. Every t in
the tables is reported above, and no number here should be read as anything but
what its t says. The largest is 3.18, and it is negative.

Gold's category mapping is approximate. The 4.17 bp a week financing charge is
79% of the best cell's gross return.

## Ledger

Eighteen cells: six primary (T081-T086) and twelve lag variants (T087-T098).
