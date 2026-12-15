# PRE-REGISTRATION: the reclaim leg alone, as a single-position strategy

Ordered 12 December 2026. Written and hashed **before** any figure is computed. If a figure below disagrees
with this document, the document wins and the disagreement is reported.

## 1. The object, named

Leg B, `reclaimK10`, of the EURUSD arm, taken from its own written specification `SPEC_eurusd_arm.md`
section 3, not from the code that first produced it. It is **not** a re-run of the closed four-leg book and
not a re-run of the two-leg EURUSD pool. The question is different: whether one leg of a book that was closed
for concurrency stands alone once the concurrency is removed.

The rule, verbatim from the specification:

- One-minute bars, London time. Session 08:00 to 15:59 Europe/London. A session with fewer than 400
  one-minute bars is skipped, and a skipped session also resets the previous-session reference.
- Prior level: the high H1 and the low L1 of the previous qualifying session, measured inside the same
  08:00-16:00 window.
- Sweep: the first bar of today's session whose high is above H1 or whose low is below L1.
- `above` is true when `high - H1 >= L1 - low` at the sweep bar.
- Reclaim: the first bar at or after the sweep bar whose close is strictly inside the prior range,
  `L1 < close < H1`.
- At least one bar must remain in the session after the reclaim bar.
- Entry at the close of the reclaim bar. Risk = distance from entry to the sweep extreme, the highest high
  (upside sweep) or lowest low (downside sweep) from the sweep bar through the reclaim bar. Stop one risk
  distance away on the sweep side. Target 1R. Stop and target tested only from the bar after the entry bar.
- Exit at the close of the last one-minute bar before 16:00 London. Never held overnight.
- Depth filter `depth_bp = (extreme - H1)/entry*1e4 > 10`, which as signed keeps **upside sweeps only**, so
  the leg is **short only**.

## 2. Single position, stated before measurement

The parent's condition is "no concurrency". The existing 678-row list is checked for it rather than assumed:
no leg may enter before the previous leg has exited. If the fresh implementations produce overlaps, the
single-position variant is defined as taking the first signal and skipping any signal whose entry falls
before the open position's exit, and both the raw and the single-position figures are reported.

## 3. The four numbers, and how each is computed

1. **Trade count per 60 days.** Legs divided by the span in years divided by 6.085. Reported for the full
   span, for 2016-2025 alone, and for pre-2016 alone, because a rate that is not stable is not a rate.
2. **Net R per trade at the settled basis.** The settled EURUSD round turn is 1.358 pips
   (`cost_basis_settled.csv`), which at the settlement price of 1.1911 is 1.140bp. Each trade's own round
   turn is computed from the measured hourly spread table used in the programme (`SPREAD` in
   `build_intraday_trades.py`) plus 0.6 pip commission, expressed in R by dividing by that trade's risk.
   The net figure is checked against the 1.358-pip settled row trade by trade, and the mean is reported both
   as the list carries it and as recomputed.
3. **Worst drawdown in R on its own**, peak to trough on the sequential single-position equity curve, plus
   the worst rolling 12 months and the worst single trade. The worst drawdown is what sets the size.
4. **Size and months.** Size is set by the drawdown: `r = 10% / (worst DD in R)`, with a 20% margin inside
   the rule, so `r = 8% / (worst DD in R)`. Months to +8% is `8 / (mean R per trade x trades per month x r)`,
   the same arithmetic as `challenge_arithmetic_12dec.md`, so the answer is directly comparable to the cell's
   26.1 months. The daily-rule headroom is reported on the same basis: the worst single day in R against the
   3% allowance, and the risk per R at which the daily rule would bind.

## 4. What would make it fail, stated before the run

- **F1, the parent's condition and not negotiable.** If the leg's own t falls below the single-hypothesis
  bar of 1.96 once the fade leg's trades are removed, it is not a family and this closes rather than
  continuing.
- **F2, the multiplicity I am adding.** The leg is one of four legs of a book that was searched, so 1.96 is a
  floor and not the bar. The four-leg adjusted bar is 2.50 at a two-sided 5% split four ways. I will report
  the leg's t against both and will not describe it as clearing the higher bar unless it does.
- **F3, the portfolio test.** The point of the leg is to bring the months down. If the drawdown-bound size
  produces months to +8% above the cell's 26.1, then adding it does not shorten the route even if it stands
  alone, and it is recorded as a standalone positive with no route value rather than as a portfolio answer.
- **F4, the split-half test.** If the 2016-2025 half alone falls below the 1.96 bar, the forward-relevant
  claim fails whatever the full-span figure says, because the forward record starts now and not in 2005.
- **F5, the daily rule.** If the worst single trade is materially worse than 1R, the headroom claim changes
  and the size is set from the daily rule rather than from the drawdown.

## 5. Reproduction, and the standing rule

Two implementations written independently from section 1 above, neither reusing the other's code and neither
copying `build_intraday_trades.py`. They are reconciled **trade by trade against each other and against the
existing 678-row list** on entry timestamp, direction, entry, risk and exit. No figure is reported until the
reconciliation is at 100% or the residue is named as the finding. A test that has not been shown to fail is a
certificate, so each implementation carries a negative control that must break it.

## 6. Scope of what a pass would mean

A pass would establish that this leg, alone, has a positive net expectancy per trade on 2005-2025 and a
drawdown that sets a size. It would not establish that the expectancy persists, that the venue will fill it at
the measured spread, or that two families at correlation +0.011 bring the months down. 2016-2025 is
development data at programme level: nothing here is out-of-sample and no confirmation is claimed.
