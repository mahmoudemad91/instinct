# Reconciliation: 35/85 against 37/85, and the median 51

14 December 2026. Same arm both times: $5,000, 5% daily, 0.65% floor-aware, gold A3 + NDX,
regime E, lockin, 85 starts, 2020-01-03 to 2024-11-01, truncated at 2024-12-31.

## The difference is the clock origin, not the endpoint

Both builds agree on eventual 58, breach 2 and inactivity 25, so they ran the same 85 attempts.
They differ only in when the 60-day clock starts:

| Clock | 60-day pass | Median | Q1 / Q3 |
|---|---|---|---|
| From the first trade's entry (the engine's `days` field) | **37 = 43.5%** | **48.0** | 22 / 94 |
| From the account's start date (the grid date) | **35 = 41.2%** | **53.5** | 22 / 96 |

The whole of the difference is two starts, 2023-05-26 and 2023-06-16. Both begin trading on
2023-07-12, **47 days after the earlier account opened**, and both pass 48 days later. Counted from
the first trade they are 48-day passes; counted from the account start they are 95 and 74.

No averaging, no tie-break: it is the same 58 passes read against two different origins.

## Which clock the canonical engine and the preregistration imply

The documented definition is the first-trade clock, twice over:

- `05-ACCOUNT-RULES-c045b1d3.md` line 190: "the 60 days are applied as the user's constraint,
  counted as calendar days **from the first trade day**, across both phases together."
- `06-EXPERIMENT-PLAN-v1.0-5b8f8ac9.md` line 103: "Primary endpoint: both-phase completion within
  60 calendar days. **Identical definition to the 45.8% baseline.** Completion day is the day the
  last position closing the phase 2 target is closed."

The frozen baseline is built on that clock, and the engine's `days` field is that clock. So the
canonical number for this arm is **37 of 85 = 43.5%, median 48 days**, and that is what my sweep and
my instrumented copy both return, because both read the engine's own field. The closure's 35 comes
from a clock no document specifies.

## But the closure's clock is the stricter one, and it is the one he would recognise

He buys the account on the grid date. Forty-seven idle days are still forty-seven of his sixty. The
documented clock flatters the book in exactly the case that matters, which is why the two affected
attempts are the ones with a seven-week wait for the first trade.

Under the account-start clock the frozen baseline itself changes:

| Grid | First-trade clock | Account-start clock |
|---|---|---|
| 85 starts (validation) | 37 = 43.5%, median 48 | 35 = 41.2%, median 53.5 |
| 120 starts (frozen baseline) | **55 = 45.8%, median 39.0** | **53 = 44.2%, median 39.5** |

So the choice is worth 2 passes on both grids, about 1.6 points, and it is the same two starts in
kind: accounts that sat idle before their first trade.

## The median of 51 is not reproducible

No construction I can build returns 51:

| Construction | Median |
|---|---|
| First-trade clock | 48.0 |
| Account-start clock | 53.5 |
| Account-start, dates only (no time of day) | 53.5 |
| Phase 1 and phase 2 floored separately, then summed | 53.0 |
| Median over all 85 attempts rather than the 58 passes | 70 to 76 |

The 35 and the 51 in the closure report cannot both come from one construction. The 35 is exactly
the account-start clock; the 51 matches nothing, so it should be recomputed from the script rather
than quoted to him.

## What I recommend, and the numbers either way

Pin the clock in the preregistration before another figure is quoted, because it moves the headline.

1. **Adopt the account-start clock** (my recommendation). It matches his constraint, it removes an
   optimism that only appears when the book sits idle, and it costs 1.6 points. Then the closure's
   41.2% is the right number for the right reason, its median corrects to 53.5, and the frozen
   baseline must be re-cut from 45.8% to **44.2%** (53 of 120, median 39.5) everywhere it appears.
2. **Keep the documented first-trade clock.** Then the canonical numbers stand at **43.5% and 48
   days** for this arm, the frozen baseline stays at 45.8%, and the closure report needs correcting
   from 41.2% and 51 to 43.5% and 48.

Either way the closure's pair of 41.2% and 51 is wrong as issued: one number belongs to a clock that
is not the documented one and the other belongs to no construction at all.

## Not the cause, but worth recording

`05-ACCOUNT-RULES-c045b1d3.md` line 141 sets `min_days = 3` for the 5% daily variant, and the engine
does not implement it (`frozen/audit.md`, section 9: "Not implemented"). It cannot explain any of
this, because no pass on either grid completes before five weekdays, but it is a documented
parameter the code omits and it should be either implemented or struck from the rulebook.

### Reproduction

`reconcile_clock.py`: the 85-start and 120-start grids, both clocks, every pass listed with its
grid date, first trade, completion and both day counts.
