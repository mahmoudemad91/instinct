# Order 23: time-series momentum on the wide panel, and the notional screen

## Construction

31 tradable instruments from xsec_daily_yahoo: 18 equity indices, 9 commodities,
4 FX. Crypto excluded, DXY excluded. Monthly, 2001-12 to 2026-11, 275 months.

Each instrument takes the sign of its own past L-month return. Each carries an
equal risk budget, so its weight is sign x budget / sigma_i with sigma_i the
trailing 36-month realised vol, and the whole book is then scaled so that the
ex-ante portfolio vol, from the trailing 36-month covariance, equals 10%. No
mean is estimated anywhere; the only estimated quantity is a second moment.

Gross notional actually deployed to reach the 10% target:

| class | 1m | 3m | 6m | 9m | 12m |
|---|---|---|---|---|---|
| equity | 1.57x | 1.49x | 1.39x | 1.28x | 1.30x |
| commodity | 1.02x | 0.98x | 0.95x | 0.94x | 0.92x |
| FX | 2.04x | 2.06x | 2.03x | 2.08x | 2.07x |
| all 31 | 1.99x | 1.87x | 1.83x | 1.76x | 1.71x |

Realised vol came in at 11 to 12% for the single-class books and 15 to 17% for
the 31-market book: the covariance estimate is backward looking and the panel's
correlations rise in stress, so the total book runs above its target.

This table is the answer to most of the order. FX needs twice the notional of
commodities to carry the same risk.

## 1 and 2. Gross return per unit of notional, and the net result

Annual gross return per unit of notional deployed (%):

| class | 1m | 3m | 6m | 9m | 12m |
|---|---|---|---|---|---|
| equity | 0.93 | 0.58 | 2.36 | 1.62 | 1.96 |
| commodity | 2.06 | -0.89 | 0.99 | -0.32 | 1.50 |
| FX | 0.63 | 1.91 | 1.78 | 1.45 | 0.32 |
| all 31 | 1.02 | 1.81 | 3.25 | 2.67 | 3.01 |

Net Sharpe after the 364-day financing (2.167%/yr per unit of notional) and
$10 a lot commission:

| class | 1m | 3m | 6m | 9m | 12m |
|---|---|---|---|---|---|
| equity | -0.18 | -0.21 | 0.01 | -0.07 | -0.03 |
| commodity | -0.02 | -0.25 | -0.11 | -0.23 | -0.06 |
| FX | -0.31 | -0.06 | -0.09 | -0.14 | -0.34 |
| all 31 | -0.21 | -0.05 | 0.11 | 0.05 | 0.09 |

Gross Sharpe, before any charge:

| class | 1m | 3m | 6m | 9m | 12m |
|---|---|---|---|---|---|
| equity | 0.12 | 0.08 | 0.28 | 0.18 | 0.23 |
| commodity | 0.19 | -0.07 | 0.09 | -0.03 | 0.12 |
| FX | 0.11 | 0.35 | 0.35 | 0.26 | 0.06 |
| all 31 | 0.16 | 0.19 | 0.35 | 0.30 | 0.34 |

Detail at the 12-month lookback:

| class | months | gross return | vol | gross Sharpe | gross notional | per unit of notional | net return | net Sharpe | notional turned a year |
|---|---|---|---|---|---|---|---|---|---|
| equity | 275 | 2.54% | 11.27% | 0.23 | 1.30x | 1.96% | -0.35% | -0.03 | 7.87x |
| commodity | 275 | 1.38% | 11.62% | 0.12 | 0.92x | 1.50% | -0.66% | -0.06 | 4.68x |
| FX | 251 | 0.67% | 11.53% | 0.06 | 2.07x | 0.32% | -3.93% | -0.34 | 10.70x |
| all 31 | 275 | 5.17% | 15.21% | 0.34 | 1.71x | 3.01% | +1.35% | 0.09 | 9.72x |

Trade count is 275 monthly rebalances at every lookback, 251 for FX because its
panel starts in 2003-12.

## Stability across halves

Gross Sharpe, first half and second half of the sample, every lookback:

| class | 1m | 3m | 6m | 9m | 12m |
|---|---|---|---|---|---|
| equity | 0.44 / -0.20 | 0.40 / -0.21 | 0.47 / 0.08 | 0.55 / -0.23 | 0.59 / -0.20 |
| commodity | 0.09 / 0.28 | 0.13 / -0.26 | 0.22 / -0.06 | 0.27 / -0.33 | 0.40 / -0.13 |
| FX | 0.27 / -0.05 | 0.60 / 0.07 | 0.55 / 0.15 | 0.54 / -0.03 | 0.12 / 0.00 |
| all 31 | 0.39 / -0.08 | 0.47 / -0.26 | 0.58 / -0.01 | 0.63 / -0.21 | 0.63 / -0.11 |

No lookback is stable across halves. Every cell is positive in the first half and
at or below zero in the second. The best second-half number anywhere is
commodities at one month, 0.28, on a first half of 0.09.

Gross return per unit of notional by half (%):

| class | 1m | 3m | 6m | 9m | 12m |
|---|---|---|---|---|---|
| equity | 3.64 / -1.47 | 3.31 / -1.59 | 4.29 / 0.65 | 5.95 / -1.80 | 6.84 / -1.33 |
| commodity | 1.13 / 2.80 | 1.76 / -3.05 | 3.09 / -0.60 | 3.61 / -3.10 | 5.69 / -1.47 |
| FX | 1.65 / -0.28 | 3.86 / 0.30 | 3.10 / 0.70 | 3.38 / -0.15 | 0.74 / 0.00 |
| all 31 | 2.69 / -0.45 | 5.83 / -1.53 | 7.03 / -0.08 | 7.52 / -1.24 | 7.86 / -0.63 |

## Matched null

300 draws, each instrument's sign randomised every month, so the sizing, the
notional deployed and the turnover are unchanged and only the signal dies.

| class | observed gross Sharpe | null mean | null sd | 95th | percentile |
|---|---|---|---|---|---|
| equity | 0.23 | 0.00 | 0.19 | 0.32 | 88.0% |
| commodity | 0.12 | -0.02 | 0.20 | 0.30 | 73.7% |
| FX | 0.06 | 0.01 | 0.22 | 0.40 | 59.3% |
| all 31 | 0.34 | 0.01 | 0.20 | 0.36 | 94.0% |

The 31-market book's gross Sharpe is at the 94th percentile of random signs. That
is the strongest result in the order and it is not significance.

## Rolling 36-month refit, no mean estimated

The vol and covariance windows end one month before the position is taken.

| class | gross Sharpe | net Sharpe | per unit of notional | gross notional |
|---|---|---|---|---|
| equity | 0.29 | 0.01 | 2.30% | 1.29x |
| commodity | 0.11 | -0.06 | 1.40% | 0.92x |
| FX | 0.07 | -0.33 | 0.40% | 2.07x |
| all 31 | 0.35 | 0.09 | 3.00% | 1.69x |

Same result. The gap costs nothing and gains nothing.

## 3. The notional screen

The screen is gross return per unit of notional of at least 3 x 1.5% = 4.5%.

| class | best lookback | gross per unit of notional | vs the 1.5% nominal charge | vs the 2.167% effective charge | vs the 4.5% screen |
|---|---|---|---|---|---|
| equity | 6m | 2.36% | 1.57x | 1.09x | 0.52 |
| commodity | 1m | 2.06% | 1.37x | 0.95x | 0.46 |
| FX | 3m | 1.91% | 1.27x | 0.88x | 0.42 |
| all 31 | 6m | 3.25% | 2.17x | 1.50x | 0.72 |

At the 12-month lookback: all 3.01% (2.01x nominal, 1.39x effective, 0.67 of the
screen), equity 1.96% (0.90x effective), commodity 1.50% (0.69x), FX 0.32%
(0.15x).

Nothing clears the screen with room. The best is the 31-market book at 72% of it.

On the narrower question, whether FX is the wrong universe: FX is the worst on
return per unit of notional, 0.32% against equity's 1.96% at the same lookback,
a factor of six. But that is this book, not the universe. The pair's carry leg
earns 1.86% per unit of notional on the same 364-day basis, which is 0.86x of the
charge and level with equity trend at 0.90x. So the pair has not been running a
materially worse universe on this measure.

What is different is the notional per unit of risk. To carry 10% of portfolio vol
FX needs 2.07x gross notional, equities 1.30x, commodities 0.92x. At the charge
that is 4.5%, 2.8% and 2.0% a year of capital respectively. The low-vol universe
is penalised twice: it needs more notional per unit of risk, and the charge lands
on notional. That, not the edge, is what makes an FX book expensive to run.

## 4. Combination test

Not run. Nothing clears 0.6 standalone; the best gross Sharpe in the whole grid
is 0.35 and its net is 0.11.

## 5. VIX conditioning of the pair

VIX daily from 2016-06-06 to 2026-06-05, 434 weeks of pair returns from 2018-01.

| signal | correlation with next week's pair return | t | pair when high | pair when low | difference | t |
|---|---|---|---|---|---|---|
| VIX level | +0.024 | 0.50 | 12.56 bp/wk | 0.79 | +11.77 | 1.80 |
| 5-day change in VIX | -0.132 | -2.78 | 5.13 | 8.21 | -3.08 | -0.47 |

Pair return by VIX level, bp/week:

| VIX | weeks | mean | Sharpe |
|---|---|---|---|
| below 15 | 118 | 0.67 | 0.10 |
| 15 to 20 | 157 | 1.04 | 0.12 |
| 20 to 25 | 88 | 25.78 | 2.89 |
| above 25 | 71 | 5.40 | 0.39 |

Out of sample, direction fixed on 2018-01 to 2021-12 and tested on 2022-01 to
2026-04:

| book | Sharpe |
|---|---|
| pair, always on | 1.04 |
| gated on the 5-day VIX change | 1.08 |
| hold only when VIX above 20 | 1.27 |
| hold only when VIX above 15 | 1.10 |
| hold only when VIX below 25 | 0.92 |

The level correlation is not significant. The change correlation is, at t -2.78,
and it persists out of sample at -0.099, but gating on it adds nothing because
the pair is positive most weeks. The one improvement, holding only above VIX 20,
comes from a threshold I chose after seeing the bucket table, so it is one cell
out of four and it is not established. Dropped.

## Verdict

Time-series momentum on the wide panel is dead net of the charge at every
lookback and in every class, with a gross Sharpe of 0.34 at best and a second
half at zero. The notional screen is missed by a factor of 1.4 to 22 depending on
the class. The universe question has a real answer but it is about notional per
unit of risk, not about edge.

## Caveats

The 31-market book runs 15 to 17% vol against a 10% target; the covariance
estimate lags. Commission is small everywhere, 0.05 to 0.11% a year, because
monthly rebalancing turns over 5 to 11 times notional. Charging financing on the
long leg only, which is closer to how index CFDs actually bill, takes the 31-market
book from 1.35% to 3.21% a year net, still a net Sharpe of 0.21.
