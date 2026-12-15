# Path A on the full sample, 2005-2025

11 December 2026. Both legs measured on their own 2005-2025 streams. No parameter was re-fitted: the ORB is the same cell (90-minute opening range, 08:00-16:00 UTC session, breakout with the stop at the far side of the range), the book is the same two legs (fade of a 10-day breakout at 2xATR14 risk, reclaim of the prior London range after a 10-pip-plus break), and the same static hourly EURUSD spread table plus 0.6 pip commission is applied to 2005-2015 as to 2016-2025.

Span: 2005-01-04 to 2025-12-31, 127.6 periods of 60 calendar days. The 2016-2025 comparison uses 60.8 periods.

## 1. The two streams

| stream | window | legs | R/leg | legs/60d | R/60d | floating DD |
|---|---|---|---|---|---|---|
| ORB all-days | 2005-2025 | 5,347 | +0.0920 | 41.9 | +3.854 | 43.34R |
| ORB all-days | 2016-2025 | 2,559 | +0.1020 | 42.1 | +4.292 | 29.99R |
| book | 2005-2025 | 1,823 | +0.0448 | 14.3 | +0.639 | 17.66R |
| book | 2016-2025 | 802 | +0.0646 | 13.2 | +0.854 | 16.60R |

The book, by era: 2005-2015 +29.67R on 1,021 legs (+0.029R a leg), 2016-2025 +51.82R on 802 legs (+0.065R a leg). The later decade carries 64% of the profit on 44% of the legs. Its floating drawdown over the full span is 17.66R, over the in-window decade 16.60R, and realised 17.25R over the full span. Half the rate, the same risk.

The ORB's floating drawdown over the full span is 43.34R, from a May 2006 high to a May 2007 low; realised alone it is 43.07R. Its in-window drawdown is 29.99R. The 2005-2015 block carries the deeper figure, so the whole of the extra drawdown sits outside the window the sizing was measured on.

1,821 of the 1,823 book legs carry a minute path; two early legs have no coverage in the M1 panel and are in the leg count but not the event stream. That is 0.09R of the 81.58R.

## 2. The question asked: the book's rate alone

In-window path, book legs scaled to the out-of-window mean, sizing held fixed, 2,000 paths, 250 business days, block 20.

| variant | S | pass | median days | floor breach |
|---|---|---|---|---|
| 40/60 as delivered in T857 | 0.869 | 81.6% | 98 | 1.3% |
| 40/60, book at its out-of-window rate | 0.869 | 78.0% | 102 | 1.2% |
| 40/60 as delivered, 0.8x size | 0.751 | 74.8% | 123 | not run |
| 40/60, book repriced, 0.8x size | 0.751 | 71.3% | 119 | 0.4% |

The book's rate costs 3.6 points of pass rate and 4 days of median time at the size in force. The joint drawdown falls, 11.50% to 10.71%, because scaling the book's legs scales its floating path with them. That is an artifact of the construction: the book's real full-span drawdown is 17.66R, not 16.60R. This table isolates one variable and is not a sizing statement.

## 3. Both legs on the full sample

Own floor-implied size, S = 10 divided by the joint floating drawdown. 2,000 paths, 250 business days, block 20.

| split | joint DD | S | pass | median days | 0.8x pass | 0.8x median |
|---|---|---|---|---|---|---|
| ORB alone | 43.34% | 0.231 | 43.1% | 152 | 28.1% | 176 |
| 80/20 | 34.89% | 0.287 | 44.0% | 151 | 28.4% | 174 |
| 60/40 | 26.50% | 0.377 | 46.1% | 152 | 30.3% | 175 |
| 50/50 | 22.67% | 0.441 | 46.2% | 151 | 30.5% | 175 |
| 40/60 | 20.29% | 0.493 | 42.7% | 157 | 25.9% | 183 |
| 20/80 | 16.61% | 0.602 | 29.6% | 175 | 15.1% | 199 |
| book alone | 17.66% | 0.566 | 10.7% | 184 | 3.4% | 211 |

40/60 on the full sample passes 42.7% of the time in a median 157 days at S 0.493, against 81.6% in 98 days at S 0.869 in-window.

Earnings per 60 days at 40/60: 1.94% in-window; 1.93% with the book repriced at fixed size; 0.95% on the full sample.

Held at today's size on the full-sample path: S 0.869 gives 76.9% pass and 100 days, but the 10% floor is breached in 3.5% of paths against 1.3% in-window. At 0.751, 70.5% and 1.9%.

## 4. Where the damage is

40/60 joint floating drawdown, four cells, each changing one thing:

| basis | joint DD | S |
|---|---|---|
| both legs in-window 2016-2025 (T857) | 11.50% | 0.869 |
| book at its out-of-window rate, in-window path | 10.71% | 0.934 |
| ORB full span, book at its in-window rate | 23.77% | 0.421 |
| both full span 2005-2025 | 20.29% | 0.493 |

The ORB's longer sample adds 12.27 points of joint drawdown. The book's rate change subtracts 0.79. The book's rate is not what breaks the case; the ORB's own drawdown is.

## 5. What this does and does not change

- It changes the sizing driver. The drawdown the floor is sized from is 43.34R on the ORB's own full record, not 29.99R on the last ten years. That record is in-sample for the cell, so this is not out-of-sample evidence; it says the ORB's own record contains a deeper drawdown than the window that was quoted, which is the weaker and still uncomfortable claim.
- It does not re-establish the split. 50/50 46.2, 60/40 46.1, 80/20 44.0, 40/60 42.7, a spread of 3.5 points against a standard error near 1.1 at 2,000 paths. 40/60 is not the best split on this sample; the ordering should not be read.
- It does not re-fit anything. The 2016 start was a filter at `cmp3.py` line 8, not a data wall.
- It flatters the book's out-of-window rate. The static spread table and 0.6 pip commission are applied unchanged to 2005-2015, and pre-2016 spreads were wider in most hours, so 0.0448 is if anything too high and the true ratio is worse than 69%.
- It assumes one regime. The bootstrap pools 21 years of daily increments; the 2016-2025 numbers assumed the last ten years are representative instead. The full-sample assumption is the conservative one and the only one the book's unstinted data supports.

## Files

- streams: `/downloads/systems/combo_events_orb_nf_full.npz`, `/downloads/systems/combo_events_book_full.npz`
- scripts: `reprice_full.py`, `reprice_calc.py`, `reprice2.py`
- ledger: T858 (book out-of-window rate), T859 (this repricing)
