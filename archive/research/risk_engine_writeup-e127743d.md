# Risk engine: corrected daily-limit test, correlated ceilings, bootstrap and stress

## The headline

Every risk figure in the record was computed on the close mark. The close mark is the lower bound of a bracket whose upper bound is 30 to 55 points worse, and the record never said it was a bracket. That is the error, more than any single number.

Two independent holes were found in audit, both real, and both have now been measured rather than described. The daily limit was tested on the wrong equity, and the 1% rule was never applied to correlated positions. The second one turns out to be the more serious of the two for book B.

## What was done

The published pass simulation was reproduced exactly in arithmetic before anything was changed: the daily test is a change test against the day's opening account value, the reference is 100 plus the higher of the previous day's realised balance or marked equity, the static 10% is per phase, targets are on realised balance, no compounding, one path per start day at a three-day step, horizon 730 days.

Reproduction on the published trade lists: B close-marked 22.8 / 38.3 / 52.5 / 57.2 / 64.8 at 0.50 / 0.75 / 1.00 / 1.25 / 1.50% risk, against published 22.8 / 37.5 / 52.5 / 58.0 / 66.1. Within 1.3 points at every size and exact at two. C2 at 0.50%: 10.9, exactly the published figure.

Only then was one parameter changed: the mark, from the daily close to the day's worst adverse point measured against the previous close. Everything else, including the phase-two floor inconsistency noted below, is identical between the two columns.

## 1. Corrected daily-death rates

Percent of attempts ending on the 3% daily limit. "Funded ever" is the share that funded both phases within the horizon.

Book B

| risk per R | published close | corrected intraday | funded ever, close -> intraday |
|---|---|---|---|
| 0.50% | 22.8 | 58.2 | 33.1 -> 24.1 |
| 0.75% | 37.5 | 93.0 | 45.3 -> 6.8 |
| 1.00% | 52.5 | 90.3 | 34.6 -> 8.4 |
| 1.25% | 58.0 | 92.9 | 32.8 -> 7.1 |
| 1.50% | 66.1 | 96.0 | 27.0 -> 4.0 |
| 2.00% | -- | 99.6 | 19.0 -> 0.4 |

Book C2

| risk per R | published close | corrected intraday | funded ever, close -> intraday |
|---|---|---|---|
| 0.50% | 10.9 | 50.7 | 67.9 -> 43.9 |
| 0.75% | -- | 69.5 | 41.9 -> 27.0 |
| 1.00% | -- | 87.4 | 30.8 -> 10.2 |
| 1.50% | 81.2 | 97.2 | 15.5 -> 2.7 |
| 2.00% | -- | 99.0 | 6.7 -> 0.9 |

The corrected column is an upper bound on the death rate, because it sums each open position's worst point of the day as though every position reached its worst at the same instant. The close column is the lower bound. The true figure lies between. For B's CHF cluster the simultaneous assumption is close to literal; across four currencies it is not.

Two checks support the bracket. Building B's intraday leg from the one-minute panel where it covers the trade and from daily high and low elsewhere agrees to half a point of day-level breach incidence (25.2% against 24.7% of days at 0.5% risk). And the mark convention is preserved exactly: positions are marked from the entry day to the day before exit, with the booked R realised on exit, so nothing is counted twice.

What this does to earlier conclusions. "The daily limit is the binding constraint" survives and is stronger. "0.50% is the cell where the account almost always survives long enough to fund" does not survive at the level it was stated: B's funded rate falls from 33.1 to 24.1, and above 0.75% three quarters of B attempts end on a single day. Nothing funds inside 45 days is unaffected, since it was already 0 to 1%.

## 2. The correlated 1% ceiling

The ceiling was derived as 1% divided by the worst single trade or idea. Applying the same rule to positions open at the same time that share a currency gives a much tighter ceiling. Two readings are reported because they measure different risks.

Book B, by shared currency, worst simultaneous aggregate adverse excursion:

| currency | cumulative floating | one-day event |
|---|---|---|
| CHF | 26.95R (2022-09-28) | 15.83R (2015-01-16) |
| GBP | 22.59R (2020-03-19) | 16.22R (2015-01-16) |
| EUR | 17.12R (2015-03-11) | 4.14R (2020-03-19) |
| CAD | 8.54R (2014-03-19) | 3.72R (2020-03-09) |

Binding ceiling: 0.037% per R on the cumulative reading, 0.063% on the one-day reading, against 0.157% today. Two to four times tighter.

The two readings differ because the cumulative measure also captures months of drift on three simultaneously underwater CHF positions. That is real exposure but it is not a single event. The one-day reading is the defensible "one currency event" number; the cumulative one is the conservative reading of the rule.

Book C2, both coins treated as one crypto event: worst aggregate 6.85R cumulative and 6.36R on one day, both on 2022-11-08, when both coins were open and both underwater. Ceiling 0.146% and 0.157% per R, against 0.481% today. The two readings collapse into one because it is a single event, which makes that finding stronger on definitional grounds than the multiple suggests. These are lower bounds: one cell per coin per day.

What it does to the answer: at 0.037% per R, a 306-trade book adds 4.9R over fourteen years, so B cannot fund at a legal size under any simulation. This does not change the conclusion that nothing funds in 45 days. It removes the possibility that a larger size rescues it, which was the one escape route left in the record.

## 3. How many days are fatal

At 0.5% risk, a 3% daily loss is a 6R day. Days in the sample whose own worst one-day loss would breach the limit on its own:

- B: 1 day in 5,367, which is one day in twelve years.
- C2: 10 days in 4,423.
- Combined: 11 days in 5,381.

On the close leg the counts are 1 and 6. The correct framing is a rare event that happens to be fatal, not a book that routinely has days it cannot survive.

The size threshold is arithmetic, not interpolation: the daily limit divided by the observed worst day. 3% / 10.14R = 0.296% for B, 3% / 13.21R = 0.227% for C2, 3% / 14.74R = 0.204% for the combined book. Above that size, a repeat of the sample's own worst day is a breach by construction.

## 4. Portfolio block bootstrap

Resampling single trades separates losses that originally came from one event. The replacement resamples synchronized daily portfolio returns, so simultaneous positions and cross-instrument exposure are preserved. Both books' series are aggregated before resampling. Run on the corrected marking at block lengths of 5, 10 and 20 days, 1,500 paths of 730 days.

Funded ever / daily deaths:

| book, risk | L=5 | L=10 | L=20 |
|---|---|---|---|
| B 0.50% | 46 / 10 | 47 / 11 | 43 / 13 |
| B 1.00% | 34 / 59 | 38 / 55 | 38 / 53 |
| C2 0.50% | 57 / 37 | 57 / 36 | 60 / 32 |
| C2 1.00% | 26 / 72 | 24 / 73 | 25 / 72 |
| B+C2 0.50% | 65 / 30 | 62 / 32 | 60 / 30 |
| B+C2 1.00% | 22 / 76 | 22 / 76 | 22 / 75 |

Block length barely moves the result, which is itself the finding: the losses are not clustered in short runs that a five-day block would break, they are spread across the whole record. Twenty days is the right choice because the book's damage comes from multi-week correlated drawdowns, and a short block is the one choice that would recreate the separation this test exists to remove.

Caveat: this engine targets marked equity where the pass simulation targets realised balance, so its funded rates run 10 to 20 points above the path table and its daily deaths run below. The shock against no-shock comparison is on one engine and is internally valid; the absolute funded rates should not be read against section 1.

## 5. Stress multiples and the gap case

One shock day inserted at a random point in a 730-day attempt, block length 20, expressed as a multiple of the worst one-day portfolio loss observed in the sample (B 10.14R, C2 13.21R, combined 14.74R). Ruin means a daily or static breach.

| book, risk | no shock | 1x | 1.25x | 1.5x | 2x | 3x | 5x |
|---|---|---|---|---|---|---|---|
| B 0.50% | 16 | 83 | 83 | 83 | 83 | 83 | 83 |
| B 1.00% | 62 | 72 | 72 | 72 | 72 | 72 | 72 |
| C2 0.50% | 39 | 63 | 63 | 63 | 63 | 63 | 63 |
| C2 1.00% | 76 | 78 | 78 | 78 | 78 | 78 | 78 |
| B+C2 0.50% | 40 | 57 | 57 | 57 | 57 | 57 | 57 |
| B+C2 1.00% | 79 | 81 | 81 | 81 | 81 | 81 | 81 |

The multiple stops mattering at 1x. Every multiple of the observed worst day is already past the daily floor at every size tested, so the size of the tail no longer changes the answer. That is the useful form of the result: the ruin figure is not bounded by what happened to occur in the sample in the way the audit feared, because the sample's own worst day already exceeds what the rules permit. It is bounded by the frequency of such days, not by their size.

A gap scenario adds nothing beyond this. A loss large enough to gap through the daily limit is larger than 1x by construction, and 1x already ends the account.

## 6. Two limits on reproducibility

**The partial panel.** The one-minute price panel covers 200 of B's 306 trades and does not reach C2 at all, whose excursions come from daily bars. B therefore cannot be rebuilt from the panel without changing which book the number describes. Carrying the uncovered trades at their frozen R and marking them flat does not work either: a trade carried flat for four months and then realised at -6R arrives as a single-day equity jump, and the close column moves from 22.8 to 89.3. When the close and intraday columns converge, the mark has stopped being the variable under test. The corrected B column is therefore built from one source for both legs, which reproduces the published table to 1.3 points and is internally consistent.

**The phase-two floor.** The static 10% in phase two is tested on marked equity against a floor anchored on the realised balance at the moment phase one was passed. The test includes floating; the floor level excludes the floating that existed at that moment. This is a real inconsistency in the published engine. It was not corrected, and it is identical in both columns, so it does not affect the comparison, but the description of the rule in the record is wrong and should be fixed.

## Summary

The record's risk section reported the optimistic end of a bracket without saying it was a bracket. Corrected, the daily-death rates roughly double at the smallest size and rise to 90 points or more above 0.75%, funded rates fall by a third to nine tenths, the correlated ceiling is two to four times tighter than the per-trade ceiling for B and three times tighter for C2, and the ruin figure is set by the frequency of fatal days rather than by the size of the tail. No legal configuration survives.
