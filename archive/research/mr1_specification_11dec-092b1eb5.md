# Specification for review: MR-1, intraday displacement reversion

11 December 2026. NOT REGISTERED, NOT RUN. Count computed from the specification and the price panels alone, no P&L.

## Verdict on the filter, stated first

**MR-1 fails the bet-count filter at the threshold it needs and fails it worse at the stricter one.** At 0.5 ATR the nominal count is 258 entries per 60 days, but they arrive on 36 distinct days with a mean of 7.05 instruments firing together, and the effective count is 74 at a within-episode correlation of 0.2, 55 at 0.4 and 44 at 0.6. The floor the arithmetic needs is 80 independent bets. There is no plausible correlation at which this construction reaches it. At 1.0 ATR the nominal count itself is 36 per 60 days.

By the filter's own rule this family stops here, before any implementation, and that is what the numbers say. The rest of this file is written out anyway, because the parent asked for both specifications together and because the next family in this direction should not have to rediscover why this one died.

## The mechanism, and why it was worth specifying

Liquidity provision. A large intraday displacement that is not driven by scheduled news tends to revert partially as liquidity providers are paid to absorb it. The reason it was worth a specification rather than a dismissal is that it fires across many instruments on most days, which is the shape the arithmetic demands.

## Frozen specification as it would have run

- **Reference:** the price at 00:00 UTC, the last bar before the day's open.
- **Displacement:** at 12:00 UTC, `d = (P(12:00) - P(00:00)) / ATR20`, where ATR20 is the mean true range of the prior 20 complete days.
- **Trigger:** `|d| >= 0.5` (primary) and `|d| >= 1.0` (stricter), two pre-stated thresholds.
- **Direction:** against the displacement. `d >= 0.5` sells, `d <= -0.5` buys.
- **Entry:** the 12:00 UTC close. **Exit:** the 20:00 UTC close, fixed, no stop, no target, no overnight holding.
- **Risk unit:** R = ATR20, so one R is one average day's range and every instrument is comparable.
- **Universe:** all 36 instruments with usable panels, minus the two quarantined splices, GRXEUR and ETXEUR. One cell per instrument per threshold, 72 cells.
- **Cost:** measured basis-point round turn per instrument, and a 2x arm.
- **Windows:** development 2005-2015, validation 2016-2025 untouched. That split is late for this family and would need restating if it ever ran.

## The counts, measured

36 instruments, 80,289 valid instrument-days, 2005-01-01 to 2015-12-31.

| threshold | entries | entries per 60d | distinct days | mean instruments per day | days with 3 or more |
|---|---|---|---|---|---|
| 0.5 ATR | 17,258 | 258 | 2,448 | 7.05 | 80 percent |
| 1.0 ATR | 2,424 | 36 | not computed | | |

## What would have made it fail even if the count had passed

The displacement is measured against ATR20, and the exit is eight hours later at a fixed clock. On a day when the dollar moves across the board, seven instruments fire in the same direction at the same moment, so the "many instruments" advantage is mostly the same bet expressed seven ways, which is precisely what the effective-count arithmetic says. A construction that survived the filter would have to find displacements that are idiosyncratic to one instrument, and that is a different rule.

## Status

Closed on the count, before implementation. Not registered, nothing run, and no P&L exists. If the direction is revisited it needs a rule whose triggers are not shared across instruments on the same day, and it needs to pass the filter before it is specified further.
