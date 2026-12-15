# The same setup, frozen, over a whole year

**Setup.** The 20-EMA pullback in the direction of the higher-time-frame trend, GBPUSD M15, exactly the definition written for November. Nothing in it was changed: not the trend filter, not the stop, not the target, not the 48-bar clock, not the one-position rule.

**Period.** 2025, the most recent complete calendar year in the programme's own M15 panel (`GBPUSD_M15-81e67d8c.parquet`, 24,900 bars from 1 January to 31 December). The panel ends on 23 March 2026, so 2025 is the last full year in it. Timestamps in the panel are UTC and the trading week runs Sunday 22:00 to Friday 21:45.

**Cost.** The programme's 0.62bp round turn, about 0.8 pips at cable's 2025 prices, charged on every trade.

## The definition, as written for November and applied unchanged

> **Higher-time-frame trend.** H4 bars are built from the M15 bars on clock buckets 00, 04, 08, 12, 16, 20 UTC. H4 trend uses a 20-period EMA of H4 closes. Trend is UP at a given M15 bar when the last closed H4 bar closed above its H4 20-EMA and that H4 EMA is higher than it was 3 H4 bars earlier. DOWN is the mirror image. If neither holds, the higher-time-frame trend is undefined and no trade is taken.
>
> **Pullback and trigger (long case; short is the mirror).** Price must have been above the M15 20-EMA before the pullback: at least one of the 5 bars before the pullback began closed above the M15 20-EMA. Pullback / touch bar: the first bar whose low is at or below the M15 20-EMA. That bar is the touch. Trigger bar: within the next 4 bars after the touch bar, the first bar that closes above the M15 20-EMA and above the high of the touch bar. Entry: at the close of the trigger bar.
>
> **Stop, target, exit.** Stop: the lowest low from the touch bar through the trigger bar, inclusive. Risk R = entry - stop. Target: 2R above entry. Exit: whichever of stop or target is reached first on a later bar. If a single bar touches both, the stop is taken. If neither is reached within 48 M15 bars (12 hours), exit at the close of the 48th bar. Any position still open at the last bar of the trading week is closed there.
>
> **Bookkeeping.** One position at a time. A trigger that appears while a trade is open is skipped. Result is recorded in R: +2.0 on target, -1.0 on stop, or the realised amount in R on a time exit.

The same engine that produced the November sheet was run on the year. The trend is read at the touch bar, which is where the November run read it.

## Month by month

A loss is a trade that did not make money (result at or below zero, so a clock exit at zero counts as a loss). The run is the longest string of those in the month.

| month | occurrences | worked | win rate | gross R | cost R | net R | longest losing run |
|---|---|---|---|---|---|---|---|
| January | 59 | 13 | 22% | -22.92 | 3.94 | -26.86 | 9 |
| February | 57 | 16 | 28% | -12.95 | 4.05 | -17.00 | 9 |
| March | 62 | 18 | 29% | -16.48 | 4.49 | -20.97 | 10 |
| April | 63 | 23 | 37% | +0.04 | 3.36 | -3.32 | 10 |
| May | 53 | 16 | 30% | -12.60 | 3.29 | -15.89 | 7 |
| June | 61 | 17 | 28% | -16.13 | 3.98 | -20.10 | 9 |
| July | 64 | 21 | 33% | -4.31 | 4.99 | -9.31 | 9 |
| August | 55 | 24 | 44% | +7.49 | 5.36 | +2.13 | 7 |
| September | 61 | 22 | 36% | -0.36 | 5.68 | -6.04 | 8 |
| October | 64 | 21 | 33% | -6.68 | 6.07 | -12.75 | 10 |
| November | 61 | 13 | 21% | -22.88 | 4.85 | -27.73 | 8 |
| December | 67 | 24 | 36% | -1.53 | 5.59 | -7.11 | 5 |
| **Year** | **727** | **228** | **31%** | **-109.31** | **55.65** | **-164.96** | **13** |

## The year, pooled

- **727 occurrences** across the year: 61 a month, about 2.7 a day, on the 274 dates that produced one.
- **228 worked (31.4%)**: 164 reached the 2R target, 64 more were closed in profit by the clock. 471 hit the stop and 28 timed out below entry.
- **Gross -109.31R**, which is -0.150R a trade.
- **Cost 55.65R**, which is 0.077R a trade. **Net -164.96R**, -0.227R a trade.
- Average win +1.62R, average loss -0.96R. Median risk 12.8 pips, from 1.7 to 98.6.
- Longest losing run 13 trades. Worst peak-to-trough on the net curve -173R.
- The long side lost -41.59R gross over 405 trades; the short side lost -67.72R over 322. Both sides lose.

## Is November's 37% and -4.11R inside the normal range, or an unusually bad month

**It was a better than average month, not a bad one.** Ten of the twelve months of 2025 lost more than -4.11R, and eleven had a lower win rate than 37%. November 2025 itself, the same calendar month on the panel, was one of the worst months of the year at 21% and -27.73R.

The year is the answer to the bigger question, and it does not depend on which month you pick. The setup lost money in eleven of twelve months after costs, and lost money before costs as well: -109.31R gross against -55.65R of spread. August was the only month it made anything, +2.13R net, and April was flat at +0.04R gross. That is a setup with no edge on this definition, and November 2026 was a mild month inside it rather than an unlucky one.

## Flaws in the definition, written down and not fixed

Reported as instructed: these are the places where I think the definition is weak. None of them were changed for this run, and none should be changed and re-run on the same year, because that would be tuning on the data just measured.

**No minimum stop distance.** 40 of the 727 trades have a stop under 5 pips, and a 0.8-pip round turn is then a sixth of the risk or worse. This is why the cost line is 51% of the gross loss even though the median trade pays only 6% of its risk in spread.

**The touch bar may close through the line.** 454 of the 727 touches (62%) closed on the far side of the 20-EMA rather than holding at it. The definition allows that and the November sheet kept it, so it is kept here. It means most of what gets counted as a pullback is a bar that ran through the line, not one that tested it.

**The clock decides a lot.** 92 trades (12.7%) were closed by the 48-bar limit rather than by price, and the limit is arbitrary.

**The payoff needs a 33% hit rate and gets 23%.** With a fixed 2R target and a 1R stop, break-even is one win in three. The year hit the target on 22.6% of trades, and the average loss (-0.96R) is close to a full stop, so the arithmetic does not close.

**One position at a time, but no pause after a loss.** A new trigger can be taken on the bar after a stop, which is what produces the clusters and the 13-trade losing run.

## What was checked

Every one of the 727 trades was recomputed from the raw parquet by a second implementation, with the EMA and the H4 trend rebuilt a different way: touch, the five-bar condition, the four-bar trigger window, the first qualifying trigger, the stop, the entry, the exit and the week boundary. Zero mismatches. The one-position sequencing was checked separately: no trade opens before the previous one closes. The last trade of the year closes on 31 December, so nothing leaked into 2026.

## Files

- `ema20_pullback_2025_monthly.png` - the year by month, net R, with the cumulative gross and net curves.
- `ema20_pullback_2025_trades.csv` - all 727 trades: time, side, entry, stop, R in pips, exit, exit price, result in R, cost in R, net in R.

**Data note.** The November exercise ran on Yahoo's 15-minute bars because the panel was missing that month; this run is on the programme's own panel. The two are not the same feed, so the November figure quoted here is the one from the November sheet, not a re-run.

## The note, in plain sentences

The setup was counted the same way it was counted for November, over a whole year, and it lost money in eleven of the twelve months. Over the year it lost about 109R before the spread and about 165R after it, roughly a quarter of a risk unit per trade. November's minus four was not a bad month for this setup: ten months of 2025 lost more than that and eleven had a worse win rate, so November sat at the good end of a losing range. It needs about one win in three at a 2R target to break even, it found one in 3.2, and the average win came in at 1.6R rather than 2, which is the whole of the shortfall. So it was the setup, not the month.
