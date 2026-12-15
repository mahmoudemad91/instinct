# The shape of the target: how many business days the winners actually take

Run 9 December 2026, 00:19. Filtered book, corrected clock, 244 monthly starts, both books at their
own 0.75%/sd ceiling. V0 cap 0.4555%, V1 cap 0.6183%.

## One total clock, 43 business days for both phases (the user's objective)

| | V0 | V1 |
|---|---|---|
| reached +8% at all | 93 of 244 = **38.1%** | 132 of 244 = **54.1%** |
| of those, reached +13% | 31 = **33.3%** | 59 = **44.7%** |
| overall pass | **12.7%** | **24.2%** |
| business days to +8% | q10 13, q25 18, **med 27**, q75 34, q90 40, max 43 | q10 12, q25 17, **med 25**, q75 31, q90 38, max 43 |
| business days to +13% | q10 26, q25 30, **med 36**, q75 40, q90 42, max 43 | q10 25, q25 29, **med 33**, q75 38, q90 41, max 43 |
| business days spent in phase 2 | q10 4, q25 8, **med 12**, q75 16, q90 21 | q10 4, q25 8, **med 12**, q75 16, q90 19 |
| how phase 1 ends | timeout 148, inactivity 3, reached 93 | timeout 110, inactivity 2, reached 132 |
| how phase 2 ends, of those that reached 8% | timeout 62 of 93 | timeout 72 of 132, inactivity 1 |

## One clock per phase, 43 business days each (86 in total)

| | V0 | V1 |
|---|---|---|
| reached +8% | 38.1% | 54.1% |
| of those, reached +13% | 66 = **71.0%** | 106 = **80.3%** |
| overall | **27.0%** | **43.4%** |
| business days to +8% | med 27, q25 18, q75 34 | med 25, q25 17, q75 31 |
| business days to +13% | q10 29, q25 36, **med 44**, q75 52, q90 64, max 72 | q10 28, q25 32, **med 41**, q75 52, q90 60, max 76 |
| business days spent in phase 2 | q10 6, q25 11, **med 16**, q75 26, q90 32, max 43 | q10 7, q25 11, **med 16**, q75 24, q90 34, max 43 |

## What the shape says

The winners are slow and they bunch against the deadline.

- **The median winner needs 25 to 27 business days to reach +8%**, which is five to five and a half
  weeks. The fastest quartile takes 17 to 18 days, about three and a half weeks. The slowest quartile
  needs 31 to 34, six to seven weeks.
- **The median winner needs 33 to 36 business days to reach +13%.** Under the single 43-day clock
  that leaves the typical pass 7 to 10 business days of slack, and a quarter of the winners use 38 to
  40 of the 43.
- Phase 2 is not the bottleneck. It takes a median of 12 business days in both books. The time goes
  in phase 1.
- V1 is faster to +8% (median 25 against 27) and reaches it far more often (54.1% against 38.1%).
  Under the single clock it also converts better (44.7% against 33.3%).
- The single clock is what costs V1 its conversion: on its own 43-day clock phase 2 completes for
  80.3% of the starts that reached +8%, against 44.7% when phase 2 has to fit inside the same window.

**The sentence for him:** a 24% chance inside 60 calendar days does not mean a quarter of attempts get
there comfortably. It means a quarter get there, and the typical one uses 33 of the 43 business days
to do it, with phase 2 taking a median of 12 of them. There is no margin in the calendar; the book
either moves in the first five weeks or the clock wins.

## Is the partial executable as a resting limit at 2R?

Yes. The backtest assumed exactly that, and where it is wrong it is conservative in three places:

1. The 2R level is fixed at entry from the initial risk (entry to stop) and never moves. A resting
   limit at that price is what fills.
2. The fill is booked **at the level**, not better. When a bar trades through the level, the backtest
   does not credit the improvement a real limit would sometimes get.
3. The 2R target is checked only from the bar **after** the entry bar, so a target touched inside the
   entry minute is not credited at all.

Within any bar the stop is resolved before the target, so a bar that touches both is booked as a loss
on the full position. The remainder exits at the 16:00 London bar's close, a market exit at the
close, which is what the recorder will do.

One marginal optimism to note for the forward record: the test treats a bar whose high exactly equals
the 2R level as a fill. In live trading a limit at that exact price may not fill. The count of trades
affected is negligible, but if the forward record shows a lower partial rate than the backtest, that
is one of the places to look first, along with a partial that fills a tick late.
