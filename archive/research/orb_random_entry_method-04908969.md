# Random-entry benchmark, frozen USDJPY opening-range cell

Run 12 December 2026. Spec under test: `frozen_usdjpy_orb_90_16_12dec.md`, sha256 68c638af.
Script: `orb_random_entry_benchmark.py`, seed 20261212, 3,000 draws.

## The question

Does the cell's edge survive replacing its entry with a random one, holding the rest of the
construction fixed? If the excess over a random entry is inside noise, the cell is not an entry
condition at all and the forward record would be measuring the yen's drift rather than a rule.

## What is held fixed, exactly

- Session 08:00 to 15:59 London, eligible only at 470 or more of the 480 minutes.
- The 90-minute opening range, 08:00 to 09:29, and its width W = rh - rl.
- **Stop distance W**, which is the distance the cell itself uses, since the cell stops at the
  opposite extreme of the range.
- Exit at the close of the last session bar, or at the stop, whichever comes first. A stop that gaps
  fills at the worse of the stop and the breaching bar's open, as in the frozen engine.
- Cost at the settled basis: round turn 0.0106 x entry price in pips, cost_R = that divided by (W/0.01).
- The same sessions as the cell's own trades, so every comparison is paired by session.

## What changes

Only the entry. Four variants, each a complete alternative book of one trade per session:

| variant | entry minute | direction |
|---|---|---|
| **A** the headline | uniform at random over 09:30 to 15:59 | random, 50/50 |
| B hold-matched | drawn so the holding-period distribution matches the cell's own, reassigned across sessions | random, 50/50 |
| C | uniform at random over 09:30 to 15:59 | the cell's own direction that day |
| D | the cell's own entry minute | random, 50/50 |

C and D decompose the excess: C holds the direction fixed and randomises the moment, D holds the
moment fixed and randomises the side.

## How the statistics are built

Each draw takes one trade in every session, so a draw is a whole book. The 3,000 draw means form the
benchmark distribution. The per-trade t is computed inside a draw over the sessions and the median
across draws is reported, because a pooled t over 7.3 million overlapping trades would be meaningless.
The excess is the paired session-by-session difference, cell gross minus benchmark gross, with its own
t over the sessions.

## Results, 2016-2025, 2,433 sessions, 209... see the report

The numbers are in ledger T965 and in `orb_random_entry_benchmark.json`. The 2026 out-of-sample
replication is in T966 and `orb_random_entry_benchmark_2026.json`, same construction, same seed.

## What this benchmark does not do

It does not re-price execution. The cell enters on a stop order at the range extreme and this benchmark
enters at a minute open, so the cell's fill is the worse of the two by construction. That is part of
what variant C measures, and it is why C is the honest reading of "is the break entry worth anything".
