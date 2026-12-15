# The management axis, exit side: nothing beats the clock, and the design choice reverses

Entries frozen at the cell's own 3,972. Stop always the structural one. **Design decade 2005-2015, declared
before any number was computed.** Check decade 2016-2025. Metric: months to target, proportional to drawdown in R
divided by mean R, index with the clock exit at 100.

| variant | rule |
|---|---|
| E0 baseline | the clock exit at 15:59 |
| E1 target 1R | exit at +1R, else the stop, else the clock |
| E2 target 2R | exit at +2R, else the stop, else the clock |
| E3 partial | half at +1R, the remainder to the stop or the clock |
| E4 trail | the exit trails 1.0 x risk behind the best price, plus the stop and the clock |
| E5 time 120m | exit 120 minutes after the entry |

## Design decade 2005-2015, n 1,541

| variant | mean R | t | drawdown | months index |
|---|---|---|---|---|
| E0 baseline | +0.1161 | +3.10 | 31.0R | 100.0 |
| E1 target 1R | +0.0771 | +3.38 | 24.2R | 117.8 |
| E2 target 2R | +0.0597 | +2.06 | 33.2R | 208.8 |
| E3 partial | +0.0879 | +3.34 | 25.0R | 106.7 |
| E4 trail | +0.0767 | +3.19 | 22.3R | 108.9 |
| **E5 time 120m** | +0.0918 | +4.68 | 18.2R | **74.3** |

## Check decade 2016-2025, n 2,431

| variant | mean R | t | drawdown | months index |
|---|---|---|---|---|
| E0 baseline | +0.1517 | +5.06 | 25.2R | 100.0 |
| E1 target 1R | +0.0803 | +4.39 | 22.0R | 165.0 |
| E2 target 2R | +0.1034 | +4.46 | 22.9R | 133.4 |
| E3 partial | +0.1127 | +5.30 | 22.5R | 120.1 |
| E4 trail | +0.0985 | +4.99 | 18.4R | 112.4 |
| E5 time 120m | +0.0575 | +3.79 | 12.7R | 133.1 |

Full span: E0 100.0, E1 169.1, E2 171.1, E3 109.9, E4 110.2, E5 114.3.

## The verdict

**Nothing on the exit side beats the clock in either decade, and the design-decade choice reverses.** The time
stop is the fastest in the design decade at 74.3 and 33 percent slower out of window at 133.1. The two fixed
targets are slower than the clock in both decades, which is the clearest single statement here: **a target costs
return on this object, in both halves, at both 1R and 2R.** The partial is roughly neutral and the trailing exit
is slightly worse than the clock everywhere.

**The scope of this closure, stated so it is not over-read: what is closed is that no management variant beat
the clock on THIS cell, on THIS entry rule and THIS universe, on months from the start, out of window. It is not
a general claim that management cannot carry edge, and a later reader should not find "management is closed" and
think the question was settled for all entries. A different entry rule could easily carry its edge in the
management rather than in the signal, which is the user's own thesis and remains untested on any entry other
than this one.**

That closes the management axis on both sides. Stops: the design choice reverses. Exits: the design choice
reverses and the clock is the best of the six in the held-out decade. **The one thing the two axes agree on is
that the frozen rule's own management is not beaten by any of the eleven variations tried, on the objective, out
of window.** That is worth stating plainly because it is the answer to the question the user's framing raised:
on this object the management is not where a portable edge is hiding.

## Two defects in my own script, caught before anything was reported

The first run produced a target variant at **+1.02R per trade at t 51.6**, which would be the best result in the
programme's history. It was wrong twice over: the exit was returned as `d * target`, which books a short's target
hit as a loss, and then the short's target level was written `L <= e - d*tgt*risk`, which for a short evaluates
to `L <= e + risk` and fires on almost every bar. Fixed, the target variants are worse than the clock.

What caught it was an internal consistency check: **the maximum favourable excursion distribution says 46.8
percent of trades ever reach +1R, so a rule claiming a 69.9 percent +1R hit rate cannot be right.** A barrier hit
rate cannot exceed the share of trades that ever reach the barrier, and that check is now in the method notes.

## Discipline

Descriptive map, twelve cells, nothing declared as a candidate, trial count unmoved, frozen cell and forward
record untouched.
