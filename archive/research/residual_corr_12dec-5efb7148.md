# Dollar and carry factors against the two forward arms, and what they do to the joint drawdown

Ordered 12 December 2026, before anything else, because it tests a number already put in front of the user.
Code `factors_dollar_carry.py` and `residual_corr_test.py`.

## 1. The two factors, stated

**Dollar**: the first principal component of the seven majors' daily log returns, 2005-2025, 6,532 days. It
explains **54.6%** of the correlation-matrix variance. Sign fixed so that a positive value is dollar strength:
loadings EURUSD -0.431, GBPUSD -0.395, AUDUSD -0.436, NZDUSD -0.432, USDJPY +0.129, USDCHF +0.342,
USDCAD +0.385. No DXY is used because none is held clean.

**Carry**: the standard high-minus-low sort on BIS daily policy rates, monthly. The eight areas are ranked by
policy rate at the previous month end, the top three are bought against the bottom three, equal weight, held
through the following month, returns taken as each currency's return against the dollar. Rates as of the last
row: USD 3.88, EUR 2.50, JPY 1.25, GBP 4.00, CHF 0.00, CAD 2.50, AUD 4.85, NZD 2.75. The factor's own mean is
-0.51bp a day with an sd of 52.67bp.

Carry is constructible here, so the dollar-only version is not substituted for it; both are reported.

## 2. The three correlations, on the same 235 days

| | correlation | n |
|---|---|---|
| raw | **+0.0725** | 235 |
| dollar-residualised | **+0.0770** | 235 |
| dollar-plus-carry-residualised | **+0.0762** | 235 |

**The dollar factor changes the correlation by -0.005, and carry by a further -0.001. Both are far inside the
standard error of the estimate, which is 0.065 at this sample size.**

The raw correlation on the wider 265-day overlap is +0.117. That the sample alone moves the number by 0.045
while residualising on the dollar factor moves it by 0.005 is the whole answer to the question: the estimate is
noisy, and the dollar factor is not what is driving it.

## 3. Why: the legs are not dollar bets in their P&L

| leg | dollar beta, R per unit sd | R2 of the dollar regression | correlation with the dollar factor |
|---|---|---|---|
| the cell | +0.0139 | **0.0001** | +0.009 on 2,150 days |
| the reclaim leg | +0.0952 | **0.0139** | +0.118 on 253 days |

Adding carry: the cell's R2 becomes 0.0002, the reclaim leg's 0.0142.

A dollar factor that explains 54.6% of exchange-rate variation explains **0.01% of the cell's daily P&L and
1.4% of the reclaim leg's**. That is the parent's own caveat, quantified: a strategy's return is a small
residual of the variation it trades, and this one is very small. The two legs also have different dollar
exposures, which is why removing the dollar factor does not lower their mutual correlation: they do not share
the exposure in the first place.

## 4. The bad-day check, and the version of it that is not a tautology

The obvious table, the twenty worst joint days, is **not evidence and is not reported as such**. Days on which
both legs lose are the worst joint days by construction, so the table restates the definition of the sum. Any
study that presents it as a finding is presenting arithmetic.

The informative version conditions on one leg's bad days and asks what the other was doing:

- On the **65 days the reclaim leg stops out**, the cell's mean is **-0.026R** and it loses on **35 of 65
  (54%)**. Unconditionally the cell's mean is +0.080R and it loses on 56.6% of its days.
- On the 265 days both legs hold a position, the cell's mean is +0.201R against its unconditional +0.080R, and
  the reclaim leg's is +0.070R.

So on the reclaim leg's worst days the cell is mildly worse than usual in mean (-0.026R against +0.080R) and
no worse at all in hit rate. The two legs are not one bet at the tail, and the tail is not where the portfolio
claim fails.

## 5. The joint drawdown, which is the number that changes

The realised joint drawdown of -34.5R is one arrangement of the second leg's P&L in time. The counterfactual
keeps both legs' means and their factor exposures and permutes the reclaim leg's residual in five-day blocks,
2,000 draws:

| | joint drawdown | size at 8% | months to +8% | months to +13% |
|---|---|---|---|---|
| realised arrangement | -34.5R | 0.232% per R | 19.2 | 31.2 |
| **random placement, median** | **-37.8R** | **0.212% per R** | **21.0** | **34.1** |
| random placement, 5th percentile | -44.8R | 0.179% per R | 24.9 | 40.5 |
| the cell alone, for comparison | -39.4R | 0.203% per R | 24.3 | 39.5 |

The realised -34.5R is better than **82% of the 2,000 random placements**. Its total is not the explanation:
the realised combined total is +215.6R against a shuffled median of +212.5R, so the drift is preserved and only
the timing differs.

**So the honest joint drawdown is about -37.8R, not -34.5R, and the honest route is about 21 months, not 19.**
The improvement over the cell alone survives (24.3 months to 21.0, about 14% rather than the 27% the realised
arrangement implied) and it disappears in the bad tail, where the joint at the fifth percentile is 24.9 months
and no better than the cell alone.

## 6. What this does and does not establish

It establishes that the dollar and carry factors do not explain the co-movement between the two arms, and that
the two arms' P&L is almost unrelated to either factor. A null on the factor question, and a real result rather
than a failed test.

It does not establish that the realised diversification is structural. The drawdown reduction from -39.4R to
-34.5R is a favourable arrangement of the second leg's returns in time; the expected reduction is about 1.6R,
not 4.9R.

The limit, stated as the parent asked: the prior sets the direction of the question and does not answer it. A
factor explaining 54.6% of exchange-rate variation explains 0.01% and 1.4% of these two legs' P&L, and that is
the finding, not a failure to find one.
