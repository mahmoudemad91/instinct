# Cross-class correlation of the reversal family: is the ceiling a within-class property?

Step three of the 08:34 order, run 12 December 2026. Code `cross_class_daily.py` and `cross_class_corr.py`.

**The family**: `fadeL10`, `SPEC_eurusd_arm.md` section 2, run unchanged and **gross** on every instrument in
every class. Gross because a correlation does not use cost, which is the reading the parent accepted, so the
energy proxy cost is never consulted here.

**The 0.084 reference is a different object and must be said first.** The stock cross-section figure is a
pairwise phi correlation of the RSI(2) daily event indicator, a signal-indicator correlation. What is measured
here is the correlation of the family's daily return series, and separately the correlation of raw daily
returns. The comparison is indicative, not like for like.

## 1. What was run, and the clock approximation

32 instruments: crypto 9 (BTC, ETH, SOL, ADA, XRP, DOGE, LTC, BCH, LINK), energy 4 (CL, NG, WTIUSD, BCOUSD),
indices 7 (NQ, ES, YM, RTY, NSXUSD, SPXUSD, UKXGBP), metals 5 (GC, SI, HG, PL, XAUUSD), FX 7 majors.

Where the clock forces an approximation, named rather than adapted: the specification's daily bar is a calendar
day in Europe/London 00:00-23:59. That is exact for the six instruments we hold as one-minute panels, which are
resampled here. For the Yahoo series it is the vendor's own daily bar, 00:00 UTC for crypto and the exchange
session for futures, so the 10-day lookback counts vendor bars rather than London days for those instruments.
Brent stops in 2017 and the WTI panel in 2023, both named in the data statement.

The family's own mean R per trade by class, gross: crypto **-0.12 to -0.004** across the nine coins, energy
+0.005 to +0.049, indices -0.018 to +0.024, metals -0.057 to +0.019, FX -0.041 to +0.039. The class with the
lowest correlation is the class where this family loses most.

## 2. Instrument level, on days both instruments hold a position

| | pairs | mean | median | max |
|---|---|---|---|---|
| **within class** | 93 | **+0.552** | +0.573 | +0.878 |
| **across class** | 231 | **+0.103** | +0.117 | +0.400 |
| pooled | 324 | +0.232 | | |

Within class: indices +0.674, crypto +0.594, energy +0.534, FX +0.426, metals +0.423.

Across class, by block: crypto x FX **-0.025**, crypto x energy **-0.024**, crypto x metals **-0.008**,
indices x metals +0.055, energy x metals +0.065, energy x FX +0.068, energy x indices +0.123,
FX x indices +0.125, FX x metals +0.166, crypto x indices **+0.187**.

## 3. Class level, equal weight inside each class

| | crypto | energy | fx | indices | metals |
|---|---|---|---|---|---|
| crypto | 1.000 | -0.007 | +0.002 | +0.171 | -0.033 |
| energy | -0.007 | 1.000 | +0.074 | +0.114 | +0.056 |
| fx | +0.002 | +0.074 | 1.000 | +0.135 | +0.138 |
| indices | +0.171 | +0.114 | +0.135 | 1.000 | +0.081 |
| metals | -0.033 | +0.056 | +0.138 | +0.081 | 1.000 |

Overlapping days on each pair: crypto-energy 559, crypto-fx 822, crypto-indices 763, crypto-metals 802,
energy-fx 916, energy-indices 851, energy-metals 981, fx-indices 1,101, fx-metals 1,336, indices-metals 1,160.
Mean cross-class at the class level **+0.073**.

## 4. The ceiling, on the formula that applies

Pooled bets across the 32 instruments: **257.2 per 60 days**, on a flat 15-year span for every instrument
although the spans differ, which is a simplification and does not change the conclusion.

| average pairwise rho | N_eff at N = 257 | ceiling 1/rho |
|---|---|---|
| within class, +0.552 | 1.8 | 1.8 |
| across class, +0.103 | 9.4 | 9.8 |
| pooled, +0.232 | 4.3 | 4.3 |

Reaching 80 effective bets at this N needs an average pairwise rho of **0.0086**, a tenth of the across-class
figure and a sixty-fourth of the within-class one.

## 5. Reference: raw daily returns, no rule involved

Within class **+0.488** (94 pairs), across class **+0.102** (394 pairs). The same five-to-one ratio appears in
the underlying returns, so the co-movement is in the markets rather than added by the rule.

## 6. What this answers

Cross-class correlation is about five times lower than within-class: +0.103 against +0.552 at the instrument
level, +0.073 at the class level. Going across classes raises the ceiling from about 1.8 effective bets to
about 10.

It does not come in well below 0.084. At +0.103 it sits at the reference, and the pooled figure is higher
still. So on the parent's own stated test the reading is the negative one: **the ceiling is general, not a
property of the two classes we happened to test.** The blocks that do sit at or below the reference are the
ones the venue cannot use: crypto, where the ceiling is lowest, is two tradable pairs with no intraday history,
and crypto x indices at +0.187 is the one block that is clearly above it.

The honest statement of the mechanism: this family is a short-horizon reversal bet, and short-horizon reversal
returns across markets share a common component, so adding classes moves the ceiling by a factor of five and
leaves it an order of magnitude short of 80.
