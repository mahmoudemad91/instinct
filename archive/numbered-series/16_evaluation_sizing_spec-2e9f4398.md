# Evaluation-only sizing: the frozen specification

Written 8 December 2026, 21:05 EET, **before any variant in it was run**. Nothing below may be
changed after a result exists. Any variant added later is reported separately and labelled as
added after the fact.

## The frozen basis

Everything here uses the corrected Strategy A book and nothing else: the filtered book at the
frozen 0.9074 cut, 3,740 trades over 5,478 trading days, 2025 rebuilt from the minute panel, daily
standard deviation 1.7666R, one R sized at **0.4245% of equity** (0.75% divided by 1.7666R), $5 per
lot round-turn commission, 3% daily loss limit, 10% static floor per phase, the firm's phase
structure (Phase 1 8%, Phase 2 5% on a fresh account at purchased size), and the same 43-business-
day window for both phases.

The start set is the same 244 monthly starts with a 179-business-day runway used in the curve, and
every interval is the same 95% bootstrap over start years, unit = calendar year of the start date,
10,000 reps, seed 7. Every variant is measured on identical starts, so differences between rows are
sizing and nothing else.

## The ceiling, stated as a constraint on each variant

The ceiling is a limit on the **daily standard deviation of the account's return**, so a variant
whose own return series is more volatile is sized down until it is not. Concretely, every variant
is run at `cap_v = 0.75% / sd_v`, where `sd_v` is that variant's own daily standard deviation over
2005-2025 including the days it does not trade. This is the convention the optimisation document
already uses for its variants and it is the only one that makes rows comparable.

A variant that cannot respect the ceiling at any point in its own construction is out of scope and
is not run. In particular, no variant may size above 0.4245% of equity per R at any time.

## The frozen variant list

Each is a multiplier on the baseline size, a function of the account's current return `r` (as a
fraction of the phase's starting balance), the day index `d` and the window length `h`.

| id | rule | multiplier |
|---|---|---|
| V0 | baseline, constant 1R at the cap | 1.00 |
| V1 | time-linear de-risking | 1.00 for d <= h/3, 0.75 for the middle third, 0.50 for the last third |
| V2 | size down when ahead of pace, full when behind | clamp(1 - 2(r - pace), 0.25, 1.00), pace = target * d / h |
| V3 | profit-lock step-down | 1.00 below +4%, 0.50 from +4%, 0.25 from +6% |
| V4 | floor-proximity brake | clamp((r - floor) / (0.5 * |floor|), 0.25, 1.00) |
| V5 | half size when both pairs trade on the same day | 0.50 on those days, 1.00 otherwise |
| V6 | uniform de-risking control | 0.75 throughout |
| V7 | trailing 20-day volatility target, capped at 1.00 | min(1, sd_target / sd_20) |

V0 and V6 are controls: V0 is the baseline, V6 shows what lower risk costs, and V7 is the variant
the record already rejected, re-run on the current basis so the table is internally consistent.

## What is reported for every row

Two-phase pass probability with its 95% interval, phase-1 completion probability, phase-2
completion given phase 1, timeouts, daily-loss breaches, static-floor breaches, worst day in R and
as a percentage of equity, the deepest peak-to-trough drawdown of the account, the 1st and 5th
percentile daily return, and the realised daily standard deviation that the cap was derived from.

## The prior, stated before the results

At 0.4245% of equity per R this book produces a worst day of 2.28 sigma, so the daily limit is never
touched, and the static floor is never approached. If that stays true, no sizing rule can help: the
baseline already sits at the ceiling on every day of the window, so the only direction a sizing
rule can move is down, and a barrier that is never reached cannot be made less likely. The runs
below exist to test that reasoning rather than to assert it, and if a row contradicts it the row
wins.
