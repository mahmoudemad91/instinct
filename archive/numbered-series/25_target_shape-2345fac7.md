# The shape of the target: how many business days the winners actually take

Rewritten 9 December 2026, 00:24. **The V1 column has been removed.** The partial at 2R is rejected
(`26_v1_correction.md`); its column here was computed on a defective exit walk and is void. The V0
column is unaffected and is the only book this document now describes.

Filtered book, corrected clock, 244 monthly starts, V0 at its own 0.75%/sd ceiling of 0.4555% of
equity per R.

## One total clock, 43 business days for both phases (the user's objective)

| | V0 |
|---|---|
| reached +8% at all | 93 of 244 = **38.1%** |
| of those, reached +13% | 31 = **33.3%** |
| overall pass | **12.7%** |
| business days to +8% | q10 13, q25 18, **med 26**, q75 34, q90 40, max 43 |
| business days to +13% | q10 26, q25 30, **med 36**, q75 40, q90 42, max 43 |
| business days spent in phase 2 | q10 4, q25 8, **med 12**, q75 16, q90 21 |
| how phase 1 ends | timeout 148, inactivity 3, reached 93 |
| how phase 2 ends, of those that reached 8% | timeout 62 of 93 |
| worst day | -1.04% |
| deepest drawdown | -5.59% |

## One clock per phase, 43 business days each (86 in total)

| | V0 |
|---|---|
| reached +8% | 38.1% |
| of those, reached +13% | 66 = **78.5%** |
| overall | **29.9% [22.1, 37.7]** |
| business days to +8% | med 26, q25 18, q75 34 |
| business days to +13% | q10 29, q25 36, **med 44**, q75 52, q90 64, max 72 |
| business days spent in phase 2 | q10 6, q25 11, **med 16**, q75 26, q90 32, max 43 |

## What the shape says

The winners are slow and they bunch against the deadline.

- **The median winner needs about 26 business days to reach +8%**, five weeks. The fastest quartile
  takes 18 days, about three and a half weeks. The slowest quartile needs 34, close to seven weeks.
- **The median winner needs 36 business days to reach +13%.** Under the single 43-day clock that leaves
  the typical pass 7 business days of slack, and a quarter of the winners use 40 or more of the 43.
- Phase 2 is not the bottleneck. It takes a median of 12 business days. The time goes in phase 1.
- The single clock is what costs conversion: on its own 43-day clock phase 2 completes for 78.5% of the
  starts that reached +8%, against 33.3% when phase 2 has to fit inside the same window.

**The sentence for him:** a 12.7% chance inside 60 calendar days does not mean an eighth of attempts get
there comfortably. It means an eighth get there, and the typical one uses 36 of the 43 business days to
do it, with phase 2 taking a median of 12 of them. There is no margin in the calendar; the book either
moves in the first five weeks or the clock wins.

## Is a partial at 2R executable as a resting limit?

The mechanics answer still holds and is worth keeping even though the variant is rejected: a partial at
a fixed 2R level is executable as a resting limit, because the level is fixed at entry from the initial
risk and never moves, the fill is booked at the level and not better, and the target is only checked
from the bar after the entry bar. Where the test is optimistic, it is marginal: a bar whose high exactly
equals the 2R level is treated as a fill, and a real limit at that exact price may not fill.
