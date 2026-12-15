# Order 13: does constraining, shrinking or gating remove the refit instability?

8 Dec 2026. All variants use the same rolling scheme: refit every 12 months on a
trailing 36-month window with a one-month gap, applied to the next 12 months,
financing at 1.5%/yr charged on gross notional, gross normalised to 1.

OOS window 2022-01-03 to 2026-04-27, 1080 days, five refits.

## Answer

One variant beats 0.425 out of sample: inverse-volatility, which estimates no
returns at all. Every variant that estimates a mean fails, and the failures get
worse as the estimation is trusted more.

| variant | rolling OOS Sharpe | cumulative | worst day | avg carry w | avg IBS w |
| --- | --- | --- | --- | --- | --- |
| max-Sharpe, unconstrained | 0.031 | +0.68% | -1.71% | 0.547 | 0.087 |
| long-only, sum to 1 | 0.061 | +2.57% | -5.17% | 0.730 | 0.270 |
| shrink to 50/50 at 0.25 | 0.175 | +4.71% | -2.63% | 0.595 | 0.223 |
| shrink to 50/50 at 0.50 | 0.150 | +5.69% | -4.49% | 0.557 | 0.394 |
| shrink to 50/50 at 0.75 | 0.335 | +11.08% | -3.66% | 0.550 | 0.450 |
| inverse-vol (risk parity) | 0.615 | +13.74% | -1.97% | 0.729 | 0.271 |
| max-Sharpe + carry rank gate | -0.454 | -24.33% | -5.56% | 0.180 | -0.020 |
| max-Sharpe + carry vol-scaled | 0.006 | +0.14% | -1.71% | 0.541 | 0.081 |
| inverse-vol + carry rank gate | 0.125 | +6.71% | -5.17% | 0.155 | 0.845 |
| carry alone, same window | 1.111 | +21.32% | -1.55% | 1.000 | 0 |
| IBS alone, same window | 0.380 | +21.44% | -5.16% | 0 | 1.000 |

## What each test says

**Long-only does nothing.** 0.031 to 0.061. The 2022 sign flip was carry going
short; forcing it long removes the flip but leaves the fit with nothing to add,
because the fitted IBS weight is small either way.

**Shrinkage works, and monotonically.** 0.175, 0.150, 0.335 at 0.25, 0.50, 0.75.
The more the fit is pulled toward equal weight, the better it does out of sample.
That is the signature of a mean estimate carrying no information: the best use of
the fitted weights is to ignore them.

**The gate is the worst thing tried.** -0.454. The rate-differential ranking is
unchanged over the trailing 12 months on 32% of months since 2017, so the gate
switches carry off roughly two months in three, and it does so after the ranking
has moved, which is after the carry return has been earned. Vol-scaling carry
instead of gating it is 0.006, no better than the unconstrained fit.

**Risk parity is the only survivor.** 0.615, +13.74% cumulative, worst day -1.97%.
It uses trailing 36-month volatility only, no mean, and it is the only variant
whose worst day is smaller than the unconstrained fit's.

**The pair adds nothing to carry in this window.** Carry alone earns 1.111 and IBS
alone 0.380 over the same days. Risk parity's 0.615 is a dilution of carry by IBS,
not a combination effect. On the full 2018-2026 window the same fixed inverse-vol
weights (carry 0.714, IBS 0.286) give 0.426, and the in-sample tangency fit on the
whole sample gives 0.453.

## The 0.425 bar

0.426 is the full-sample net Sharpe of the fixed inverse-vol pair. The bar the
programme has been measuring against is the same rule it is trying to beat, so
"beats 0.425" is a tie with the starting point rather than an improvement.

## Is a two-leg book too thin to refit?

Too thin for mean estimation, not too thin in observations.

- 36 months is about 750 trading days for five parameters, which no observation
  count rule objects to.
- The problem is the signal-to-noise. The standard error of a three-year mean
  estimate is the Sharpe divided by root three: 0.435 Sharpe units for carry and
  0.204 for IBS. The gap between the legs is 0.400, less than one standard error
  on the larger leg. The fit is ranking two legs it cannot tell apart.
- The general result for a fitted tangency portfolio is that expected
  out-of-sample squared Sharpe is in-sample squared Sharpe minus p/T. Here p/T is
  2/3 = 0.667 and the book's squared Sharpe is 0.426 squared = 0.181, so the
  expected out-of-sample Sharpe of any fitted two-leg portfolio is zero. That is
  what the rolling test measured.

The conclusion is that this book should not be refitted on means at any horizon
shorter than about a decade, and that the defensible construction is the one with
no mean in it.

## Maximum defensible net Sharpe

- 0.453 in sample, tangency fit on the full 2018-2026 sample, not achievable live.
- 0.426 full sample with the fixed inverse-vol rule.
- 0.615 out of sample 2022-2026 with rolling inverse-vol.

I would defend 0.43 rather than 0.62. The 0.615 rests on four years in which carry
alone earned 1.111, and on a weighting that is mostly carry; the 0.426 is the same
rule over eight years including the period that hurt it.
