# Cross-family correlation test, four steps

Ordered 12 December 2026. Code `portfolio_corr_test.py`, second construction `pc_robust.py`.
Every figure below is measured on the per-trade lists named in section 1. Nothing here is a verdict.

## 0. What the partition had to be

Two splits were forced by the data before any correlation could be read.

The four-leg intraday book is not one family. Its `yen` leg is the USDJPY opening-range rule at correlation
**+0.998** with the frozen cell over 2,686 overlapping days, so it is a duplicate of the opening-range family
and is removed from every figure. Its `cable` leg is the same rule on a second instrument at **+0.114** over
2,661 days; that number is a within-family correlation and is reported as such, not as a family.

The intraday-momentum family's two arms are exact mirrors, so only the momentum arm is a family. The reversal
arm is used as the common reversal factor. The consequence is that the momentum arm's beta on that factor is
**-1.000 with R2 1.000**, a construction identity rather than a finding, and it is labelled that way wherever
it appears.

## 1. The families

| family | bets | span | mean | sd | bets/60d |
|---|---|---|---|---|---|
| opening range (USDJPY cell, net R) | 3,974 | 2005-01-04 to 2025-12-31 | +0.0751 | 1.4727 | 31.1 |
| intraday momentum (indices, net bp) | 4,893 | 2009-03-16 to 2025-12-31 | -1.6032 | 15.8962 | 47.9 |
| intraday momentum (FX, net bp) | 5,309 | 2005-01-03 to 2025-12-31 | -1.7936 | 6.5472 | 41.6 |
| multi-day hold H=5 (gross bp) | 5,271 | 2005-01-03 to 2025-12-23 | +1.0933 | 74.5883 | 41.3 |
| reversal (EURUSD fade+reclaim, net R) | 1,726 | 2005-01-11 to 2025-12-23 | +0.0449 | 0.7159 | 13.5 |

Excluded for want of a per-trade list: the RSI(2) stock cross-section (it lives with the literature agent and
its 65-stock panel was never written to this workspace), the index and metal cells of the opening-range family
whose panels are quarantined or unpriced (T984: four of five instruments unpriced), the carry construction
(a monthly basket with no per-trade list), and the four-leg book as a whole for the reason in section 0.

The multi-day family enters **gross**: its own record carries no cost model. Net of its measured 1.720bp fee
it is **-0.6267bp**, so its positive mean does not survive its own cost.

## 2. Raw pairwise correlation, overlapping position days only

|  | ORB | IX mom | FX mom | MD H=5 | REV |
|---|---|---|---|---|---|
| ORB | 1.000 | -0.029 | +0.082 | +0.059 | +0.011 |
| IX mom | -0.029 | 1.000 | +0.014 | +0.002 | -0.021 |
| FX mom | +0.082 | +0.014 | 1.000 | +0.064 | +0.026 |
| MD H=5 | +0.059 | +0.002 | +0.064 | 1.000 | +0.019 |
| REV | +0.011 | -0.021 | +0.026 | +0.019 | 1.000 |

Overlapping days: ORB-IX 3,583; ORB-FX 3,971; ORB-MD 3,963; ORB-REV 1,196; IX-FX 4,168; IX-MD 4,158;
IX-REV 1,307; FX-MD 5,268; FX-REV 1,627; MD-REV 1,618.

Mean **+0.023**, median +0.016, min -0.029, max +0.082. The registered kill line is about 0.3.

Rank correlation on the same days agrees: mean **+0.030**, max +0.117, so the result is not an artefact of the
multi-day series' fat tails.

## 3. Residual correlation after regressing each family on a common reversal factor

Factor = the FX reversal arm (5,309 days, mean -1.6792bp).

| family | beta | corr with factor | R2 | n |
|---|---|---|---|---|
| ORB | -0.0183 | -0.082 | 0.007 | 3,971 |
| IX mom | -0.0339 | -0.014 | 0.000 | 4,168 |
| FX mom | -0.9998 | -1.000 | 1.000 | 5,309 |
| MD H=5 | -0.7305 | -0.064 | 0.004 | 5,268 |
| REV | -0.0027 | -0.026 | 0.001 | 1,627 |

Residual matrix, mean **+0.005**, median +0.004, min -0.030, max +0.052.

Robustness on a second factor, the index reversal arm (4,893 days): residual mean **+0.020**, median +0.019,
min -0.055, max +0.072. On that factor the residual sits at the raw level rather than below it.

So the answer to the registered question is factor-dependent and both readings are near zero: against the FX
reversal factor the residual collapses from +0.023 to +0.005, against the index reversal factor it does not
move (+0.020 against +0.023).

## 4. The joint count

| family | bets/60d |
|---|---|
| opening range | 31.1 |
| intraday momentum (indices) | 47.9 |
| intraday momentum (FX) | 41.6 |
| multi-day hold H=5 | 41.3 |
| reversal | 13.5 |
| **total raw** | **175.4** |

Haircut N_eff = N_raw / (1 + (k-1)rho) with k=5: at the raw mean +0.023, **160.8 effective per 60 days**; at
the residual mean +0.005, **171.8**. The registered gate is 80.

Restricted to the families whose own record shows a positive mean (opening range 31.1, multi-day 41.3,
reversal 13.5), the raw count is **86.0 per 60 days** before any haircut. Of those three, the multi-day number
is gross and negative net of its own fee, and the reversal number is a post-hoc subset of a book that was
closed (+0.0449R, t 2.61, made of eurusd_reclaim +0.0896R t 2.85 and eurusd_fade +0.0147R t 0.82), so it is
not a registered family.

## 5. A defect in my own first pass, and the construction that caught it

The first pass grouped the index-momentum series on the entry **timestamp** rather than the calendar day,
producing 11,142 pseudo-days where the data has 4,893 days. That broke alignment against every other family
and reported the index-FX correlation as **+0.135**; the true value is **+0.014**. The second construction,
which rebuilds both series from the raw CSVs and computes the correlation with a hand-rolled formula
(+0.013931, matching the corrected builder to six decimals), is what caught it. The corrected figures are the
ones in sections 2 to 4. No figure from the first pass was reported.

## 6. What these numbers do and do not say

They say the families are not the same bet: no pairwise correlation exceeds +0.082 and the mean is +0.023,
against a kill line of 0.3. On this measurement diversification across families is real, and the joint count
clears the 80 gate by a factor of two before any expectancy is considered.

They do not say a portfolio of these families has an edge. Three of the five have negative means. The two
positives are one gross number that is negative net of its own fee and one post-hoc subset of a closed book.
A count is a count of bets, not of positive-expectancy bets, and the count of the latter is the number in the
last paragraph of section 4.
