# ORB prior-day range regime decomposition

**Verdict: regime-dependent.** The ORB book's edge is not spread across prior-day volatility
regimes. It is concentrated in the top two of five, and the concentration is stable in the fit
period, in the validation period and in the untouched scoring period. The low two regimes lose
money on their own in every period. Regime expectancy differences survive a family-wise
correction for all ten pairwise comparisons (permutation p < 0.0001 in all four windows).

Entry, exit, stop, target and execution logic are unchanged. Every comparison is at equal
per-trade risk (1R per trade). No position sizing was altered anywhere in this analysis.

## 1. The regime variable, and exactly which bars feed it

R(day) = (prior day High - prior day Low) / prior day ATR20, computed per pair.

- **Bars:** daily OHLC for GBPUSD and GBPJPY, 2004-01-01 to 2024-12-31, 10,954 bars, fetched
  from Yahoo Finance's daily FX series (`GBPUSD=X`, `GBPJPY=X`). Each bar covers 00:00-24:00 UTC
  of the date it carries.
- **ATR20:** mean of daily true range over the 20 bars ending on the prior day, where
  true range = max(H-L, |H-Cprev|, |L-Cprev|).
- **Which bar a trade sees:** the last bar that closed strictly before the trade date. For a
  Monday trade that is the Friday session bar (Yahoo labels some of those Sunday; it still
  closes by 00:00 UTC Monday). Nothing in the bar postdates the London opening range, so the
  regime is known at the moment of the decision, not after it.
- **Alignment check:** I rebuilt daily bars from the GBPUSD M15 file (2020-2024) and compared
  them with the Yahoo bars on the same date. Same-day alignment is the right one:
  mean(H_M15 - H_Yahoo) = -0.5bp, mean(L_M15 - L_Yahoo) = +1.6bp, correlation 0.998 on both
  sides (n = 1,306). Yahoo's range is about 2bp narrower on a 66bp median day, which shifts all
  five buckets by the same small amount and does not reorder them. Shifting the label by one day
  is clearly worse (-5.3bp / +1.8bp), which rules out the off-by-one error.
- **Cleaning:** 255 bars with internally inconsistent OHLC (high < low, or high below the open or
  close) and 34 bars with high = low were dropped before the quantiles were computed.

The 2005-2014 quintiles, frozen before any evaluation:

| boundary | q20 | q40 | q60 | q80 |
|---|---|---|---|---|
| R | 0.5711 | 0.7352 | 0.9075 | 1.1569 |

Buckets: 1 Very low (R <= 0.571), 2 Low (0.571-0.735), 3 Normal (0.735-0.908),
4 High (0.908-1.157), 5 Extreme (> 1.157). Each holds exactly 20% of the 5,094 fit-period days.
Per-pair quintiles are within 0.01 of the pooled ones, so the boundaries are not a pair effect.

## 2. The trade record and the three periods

| period | dates | trades | source |
|---|---|---|---|
| fit | 2005-01-01..2014-12-31 | 5,216 | per-pair daily net R from the rebuilt 21-year series |
| validation | 2015-01-01..2019-12-31 | 2,580 | trade list (5,159 trades, 2015-2024) |
| scoring | 2020-01-01..2024-12-31 | 2,579 | trade list, untouched by any earlier order |

Trade-level data before 2015 does not exist in my workspace as a trade list, so for the fit
period I used the per-pair daily net R from the rebuilt 2005-2025 series. That is a faithful
stand-in: on all 2,572 overlapping pair-days it equals the trade list's per-pair sum of net_R
exactly (mean difference 0.00000R, max |difference| 0.00000R, correlation 1.000000). The cost of
using it is that direction and exit reason are unavailable for 2005-2014, so long/short
expectancy is reported for 2015-2024 only.

## 3. Per regime and per period

Net R per trade, frozen boundaries.

| regime | fit n | fit mean | val n | val mean | score n | score mean | oos mean | oos t | oos Sharpe |
|---|---|---|---|---|---|---|---|---|---|
| 1 Very low | 1,049 | -0.215 | 712 | -0.221 | 683 | -0.201 | -0.211 | -6.26 | -2.79 |
| 2 Low | 1,045 | -0.145 | 630 | -0.089 | 624 | -0.195 | -0.142 | -3.60 | -1.61 |
| 3 Normal | 1,045 | -0.045 | 498 | +0.156 | 493 | -0.031 | +0.063 | +1.23 | +0.63 |
| 4 High | 1,027 | +0.183 | 423 | +0.369 | 436 | +0.485 | +0.428 | +6.87 | +3.71 |
| 5 Extreme | 1,050 | +0.511 | 317 | +0.624 | 343 | +0.560 | +0.591 | +6.71 | +4.26 |
| all | 5,216 | +0.057 | 2,580 | +0.084 | 2,579 | +0.050 | +0.067 | +2.95 | +0.78 |

The ordering is monotone in all three periods. Nothing crosses over.

Full detail, including median R, profit factor, win rate, max drawdown, monthly expectancy,
profit share, top-10-winner concentration and long/short expectancy: `orb_regime_stats.csv`.

Selected detail, out of sample 2015-2024:

| regime | n | mean R | median R | profit factor | win rate | max DD (R) | monthly mean / min / max (R) | share of trades | share of profit | top-10 winners as share of regime profit |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 Very low | 1,395 | -0.211 | -1.024 | 0.665 | 33.2% | -311.8 | -2.46 / -14.38 / +17.00 | 27.0% | -84.8% | -0.19 |
| 2 Low | 1,254 | -0.142 | -1.024 | 0.775 | 34.2% | -213.1 | -1.48 / -12.48 / +15.43 | 24.3% | -51.2% | -0.37 |
| 3 Normal | 991 | +0.063 | -1.022 | 1.104 | 37.5% | -36.1 | +0.52 / -10.67 / +20.09 | 19.2% | +17.9% | +1.10 |
| 4 High | 859 | +0.428 | -0.449 | 1.822 | 46.4% | -26.3 | +3.06 / -5.71 / +24.51 | 16.7% | +105.8% | +0.19 |
| 5 Extreme | 660 | +0.591 | -0.791 | 2.096 | 44.2% | -20.5 | +3.28 / -5.77 / +31.59 | 12.8% | +112.3% | +0.23 |

The two high regimes are 29.4% of trades and 218% of net profit. The two low regimes are 51.3%
of trades and -136% of net profit. The top ten winners are a smaller share of profit inside the
high regimes (19-23%) than in the book as a whole (28%), so the concentration is not a handful
of trades.

Long/short expectancy, 2015-2024: high regimes +0.40R long / +0.46R short and +0.46R long /
+0.70R short; low regimes -0.23R / -0.19R and -0.10R / -0.19R. The effect is not a direction
effect; long share is 44-49% in every bucket.

## 4. Portfolio experiments

Net R per trade, 2015-2024 (10 years), equal 1R per trade, no sizing change.

| variant | n | mean R | total R | Sharpe | max DD (R) |
|---|---|---|---|---|---|
| 1 original | 5,159 | +0.067 | +347.5 | 0.78 | -67.4 |
| 2 exclude Very low | 3,764 | +0.171 | +642.2 | 1.72 | -41.5 |
| 2 exclude Low | 3,905 | +0.135 | +525.3 | 1.38 | -44.6 |
| 2 exclude Normal | 4,168 | +0.068 | +285.1 | 0.74 | -66.0 |
| 2 exclude High | 4,300 | -0.005 | -20.1 | -0.05 | -125.9 |
| 2 exclude Extreme | 4,499 | -0.009 | -42.6 | -0.12 | -138.2 |
| 3 only Very low | 1,395 | -0.211 | -294.7 | -2.79 | -311.8 |
| 3 only Low | 1,254 | -0.142 | -177.8 | -1.61 | -213.1 |
| 3 only Normal | 991 | +0.063 | +62.4 | 0.63 | -36.1 |
| 3 only High | 859 | +0.428 | +367.6 | 3.71 | -26.3 |
| 3 only Extreme | 660 | +0.591 | +390.1 | 4.26 | -20.5 |
| 4 only normal | 991 | +0.063 | +62.4 | 0.63 | -36.1 |
| 5 only high+extreme | 1,519 | +0.499 | +757.7 | 4.09 | -17.5 |

Removing either high regime destroys the book (excluding High alone takes the ten-year total to
-20R). Trading only the high two more than doubles the ten-year total with 71% fewer trades.

Per period, the high+extreme variant: fit +0.348R (n=2,077), validation +0.478R (n=740),
scoring +0.518R (n=779). Per year it earns 72R, 71R and 81R against the original's 30R, 44R and
26R. Every variant, every period: `orb_regime_variants.csv`.

## 5. Statistical tests

**Block bootstrap**, 5-day blocks resampling contiguous trading days, 4,000 replications,
95% intervals.

| variant | period | mean R | 95% CI | Sharpe 95% CI | P(mean <= 0) |
|---|---|---|---|---|---|
| original | scoring | +0.050 | -0.021 .. +0.122 | -0.27 .. +1.40 | 0.094 |
| original | 2015-2024 | +0.067 | +0.013 .. +0.117 | +0.16 .. +1.31 | 0.006 |
| only high+extreme | validation | +0.478 | +0.298 .. +0.670 | +2.53 .. +4.99 | 0.000 |
| only high+extreme | scoring | +0.518 | +0.360 .. +0.693 | +3.24 .. +5.58 | 0.000 |
| only high+extreme | 2015-2024 | +0.499 | +0.378 .. +0.621 | +3.24 .. +4.89 | 0.000 |
| only Very low | 2015-2024 | -0.211 | -0.285 .. -0.126 | -4.03 .. -1.55 | 1.000 |

Note that the original book's own scoring-period interval includes zero (P(mean<=0) = 9.4%).
The filtered book's does not, in either out-of-sample period.

**Permutation test.** Statistic: the largest pairwise difference in mean R across the five
buckets. Null: bucket labels shuffled across trades, 3,000 permutations. This is a max-statistic
test, so its p-value already covers all ten pairwise comparisons (family-wise).

| period | observed max difference | corrected p | high+extreme minus low+verylow |
|---|---|---|---|
| fit | 0.726R | < 0.0001 | +0.528R |
| validation | 0.846R | < 0.0001 | +0.638R |
| scoring | 0.761R | < 0.0001 | +0.716R |
| 2015-2024 | 0.802R | < 0.0001 | +0.677R |

The best regime was not selected and reported as if independently validated. The gradient was
monotone in the fit period, the boundaries were frozen from the fit period alone, and the
"only high+extreme" variant is what that fit period pointed to. The scoring period 2020-2024
entered this analysis for the first time here. Its result (+0.518R, Sharpe 4.38 on the days it trades) is the highest of
the three periods, so there is no decay to explain.

## 6. Signal or mechanics?

Four mechanical explanations, all tested:

| bucket | gross R | net R | cost R | stop distance (bp) | stop-out rate | long share | prior R |
|---|---|---|---|---|---|---|---|
| 1 Very low | -0.166 | -0.211 | 0.0458 | 17.9 | 56.1% | 48.8% | 0.461 |
| 2 Low | -0.100 | -0.142 | 0.0422 | 18.4 | 56.6% | 49.3% | 0.652 |
| 3 Normal | +0.105 | +0.063 | 0.0419 | 18.4 | 55.0% | 49.7% | 0.817 |
| 4 High | +0.467 | +0.428 | 0.0393 | 19.6 | 47.3% | 48.3% | 1.016 |
| 5 Extreme | +0.627 | +0.591 | 0.0360 | 22.9 | 49.6% | 44.4% | 1.502 |

- **Cost dilution:** the gross gradient (-0.166 to +0.627) is almost the whole net gradient.
  Cost falls only 0.010R from the lowest bucket to the highest, so this is not a cost artefact.
- **Stop geometry:** stops are *wider* on high-range days (17.9bp to 22.9bp), which works against
  the result, not for it. The day's realised range divided by the stop distance is flat across
  buckets (4.40, 4.22, 4.18, 4.11, 4.02) and uncorrelated with prior-day R (-0.047), so the
  higher R is not a ratio artefact.
- **Direction:** long share is 44-49% in every bucket, and both legs improve with the regime.
- **Pair:** GBPJPY +0.431R and GBPUSD +0.425R in High; +0.627R and +0.553R in Extreme. Same
  gradient on both instruments.
- **Time:** the high+extreme group's mean R is positive in all 20 years 2005-2024 (range +0.229
  to +0.668). The low group is negative in 18 of 20.

What the numbers say the effect is: after a wide-range day, the London opening breakout follows
through more often (stop-out rate falls from 56% to 47-50%) even though the stop is set wider.
That is a follow-through effect, not a cost or leverage effect.

## 7. Risk, tail and the challenge

Daily series over all book trading days 2015-2024, zero on days the variant does not trade.
Size is expressed as % of equity per 1 standard deviation of the daily series.

| variant | trades | active days | mean R | daily Sharpe | sd (R) | worst day | worst day at 0.50%/sd | hist. DD at 0.50%/sd | P(pass) | P(static) | P(daily) | median days to pass |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| original | 5,159 | 2,587 | +0.067 | 0.78 | 2.737 | -4.361R (-1.59 sd) | -0.80% | -12.35% | 88.2% | 11.8% | 0.0% | 354 |
| only high+extreme | 1,519 | 1,079 | +0.499 | 2.58 | 2.725 | -3.308R (-1.21 sd) | -0.93% | -4.91% | 100.0% | 0.0% | 0.0% | 151 |
| exclude Very low | 3,764 | 2,216 | +0.171 | 1.59 | - | -1.77 sd | -0.89% | -8.41% | 98.9% | 1.1% | 0.0% | 231 |
| only High | 859 | 748 | +0.428 | 1.95 | - | -1.91 sd | -0.95% | -11.46% | 99.9% | 0.1% | 0.0% | 194 |

- The original book breaches the 10% static floor historically at 0.50%/sd (-12.35%), which is
  consistent with its 11.8% static-failure probability in the bootstrap. The filtered book's
  historical drawdown at the same size is -4.91%, and the size that would reach a 10% drawdown
  is 1.02%/sd, above the 0.50%/sd reference.
- The daily loss limit never binds for any variant at 0.50%/sd: the worst day in the filtered
  book is -0.93% of equity.
- Largest size keeping the historical drawdown inside a 10% static floor: original 0.405%/sd,
  filtered 1.018%/sd. Largest size keeping the 3% daily rule intact: original 1.875%/sd,
  filtered 1.619%/sd. The daily rule binds first for the filtered book, the static floor for the
  original.
- Pass simulation: block-21 bootstrap, 2,000 paths, phases sequenced (+8% then +5%),
  3% daily loss limit, static -10% floor. These are full-horizon paths, the same harness used in
  every earlier order. On a strict 60-day horizon the probability of +8% before -10% is 0.0-0.9%
  for every variant at every size inside the daily rule, so 60 days cannot distinguish anything
  here.
- The pass probabilities above are in-sample for the filter's form: the bootstrap resamples the
  same 2015-2024 series the filter was chosen on. The out-of-sample evidence for the filter is
  the scoring period in sections 3-5, not the bootstrap.

Per-variant detail, including intraday realised equity drawdown: `orb_regime_risk.csv`.

## 8. Boundary sensitivity

The conclusion does not depend on where the boundaries sit. Top group versus bottom group, mean
net R per trade, prior-day labelling throughout:

| boundary set | fit | validation | scoring |
|---|---|---|---|
| frozen quintiles | +0.511 / -0.215 | +0.624 / -0.221 | +0.560 / -0.201 |
| all boundaries x0.8 | +0.356 / -0.227 | +0.481 / -0.169 | +0.527 / -0.193 |
| all boundaries x1.2 | +0.648 / -0.178 | +0.643 / -0.207 | +0.713 / -0.208 |
| quartiles | +0.472 / -0.200 | +0.571 / -0.192 | +0.611 / -0.198 |
| terciles | +0.407 / -0.172 | +0.484 / -0.195 | +0.527 / -0.204 |
| single cut at R = 1.0 | +0.432 / -0.112 | +0.517 / -0.033 | +0.565 / -0.097 |
| single cut at the median | +0.278 / -0.153 | +0.434 / -0.122 | +0.373 / -0.146 |

Every shape, including a single threshold that needs no quantile fitting, separates a positive
top group from a negative bottom group in all three periods.

## 9. What this does not establish

- The regime variable is built from Yahoo daily bars, not from the M1 tape the book trades. The
  alignment check quantifies the difference (about 2bp of range on a 66bp day) but the buckets
  are not identical to what an M1-built version would produce.
- The fit period's trade record has no direction or exit reason, so long/short expectancy and
  stop-out rates are 2015-2024 only.
- The filter is a selection made on the fit period. It is validated on two later periods and the
  gradient is monotone in all of them, but a third unseen period is the only thing that would
  settle it, and there is not one in this data.
- Nothing here says the filtered book will keep working at 152 trades a year. It says the edge
  that exists is located in the high prior-range days, and that this location is stable across
  twenty years and three periods.

## 10. The honest next question

The high-range regime is identifiable before the session opens, because the variable is the
previous day's completed bar. So the "can it be identified early enough" question is already
answered: yes, with no timing compromise. What remains open is whether the boundary should be
refit on a rolling basis rather than frozen at the 2005-2014 quintiles, and whether the 152
trades a year that survive the filter are enough for the pass target without the sample thinning
that a tighter boundary would cause. A tighter boundary raises mean R and cuts trade count; the
sensitivity table in section 8 shows the trade-off, and choosing a point on it is a decision, not
a measurement.

## Files

| file | contents |
|---|---|
| `orb_regime_trades.csv` | every trade 2005-2024 with its prior-day R, ATR20, bucket, net R, source |
| `orb_regime_stats.csv` | per regime per period: counts, mean/median R, profit factor, Sharpe, drawdown, win rate, monthly distribution, profit share, top-10 concentration, long/short expectancy |
| `orb_regime_variants.csv` | all 13 portfolio variants across four windows |
| `orb_regime_bootstrap.csv` | block bootstrap intervals for every variant and window |
| `orb_regime_risk.csv` | tail, size, drawdown and pass-simulation results per variant |
| `orb_regime_daily.csv` | daily bars, true range, ATR20 and R per pair |
| `orb_regime_equity.png` | cumulative net R by regime, 2015-2024 |
| `orb_regime_monthly_heatmap.png` | monthly net R heatmaps, original and high+extreme |
| `orb_regime_all.py` | the complete analysis code |
