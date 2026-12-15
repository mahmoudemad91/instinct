# Rule-free benchmark: method specification

For the USDJPY opening-range cell, and for any other frozen cell. Written 12 Dec 2026 from the index run, so the two benchmarks are comparable.

## What it measures

What the cell's construction earns when the entry condition is removed. It splits the cell's mean R per trade into the part an arbitrary entry with the same mechanics would have earned and the part the entry condition adds. It changes no cell, selects nothing, and is not a re-parameterisation.

## What must be identical to the cell

Instrument, window, session clock and timezone, the range window, the coverage rule, the exit time and convention, the cost basis, and the R definition. Only the entry minute and the direction are randomized.

## 1. Opportunity set

- A day is eligible if it passes the cell's own coverage rule and the range is defined.
- Draw exactly one entry per eligible day. Do not draw with replacement: the t statistic assumes independent trades, and repeated days are not independent. If the eligible-day count is under 3,000, repeat the whole pass with different seeds and pool, reporting each seed separately as well as pooled.
- Sample the entry minute uniformly from the tradable window, from the minute the range completes (exclusive) to the exit time (exclusive), on the same bar grid the cell uses. That is the set of minutes at which the cell could have entered, so uniform sampling preserves the opportunity set.
- Do not restrict draws to days on which the range broke, unless you report the break rate and the unconditional version as well. Conditioning on a break selects days whose price has already moved, which is the information the cell is supposed to use, and a benchmark conditioned that way cannot answer whether the break adds anything.

## 2. Direction

- Coin flip, independent of the day's move and of the sampled minute.
- From the same random stream, also report the long-only and the short-only halves, so the three are comparable draw for draw.

## 3. Entry price

Close of the sampled minute bar. State the bar convention (bid, ask or mid) and use the one the cell uses.

## 4. Stop

- Distance equals the range width, range high minus range low, over the same range window the cell uses, as of the range end, fixed for the day. That is the cell's own R denominator: a long at the range high stops at the range low, one range width away.
- Stop price is entry minus the range width for a long, plus it for a short. Assert in code that the stop distance equals the range width on every draw.
- No ATR multiple and no other distance. A different distance makes R a different unit and the means stop being comparable.

## 5. Exit

The same time exit as the cell, with the same convention for the bar at that timestamp. No target, no trailing stop, no other exit. A draw that leaves no room between entry and exit, or whose entry falls after the exit cutoff, is dropped and counted, not repaired.

## 6. Costs

Identical to the cell's basis: the same round turn in pips, from the same cost model, applied the same way, and the same per-trade cost the cell carries. Do not re-derive from a spread column the cell does not use. Report gross and net mean R for the cell and for the benchmark, so the excess can be taken on either.

## 7. R definition

Same denominator as the cell. State the pip-to-price conversion.

## 8. Draws, seeds, and what is reported

- Fixed integer seeds, reported: 20261212, 20261213, 20261214. The same seeds for every variant.
- Per seed and pooled: n, mean gross R, mean net R, standard deviation, t, share stopped, share timed out, average hold in minutes, and the distribution at the 5th, 25th, 50th, 75th and 95th percentile.
- Also report: eligible-day count, break rate, and the number of draws dropped with the reason.

## 9. The comparison, fixed before the numbers are seen

- Excess equals the cell's mean net R minus the benchmark's mean net R.
- Significance: Welch two-sample t on the excess, using the cell's own per-trade dispersion and the benchmark's, with the 95 percent interval for the excess.
- Decision rule, stated in advance. If the 95 percent interval for the excess contains zero, the cell's mean R is not distinguishable from a rule-free entry with the same construction, and the cell is not an entry condition. If the lower bound is above zero, the entry condition survives this test and the forward run is testing something.
- Report the same test on gross as well as on net.

## 10. Direction, and why

On a symmetric two-sided rule use random direction as the primary, and report the long and short halves of the same draws.

Reasons. A currency pair has no drift that can be relied on, so randomizing direction isolates the entry condition instead of an instrument trend. The cell is two-sided, so a long-only benchmark would compare a two-sided rule against a one-sided one and the difference would mix the entry condition with the pair's trend over the window. And the split gives the drift measure for free: the mean long minus the mean short over identical draws is what the instrument did inside the same construction.

What each tells us that the other does not. Random direction answers whether the break beats an arbitrary entry. The long and short split answers whether the cell's edge is the break or whether it is that the cell happened to be net long the yen in a window when the yen moved. On the index those two collapsed into one question because drift dominated everything. On a pair they separate, and the split is the only thing that makes them separable. Run both: the split costs nothing beyond the same stream.

## 11. Implementation checks, asserted in code

- stop distance equals the range width on every draw
- exit timestamp is after the entry timestamp
- entry minute lies inside the tradable window
- no draw on an ineligible day
- per-trade cost equals the cell's per-trade cost
- draw count equals the eligible-day count for each seed

## 12. What would make the benchmark wrong

- sampling only break days, which conditions on the signal
- a stop distance other than the range width, which changes the unit of R
- drawing with replacement and treating the draws as independent, which overstates n
- a different cost basis, which makes the excess meaningless
- choosing the direction after seeing the day's outcome, which makes the benchmark meaningless. Coin flip only.
