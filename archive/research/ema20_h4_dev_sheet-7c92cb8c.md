# 20-EMA pullback on H4, development 2020-2023

## The bar, before any expectancy

- **Median stop: 55.6 pips.**
- **Round turn: 0.79 pips** (0.62bp at cable's 2020-23 prices, about 1.27).
- **Median stop is 70 times the round turn**, against the 8x bar.
- Cost is **1.5% of R** on the median trade.

**Pass.** The stop is large enough that the spread is no longer the story: 4.78R of cost across four years, against 13.22R of gross loss. Whatever this run shows is about the setup, not about the spread.

## The run

Same 20-EMA pullback entry, same touch and trigger, same stop, same one-position rule, no target, exit at 16:00 London on the entry day or at the stop. The trend filter moved up one level: the setup frame is H4, so the direction comes from the daily 20-EMA (last closed daily bar above its EMA and that EMA higher than three daily bars earlier, mirror for down). Development 2020 to 2023. 2024 and 2025 were not touched.

**Sample: 287 trades.** Above the 200 threshold, so it is not an insufficient sample, but it is thin next to the M15 runs (545 and 727 trades). The annual figures below rest on 61 to 83 trades each.

| year | trades | worked | win rate | clock exits | gross R | cost R | net R | longest losing run |
|---|---|---|---|---|---|---|---|---|
| 2020 | 61 | 34 | 56% | 48 | +7.14 | 0.86 | +6.28 | 4 |
| 2021 | 66 | 22 | 33% | 39 | -16.77 | 1.33 | -18.11 | 6 |
| 2022 | 77 | 35 | 45% | 55 | +2.77 | 1.07 | +1.70 | 5 |
| 2023 | 83 | 37 | 45% | 57 | -6.35 | 1.52 | -7.87 | 7 |
| **2020-2023** | **287** | **128** | **45%** | **199** | **-13.22** | **4.78** | **-18.00** | **7** |

## The verdict

**Net expectancy is -0.063R a trade, which is below zero. By the criterion written before the run, the pullback idea is dead: the next step is a different entry, not a different time frame.** Gross is -0.046R a trade and the spread takes 0.017R, so the setup was already losing before costs.

- **Win rate 44.6%**, average win **+0.78R**, average loss **-0.71R**. A 44.6% win rate with a 0.78R average win does not cover a 0.71R average loss.
- **Clock exits 199 (69%)**, average **+0.38R**. **Stops 88 (31%)** at exactly -1.00R.
- **Worst year 2021: -18.11R net.** Best year 2020: +6.28R.
- **Longest losing run 7 trades.** Worst peak-to-trough **-29.5R net**.
- 21 of 48 months made money net. Median hold 6.8 hours, longest 15.8.
- The long side -14.55R net over 152 trades, the short side -3.44R over 135.

## Does the clock exit still carry the result at H4

**No. It stops cancelling in the setup's favour.** The 199 clock exits made +74.78R gross, an average of +0.38R. The 88 stop-outs lost -88.00R at -1.00R each. At M15 the same comparison was +415.86R of clock exits against -404.00R of stops, which is how a losing year still showed a positive gross. Here the stops simply win.

The reason is the size of the stop, not the entry. The median stop is 55.6 pips, a single H4 bar's median range is 34.5 pips, and the median clock exit travelled 27 pips over 6.8 hours, which is about 0.5R. Only 19% of clock exits got past 1R, and 35% closed negative. At M15 the stop was 8 pips and a session's travel was many risk units, so the clock was effectively a free option on the session's drift. At H4 the same clock is worth about 0.4R, and 31% full stops costs more than that.

**So the mechanism does not transfer.** What looked like an edge in the M15 clock exit was a property of a very tight stop meeting a fixed session close, and it disappears when the stop is set at a size the market respects. That is the answer to whether the pullback idea has anything in it: on this evidence, the exit was doing the work, and the entry was not.

## Judgement calls, listed

- **327 triggers skipped** because the entry would land at or after 16:00 London on its own entry day. At H4 that means the 16:00 and 20:00 UTC closes are not traded; the 00:00, 04:00, 08:00 and 12:00 UTC closes are.
- **334 triggers blocked** by an open position, which is the one-position rule doing its job.
- **The stop is set on H4 bars** (lowest low from touch through trigger) but **detected on M15 bars**, so it is taken at its level rather than at an H4 close. That is the same treatment as the M15 runs, one level finer.
- **The daily filter uses UTC calendar days**, which includes a thin Sunday bar of eight M15 bars. Monday's direction is therefore read off Sunday's stub day. That is a wart of a UTC daily bar on a Sunday-open market; it is consistent across the run and it is not tuned.
- **Entries at the 00:00 UTC close** are taken, since 00:00 UTC is midnight in London, and are held up to the 16:00 London close: the longest hold is 15.8 hours.

## What was checked

All 287 trades were re-derived from the raw parquet by a second implementation: H4 bars rebuilt from integer four-hour buckets rather than a resample, the EMA computed in the alpha form, the daily direction mapped by searching the daily bar ends rather than by a shifted merge, the touch and trigger re-found independently around each entry, the stop, the entry price, the 16:00 London instant computed from the BST calendar, and the stop scan on M15. Zero mismatches. No trade opens before the previous one closes. Clock exits land at 14:45 UTC in summer and 15:45 UTC in winter, which is 16:00 London in both.

## Files

- `ema20_h4_dev.png` - net R by year, and the cumulative gross and net curves trade by trade.
- `ema20_h4_dev_trades.csv` - all 287 trades: entry time, side, entry, stop, R in pips, exit time, exit type, result, cost, net, hold in hours, MFE and MAE in R.