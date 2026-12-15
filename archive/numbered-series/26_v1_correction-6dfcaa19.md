# Correction: my V1 was wrong, and the sign flips

Written 9 December 2026, 00:20. This withdraws every V1 number in `24_v1_crosscheck.md` and
`25_target_shape.md`.

## The bug

My V1 was not a plain half-at-2R. Two lines in the exit walk were wrong.

**Bug 1, the one that matters.** When the stop was hit **before** the partial filled, I booked the
trade at **-0.5R** instead of -1.0R. The line read
`v1 = (1.0 if banked else 0.0) + 0.5*(-1.0)`, which evaluates to -0.5 when nothing has been banked.
It should be -1.0: the whole position is still on. That halved every losing trade that never reached
2R, which is about 78% of them.

**Bug 2.** When the trade reached the 16:00 clock without a partial, I booked **half** the full
outcome instead of the full outcome. The line read `0.5*s*(cc[-1]-entry)/risk` where it should be
`s*(cc[-1]-entry)/risk`.

Together they inflated V1's mean by about 0.17R per trade unfiltered and, more importantly, suppressed
its variance, which is why its standard deviation came out at 1.2130R instead of the true 1.3670R and
why its cap looked 36% higher than it should have.

## The five answers

1. **What happens to the remaining half's stop after the partial?** Nothing. It stays at the original
   opposite extreme of the range and is never moved to entry, to the partial level or anywhere else.
   There is no stop move in my V1. The sign flip was the loss-halving bug, not a stop move.
2. **Cost on the two-exit trade?** One round turn, charged identically to V0. Notional traded is two
   units either way: entry 1 plus exit 1, against entry 1 plus partial 0.5 plus final 0.5. The spread
   paid is the same 0.62bp / 0.89bp, so `cost_R` is the same.
3. **Is the partial credited on the entry bar?** No. Only from the bar after the entry bar (`j > i`).
4. **What is 2R measured against?** The initial risk in price, `|entry - stop|`, gross of cost. Cost
   is subtracted afterwards as `cost_R = cost_bp / risk_in_bp`.
5. **The slice.** Below.

## The slice, corrected panel, filtered book, 2015-2024, same rows

| | mine | the book's owner |
|---|---|---|
| trades | 1,447 | 1,517 |
| clock exit | **+0.5342R** | +0.5382R |
| half at 2R | **+0.4549R** | +0.4512R |
| paired difference | **-0.0794R** | -0.0869R |
| t | **-4.96 day-clustered, -5.47 naive** | -5.81 |

The two engines agree to 0.004R on both means and to 0.008R on the paired difference. The trade counts
differ because the other engine walks the broker's 5,159 rows and mine walks my own rebuild of 4,929;
the conclusion does not depend on that.

Rest of the book, my rebuild, corrected clock, plain half at 2R with the stop unchanged:

| slice | n | clock | half at 2R | paired | t (day-clustered) |
|---|---|---|---|---|---|
| filtered 2005-2025 | 3,640 | +0.4495 | **+0.3803** | **-0.0692** | **-7.61** |
| filtered 2015-2024 | 1,447 | +0.5342 | +0.4549 | -0.0794 | -4.96 |
| filtered 2005-2014 | 2,049 | +0.3917 | +0.3317 | -0.0600 | -5.44 |
| unfiltered 2005-2025 | 10,578 | +0.0869 | +0.0752 | -0.0118 | -2.61 |
| unfiltered 2005-2014 | 5,135 | +0.0937 | +0.0849 | -0.0088 | -1.36 |
| unfiltered 2025 | 514 | -0.0298 | -0.0376 | -0.0078 | -0.44 |

The partial costs money in every slice. It is worst where the book is strongest: -0.079R on the
filtered 2015-2024 block, which is the period the incumbent is best in.

## What this does to the pass probabilities

Filtered book, 244 starts, one total clock, 60 days:

| | cap | pass | 95% CI | P1 | P2 given P1 | worst day | deepest drawdown |
|---|---|---|---|---|---|---|---|
| V0 | 0.4555% | **12.7%** | [8.2, 17.6] | 38.1% | 33.3% | -1.04% | -5.59% |
| V1 at its own ceiling | 0.5486% | **12.7%** | [7.8, 17.6] | 40.6% | 31.3% | -1.25% | -6.58% |
| V1 at V0's cap | 0.4555% | **6.6%** | [2.9, 10.7] | 29.9% | 21.9% | -1.04% | -5.47% |

At its own ceiling the partial is **exactly neutral**: the lower variance buys 20% more size, and that
buys back precisely the expectancy it destroys. At a fixed size it halves the pass probability. And
the path is worse, not better: worst day -1.25% against -1.04%, drawdown -6.58% against -5.59%.

## What is withdrawn

Everything in `24_v1_crosscheck.md` and `25_target_shape.md` about V1: the 24.2%, the 8.6%, the
"direction confirmed", the claim that the partial improves the path, the business-day distributions
for V1, and the +0.0587R paired figure. All of it was computed on the buggy walk. The V0 numbers in
both documents are unaffected: V0 never enters the V1 branch.

The target-shape analysis for V0 stands on its own and is the useful part of the earlier work: the
median winner needs 27 business days to reach +8% and 36 to reach +13%, with phase 2 taking a median
of 12.

## The verdict

The partial at 2R is not a candidate. It loses on the filtered book at t -7.6 over twenty years and
t -5.0 on the 2015-2024 block, it is neutral at the ceiling and worse at a fixed size, and it makes
the path worse rather than better. The structural argument from the book's owner is right: the money
is in the trades that run past 2R, and the partial sells half of exactly those.

A ledger row should record it: one rule tested, rejected on the paired difference, T483 by the loop
agent's numbering.
