# V1 (50% partial at 2R) through the pass chain, corrected

Rewritten 9 December 2026, 00:24. The first version of this document, written at 00:11, was computed on
a defective exit walk and its conclusions were wrong. The defect and the corrected numbers are in
`26_v1_correction.md`; this document now carries only the corrected figures.

## The two books

Corrected clock throughout, both pairs 2005-2025, 08:00-16:00 London sessions, 60-minute opening range,
entry at the range extreme or the bar open when worse, stop at the opposite extreme, cost 0.62bp GBPUSD
and 0.89bp GBPJPY charged as `cost_R = cost_bp / risk_in_bp`.

- **V0**: stop when touched, otherwise the 16:00 London bar's close. Unchanged by the correction; it has
  1,179 trades above +2R with a maximum of +12.60R, so it is an uncapped book.
- **V1**: 50% banked at exactly +2R, remainder to the stop or the 16:00 London bar, stop never moved.
  The target is checked from the bar after the entry bar. Within a bar the stop resolves first. One
  round turn, the same as V0.

Rebuild: 10,578 trades, V0 net +0.0869R. Filtered to the programme's book (`prior_R > 0.9074`): **3,640
trades**, V0 +0.4495R, V1 +0.3803R, paired **-0.0692R**, day-clustered t **-7.61**. The partial fills on
30.1% of trades.

Daily standard deviation on the filtered book: V0 1.6465R, V1 1.3670R. At the 0.75%/sd ceiling V1 may
size at 0.5486% per R against V0's 0.4555%.

## One identity worth stating first

Because the partial moves neither the stop nor the clock, the remaining half's outcome for a trade that
reaches 2R is exactly what the whole position would have made. So for every trade

    half at 2R = (clock + full exit at 2R) / 2

exactly, not on average. The residual over all 10,578 trades is 1.8e-15. The consequence is that the
three comparisons below are one comparison: the partial beating a full exit at 2R, the clock beating a
full exit at 2R, and the clock beating the partial are the same paired series scaled by two, and their
t statistics are identical in magnitude.

| filtered 2005-2025, n 3,640 | mean R | vs clock | t |
|---|---|---|---|
| clock exit (V0) | **+0.4495** | - | - |
| full exit at 2R | +0.3111 | -0.1384 | -7.61 |
| half at 2R (V1) | +0.3803 | -0.0692 | -7.61 |

## The ranking on the user's objective

244 monthly starts, one total clock of 43 business days for both phases.

### At each book's own ceiling

| horizon | V0 | V1 |
|---|---|---|
| 60 d | **12.7% [8.2, 17.6]** | **12.7% [7.8, 17.6]** |
| 90 d | 27.9% [20.9, 34.7] | 29.1% [22.6, 35.1] |
| 120 d | 39.3% [30.6, 47.5] | 41.8% [33.5, 49.6] |
| 180 d | 61.1% [49.2, 71.8] | 64.3% [54.8, 73.2] |
| 250 d | 78.7% [67.9, 88.1] | 83.6% [77.0, 90.2] |

At 60 days V0 runs P1 38.1%, P2 given P1 33.3%, worst day -1.04%, deepest drawdown -5.59%. V1 runs
P1 40.6%, P2 given P1 31.3%, worst day -1.25%, deepest drawdown -6.58%.

**At the ceiling the partial is neutral at 60 days and mildly ahead at longer horizons, and the path is
worse on both measures.** The lower variance buys 20% more size, and that buys back almost exactly the
expectancy the partial destroys. It does not double anything.

### At a fixed risk, both at V0's 0.4555%

| horizon | V0 | V1 |
|---|---|---|
| 60 d | **12.7%** | **6.6% [2.9, 10.7]** |
| 90 d | 27.9% | 22.1% [15.1, 29.4] |
| 120 d | 39.3% | 35.2% [26.6, 43.6] |
| 180 d | 61.1% | 55.7% [44.5, 66.4] |
| 250 d | 78.7% | 75.4% [64.8, 85.2] |

**At a fixed size the partial loses at every horizon.** At 60 days it halves the pass probability.

## The clock convention in the loop agent's harness

Running the same books on one clock per phase, 43 business days each and 86 in total, the convention the
objective rules out:

| | V0 | V1 |
|---|---|---|
| own ceiling | 29.9% [22.1, 37.7] | 32.0% [24.6, 38.9] |
| fixed risk at 0.4555% | 29.9% | 23.0% [15.5, 30.6] |

The loop agent's V0 came out at 26.59%, which sits inside that 29.9% interval and nowhere near the 12.7%
a single 60-calendar-day clock gives. Its pass simulation is therefore running each phase on its own
43-day clock rather than both phases inside the single window the objective specifies. This point is
independent of the exit defect and still stands.

## Verdict

**V1 is rejected.** On the filtered book the partial costs 0.0692R a trade at day-clustered t -7.61 over
twenty years and 0.0794R at t -4.96 on the 2015-2024 block. It is neutral at the ceiling, worse at a
fixed size, and worse on the path. The money in this book is in the trades that run past 2R, and the
partial sells half of exactly those.
