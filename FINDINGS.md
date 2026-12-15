# What the programme found, including everything that failed

This file reports the result in full. The failures come first and at the same depth as anything else,
because a record that shows only the promising parts misrepresents the work. Where a rule produced no
number, it says so and says why: no result is not a pass.

---

## 1. The bar every rule was judged against

The evaluation account requires 8 percent of the starting balance in phase 1 and 5 percent in phase 2.
At the risk the firm's contract allows, 1 percent of the account per trade, trade idea or position,
one R is 1 percent, so the two phases require 13R.

Spread over the 60 calendar days the objective allows, at the roughly 40 trades per 60 days the
fastest rules actually produce, 13R requires **0.325R per trade** (13 divided by 40, exactly).

That number is the point of the whole programme. A rule that is statistically real but earns +0.05R
per trade has failed this objective and is reported as a failure. Every figure below is measured
against 0.325R, not against zero.

## 2. The seven strategy families: every one negative or zero

Pooled median-of-cells t is the family's average across its cells; the bar for a single cell was
3.748 at 280 cells, and 4.899 for a best-in-grid figure across 51,800 configurations. Nothing cleared
either bar. Every row passed the two-implementation gate.

| family | what it is | cells | pooled median t | best cell | best cell t | best configuration anywhere |
|---|---|---|---|---|---|---|
| F1 | candlesticks | 20 | -0.27 | NSXUSD long | +1.59 | +3.49 |
| F2 | levels | 20 | -1.79 | XAUUSD buy | +1.31 | +2.93 |
| F3 | structure, BOS/CHoCH | 20 | -0.37 | XAUUSD long | +1.24 | +2.90 |
| F4 | order blocks (ICT) | 20 | -0.07 | XAUUSD short | +0.88 | +2.51 |
| F5 | geometry | 20 | -0.92 | USDJPY short | +0.01 | +1.47 |
| F6 | opening range, declared rule | 40 | -0.60 | GBPUSD touch | +1.81 | +2.03 |
| F7 | failed breakout | 20 | -0.55 | EURUSD short | +0.66 | +1.71 |

The best single configuration in the whole family sweep is +3.49, against a bar of 4.899 for a
best-in-grid figure. Every positive cell in F1, F2 and F3 is carried by its long side alone; the
declared F6 rule has no positive cell at all.

## 3. His 69 definitions: 56 ran, none worked

Each was tested on instruments it was not built on, at its median parameter setting, costs included.
Every one of the 69 appears exactly once below, in one of five outcomes that cannot overlap.

- **36 are negative with evidence against zero**, meaning a pooled mean below zero with a two-sided
  |t| of at least 2. The worst are inside-bar clusters at -0.2135R, range breakout at -0.1043R, sweep
  plus BOS at -0.0835R and bull trap at -0.0781R.
- **20 are near-zero or statistically inconclusive.** That is everything else that ran: sixteen
  negative means whose t does not reach 2, and four that sit just above zero, being previous day high
  breakout +0.0015R (t +0.22), previous low sweep +0.0046R (t +0.41), bullish fair value gap +0.0015R
  (t +0.14) and Asian low sweep +0.0066R (t +0.58). A thousandth of an R is zero.
- **3 produced no number because the two implementations disagreed** (supply and demand retest,
  mitigation block, displacement retracement). A rule that fails the gate has no result, and none is
  quoted.
- **2 were never run** (equal high sweep, equal low sweep) for compute reasons. No evidence either way.
- **8 are covered by an earlier family** and were not re-run, so they carry that family's result
  rather than a new one.

Every row, with its number and its outcome, is in the programme document's section 3. [docs/register.md](docs/register.md)
carries the same numbers in the earlier layout, where rows were grouped by verdict rather than by outcome;
where the two differ in grouping, section 3 of the programme document governs.

**Duplicates found along the way.** Five pairs of his definitions are one rule written twice:
triangle breakout and wedge breakout produce identical numbers to four decimals; failed breakout,
bull trap and bear trap are one rule applied to two boundaries; break and retest and role reversal
differ only by a close condition; FVG 50 percent retracement and consequent encroachment are
identical; and the mirror pairs (equal high and low, previous high and low, Asian high and low,
previous session high and low) are one hypothesis tested twice in opposite directions.

## 4. The only thing that ever cleared a bar, and how it died

The Donchian baseline, k=10, 1.5 ATR stop, 2.0 ATR target, published parameters, never tuned.

| sample | result |
|---|---|
| Nasdaq long, at home, 974 trades | **+0.1883R**, t 5.00 |
| Gold long, at home, 959 trades | +0.1116R, t 2.95 |
| Seven usable unseen instruments, 2015-2025, long | **-0.0137R**, t -0.78 |
| Seven usable unseen instruments, 2015-2025, short | -0.0250R, t -1.33 |

An eighth unseen instrument, GRXEUR, is excluded from every pooled figure for a vendor data break and is
not part of these numbers; the out-of-sample set is seven usable instruments, not eight.

This is the clearest single finding in the programme. The one rule that beat its bar went to zero and
below on markets it had never seen. That is what a fitted sample looks like, and it is why nothing
here is a candidate.

The same conclusion appears across the board: the seven usable unseen instruments are worse than the five
originals on every cell tested. On the levels family, the same five instruments give +0.10R over
2010-2025 and +0.0001R over 2015-2025.

## 5. The risk side closes the objective independently

Even where a rule earns something, the account rules decide the outcome. Simulated on the Donchian
baseline with each instrument's own trades in their own order, 1,000 paths per row, at the
contractual 1 percent cap:

| rule | pass, eventually | pass inside 60 days | breach | median days |
|---|---|---|---|---|
| Nasdaq long, 1.0% risk | 98.8% | **0.0%** | 1.2% | 377 |
| Nasdaq long, 2.0% risk | 83.1% | 12.6% | 16.9% | 135 |
| Gold long, 1.0% risk | 75.2% | **0.0%** | 24.8% | 341 |
| Gold long, 2.0% risk | 62.8% | 13.8% | 37.2% | 118 |

The short-side controls, same rule and parameters, breach in 59 to 84 percent of attempts at the
smallest size, which is what the same rule earns when the market's drift is removed.

So the 60-day objective is not closed by a shortage of searching. It is closed by the arithmetic: at
1 percent risk per trade, nothing in this programme finishes inside 60 days, and the risk levels that
do finish inside 60 days are the ones the contract forbids.

The full risk table is in
[docs/preregistration/RISK-TABLE-DONCHIAN.md](docs/preregistration/RISK-TABLE-DONCHIAN.md).

## 6. Where the search stopped short of 13R

| route | measured edge | trades per 60 days | R per 60 days | shortfall to 13R |
|---|---|---|---|---|
| Donchian Nasdaq long | +0.19R | ~10 | 1.88R | factor 6.8 |
| Tokyo-session cell | +0.053R | 41 | 2.14R | factor 6.1 |

Nothing measured is closer than a factor of six on either route. The hurdle is not a fixed number: it is
13R divided by the executable trades a rule actually produces in 60 days, so it is 0.325R at 40 trades,
1.30R at the Nasdaq baseline's 10, and 0.317R at the Tokyo cell's 41. The best rule measured anywhere
earns 0.19R at a quarter of the frequency the reference value assumes.

## 7. Defects found in the work itself, kept rather than removed

- **A vendor data break.** The GRXEUR file jumps from 3065 to 16429 in one bar on 15 June 2020, a
  1.37 log move, and produced a 1.05R artefact before it was caught by eye. GRXEUR is excluded from
  every pooled figure. The check that would have caught it (maximum single-bar log return per
  instrument) was run on none of the other twelve.
- **A session-specific hole in 2023.** A panel check, run by the agent that holds the minute data on
  freshly fetched vendor files rather than by this document's own work, found that bars are thinned
  from February to July 2023, deepest in April and July at about a third of each month missing, and
  back to normal by August. It is not a contiguous gap but thinning inside those months, and it is
  session-specific: hours 00 to 10 run at 0.98 to 0.99 of the 2022 and 2024 average, hours 11 to 23 at
  0.51 to 0.63. Every cell in the book enters in the US session, so the hole removes trades rather
  than degrading them, which is why 2023 trade counts are 113 and 115 against roughly 195 to 200 in
  neighbouring years. The surviving days are not worse: +0.0561R per day over 155 clean days, between
  2022's -0.0693 and 2024's +0.0823. It weakens the 2023 contribution to the session shapes 91 to 101
  and to the opening-range family F6, and it does not touch any conclusion drawn from 2015 to 2022 or
  from 2024 to 2025.
- **A superseded implementation.** The first opening-range family used the 00:00 London range instead
  of the declared 08:00 to 09:29 range, and produced a USDJPY cell at t 3.96. The declared rule has
  no positive cell. The earlier number is superseded and must not be quoted.
- **The gate proves code agreement, not correctness.** Two implementations written by the same person
  from the same written definition will agree on the same misreading. Two such errors survived the
  gate and were caught only by a null test and by a related rule disagreeing.
- **No dependence-aware inference.** Every t in the programme is a plain one-sample t on trades that
  overlap in time and cluster by regime. A block bootstrap or cluster-robust standard error was never
  computed. This is the largest statistical weakness in the work and it could only widen the
  intervals around numbers that are already six times short.
- **An unmeasured cost model.** Costs are a vendor figure of 1.06 basis points round turn, never
  reconciled against the account's actual fills, spread or commission. Halving or doubling it changes
  no verdict.
- **Overlapping positions.** One position per signal with overlaps permitted and no portfolio cap, so
  every trade count here is larger than an account could actually hold, and no figure is net of
  position limits.

## 8. What has no evidence in either direction

- **Five new hypotheses were specified and none was run.** Close location within a multi-bar range;
  multi-timeframe agreement; loss of follow-through after persistence; pullback depth and duration;
  intraday drift. The research was frozen before any of them was computed, so there is no result to
  report for any of them. Intraday drift is descriptive only and cannot become a trading rule without
  a separate declared test on data it has not seen.
- **Two of his shortlist experiments have never been run in any form**: the pin bar at a swing level
  and the double top and bottom.
- **No rule was re-cut after a failure.** A hypothesis that failed is recorded and not repaired.

## 9. What would change the answer, and what would not

A dependency-aware standard error could leave a cell positive; it is not computed, so this is
unknown. A measured cost model would move numbers by hundredths of an R. A different instrument set
would give a different answer, which is exactly what the seven-instrument control demonstrated.

None of these is a route to 13R. They change the size of an interval around an edge that is already a
factor of six short of what the objective needs.

## 10. What is not in this repository

The minute data (683 MB of public vendor files, rebuilt by the script in [data/](data/)) is not
committed. The trade file does not carry entry price, stop price, exit time or exit price, so a
single trade cannot be reproduced from outside the engine;
[docs/limits/REPRODUCTION-GAPS.md](docs/limits/REPRODUCTION-GAPS.md) names that gap and the others a
reader needs to know about before trying.
