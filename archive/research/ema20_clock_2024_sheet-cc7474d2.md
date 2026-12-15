# No target, exit at 16:00 London, run on 2024

**The one change.** Same 20-EMA pullback entry, same stop, same H4 filter, same one-position rule, same touch-bar reading of the trend. No target. The position is closed at 16:00 London on the entry day, or at the stop, whichever comes first.

**The year.** 2024, which this setup has never been run on. Same panel, same engine, same 0.62bp round turn. Times below are UTC; 16:00 London is 16:00 UTC in winter and 15:00 UTC in summer.

**The kill criterion, written before the run.** If net expectancy on 2024 is at or below zero, the setup is dead.

## The verdict

**Net expectancy is -0.083R a trade, which is below zero. The setup is dead on the preregistered test.** Gross is +11.86R over 545 trades, +0.022R a trade, and the spread costs 0.105R a trade. Nothing was retuned to rescue it.

## Month by month

A loss is a trade that did not make money (result at or below zero). The run is the longest string of those in the month.

| month | occurrences | worked | win rate | clock exits | gross R | cost R | net R | longest losing run |
|---|---|---|---|---|---|---|---|---|
| January | 45 | 4 | 9% | 7 | -34.57 | 4.07 | -38.64 | 19 |
| February | 48 | 4 | 8% | 7 | -31.39 | 4.87 | -36.26 | 16 |
| March | 50 | 10 | 20% | 11 | +1.75 | 5.75 | -4.01 | 12 |
| April | 47 | 11 | 23% | 13 | +6.59 | 4.92 | +1.67 | 7 |
| May | 48 | 7 | 15% | 10 | -3.96 | 5.97 | -9.93 | 10 |
| June | 32 | 7 | 22% | 9 | +0.92 | 4.03 | -3.11 | 6 |
| July | 49 | 14 | 29% | 17 | +33.47 | 5.97 | +27.50 | 8 |
| August | 40 | 13 | 32% | 15 | +19.07 | 4.06 | +15.01 | 8 |
| September | 55 | 10 | 18% | 13 | -15.48 | 6.27 | -21.75 | 11 |
| October | 51 | 12 | 24% | 17 | +10.98 | 4.85 | +6.13 | 8 |
| November | 38 | 12 | 32% | 12 | +22.41 | 2.91 | +19.50 | 7 |
| December | 42 | 8 | 19% | 10 | +2.08 | 3.60 | -1.52 | 10 |
| **Year** | **545** | **112** | **21%** | **141** | **+11.86** | **57.26** | **-45.40** | **19** |

## The year, pooled

- **545 occurrences**, 45 a month and about 2 a day. Lower than 2025's 61 a month because a trigger that fires at or after 16:00 London cannot be closed on the clock that day and is not taken.
- **112 worked (20.6%)**. Average win +3.81R, average loss -0.96R.
- **Gross +11.86R**, **cost 57.26R**, **net -45.40R**.
- Longest losing run **19 trades**, in January and February.
- Worst peak-to-trough **-100.28R net** (-73.69R gross), from the January-February hole.
- Median risk 8.4 pips, from 1.6 to 76.1, so the spread is 9.4% of the median trade's risk.
- Five months made money net: April, July, August, October, November. Two months lost more than 35R: January and February.
- The long side lost -23.34R net over 277 trades, the short side -22.06R over 268.

## Did removing the target fix the arithmetic

**No.** It moved gross from -0.150R a trade in 2025 to +0.022R a trade here, which is a real change, but the spread takes 0.105R a trade, so net is still negative at -0.083R. Gross came in at roughly zero for the year, and zero is not enough to pay for the round turn.

## The separate question: do the clock exits carry the result

**Yes, and almost all of it sits in a handful of trades.** 141 of the 545 trades (26%) ended at 16:00 London rather than at the stop. Those 141 made +415.86R gross, an average of +2.95R each. The 404 stop-outs lost -404.00R at exactly -1.00R each. The two nearly cancel, which is why the gross for the year is close to zero.

The clock exits are mostly winners, which is what a trade looks like when it has survived the session without hitting its stop: 79% closed in profit, median excursion +2.08R, median worst point -0.49R. The size is uneven, though. The ten best trades of the year made +149.83R net between them; without those ten the year is -195R instead of -45R. Thirty trades held more than twelve hours, entered in the first hours of the London day, made +167.69R net on their own.

That is the same mechanism the range break relies on, and it does show up in a pullback entry: the clock lets a winner run for the whole session instead of capping it at 2R. But it arrives as 141 clock exits averaging 2.9R against 404 full stops, and it is thin enough that ten trades decide the year.

## Judgement calls, listed

**Triggers at or after 16:00 London are not taken.** There is no 16:00 London left on the entry day to close at, so the signal is skipped. That removed 832 triggers, more than the 545 taken, so it is the single biggest decision in this run and it is not a parameter of the definition, it is how I read the instruction.

**How much that decision matters.** If instead those 832 are held to the next 16:00 London, they add -15.69R net between them, and the two sets together come to about -61R. The verdict does not turn on the choice: net expectancy is negative either way. That combined figure ignores the one-position interaction between the two sets, so treat it as a bound, not a result.

**The 16:00 bar.** The exit is the close of the bar that closes at 16:00 London, not the bar that opens at 16:00. Entering on that same bar is not allowed, because the exit would be at the entry price.

**Entries just after London midnight.** The entry day is the London calendar date at entry, so a trade entered at 00:15 London is held to 16:00 London the same day, up to sixteen hours. Thirty trades hold more than twelve hours and they are the profitable ones, so this reading is worth knowing about. The alternative, skipping anything that cannot be closed within twelve hours, would remove them.

## What was checked

All 545 trades were recomputed from the raw parquet by a second implementation: the EMA and the H4 trend rebuilt a different way, the touch, the five-bar condition, the four-bar trigger window, the first qualifying trigger, the stop, the entry, the 16:00 London bar computed from the BST calendar rather than from a timezone conversion, the stop scan and the clock. Zero mismatches. No trade opens before the previous one closes. The clock exits land at 15:45 UTC in winter and 14:45 UTC in summer, which is 16:00 London in both, and the one at 07:15 is Christmas Day, when the market shut after ten bars.

## Files

- `ema20_clock_2024_monthly.png` - 2024 month by month, with 2024 and 2025 cumulative net R on the same axis.
- `ema20_clock_2024_trades.csv` - all 545 trades: time, side, entry, stop, R, exit time, exit type, result in R, cost, net, hold in hours, MFE and MAE in R.