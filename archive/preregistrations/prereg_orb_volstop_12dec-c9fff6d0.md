# PRE-REGISTRATION: the same break signal with a volatility-scaled stop

Registered 12 December 2026, not run. This is backlog item 7 with a measured mechanism behind it instead
of a hunch. It is a **new construction, not a re-parameterisation of the frozen cell**, and it does not
rescue anything.

## Why it exists

The frozen cell's cost ratio drifted as the price level rose: 0.0634R mean on 2016-2025 at an average
entry of 122.3, and 0.0986R on the ten months of 2026 at an average entry of 158.4, while the gross held
at +0.1355R against +0.1510R. The cause is not that the round turn rose in R terms by itself. It is that
the stop is the day's opening-range width, which is a single day's measure and is small on quiet days, and
the mean of a ratio is dominated by its small denominators. The range stop's 5th percentile is 8.6 pips
against a mean of 26.5, and on those days the round turn is a fifth of R.

## The specification

Held at the frozen specification exactly, sections 2 to 6: the same session 08:00 to 15:59 London, the
same 470-of-480 coverage rule, the same 90-minute opening range, the same first-breach entry, the same
direction rule for a bar that breaches both sides, the same entry at the level or worse, and the same
15:59 London clock exit or stop.

**One thing changes: the stop distance.** Instead of the opposite extreme of the range, the stop is

    stop distance = k x ATR60, with k = 1.5 fixed

where ATR60 is Wilder's ATR14 of 60-minute bars in pips, the same definition `smc_cost_first.py` uses, read
from the last completed 60-minute bar at the entry minute. There is no other free parameter, so this is one
cell and not a grid.

**Why k = 1.5 and not something else.** Because k does not matter economically. Both the gross R and the
cost R scale as one over the stop distance, so changing k rescales the R unit and leaves the ratio of gross
to cost untouched. k = 1.5 is taken from the programme's existing cost-table convention so the arithmetic
here is directly comparable with `cost_basis_settled.csv`. A sweep of k would be a search and is not part
of this registration.

## The arithmetic, computed before any run and with no P&L in it

Cost at the settled basis, round turn = 0.0106 x entry price in pips, and `cost_R = round turn / stop`.

| window | stop | mean stop, pips | stop 5th pct | mean cost_R | cost_R 5-95th |
|---|---|---|---|---|---|
| 2016-2025, range stop (the cell) | the day's range width | 26.46 | 8.60 | **0.0634** | 0.024 to 0.135 |
| 2016-2025, 1.5 x ATR60 | 1.5 x ATR60 | 26.67 | 11.25 | **0.0593** | 0.028 to 0.105 |
| 2026, range stop (the cell) | the day's range width | 26.85 | 8.56 | **0.0986** | 0.040 to 0.215 |
| 2026, 1.5 x ATR60 | 1.5 x ATR60 | 28.03 | 12.12 | **0.0723** | 0.040 to 0.142 |

Three things follow, and only the first is good news.

1. The stop stays the same size: the ratio of the ATR stop to the range stop is 1.01 in 2016-2025 and 1.04
   in 2026, so the gross edge in pips has no reason to change much and the swap is not a redesign.
2. The cost ratio improves in both windows: 0.0634 to 0.0593 in development, and 0.0986 to 0.0723 in 2026.
3. **It does not fix the drift, it only halves it.** Cost_R still rises 22 percent from development to
   2026 under the ATR stop, against 56 percent under the range stop. The residual is real: ATR60 in bp of
   price was 1,337 median over 2016-2025 and 1,110 in 2026, so volatility in relative terms fell 17 percent
   while the round turn in bp stayed fixed at 1.06. Nothing about the stop can fix that. Only a smaller
   round turn in bp can.

So the honest claim for this registration is narrow: **a smoother denominator removes about half the cost
drift.** It does not make the family cheap.

## Count, computed from the specification before implementation, as the standing rule requires

The signal frequency is unchanged, so the count is unchanged: 243 trades a year, which is **40 bets per 60
calendar days**, one trade per day with no cross-sectional legs and nothing to divide by. That is **below
the 80 effective-bet floor** the programme applied as a screening gate. By the count gate this fails, and
the standing rule says to say so and stop.

It is registered anyway because the parent's decision of 12 December replaced the count gate with the
Sharpe bar for the frozen cell, and this is the same signal with a different stop. That is a decision for
the parent, not for me: **the count is short and I am recording it as short.**

## Multiplicity, stated before anything is run

Conceived on 12 December 2026, after seeing the 2026 cost decomposition. It is the second construction of
this signal, so any t it produces must be read as best-of-two at minimum, and it is a post-hoc variant of a
family that has already been searched across 126 cells. It goes forward on its own multiplicity and it is
not evidence about 2016-2025.

## Where it may be evaluated, and where it may not

- **Not on the development window.** A run on 2016-2025 would be a re-look at data that has already
  produced two constructions, and the parent has ruled it out as evidence.
- **Not on the ten months of 2026** as independent evidence either, since those months are what produced
  the cost mechanism this registration rests on.
- **On the forward record**, alongside the frozen cell, from the same data protocol and the same row
  schema, so the two are compared on identical sessions.

## What would falsify it

If, on the forward record, the realised mean cost_R at a 1.5 x ATR60 stop is not materially below the
frozen cell's on the same sessions, then the mechanism is wrong and the construction has no reason to
exist. That is the one test this registration asks for, and it does not need years of data to answer,
because it is a cost measurement rather than a P&L claim.
