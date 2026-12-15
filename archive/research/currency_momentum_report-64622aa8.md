# Currency-level cross-sectional FX momentum, 2015-2024

A rebuild of the Round 8 cross-sectional test at currency level, built twice from two
price sources, with the controls specified before the first run.

## Answer

All sixteen cells lose money, gross as well as net. In all sixteen the actual book does
worse than the median turnover-matched random book, and in nine of the sixteen it is
beaten by at least 95% of them. Nothing here is worth forward-testing.

The currency-level fix he asked for is cosmetic. At matched risk the currency book and
the pair book are the same trade to within 0.6 bp per rebalance. The pair book looks
twice as bad only because six pairs at equal weight carry twice the currency notional.

## What was built

Eleven currencies: USD EUR JPY GBP CHF AUD NZD CAD SEK NOK DKK. Fixed in advance, not
selected on performance. All are in the FundingPips G10 instrument list.

Weekly grid, week ending Friday, last date in the week with a complete cross-section.
Sample 2015-2024, discovery 2015-2021, holdout 2022-2024.

A currency's return is its log change against the equal-weighted basket of all eleven,
so it is numeraire-free. The momentum score is the sum of those weekly returns over the
formation window. Rank the eleven, go long the top three and short the bottom three at
one third each: six legs, dollar-neutral, gross 2x. Three and three is the top and
bottom third of eleven rounded down, and it keeps six legs so the pair book can be
matched leg for leg.

Sixteen cells: formation 1, 2, 3, 4 weeks against holding 1, 2, 3, 4 weeks, all
pre-specified, all reported. Non-overlapping holdings, so each rebalance yields one
clean return.

Costs: 2.5 bp round trip per leg, charged as 1.25 bp on the change in weights at each
rebalance plus the closing cost of the final book. Re-run at 4 bp.

Two sources, one spec, two separately written engines: ECB reference rates (14:15 CET
fix, EUR base) and Federal Reserve H.10 (noon buying rates, New York, USD base).

## The sixteen cells, currency level

Build A, ECB. Returns are per rebalance, before and after the 2.5 bp cost.

| f | h | rebal | gross bp | net bp (2.5bp) | t | Sharpe | max DD | turnover | net bp (4bp) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 521 | -1.29 | -4.87 | -1.18 | -0.37 | -0.34 | 2.87 | -7.03 |
| 1 | 2 | 260 | -14.34 | -18.00 | -2.32 | -0.73 | -0.41 | 2.92 | -20.20 |
| 1 | 3 | 173 | -6.81 | -10.40 | -0.91 | -0.29 | -0.25 | 2.86 | -12.56 |
| 1 | 4 | 130 | -27.73 | -31.39 | -2.09 | -0.66 | -0.37 | 2.91 | -33.59 |
| 2 | 1 | 521 | -4.16 | -6.73 | -1.65 | -0.52 | -0.37 | 2.05 | -8.28 |
| 2 | 2 | 260 | -16.40 | -20.08 | -2.46 | -0.78 | -0.46 | 2.93 | -22.28 |
| 2 | 3 | 173 | -2.50 | -5.93 | -0.53 | -0.17 | -0.14 | 2.73 | -7.99 |
| 2 | 4 | 130 | -34.25 | -37.90 | -2.73 | -0.86 | -0.45 | 2.90 | -40.08 |
| 3 | 1 | 521 | -5.79 | -7.96 | -1.94 | -0.61 | -0.39 | 1.72 | -9.25 |
| 3 | 2 | 260 | -13.17 | -16.14 | -1.99 | -0.63 | -0.37 | 2.37 | -17.92 |
| 3 | 3 | 173 | -15.02 | -18.72 | -1.78 | -0.56 | -0.26 | 2.95 | -20.95 |
| 3 | 4 | 130 | -34.84 | -38.56 | -2.59 | -0.82 | -0.40 | 2.96 | -40.79 |
| 4 | 1 | 521 | -3.48 | -5.36 | -1.37 | -0.43 | -0.28 | 1.50 | -6.48 |
| 4 | 2 | 260 | -13.77 | -16.39 | -2.21 | -0.70 | -0.38 | 2.09 | -17.97 |
| 4 | 3 | 173 | -8.86 | -12.01 | -1.20 | -0.38 | -0.23 | 2.51 | -13.91 |
| 4 | 4 | 130 | -36.85 | -40.59 | -2.66 | -0.84 | -0.45 | 2.98 | -42.84 |

Reading it:

- Every cell is negative net. Every cell is also negative gross, so this is not a cost
  problem. The ranking is wrong-signed before any cost is charged.
- Seven of sixteen cells have t below -2, the worst at -2.73. The best cell (1 week
  formation, 1 week holding) is -4.87 bp per rebalance, t -1.18.
- The holdout is negative in all sixteen cells. Discovery is negative in fifteen of
  sixteen.
- The pattern by formation window is monotone in the wrong direction: longer formation
  windows lose more. Four weeks of formation held four weeks loses 36.9 bp per rebalance
  gross. That is the signature of cross-sectional reversal in this universe over one to
  four week horizons, not momentum.

## The controls

| f | h | book percentile of 9,240 | null median bp | null 95th bp | p vs null | placebo median bp | p vs placebo | discovery bp | holdout bp |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.49 | -3.55 | 1.60 | 0.66 | -4.47 | 0.56 | -5.97 | -2.28 |
| 1 | 2 | 0.47 | -3.85 | 6.91 | 0.98 | -5.02 | 1.00 | -23.33 | -5.36 |
| 1 | 3 | 0.49 | -3.98 | 11.38 | 0.76 | -4.81 | 0.73 | -1.44 | -31.85 |
| 1 | 4 | 0.45 | -3.03 | 17.64 | 0.99 | -5.54 | 0.89 | -27.76 | -40.19 |
| 2 | 1 | 0.48 | -2.67 | 2.59 | 0.90 | -3.91 | 0.76 | -6.77 | -6.64 |
| 2 | 2 | 0.46 | -3.85 | 6.91 | 1.00 | -6.12 | 1.00 | -20.66 | -18.69 |
| 2 | 3 | 0.50 | -3.70 | 11.39 | 0.60 | -6.56 | 0.44 | 2.42 | -25.92 |
| 2 | 4 | 0.44 | -2.97 | 17.50 | 1.00 | -8.00 | 0.98 | -32.21 | -51.67 |
| 3 | 1 | 0.48 | -2.21 | 3.14 | 0.97 | -3.82 | 0.91 | -10.06 | -3.00 |
| 3 | 2 | 0.47 | -3.14 | 7.17 | 0.98 | -4.98 | 0.91 | -14.36 | -20.37 |
| 3 | 3 | 0.45 | -4.07 | 11.51 | 0.94 | -7.44 | 0.72 | -13.74 | -30.64 |
| 3 | 4 | 0.45 | -3.03 | 17.64 | 1.00 | -10.86 | 0.95 | -32.75 | -52.60 |
| 4 | 1 | 0.49 | -1.91 | 3.12 | 0.86 | -3.53 | 0.60 | -2.68 | -11.67 |
| 4 | 2 | 0.47 | -2.89 | 7.33 | 0.99 | -6.59 | 0.96 | -11.78 | -27.36 |
| 4 | 3 | 0.46 | -3.31 | 12.03 | 0.82 | -8.76 | 0.60 | -5.78 | -26.92 |
| 4 | 4 | 0.43 | -3.03 | 17.64 | 1.00 | -10.95 | 0.95 | -21.75 | -86.19 |

**Random-portfolio null.** Every admissible six-leg portfolio at each rebalance date is
enumerated: 9,240 of them. On an average date the actual book sits at the 43rd to 50th
percentile of that set. A book with no information sits at the 50th. The ranking
produces nothing, not even a little.

**Turnover-matched random paths.** 2,000 random six-leg books per cell on the same
dates, redrawn with the probability that reproduces the cell's own turnover, same costs.
No cell beats the null. Nine of sixteen cells are beaten by at least 95% of the random
books, which is a significant result in the wrong direction: the ranking is
anti-predictive at these horizons.

**Shifted-signal placebo.** The same machinery on a signal lagged by a random 1 to 52
weeks, 300 draws per cell. The actual result never stands out from the placebo
distribution (p from 0.44 to 1.00). Nothing depends on the exact window, because
nothing depends on the window at all.

**Bonferroni.** Sixteen cells, two-sided 5%: the bar is t 2.955. The project's cumulative
bar over 625 prior specifications plus these sixteen is t 3.95. Nothing clears either.
The largest absolute t in the table is 2.73 and it is negative.

## Pair level against currency level

Same eleven currencies, all 55 pairs, ranked on their own formation return, long top
three, short bottom three at one third each, same dates, same costs.

| f | h | currency net bp | currency Sharpe | currency DD | pair net bp | pair Sharpe | pair DD | pair turnover | pair net bp at half size |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | -4.87 | -0.37 | -0.34 | -5.97 | -0.20 | -0.54 | 3.70 | -2.98 |
| 1 | 2 | -18.00 | -0.73 | -0.41 | -32.90 | -0.58 | -0.69 | 3.73 | -16.45 |
| 1 | 3 | -10.40 | -0.29 | -0.25 | -13.83 | -0.17 | -0.42 | 3.69 | -6.92 |
| 1 | 4 | -31.39 | -0.66 | -0.37 | -61.71 | -0.53 | -0.71 | 3.77 | -30.86 |
| 2 | 1 | -6.73 | -0.52 | -0.37 | -9.60 | -0.33 | -0.53 | 3.03 | -4.80 |
| 2 | 2 | -20.08 | -0.78 | -0.46 | -30.69 | -0.52 | -0.63 | 3.73 | -15.35 |
| 2 | 3 | -5.93 | -0.17 | -0.14 | 7.84 | 0.09 | -0.20 | 3.67 | 3.92 |
| 2 | 4 | -37.90 | -0.86 | -0.45 | -82.12 | -0.77 | -0.74 | 3.79 | -41.06 |
| 3 | 1 | -7.96 | -0.61 | -0.39 | -14.58 | -0.51 | -0.61 | 2.67 | -7.29 |
| 3 | 2 | -16.14 | -0.63 | -0.37 | -36.04 | -0.62 | -0.61 | 3.35 | -18.02 |
| 3 | 3 | -18.72 | -0.56 | -0.26 | -31.24 | -0.38 | -0.40 | 3.73 | -15.62 |
| 3 | 4 | -38.56 | -0.82 | -0.40 | -83.14 | -0.74 | -0.68 | 3.76 | -41.57 |
| 4 | 1 | -5.36 | -0.43 | -0.28 | -13.05 | -0.46 | -0.58 | 2.41 | -6.53 |
| 4 | 2 | -16.39 | -0.70 | -0.38 | -37.71 | -0.72 | -0.67 | 3.11 | -18.86 |
| 4 | 3 | -12.01 | -0.38 | -0.23 | -43.47 | -0.61 | -0.59 | 3.54 | -21.74 |
| 4 | 4 | -40.59 | -0.84 | -0.45 | -76.25 | -0.66 | -0.71 | 3.77 | -38.12 |

Mean over the sixteen cells: currency -18.19 bp, pair -35.28 bp. The pair book looks
twice as bad, and it is exactly twice as big. Six pairs at one third each is 4.0 of
currency notional, because every pair is a long and a short currency; the currency book
is 2.0. Halve the pair book to match and the means are -17.64 bp against -18.19 bp. Ten
of the sixteen cells the pair book is the less bad one. On Sharpe the pair book is
slightly better, -0.48 against -0.59, and Sharpe does not care about size.

So the answer to his question is no. Currency-level construction does not beat
pair-level. It removes the double counting, and the double counting is real and
measurable: in the pair book a currency's average absolute exposure ranges from 0.50
units for JPY to 0.23 for EUR, against exactly 0.33 for every currency the currency
book selects. Two currencies that each appear in ten of the 55 pairs get weights 2.2x
apart. But removing that distortion changes nothing about the return, because the
ranking has no information in it at either level.

The pair book is also not a clean cross-sectional bet: its mean net USD exposure is 0.36
units against 2.0 of pair notional, so roughly 18% of the book is an unhedged dollar
position that the currency book cannot run by construction. Its slightly better Sharpe
comes with a worse drawdown, -58% against -35%, and part of it is that dollar bet.

## Momentum against carry

Cross-sectional rank correlation between the momentum score and a carry score built the
same way (three-month interbank rate minus the eleven-currency mean, from FRED OECD
series), averaged over every rebalance date: 0.02. By formation window it is 0.021,
0.021, 0.016, 0.020.

Correlation of the weekly returns of the momentum book and an identically built carry
book: -0.07, -0.03, -0.07, -0.01 for formation 1 to 4 weeks.

They are not the same trade. Momentum here is not carry in different clothes, and the
two books are essentially uncorrelated. That is the whole of what this test says about
carry.

Caveat, stated plainly: this carry reconstruction earns -1.3% a year at t -0.66, not the
+2.94% the project measured on its seven-currency tradeable subset. Different universe,
different construction, different rate series. So the correlation above is an answer
about whether the two signals overlap, not a verdict on carry.

## The reimplement check

Two engines, written separately, run against two sources. Each engine was also run on
the other engine's data, which separates a code difference from a data difference.

| f | h | ECB net bp | H.10 net bp | difference | ECB Sharpe | H.10 Sharpe | ECB pair bp | H.10 pair bp |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | -4.87 | -6.81 | 1.94 | -0.37 | -0.51 | -5.97 | -16.82 |
| 1 | 2 | -18.00 | -18.59 | 0.58 | -0.73 | -0.70 | -32.90 | -40.49 |
| 1 | 3 | -10.40 | -5.18 | -5.23 | -0.29 | -0.15 | -13.83 | -17.71 |
| 1 | 4 | -31.39 | -30.62 | -0.78 | -0.66 | -0.61 | -61.71 | -81.98 |
| 2 | 1 | -6.73 | -6.37 | -0.37 | -0.52 | -0.46 | -9.60 | -9.91 |
| 2 | 2 | -20.08 | -19.38 | -0.70 | -0.78 | -0.74 | -30.69 | -34.32 |
| 2 | 3 | -5.93 | 1.16 | -7.09 | -0.17 | 0.03 | 7.84 | 2.83 |
| 2 | 4 | -37.90 | -53.60 | 15.71 | -0.86 | -1.03 | -82.12 | -92.44 |
| 3 | 1 | -7.96 | -11.02 | 3.06 | -0.61 | -0.81 | -14.58 | -23.39 |
| 3 | 2 | -16.14 | -23.56 | 7.42 | -0.63 | -0.90 | -36.04 | -54.28 |
| 3 | 3 | -18.72 | -20.09 | 1.37 | -0.56 | -0.62 | -31.24 | -33.35 |
| 3 | 4 | -38.56 | -51.30 | 12.75 | -0.82 | -0.98 | -83.14 | -112.43 |
| 4 | 1 | -5.36 | -5.83 | 0.48 | -0.43 | -0.43 | -13.05 | -15.89 |
| 4 | 2 | -16.39 | -15.45 | -0.95 | -0.70 | -0.63 | -37.71 | -42.00 |
| 4 | 3 | -12.01 | -13.48 | 1.47 | -0.38 | -0.41 | -43.47 | -45.55 |
| 4 | 4 | -40.59 | -45.50 | 4.91 | -0.84 | -0.79 | -76.25 | -91.05 |

**The code replicates.** Feeding each engine the other engine's data reproduces the
other's table to within 1.6 bp per rebalance at the worst cell, and to 0.00 bp in most.
The two implementations are doing the same thing.

**The data does not.** The two official fixings disagree by 4.05 bp per rebalance on
average and 15.7 bp at the worst cell. Cell correlation 0.97, rank correlation 0.90,
sign agreement 15 of 16. At pair level the disagreement doubles to 9.02 bp, tracking the
doubled gross exposure.

The weekly return of a currency measured at 14:15 CET and at noon New York correlates
0.91 across the two sources. That is the whole cause: a 3 to 4 hour offset
between the 14:15 CET fix and noon in New York, on a weekly return whose standard
deviation is about 80 bp.

The consequence for the reimplement rule is direct. The two builds agree on the
conclusion, which is that the strategy loses. They would not agree on a positive
result: a 5 bp per rebalance edge is smaller than the 4 bp spread between two official
fixings of the same market. Any claim of an edge at this frequency would fail the
rebuild check on source disagreement alone, before anyone looked at the statistics.

## What this does not claim

Eleven G10 currencies only, no emerging markets, no forwards or swaps in the signal,
weekly official fixings rather than tradeable prices, one numeraire construction, one
decade. The four-week cells have 130 rebalances and low power; the one-week cells have
521.

It is not a claim that cross-sectional momentum fails everywhere. It is a claim that it
fails here, on this universe, at these frequencies, at both construction levels, on both
sources, gross and net.

DKK is pegged to EUR, so the eleven-currency cross-section really has ten independent
members and a long EUR against short DKK position is noise plus cost. Excluding DKK
changes nothing: 1wk/1wk goes from -4.87 to -4.26 bp, 2wk/4wk from -37.90 to -37.83,
3wk/4wk from -38.56 to -39.64, 4wk/1wk from -5.36 to -5.73. The universe was fixed
before the run, so DKK stays in the table, but the conclusion does not rest on it.

It is not a claim about carry, for the reason given above.

The reversal sign is worth one sentence and no more: the negative returns are largest at
three and four week formation windows, which is what short-horizon reversal looks like.
That was not the hypothesis being tested, it was not pre-registered, and finding it
inside a momentum test makes it an observation, not evidence.

## Deviations from the frozen spec

Three, all logged before the final run and none chosen on performance:

1. The rebalance grid was first anchored to the start of the loaded price history, which
   made the two, three and four week holding cells depend on how much history was
   loaded. It is anchored to the first week ending on or after 1 January 2015.
2. Price history is loaded from 2010 rather than 2014 so the shifted-signal placebo has
   a full 52 weeks of lag available. The evaluation window is unchanged.
3. Ties in the ranking break by currency order. On 3 of 521 dates a tie at the long or
   short boundary changed the position, worth up to 35 bp on those rebalances. Noted as
   a precision limit.

## Verdict

Dead at both construction levels on both sources: no cell beats a random six-leg
portfolio, nothing comes near the Bonferroni bar, and the sign is the wrong one for
momentum. Not worth forward-testing.
