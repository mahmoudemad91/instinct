# Objects available to combine, the declared combination list, and a replication defect in one of them

Ordered 12 December 2026. Part one of the combining track, plus a finding that came out of building the
inventory and that bears on the forward record.

## 1. The inventory

Everything below carries its own trade list, its own t, its own drawdown in R, its own rate and its own basis.
R-based objects can be summed; the bp-based ones cannot without inventing a stop, and are listed separately
rather than converted.

| object | n | span | mean R | t | drawdown | bets/60d | basis |
|---|---|---|---|---|---|---|---|
| ORB cell USDJPY (frozen) | 3,974 | 2005-01-04 to 2025-12-31 | +0.0625 | +2.66 | -47.6R | 31.1 | spec s7 |
| ORB cable GBPUSD | 2,701 | 2015-01-02 to 2025-12-31 | +0.0228 | +0.88 | -87.5R | 40.4 | hourly spread + 0.6 + 0.3 on stops |
| fadeL10 EURUSD (book leg) | 1,090 | 2005-02-09 to 2025-12-16 | +0.0152 | +0.74 | -21.4R | 8.6 | same |
| **reclaimK10 EURUSD** | **678** | **2005-01-11 to 2025-12-23** | **+0.0863** | **+2.73** | **-13.2R** | **5.3** | same |
| clock G1 EURUSD k=0.15 | 282 | 2005-02-07 to 2005-11-10 | +0.2371 | +3.52 | -6.4R | 2.2 | as the clock builder charges it |
| fadeL10 EURUSD (sweep, the spec's Leg A) | 1,145 | 2005-02-04 to 2025-12-11 | +0.0281 | +1.45 | -19.6R | 9.0 | sweep gross minus cost |
| fadeL10 GBPUSD (sweep) | 1,158 | 2005-01-27 to 2025-12-23 | +0.0198 | +0.98 | -18.3R | 9.1 | sweep gross minus cost |
| fadeL10 USDJPY (sweep) | 1,094 | 2005-02-03 to 2025-12-19 | -0.0025 | -0.12 | -43.6R | 8.6 | sweep gross minus cost |
| reclaim EURUSD, both sides, no depth filter | 3,629 | 2005-01-06 to 2025-12-31 | -0.1316 | -8.01 | -498.4R | 28.4 | sweep gross minus cost |
| reclaim GBPUSD, no depth filter | 3,715 | 2005-01-04 to 2025-12-31 | -0.1729 | -10.36 | -646.6R | 29.1 | sweep gross minus cost |
| reclaim USDJPY, no depth filter | 3,204 | 2005-01-04 to 2025-12-31 | -0.2116 | -12.11 | -685.4R | 25.1 | sweep gross minus cost |

Not combinable in R and stated rather than converted: intraday momentum FX, 5,309 day-observations at -1.7936bp
net and 41.6 bets per 60 days; intraday momentum indices, 4,893 at -1.6032bp and 47.9; multi-day hold H=5,
5,271 at +1.0933bp gross and -0.6267bp net and 41.3. None of the three has a stop, so none has an R, and
inventing one to make them add up would be the modelled-value substitution the programme forbids.

Two objects appear twice under one name and the difference is named, not smoothed: the fadeL10 on EURUSD is
1,090 trades in the book's list and 1,145 in the sweep's, and the specification's Leg A is the 1,145. They are
different constructions and only one of them is the registered rule.

The clock G1 row is the best t on the table at 3.52, and it carries the defect the programme already recorded:
its 4R stop never fired in either window, so its tail is unbounded and its drawdown of -6.4R is not a measure
of what it can lose.

## 2. A replication defect in the reclaim leg, found while building the inventory

The reclaim leg's edge is carried entirely by the depth filter, and the filter does not replicate across
instruments. Upside sweeps only, exit 1R, EURUSD:

| depth bucket, bp | n | mean net R | t |
|---|---|---|---|
| 0 to 5 | 957 | -0.2168 | -6.35 |
| 5 to 10 | 237 | -0.0896 | -1.38 |
| **10 to 15** | **192** | **+0.1884** | **+2.73** |
| 15 to 20 | 98 | +0.1542 | +1.66 |
| 20 to 25 | 80 | +0.1137 | +1.16 |
| 25 to 30 | 65 | -0.0985 | -1.04 |
| 30 to 40 | 99 | +0.1161 | +1.67 |
| 40 to 60 | 94 | +0.0619 | +0.93 |
| above 60 | 50 | +0.1220 | +1.96 |

The cut at 10bp is not a knife edge: the relationship is a step, the correlation of depth with net R is +0.11,
and every bucket above 10 is positive except one. On that evidence the filter is a real conditioning variable
rather than a fitted threshold, and that much is reassuring.

**But the same rule at the same threshold on the other two pairs does not work.** With depth above 10bp:
EURUSD **+0.114R** (sweep basis), GBPUSD **-0.032R** at t -0.96, USDJPY **-0.016R** at t -0.50. One positive
out of three, and the two negatives are not close.

So the leg's edge looks instrument-specific. Three instruments were tried at this rule and one came back
positive, which puts the applicable bar at about **2.39** rather than 1.96. The full-span t of 2.73 clears that
marginally; the 2016-2025 t of 1.59 does not clear anything.

This does not change the forward record, which is registered and which is precisely the instrument that
resolves this question. It changes the prior on it, and a reader of the record must have it, so it goes into
the header's defect section before the first row.

## 3. The declared combination list

Ten combinations, declared here before any of them is computed, each with what it is expected to fix and why
that mechanism should work. **Ten declared tries means the bar is the one-sided 5% Bonferroni bar for ten,
which is t 2.81, and every result is reported against that and not against 1.96.**

Design half 2005-2015, evaluation half 2016-2025. Any choice among the ten is made on the design half only.

| id | combination | what it is meant to fix, and why |
|---|---|---|
| C1 | cell + reclaim | the registered reference row; not a new test, included so every other row has a baseline |
| C2 | cell + cable | two opening-range instruments in different currencies; the measured correlation is +0.114, so if the edge is a session property rather than a yen property this should show it |
| C3 | cell + fadeL10 EURUSD | a breakout against a fade of a ten-day extreme; opposite signal classes, so their drawdowns should not coincide |
| C4 | reclaim + fadeL10 EURUSD | the two legs of the pool that was closed; the book died of four-way concurrency, and two legs have the daily-rule headroom the book never had |
| C5 | cell + reclaim + fadeL10 EURUSD | one breakout plus two reversals, the three-way version of C3 and C4 |
| C6 | clock G1 + cell | an ATR-gap trigger against a range trigger on the same session; different entry mechanism, same clock |
| C7 | cell + fadeL10 GBPUSD | whether the reversal block is instrument-specific or a property of the session |
| C8 | reclaim + clock G1 | both EURUSD, both intraday, different triggers; if these two are independent the reversal block is two bets and not one |
| C9 | cell + reclaim + fadeL10 EURUSD + clock G1 | the four-way; the ceiling test for everything on the table |
| C10 | cell + fadeL10 USDJPY | the same instrument, opposite signal classes, which is the cleanest orthogonality test available and the one least likely to be flattered by cross-instrument co-movement |

Each row is reported with drawdown first, then size, then months, then the mean pairwise correlation of the
legs inside it, on both halves, and logged in the ledger whether it wins or loses.

**What would make a row a hit:** a drawdown at the evaluation half at least 10% below the best single object in
the row, with the same or better mean R per month, at t above 2.81 on the evaluation half. Anything else is one
line.
