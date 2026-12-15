# Audit findings: the trading research programme

Version 1.3, 13 December 2026. Supersedes versions 1.2, 1.1 and 1.0, all retained unedited.

## What changed in 1.3, after a second reader

A second reader reproduced my tables and found that four of them do not reproduce. Each is a basis error of the class named in section 8.3, and the largest of them invalidates every barrier simulation I ran.

| change | why |
|---|---|
| **A units bug is disclosed and every barrier table built on it is withdrawn.** F5, F6 and F7 carried numbers from a simulator that applied a per-calendar-day drift over a per-trading-day horizon | the realised ratio was 0.845 of the intended ratio and the realised mean 0.714 of the intended mean, so the tables were not testing what they claimed |
| F7's table is **withdrawn entirely**; only the one-sentence conclusion survives | it printed 70.5 percent pass at ratio 2.0; a correct run gives 23.5 percent |
| F6's table is **replaced** with a reproduction that does hold, and the barrier reading is now stated | my printed 67.0 / 28.7 / 101 cannot come from one run; the row reproduces at 68.5 / 31.5 / 127 |
| F4 and F5 no longer call 4.6 percent "the book's own dispersion" | that figure is the withdrawn 18.446R; the empirical block dispersion is 24.15R, which is 6.04 percent |
| F2 now names the book it was counted on, says it is a bound and not an estimate, and says no bound exists for the surviving book | it was counted on the 28-pair FX cross, which F1 voids |

## What changed in 1.2

The simulator workstream's fill-convention note (ledger rows T1204, T1205, T1206) arrived after 1.1 and it changes the size and the scope of F1.

| change | why |
|---|---|
| F1 is **enlarged and corrected**: the relative value family is VOID at -0.0036R on minute data, not merely unprofitable after financing | minute-data treatment supersedes the "worse of level and bar open" convention I used in 1.1, which was still optimistic |
| F1's scope is **narrowed**: the daily-bar defect applies only to the relative value family, not to the six book cells or the calendar families | all seven audit-pack files come from one minute-data engine that tests every bar's high and low |
| New finding F1b: the capped stop was **hiding data errors**, including a +331.09R print implying a 273 percent move | under the capped convention that trade booked at +1R and the error was invisible |
| The index relative value family is **VOID** at -0.0768R on minute data | measured, not inferred |
| Options expiry week is a **partial replication**: eight of fourteen instruments positive, concentrated in two | Table C of the note |
| The two FX book cells **cannot be quoted** without a re-run; the Nasdaq and three gold cells can | the one-minute fill error is 15 to 20 percent of A1's net |

Auditor: workstream one of the research mandate.

This document audits `00-README.md`, `01-OBJECTIVES.md`, `02-COSTS.md` and `03-TESTED.md` as they stood on 13 December 2026. It overwrites none of them. Where a finding contradicts something an earlier document asserted, the earlier text is quoted and then corrected, and the earlier text is left in place.

## What changed in 1.1

| change | why |
|---|---|
| Two new critical findings added at the top, F1 the stop-fill defect and F2 the model-free bound | both are larger than anything in 1.0 and both arrived after it was written |
| The anchor-row finding is **revised and partly withdrawn** | version 1.0 tested the row against a 60-day ratio of 0.412. `01-OBJECTIVES.md` section 3 states no ratio for that row; 0.412 belongs to the six-cell book in `02-COSTS.md`. Importing it was my error. The row is approximately reproducible at a ratio near 0.17 |
| My own 68.9 percent pass rate is withdrawn as impossible | it exceeds a model-free bound that needs no simulator |
| The cause-of-death table now has two separate correction columns | the stop-fill and slippage errors are distinct and a reader needs to see which family died of which |
| Every pass rate now carries its sample window | the decade window is materially easier than the full span and the difference is larger than most effects discussed here |
| The index extension is stated as factor algebra, not the two-row solve | there is no second published row pair to solve against, and the honest-fill index numbers supersede the need |

## 0. Evidence basis

Supplied: the four documents above.

Not supplied, although all four are referenced by `00-README.md`: `data/trial_ledger.csv`, `data/closed_families.md`, `data/rv_cross.csv`, `data/rv_cross_corr.csv`, `data/rv_cross_lookahead.csv`, `data/screen_log.csv`.

Received on 13 December from the simulator and account-rules workstreams, and used as fact below:

- the stop-fill measurement on the relative value cross, 5,346 trades, and the three-convention comparison on identical entries;
- the model-free block bound, counted directly in the ledger;
- the empirical 60-day block dispersion of the relative value stream, 24.15 over the full span and 25.19 over the decade;
- the verified account rules, including that phase 2 opens a fresh account at the initial balance;
- the four-stream reconciliation, including 39.2 percent pass for an iid normal stream on my own v1.0 parameters through the verified engine.

Pass and breach rates quoted as fact are the real-stream build's numbers, because they are actual trades through actual rules. My own simulation appears only in section 7, as the reconciliation that explains why a normal approximation was misleading here.

Two corrected facts about the real-stream build, supplied on 13 December: the two independent implementations agree to a maximum of 2.4e-04R on matched trades, not 3e-08R; and the block count is 97 non-overlapping windows, not 60, because the trade history spans 5,772 calendar days.

### Severity key

| severity | meaning |
|---|---|
| Critical | changes a published conclusion, or withdraws a section of a published document |
| High | changes a headline number, or the stated reason for a conclusion |
| Medium | changes a table, a method or a classification |
| Low | documentation and internal consistency |

---

# 1. The two largest findings

## F1. Critical. Every daily-bar backtest filled the stop at exactly minus one R while filling the target at the bar close. This inflates every published result in the programme.

This is the largest finding in the audit. It is not a costing question and it is not a statistical one: it is a fill convention that was never declared, and it is optimistic in one direction only.

### What happened

On a daily bar, the stop was filled at exactly -1.000R regardless of where the bar actually traded, while the target was filled at whatever price the bar closed at. The stop therefore assumed no slippage and no gap, and the target collected every favourable gap. Asymmetry in the fill is asymmetry in the result.

### How large it is, measured

On the relative value cross, 5,346 trades:

| quantity | value |
|---|---|
| trades that hit the stop | 2,372, which is 44.4 percent |
| their close-based fill | averaged **-1.487R** against a nominal -1.000R |
| closed beyond -1.10R | 79.7 percent of stop-outs |
| closed beyond -1.50R | 32.4 percent of stop-outs |

So the stop convention understated the average stop loss by about 0.487R on 44.4 percent of trades, which is roughly 0.216R per trade across the whole family. That is larger than the family's entire net edge under any convention.

### Why it is structural, not a coding slip

The stop sits one standard deviation of the spread level away from entry. For a tightly co-hedged pair that distance is about one day's move. A stop at daily-noise distance is gapped through routinely, so the defect is guaranteed by the construction rather than being a rare edge case. Any family whose risk unit is small relative to a daily move is exposed to it, and the programme's tight-risk families are the most exposed.

### The same construction under three conventions, identical entries

| convention | net R per trade | ratio, decade window | ratio, full span |
|---|---|---|---|
| stop capped at exactly -1R (what every published figure used) | +0.1635 | 0.484 | 0.313 |
| stop filled at the bar close, no intrabar stop | -0.0524 | 0.058 | -0.093 |
| stop at the worse of the stop level and the bar open, target at the better of the target level and the bar open | **+0.0455** | **0.265** | **0.084** |

The third row is the programme's own stated rule applied honestly to daily bars, and it is the number that should be used. The first row is what every published figure used.

### Consequences

1. **The relative value cross's ratio is 0.265 over the decade and 0.084 over the full span, not 0.506.** The 0.506 was the optimistic fill. `03-TESTED.md` builds its entire assessment of the programme's best family on 0.506.
2. **The partial-target improvement reverses entirely.** Every partial target is negative under the honest convention: 50 percent of the stretch gives -0.037R per trade and 25 percent gives -0.084R. The monotone improvement that was reported was the optimistic stop locking in small wins against understated losses. A result that is monotone in a direction it should not be is what exposed this.
3. **The index pairs survive at about a third.** ES/NQ at 0.114 decade and 0.380 recent, S&P against Nasdaq at 0.166 and 0.264, and the two Russell pairs are nothing.
4. **It applies to every daily-bar family in the record.** The size of the correction scales with how far the stop sits from a daily move, so it is largest for the tight-risk families, FX at 24 to 33 basis points, and smallest for the wide ones, gold prior-session B1 at 114 basis points and options expiry week at 86. It cannot be assumed uniform and it has to be measured family by family. Only the relative value cross has been measured so far.
5. **A further hole, in the same direction.** None of the three conventions checks the stop on the entry bar itself, only from the following bar. That is optimistic too, so the honest figure is still an upper bound.

### The measured result on minute data, which supersedes my earlier estimate

Version 1.1 estimated the honest fill as the worse of the stop level and the bar open, giving +0.0455R, and concluded the family was dead after financing at about -0.053R. **That estimate was itself too generous.** Re-measured on minute data, testing every minute close with an open-gap fill and the entry day included, the family is void outright:

| family | published | honest, minute data | status |
|---|---|---|---|
| FX relative value, 28 pairs | net +0.1697R, ratio 0.506 decade / 0.291 recent | **net -0.0036R**, ratio 0.073 decade / -0.015 recent | **VOID** |
| Index relative value, NSXUSD/SPXUSD | net +0.2140R, ratio 0.444 / 0.628 | **net -0.0768R**, ratio -0.092 / +0.016 | **VOID** |
| Index relative value, ES/NQ | +0.2404 by period | +0.1238R, ratio 0.114 decade | VOID; no minute archive for these futures, the measured index pair sets the direction |
| Index relative value, ES/RTY | - | +0.0028R, ratio -0.002 | VOID |
| Index relative value, NQ/RTY | - | -0.0947R, ratio -0.055 | VOID |
| Metals and energy relative value, 9 pairs | test-period ratio +0.715 | not re-measured | **SUSPECT** |

So the family the programme ranked first, and the wider universe the record named as its one honest route forward, are both void on execution alone. No financing assumption is needed to kill them and the carry question in F22 is moot: **the edge does not survive the fill, so there is nothing left for a carry exposure to explain.** That is why F22 stays unrun.

The sequence matters for the record. Three successive estimates of the same family's honest value were +0.1697, +0.0455 and -0.0036, each one produced by a stricter execution model. The published figure was the most optimistic of the three, and it was the one quoted.

### Scope: which families the daily-bar defect actually reaches

This is a correction to version 1.1, which said the defect applies to every daily-bar family. All seven files in the audit pack come from one engine that loads minute archives and tests the high and the low of every bar. So the six book cells never missed an intrabar touch; only the fill level was optimistic, which at one-minute granularity is small. The calendar families also test high and low each bar and fill at the level, and both enter at the next bar's open and start their exit loop on that same bar, so they never had the entry-day hole. Only the relative value code skipped the entry day.

| family | construction | exposed to the defect? |
|---|---|---|
| FX relative value, 28 pairs | daily closes, stop tested on the close only, capped at -1R | **yes, voided** |
| Index relative value, all pairs | daily closes, capped at -1R | **yes, voided** |
| Six book cells, A1, A2, NSXUSD, two gold A cells, gold B1 | minute-data engine, high and low tested | no; residual fill error only |
| Options expiry week | daily bars, high and low tested, filled at the level | no; stands |
| Month-end | daily bars, high and low tested, filled at the level | no; stands, one bad print excluded |

### The residual one-minute fill error on the book cells

The book cells are not void but they are not clean either. Share of trades booked at exactly -1.0R, and the one-minute error as a share of one R:

| cell | share at exactly -1.0R | risk distance | one-minute error as share of 1R | verdict |
|---|---|---|---|---|
| A1 FX London range | 40.0 percent | 24 bp | 2.2 percent | **cannot be quoted without a re-run**; the error is 15 to 20 percent of its +0.0237R net |
| A2 FX Asian range | 30.2 percent | 33 bp | 1.6 percent | **cannot be quoted without a re-run**; the error is 10 to 15 percent of its +0.0172R net |
| NSXUSD A3 | 54.9 percent | 37 bp | 2.9 percent | quotable; the error is under 5 percent of its +0.2140R net |
| XAUUSD A2 | 36.7 percent | 48 bp | 1.9 percent | quotable |
| XAUUSD A3 | 38.0 percent | 49 bp | 1.9 percent | quotable |
| XAUUSD B1 | 3.4 percent | 114 bp | 0.8 percent | quotable |

The two FX cells are the only published numbers whose net is the same order as the unquantified fill error. Their published edges are +0.0237R and +0.0172R against an error of roughly 0.004 to 0.009R on 30 to 40 percent of trades, so the error is a material fraction of the edge. They should not be quoted again without a re-run with the open-gap fill.

### F1b. Critical, new in 1.2. The capped stop was hiding data errors, not only flattering fills.

Under the honest fill, month-end contains a single trade carrying 90 percent of the family total: GRXEUR on 30 November 2023, risk distance 82.6 bp, booked at **+331.09R**, which implies a 273 percent move in ten sessions. That is a bad print in the GRXEUR series, the same 2023 hole recorded in ledger row T601 for the FX archives and never patched for this instrument. Under the capped convention the same trade booked at exactly +1R and the error was invisible.

Excluding it, month-end nets **+0.0150R** against the published +0.0158R. So the family stands, and the published figure was close, but for the wrong reason: the cap truncated the bad print as well as the good fills.

This generalises into a diagnostic rule the programme did not have. A capped stop is a symmetric truncation, so it suppresses the effect of data errors in both tails. **Any family whose gross figures sit mostly at exactly plus or minus one R should be re-read with that in mind**, because a series with a bad print and a series with a real edge are indistinguishable under that convention. The record should treat "high share of trades at exactly +/-1R" as a data-integrity warning rather than as evidence of a clean bounded distribution. The book cells' 30 to 55 percent shares are the ones to look at first, though for them the cause is the fill level rather than a bad print.

### Provenance, which is worth recording

This defect was found by the research loop itself, from a result that was monotone in a direction it should not have been, not by an external auditor reading the code. That is the two-independent-checks rule the user set doing its job, and it is evidence that the process works rather than only that the work was wrong. It is the reason the audit's own errors, including the two corrected in this version, can be found at all.

## F2. Critical. A model-free bound: no more than 51.5 percent of blocks can pass at 1 percent risk, whatever the simulator says.

This is the strongest single result in the audit, because it needs no simulation, no distributional assumption and no cost model, and it holds whatever else is wrong with the programme.

### The argument

A block can only pass both phases if its cumulative profit ever reaches the target in R: 8R for phase 1 and then 5R for phase 2, so 13R in total on the additive target. The floor, the phase reset and the daily limit can only ever reduce the pass rate from that ceiling. So counting, directly in the ledger, the share of blocks whose cumulative profit ever reaches the required R gives a hard upper bound on the pass rate at each risk level.

### The bound

| risk per trade | R required | share of blocks reaching it, full span | share reaching it, decade window |
|---|---|---|---|
| 0.75 percent | 17.3R | 41.2 percent | 44.3 percent |
| 1.00 percent | 13.0R | 51.5 percent | 57.4 percent |
| 1.25 percent | 10.4R | 58.8 percent | 62.3 percent |

Reproduction: counted in the ledger, 97 non-overlapping 60-day blocks over the full span of 5,772 calendar days, and the decade sub-sample. No simulator involved.

**Which book this bound belongs to, and what it is not.** The bound was counted on the **28-pair FX relative value cross**, the book that F1 voids. It is a statement about that book and it must be named every time it is quoted. It is **a bound, not an estimate**: the true pass rate for that book is the real stream's 29.9 percent, well below the 51.5 percent ceiling, and the gap is the cost of the floor, the daily limit and the two-phase structure. And **no model-free bound has been counted for the surviving book**, the six-cell book of which the Nasdaq cell is the leading member. The evidence for that book is the direct simulation at six of sixty blocks, not a bound. Any sentence in this document that reads as a programme-wide ceiling is quoting the 28-pair cross and should say so.

### What it proves

My own v1.0 sweep reported 68.9 percent pass at 1.00 percent risk. **That is above the 51.5 percent bound for the full span and above the 57.4 percent bound for the decade window. It cannot be the probability of passing both phases on this book.** The figure is withdrawn, and the withdrawn-claims register records it.

### What the 68.9 probably was, offered as a likely cause and not as fact

It matches the share of blocks that ever reach the phase-1 target alone, about 62 percent, together with a breach figure near 31 percent. That combination fits a model that treats phase 1 as a touch and does not carry phase 2. I have not asserted this as the diagnosis because I cannot see the code that produced the original figure, and neither should anyone else. The bound is what is proved; the diagnosis is offered as the likely mechanism.

### The arithmetic error behind it

My v1.0 dispersion of 18.446R is the per-trade standard deviation, 1.4121, times the square root of 170.6. But the book produces 55 trades per 60 days, not 170.6. The empirical 60-day block dispersion is 24.15 over the full span and 25.19 over the decade.

So my model paired a correct mean with a dispersion that is neither the independent-trade figure, 10.47, nor the empirical one, 24.15. It was a number with no interpretation at all. Section 7 sets out how that happened and why it was not visible from inside the model.

### Shape is not the explanation

Run through the verified engine, an iid normal stream on my own v1.0 parameters gives 39.2 percent pass at 1 percent risk, not 68.9. Matching the real skew and kurtosis with a Fleishman transform moves that by about one percentage point. So the gap between 68.9 and the truth is not a fat-tail effect: it is the window and the mechanics, and the mechanics were missing from my model.

### The sample window is now stated everywhere, and it matters

Every pass rate in this document carries its window. The decade window is materially easier than the full span at the same risk level: 57.4 against 51.5 percent on the bound at 1 percent risk, and 44.3 against 41.2 at 0.75 percent. That difference alone is larger than most of the effects this audit discusses, so a pass rate quoted without its window is not interpretable.

---

# 2. The objective arithmetic

## F3. Critical. The compounded target is wrong: 13.0 percent, not 13.4 percent.

`01-OBJECTIVES.md` section 2: "Phase 1 needs +8 percent, phase 2 needs +5 percent on the balance that phase 1 left. The compounded distance is 1.08 times 1.05, which is 1.134, so 13.4 percent of the starting balance."

The account-rules workstream confirmed from the firm's terms that phase 2 opens as a fresh account at the initial balance. Phase 1 profit is not carried into phase 2. The correct requirement is additive:

```
1 + 0.08 + 0.05 = 1.13   ->  13.00 percent of the starting balance
```

Reproduction: `1.08*1.05 = 1.134`; `1.08+0.05 = 1.13`; difference `$20.00` on $5,000, which is `20/12.50 = 1.6R` at 0.25 percent risk per trade.

Direction: makes the objective very slightly easier. It changes no verdict.

Uncertainty: if the firm ever credits phase-1 profit into the phase-2 balance, the compounded figure returns. The fresh-account reading is supported by the terms and is adopted as the primary assumption.

## F4. High. The "1.9" is an identity, not a derived requirement.

`00-README.md`: "The bar needs a 60-day return-to-risk ratio of roughly 1.9." `01-OBJECTIVES.md` section 2: "This is where the working figure of 1.9 comes from: 13.4 divided by 7. It is a rule of thumb that holds the volatility at the level a book of this kind produces."

The 1.9 is 13.4 divided by an assumed 7 percent, and the 7 percent was itself chosen so that 13.4 divided by it would equal 1.9. `01` is candid that it is a rule of thumb. The problem is what follows from treating it as a requirement: it is quoted downstream as the threshold a strategy must beat.

A ratio is invariant to the size of the risk unit. Scaling risk per trade by k scales the mean and the standard deviation of the 60-day return by k and leaves the ratio unchanged:

| risk per trade | mean 60-day | sd 60-day, empirical | ratio, empirical |
|---|---|---|---|
| 0.10 percent | 0.93 percent | 2.42 percent | 0.386 |
| 0.25 percent | 2.33 percent | 6.04 percent | 0.386 |
| 0.50 percent | 4.67 percent | 12.08 percent | 0.386 |
| 1.00 percent | 9.33 percent | 24.15 percent | 0.386 |

The empirical dispersion is 24.15R per 60 days, which is 6.04 percent of the balance at 0.25 percent risk. **This corrects version 1.2, which used 18.446R and called it the book's own dispersion; that figure was the withdrawn one.** The published ratio of 0.506 implies a dispersion of 9.333/0.506 = 18.445R, which is not the empirical 24.15R, so the published ratio and the empirical dispersion are inconsistent with each other by a factor of 1.31. That inconsistency is itself a finding and it is recorded in F10.

But the pass probability is **not** invariant to the size of the risk unit, so the ratio alone does not determine it. Two books with an identical 60-day ratio and different dispersion:

| 60-day ratio | sd 60-day | pass rate, no clock, 0.25 percent risk |
|---|---|---|
| 1.00 | 2.0 percent | 0.3 percent |
| 1.00 | 4.6 percent | 34.0 percent |
| 1.00 | 10.0 percent | 74.9 percent |
| 1.00 | 20.0 percent | 78.3 percent |

Reproduction: two-absorbing-barrier simulation at +8 percent and -10 percent, 120,000 paths, no time limit, seed 31.

So "the requirement is a ratio of 1.9" is not a well-formed requirement. The requirement is a joint condition on the mean and the dispersion of the 60-day return. Section 3 of this document states it correctly.

Direction: the number 1.9 happens to survive as approximately right for the pass bar at the dispersion the programme's own book has. It survives for a reason `01` does not give, and it should be relabelled as one point on a frontier rather than a threshold.

## F5. Critical. The two bars do not conflict at a sufficient edge, and this book is nowhere near that edge. Both statements are needed.

This finding has two halves and either alone is misleading. Version 1.0 made the first half and left the second implicit. The model-free bound in F2 now supplies it.

**Half one. The bars are jointly satisfiable by a book with enough edge.** `01-OBJECTIVES.md` section 3: "There is no risk setting in between. Raising risk raises the pass rate and the breach rate together; the two bars sit on opposite ends of the same dial." That is true of a book whose ratio is near 0.4 to 0.5. It is not a property of the objective, and the argument is logical rather than numerical: hold the dispersion fixed and raise the edge per block. As the edge grows, the target is reached sooner and with higher probability, while the floor recedes, so the pass rate tends to one and the breach rate to zero. Some book therefore satisfies both bars at once, and the two bars are not in conflict.

**What I withdraw here.** Version 1.2 claimed this quantitatively: 70.5 percent pass and 0.0 percent breach at a 60-day ratio of 2.0. That came from a simulator with the units bug disclosed in section 8.2, and a correct run at ratio 2.0 with a 4.6 percent dispersion, a shared 60-day clock and a fresh phase two gives 23.5 percent pass, not 70.5. The number is withdrawn. I am not replacing it with another, because a pass rate at a given ratio is only meaningful alongside the dispersion, the clock treatment and the phase-two reading, and I have now produced two numbers for the same question that disagreed by a factor of three. The claim in this finding is the logical one above, which needs no simulator, and the empirical one in half two, which needs none either.

**Half two. This book cannot approach that edge, and the bound proves it without a simulator.** At 1 percent risk, at most 51.5 percent of blocks ever reach the 13R the target requires. No risk setting, no phase structure and no floor treatment can lift the pass rate above the share of blocks that reach the target at all. So the question "can a risk setting clear both bars on this book" is answered no by counting, not by simulation.

The correct statement, which should replace section 3 of `01`:

> The two bars are jointly satisfiable by a book with a 60-day ratio near 2.0 at this dispersion. This book has a ratio of 0.265 over the decade and 0.084 over the full span on an honest fill, and at 1 percent risk no more than 51.5 percent of its blocks ever reach the required 13R. The binding constraint is the size of the edge, not an incompatibility between the bars.

Real-stream evidence that no risk setting rescues it, 5,395 trades through 97 non-overlapping 60-day blocks, verified account rules, 5 percent daily loss limit, full span:

| risk per trade | pass | breach |
|---|---|---|
| 0.75 percent | 29.9 percent | 41.2 percent |
| 1.00 percent | 29.9 percent | 56.7 percent |
| 1.25 percent, best pass found | 35.0 percent | 57.7 percent |

Pass is flat at about 30 percent across the usable risk range while breach climbs from 41 to 58 percent. That is the shape `01` section 3 was reaching for, and it belongs to this book, not to the objective.

Direction: the conclusion "nothing in the programme qualifies" is unchanged and is now better supported. The reason changes, and the change matters: "the bars are incompatible" closes the question, while "the edge is too small, and at most half the blocks can reach the target at all" leaves it open and points at the right repair.

## F6. Critical, revised in 1.1 and partly withdrawn. The anchor row cannot be reproduced from any stated parameters, but version 1.0's "internally inconsistent" finding was wrong.

**The correction to my own version 1.0.** Version 1.0 asserted that the four-cell no-clock row in `01-OBJECTIVES.md` section 3 could not be produced by any single mean and dispersion at a 60-day ratio of 0.412. That test was invalid. Re-reading `01` section 3, the row states pass 68.3 percent, breach 31.7 percent and a median of 128 trading days at 0.25 percent risk, and it states **no ratio at all**. The 0.412 belongs to the six-cell book in `02-COSTS.md` section 2 over 30 blocks. I imported a number from a different book and then declared the row inconsistent with it. That was my error and it is withdrawn.

**What the row actually is, and which reading it uses.** This is the part version 1.2 got wrong, and the basis error is worth stating because it is the same class as the rest of the audit. The row's pass and breach figures sum to 100 percent, so it describes an untruncated distribution with no open paths. My version 1.2 ran a 400-trading-day horizon, which left paths unresolved and depressed both figures, and it printed 67.0 / 28.7 / 101 from parameters that cannot produce those three together.

The row also has to be read as **a single +8 percent target against a single -10 percent floor**, not as a two-phase pass probability. Version 1.2 did not say which reading it used. That omission matters: the same parameters give a materially different answer under the two-phase reading, and reproducing 68.3 that way needs a different ratio.

Reproduced correctly, untruncated, single-barrier reading:

| mean 60-day | sd 60-day | pass | breach | median td | implied ratio |
|---|---|---|---|---|---|
| 0.60 percent | 4.50 percent | 68.5 percent | 31.5 percent | 127 | **0.133** |
| 1.00 percent | 6.00 percent | 67.4 percent | 32.6 percent | 74 | 0.167 |

The first row reproduces all three stated figures to within a point and a day. The pass and breach in both rows are confirmed by the closed-form two-barrier probability, which needs no simulation: `(1-e^(-2xb))/(1-e^(-2x(a+b)))` with `x = mean/sd^2`, `a = 0.08`, `b = 0.10`, giving 68.17 percent at the first row and 67.43 at the second.

Under the **two-phase** reading the same first-row parameters give 59.1 percent, and reproducing 68.3 that way needs a ratio of **0.275**.

So the row is fully reproducible, at a 60-day ratio of **0.133** on the single-barrier reading that its own arithmetic implies, or 0.275 on the two-phase reading. Version 1.2 quoted 0.167, which was the truncated fit and is withdrawn.

**Why it is still withdrawn.** Two reasons, neither of which is incoherence.

1. The parameters it requires, a ratio of 0.133 on the single-barrier reading or 0.275 on the two-phase reading, are not the book the programme elsewhere describes. `02-COSTS.md` attributes a ratio of 0.412 to the six-cell book. A row that needs 0.17 to reproduce cannot also be the 0.412 book, and the record never says which book the row belongs to or what its ratio was. The row is therefore unverifiable rather than false.
2. Version 1.2 reported a 27-trading-day gap on the median. With the correct untruncated run and a finer search the gap closes to one day, so there is no residual to explain.

**Status of `01-OBJECTIVES.md` section 3.** Withdrawn pending rebuild, for the reason that its parameters are unstated and its book is unidentified, not for the reason given in version 1.0. The section should be rebuilt with its ratio, its dispersion and its book named.

## F7. Critical. The "no ratio up to 10 reaches 70 percent pass" claim is arithmetically impossible.

`00-README.md`: "the direct test of what ratio would be needed did not reach a 70 percent pass rate at any ratio up to 10, because the fixed 8 percent and 5 percent targets mean the requirement is not a pure ratio."

**The table that stood here in version 1.2 is withdrawn in full.** It printed a pass rate of 70.5 percent at a 60-day ratio of 2.0. Run correctly, with a 4.6 percent dispersion, a shared 60-day clock and a fresh phase two, the answer at ratio 2.0 is 23.5 percent pass. The table was produced by the simulator with the units bug disclosed in section 8.2, and it overstated the pass rate at every ratio. It is not replaced with a new table, because a pass rate at a given ratio is only interpretable alongside the dispersion, the clock treatment and the phase-two reading, and two of my own attempts at the same question have now disagreed by a factor of three.

What survives is the single conclusion the table was there to support, and it needs no simulation: **at a ratio of 10 the pass rate is 100 percent under any convention.** A ratio of 10 means a mean 60-day return of 46 percent against a 13 percent target, and no book with that drift fails to reach the target before the clock expires. So the claim that no ratio up to 10 reaches a 70 percent pass rate is false as written, whatever the dispersion, the clock treatment or the phase-two reading.

A ratio of 10 means a mean 60-day return of 46 percent against a 13 percent target. No book with that drift fails to pass. The claim cannot describe a sweep over the ratio; it must describe something else, most likely a sweep that varied the number of trades while holding the edge fixed, which is a different experiment.

Direction: the sentence is false as written and must be withdrawn. It is currently doing load-bearing work as a defence of the central negative conclusion. The conclusion survives on other grounds, chiefly F2; this sentence does not.

---

# 3. Statistics

## F8. Critical. Twenty-eight combinations of eight pairs are at most six independent bets, and the record's own numbers imply fewer.

`03-TESTED.md`: "The measured participation ratio of 21.8 effective pairs out of 28 says the diversification channel is not exhausted in principle." And: "At a fixed edge per trade the ratio scales with the square root of the trade count, so that means about 14 times the trades, from 55 per 60 days to roughly 780."

Factor algebra. The eight quoted pairs use seven currencies: AUD, CAD, CHF, EUR, GBP, JPY, USD. Seven currencies span six independent degrees of freedom, not twenty-one bilateral rates. Each of the 28 spreads is a difference of two of the eight pair vectors, so the 28 sit in a space of rank at most 6.

```
independent bilateral rates among 7 currencies = C(7,2) = 21
spanning-tree degrees of freedom                = 7 - 1 = 6
28 pair-of-pairs spreads are differences of 8 vectors -> rank <= 7
those 8 vectors live in a 6-dimensional factor space   -> rank <= 6
HARD CEILING ON INDEPENDENT BETS = 6, not 28
```

The claimed participation ratio of 21.8 out of 28 implies an average pairwise correlation of 1.05 percent, since `21.8 = 28/(1 + 27 x 0.0105)`. A six-factor structure cannot produce that; equal loadings on six factors give a participation ratio of about 6.

**A caution on the empirical derivation, which version 1.0 overstated.** I originally solved for the average trade correlation from the four-pair and 28-pair rows and got 0.25, implying 3.76 effective independent trades per 60 days. That used a single per-trade standard deviation, 1.412R, for both rows. The two rows are not on the same basis:

- 4-pair: 6.6 trades per 60 days, mean 0.2438R, ratio 0.620, so block sd `1.609/0.620 = 2.595R`. Independence at sd 1.412R would give `1.412 x sqrt(6.6) = 3.63R`, so this row is *below* independence.
- 28-pair: 55 trades per 60 days, mean 0.1697R, ratio 0.506, so block sd `9.334/0.506 = 18.446R`. Independence would give `1.412 x sqrt(55) = 10.47R`, so this row is *above* independence.

Two rows pointing in opposite directions means one of the per-trade dispersions or one of the ratios is on a different basis. So the empirical 0.25 and 3.76 are **suggestive, not established**. What is established is the algebra: the ceiling is 6, and a 21.8 participation ratio is impossible.

Consequence, which does not depend on the disputed derivation: the square-root scaling claim is contradicted by the record's own two rows. Trades multiplied by 8.33 while block dispersion multiplied by 7.11, where independence would give 2.89. Whatever the true correlation, the "14 times the trades, from 55 to 780" route is closed. The wider-universe remedy in `03` section "What would change the answer" is not available, which is the opposite of what that section says.

## F8b. The index cross: factor algebra, not the two-row solve, and it points the same way.

The coordinator asked for the same derivation on the index pairs. It cannot be done the way the FX one was, and the reason should be stated rather than glossed: the FX solve needed two published rows, the four-pair and 28-pair block mean and dispersion. There is no equivalent pair of published rows for an index cross anywhere in the four documents, so there is nothing to solve against. The honest statement is factor algebra.

The five valid pairs are NSXUSD/SPXUSD, ES/NQ, SPXUSD/JPXJPY, UKXGBP/JPXJPY and NSXUSD/JPXJPY. They use six instruments: NSX, SPX, ES, NQ, JPX, UKX. Those span three equity markets plus one style factor, US, Japan, UK, and growth-versus-broad.

```
ceiling on independent bets = 3 (three markets plus one style factor)
```

And the five pairs are more redundant than the ceiling alone suggests:

- NSXUSD/SPXUSD and ES/NQ are the same bet twice, US growth against US broad, once in CFDs and once in futures.
- SPXUSD/JPXJPY, UKXGBP/JPXJPY and NSXUSD/JPXJPY are three versions of one bet, local equity against Japan.

So the effective independent count is about 2. That is a stronger conclusion than the FX one and it points the same way. The honest-fill index numbers now supersede any need for a solve: ES/NQ at 0.114 over the decade and 0.380 over the recent window, S&P against Nasdaq at 0.166 and 0.264, and the two Russell pairs at nothing.

## F9. High. Multiple testing: the best published result is not distinguishable from the maximum of the null.

`00-README.md`: "34 families across 1,193 ledger rows." The selection was made over those rows and the best result is quoted without reference to how large a maximum would be under no edge at all.

Expected maximum of N standard normal draws, `sqrt(2 ln N) - (ln ln N + ln 4pi)/(2 sqrt(2 ln N))`:

| trials | E[max], sd units | annualised over 10 years | annualised over 15.8 years |
|---|---|---|---|
| 34 | 1.94 | 0.614 | 0.489 |
| 1,193 | 3.17 | 1.002 | 0.797 |

The best *published* result annualises to `0.506 x sqrt(6.08) = 1.248`, barely above the maximum of 1,193 null trials. On the honest fill the best family's ratio is 0.265, which annualises to 0.653, **below** the 0.797 noise maximum over the full span. So on an honest fill there is no result in the programme that is distinguishable from the best of 1,193 coin-flips.

Block-level t statistics, `ratio x sqrt(blocks)`:

| family | decade t | recent t |
|---|---|---|
| NSXUSD New York range | 3.44 | 3.44 |
| Relative value, 4-pair (optimistic fill) | 4.80 | - |
| Relative value, 28-pair (optimistic fill) | 3.92 | - |
| Relative value, 28-pair (honest fill) | **2.05** | **0.46** |
| Options expiry week | 1.70 | - |
| XAUUSD New York range | 1.65 | 1.32 |
| XAUUSD Asian range | 1.53 | 1.10 |
| XAUUSD prior-session B1 | 1.02 | 0.93 |
| FX London range A1 | 1.00 | 0.87 |
| FX Asian range A2 | 0.97 | 0.72 |
| Month-end | 0.80 | - |

Against the 3.17 threshold, only NSXUSD clears it on both anchors once the honest fill is applied. Six of the seven "edge real, fat-tailed" families sit between 0.7 and 1.7, indistinguishable from noise. The record's fat-tail diagnosis for those was most likely detecting selection rather than shape.

## F10. Medium. The 60-day blocks are mildly dependent, and the ratio's sampling error is larger than the record implies.

Trades are held up to ten days, so a trade straddling a block boundary lands entirely in one block and creates dependence between neighbours.

Simulated lag-1 autocorrelation of 60-day block sums, entry daily, iid per-trade R:

| holding period | lag-1 autocorrelation |
|---|---|
| 1 day | +0.010 |
| 5 days | +0.029 |
| 10 days | +0.050 |
| 20 days | +0.084 |

Reproduction: 200 streams x 4,000 trading days, 43-trading-day blocks, seed 404. Small but real, and it grows with holding period, so the ten-day relative value trades carry the most.

The larger point is noise. With 97 non-overlapping blocks the ratio's standard error is `sqrt((1 + 0.506^2/2)/97) = 0.108`. With the record's 60 blocks it would be 0.15.

Two consequences:

- `03` states the four selected pairs "sit at the top of the cross's distribution at 0.562" and that adding pairs "lowered the ratio from 0.562 on the four to 0.506 on all 28". That is a 0.37-sigma difference and is evidence of nothing.
- The gap from 0.265 to 2.0 is about 16 standard errors, so the negative conclusion is safe from sampling error even though the precision claimed around it is not.

## F11. Medium. Thirty-seven of ninety-seven available blocks were discarded.

The ratio is defined in `03` on "a fixed calendar grid anchored 1 January 2016 (60 blocks) and 1 January 2021 (30 blocks)". The trade history spans 5,772 calendar days, which is 97 non-overlapping 60-day blocks. Anchoring at 2016 discards roughly 37 blocks, 38 percent of the sample. `02-COSTS.md` carries era multiples back to 2005-2010, so pre-2016 data exists and was used to generate trades. Using it for trades but not for the ratio is a choice that shrinks the sample by a third without saying so.

## F12. Medium. In-sample selection is not accounted for.

The four-pair subset was the top four of 28 by in-sample ratio, and its 0.620 is quoted as a property of a strategy. With 28 candidates the selection inflates the chosen ratio by roughly the expected maximum, about `2.58/sqrt(15.8) = 0.65` annualised, which is the same order as the ratio itself.

## F13. Medium. Overlapping trades inflate the apparent trade count.

`03` counts 5,393 trades and 55 per 60 days as the measure of evidence. With a ten-day maximum hold and entries whenever a spread reaches two sigma, consecutive trades in the same pair overlap. The independent count is the number of non-overlapping holding periods, not the number of entries: on a ten-day hold and a 60-day block the ceiling is six per pair, so 28 pairs give at most 168 independent positions per block against 55 entries counted.

## F14. Not tested in the record, and not testable from what I hold: look-ahead and entry timing.

`data/rv_cross_lookahead.csv` exists and is described as "the close-entry against next-open-entry check, per pair", so the programme did test entry timing for the relative value cross. It was not supplied, so this audit cannot confirm the result. `03` states the construction as "entry at two sigma at the next open", which is correct, and no other family's entry timing is documented in the four documents. **OPEN.**

## F15. Not addressed in the record: survivorship and regime dependence.

The 28 combinations are drawn from the eight most liquid pairs, chosen in 2026 for liquidity that existed throughout. No pair that was delisted, pegged or redenominated is in the universe. That is a mild survivorship effect and it is not acknowledged. Regime dependence is untested: the two anchors are a start-date sensitivity, not a regime test, and nothing splits the sample by volatility regime, rate cycle or crisis period. The fat-tailed families are exactly the ones whose edge would concentrate in stress.

---

# 4. The cost model

Full validation, with every figure marked measured, modelled or assumption, is in `06-COST-VALIDATION.md`.

## F16. High. Slippage is charged nowhere, and on the slippage test five families change cause of death.

`02-COSTS.md`: "Slippage is not charged anywhere. No figure in this programme includes slippage, latency, rejection or partial fills. Every net number is therefore an upper bound."

Correct as a disclosure, and the consequence is larger than "an upper bound" suggests. Because cost in R is the all-in cost divided by the risk distance, one extra basis point costs `cost_R / all_in_bp` in R, so each family has a finite headroom and several have less than a basis point of it.

| family | net R | cost R | edge/cost | headroom, bp of extra cost |
|---|---|---|---|---|
| FX London range A1 | 0.0237 | 0.0431 | 0.55 | 0.37 |
| FX Asian range A2 | 0.0172 | 0.0307 | 0.56 | 0.39 |
| Month-end | 0.0158 | 0.0230 | 0.69 | 1.37 |
| Options expiry week | 0.0213 | 0.0220 | 0.97 | 1.94 |
| XAUUSD New York range A3 | 0.0334 | 0.0271 | 1.23 | 0.99 |
| XAUUSD Asian range A2 | 0.0795 | 0.0266 | 2.99 | 2.41 |
| XAUUSD prior-session B1 | 0.0384 | 0.0110 | 3.49 | 2.81 |
| NSXUSD New York range A3 | 0.2140 | 0.0520 | 4.12 | 4.53 |
| Relative value, 28-pair | 0.1697 | 0.0250 | 6.79 | 8.82 |
| Relative value, 4-pair | 0.2438 | 0.0213 | 11.45 | 14.88 |

Reproduction: `headroom_bp = net_R x all_in_bp / cost_R`, all-in from `02-COSTS.md` sections 3 and 5.

Charging a per-family slippage assumption (stop entries with trailing stops 1.0 bp round turn on FX and index CFDs, 2.5 bp on gold; next-open market entries 1.5 bp; two-leg spreads 2.0 bp), extra cost in R is `slippage_bp x cost_R / all_in_bp`:

| family | slippage bp | extra R | net before | net after | edge/cost before | after |
|---|---|---|---|---|---|---|
| FX London range A1 | 1.0 | 0.0637 | +0.0237 | **-0.0400** | 0.55 | -0.93 |
| FX Asian range A2 | 1.0 | 0.0439 | +0.0172 | **-0.0267** | 0.56 | -0.87 |
| XAUUSD Asian range A2 | 2.5 | 0.0826 | +0.0795 | **-0.0031** | 2.99 | -0.12 |
| XAUUSD New York range A3 | 2.5 | 0.0842 | +0.0334 | **-0.0508** | 1.23 | -1.87 |
| Month-end | 1.5 | 0.0173 | +0.0158 | **-0.0014** | 0.69 | -0.06 |
| XAUUSD prior-session B1 | 2.5 | 0.0342 | +0.0384 | +0.0042 | 3.49 | 0.39 |
| Options expiry week | 1.5 | 0.0165 | +0.0213 | +0.0048 | 0.97 | 0.22 |
| NSXUSD New York range A3 | 1.0 | 0.0473 | +0.2140 | +0.1667 | 4.12 | 3.21 |
| Relative value, 4-pair | 2.0 | 0.0328 | +0.2438 | +0.2110 | 11.45 | 9.91 |
| Relative value, 28-pair | 2.0 | 0.0385 | +0.1697 | +0.1312 | 6.79 | 5.25 |

Five of the ten families carrying full numbers go negative on slippage alone, before the stop-fill correction of F1 is applied on top.

## F17. Medium. The gold charge was converted at a stale price.

`02-COSTS.md`: "the firm's stated charge of $0.2883 an ounce | 1.44 to 1.60 basis points | 2.0 to 2.9 times the measured spread ... the largest unresolved cost question in the programme."

The conversion is wrong. A range of 1.44 to 1.60 bp from $0.2883 an ounce implies gold at $1,802 to $2,002: `0.2883/0.000144 = $2,002`, `0.2883/0.000160 = $1,802`. The original comparison used gold at roughly $1,800 to $2,000, not at the levels the trades were simulated at.

Corrected, as a function of price:

| gold $/oz | $0.2883 in bp |
|---|---|
| 1,200 (2010 average) | 2.40 |
| 1,500 | 1.92 |
| 2,150 (2021-2025 average) | 1.34 |
| 3,725 (today) | 0.77 |

**This contradicts the coordinator's reading of 13 December**, which was that the discrepancy "may not exist" because $0.2883 at today's price is 0.77 bp. That is right about today and wrong about the sample. A fixed dollar-per-ounce charge falls in basis points as gold rises, so the correct treatment is not an era multiple at all: it is to recompute `0.2883/price` at each date. Done that way the charge is 1.34 bp over 2021-2025 against the 0.805 bp applied, so gold costs are understated by about 0.5 bp in the recent window and roughly matched in 2010 at 2.40 against 2.10.

Direction: gold cells get worse. On a 48 bp risk distance, 0.5 bp is 0.010R against net edges of 0.033 to 0.080R. Combined with slippage, both gold range cells die.

## F18. Medium. Commission is not a flat 0.502 basis points.

A lot is 100,000 units of the base currency, so a fixed five dollars is a different number of basis points on each pair:

| pair | notional | $5 in bp | $7 in bp |
|---|---|---|---|
| GBPUSD, GBPJPY | $127,000 | 0.394 | 0.551 |
| EURUSD, EURJPY | $110,000 | 0.455 | 0.636 |
| USDJPY, USDCAD, USDCHF | $100,000 | 0.500 | 0.700 |
| AUDUSD | $66,000 | 0.758 | 1.061 |

The flat 0.502 overstates the GBP pairs by 28 percent and understates AUDUSD by 34 percent. On a two-leg spread the bias is between 0.217 bp and 0.511 bp in the wrong direction. The $5 figure is retained as the primary assumption, as instructed; this changes how it is applied, not the figure.

## F19. Medium. The cost column and the risk-distance column are on different bases.

`03-TESTED.md` presents "median risk" in basis points beside a cost in R. Those do not reconcile by division, because cost in R averages one over each trade's risk distance, so it is governed by the harmonic mean rather than the median:

| family | cost_R x median risk bp | all-in charged, bp |
|---|---|---|
| FX London range A1 | 0.0431 x 24 = 1.03 | 0.677 |
| NSXUSD New York range | 0.0520 x 37 = 1.92 | 1.100 |
| XAUUSD Asian range | 0.0266 x 48 = 1.28 | 0.805 |

Not an error in the cost, but a documentation error with a real consequence: A1's effective cost-bearing risk distance is about 16 bp, not the 24 bp shown, which is why its slippage headroom is 0.37 bp rather than the 0.63 bp the median implies.

## F20. Low. Index and energy commission is zero, and this requires no correction to the Nasdaq cell.

The coordinator reported that commission is $5 a lot on FX and metals and zero on indices, and that the Nasdaq cell should therefore be recomputed on spread only. **That correction is not needed.** `02-COSTS.md` already describes the 1.1 bp as "declared, and deliberately conservative" against a 0.38 live reading, that is, a spread estimate rather than spread plus commission. The 1.1 bp stands.

The real problem with that cell is F19: its recorded cost of 0.0520R at a 37 bp median risk distance implies an all-in of 1.92 bp, not 1.1. If 1.1 is right the net is 0.236R rather than 0.2140R, so the published figure is conservative.

## F21. Low. The era multiple is a defensible direction applied with the wrong instrument.

`02-COSTS.md` is candid: "The era multiple is a modelling choice, not a measurement." The direction is right: `0.0923 x 3.0 = 0.277 bp` on EURUSD is about $3.05 per 100k lot for 2005-2010, and `0.1535 x 3.0 = 0.461 bp` on GBPUSD is about $5.85, both plausible for the era. The problem is that one multiplier is applied to every pair and every era, when spreads are instrument-specific, and for gold the multiplier is the wrong functional form entirely (F17).

---

# 5. Family by family: two separate errors, shown separately

`03-TESTED.md` classifies 34 families. The stop-fill defect (F1) and the slippage omission (F16) are distinct errors with different scopes, and a reader needs to see which family died of which.

**Scope of the stop-fill defect.** It applies to daily-bar backtests. The intraday range families were not backtested on daily bars, so it does not apply to them; they are corrected by slippage alone. That is why the two columns differ by family rather than moving together.

**Scope of the measured stop-fill correction.** It has been measured on the relative value cross only. For the other daily-bar families it is unmeasured, and F1 says it must be measured family by family because its size scales with how far the stop sits from a daily move. It is therefore marked unmeasured rather than estimated.

| family | bars | published net R | stop-fill correction | slippage correction | new cause of death |
|---|---|---|---|---|---|
| FX London range A1 | minute data | +0.0237 | not applicable | **-0.0400** | edge smaller than cost; also **cannot be quoted** without a re-run, the fill error is 15 to 20 percent of its net |
| FX Asian range A2 | minute data | +0.0172 | not applicable | **-0.0267** | edge smaller than cost; also cannot be quoted without a re-run, error 10 to 15 percent of net |
| XAUUSD Asian range A2 | minute data | +0.0795 | not applicable | **-0.0031** after slippage, worse after the gold charge | edge smaller than cost |
| XAUUSD New York range A3 | minute data | +0.0334 | not applicable | **-0.0508** | edge smaller than cost |
| Month-end | daily | +0.0150 after excluding one bad print | does not apply, high and low tested | **-0.0022** on +0.0150 | edge smaller than cost on slippage; the family itself stands, the bad print is F1b |
| XAUUSD prior-session B1 | minute data | +0.0384 | not applicable | +0.0042, 0.31 bp left | edge real, inside the error bar |
| Options expiry week | daily | +0.0215 measured | does not apply, high and low tested | +0.0050, inside the error bar | **stands**: ratio 0.221 decade, 0.371 recent, but a **partial replication**: 8 of 14 instruments positive, more than half the mean from NSXUSD and JPXJPY |
| NSXUSD New York range A3 | minute data | +0.2140 | not applicable | +0.1667, 3.53 bp left | **the leading candidate**: survives slippage, quotable (fill error under 5 percent of net), the only cell clearing the multiple-testing threshold on both anchors |
| Relative value, 4-pair | daily | +0.2438 | same defect, voided with the family | moot | **VOID** |
| Relative value, 28-pair | daily | +0.1697 | **measured on minute data: -0.0036** | moot | **VOID on execution alone**, before any financing or slippage |
| Index relative value, NSXUSD/SPXUSD | daily | +0.2140 | **measured on minute data: -0.0768** | moot | **VOID** |
| Index relative value, ES/NQ | daily | not published | +0.1238, ratio 0.114 decade | not applied | VOID, no minute archive; the measured index pair sets the direction |
| Index relative value, ES/RTY and NQ/RTY | daily | not published | +0.0028 and -0.0947 | not applied | VOID |

Working for the relative value cross, now measured rather than estimated:

```
published net                            +0.1697R
honest fill, minute data, entry day in   -0.0036R
                                          -------
                                          -0.0036R   VOID
```

The family does not need a financing assumption, a slippage assumption or a carry test to kill it. The fill does it.

The families that survive both corrections are NSXUSD New York range, options expiry week and month-end. Those are not the three the record ranks highest: the record ranks the 28-pair cross first, and both relative value families are void.

For the rejected families in categories D, E and F of `03`, this audit found nothing to overturn. Their deaths are on cost-to-risk-distance grounds the measured spreads support, and both corrections only make them worse.

---

# 6. How to read any pass rate in this document

Every pass rate below carries its risk level, its window and its source. A pass rate without all three is not interpretable, because the window alone moves it by more than most effects discussed here.

| figure | risk | window | source |
|---|---|---|---|
| 29.9 percent pass, 41.2 percent breach | 0.75 percent | full span, 97 blocks | real stream |
| 29.9 percent pass, 56.7 percent breach | 1.00 percent | full span, 97 blocks | real stream |
| 35.0 percent pass, 57.7 percent breach | 1.25 percent | full span, 97 blocks | real stream, best pass found |
| 41.2 percent ceiling | 0.75 percent | full span | model-free bound, F2 |
| 44.3 percent ceiling | 0.75 percent | decade | model-free bound, F2 |
| 51.5 percent ceiling | 1.00 percent | full span | model-free bound, F2 |
| 57.4 percent ceiling | 1.00 percent | decade | model-free bound, F2 |
| 58.8 percent ceiling | 1.25 percent | full span | model-free bound, F2 |
| 62.3 percent ceiling | 1.25 percent | decade | model-free bound, F2 |
| 68.3 percent pass, 31.7 percent breach, median 128 td | 0.25 percent | no clock, book unidentified | `01-OBJECTIVES.md` s3, withdrawn pending rebuild |
| 68.9 percent pass | 1.00 percent | not stated | my own v1.0 sweep, **withdrawn as impossible** |

The decade window is materially easier than the full span at the same risk: 57.4 against 51.5 percent on the bound at 1 percent risk, and 44.3 against 41.2 at 0.75 percent. Any comparison of a decade figure against a full-span figure is comparing two different experiments.

Two further conventions that must be stated with any pass rate: whether phase 2 carries the balance or opens fresh (F3), and whether the stop was filled honestly (F1). Both move the answer by more than the sampling error on the ratio.

---

# 7. Reconciliation: my own sweep, the bound, and why the sweep was wrong

Version 1.0 reported a barrier simulation giving 67.8 percent pass and 23.5 percent breach at 0.75 percent risk, and 68.9 percent pass at 1.00 percent. The real stream gives 29.9 and 29.9. The model-free bound says the true figure cannot exceed 41.2 and 51.5. This section records how my number was built, why it was wrong, and what replaced it.

## 7.1 Where the two inputs came from, and whether they were on the same basis

They were not, and one of them had no interpretation at all.

- **Mean 9.333R** = 55 trades per 60 days x 0.1697R published net edge. A direct restatement of two published numbers, on the per-trade basis.
- **Dispersion 18.446R** = 9.333 / 0.506, that is, the published mean divided by the published ratio.

So the dispersion was back-solved from the ratio. That alone meant my sweep could never have been an independent check on the ratio, and version 1.0's section 7 said so. But the deeper problem is worse than circularity, and the simulator workstream identified it: 18.446R is the per-trade standard deviation 1.4121 times the square root of **170.6**. The book produces **55** trades per 60 days, not 170.6. The empirical 60-day block dispersion is **24.15** over the full span and **25.19** over the decade.

So my model paired a correct mean with a dispersion that was neither the independent-trade figure, 10.47, nor the empirical one, 24.15. It was an artefact of dividing by a ratio and then reinterpreting the result as if it were a physical dispersion. Nothing in the model could reveal that, because the number was internally consistent with the ratio by construction.

## 7.2 Why the error was invisible from inside the model

A barrier simulation cannot tell you that its own dispersion parameter is wrong. It takes the mean and dispersion as given and returns a pass rate. Because I had built the dispersion from the ratio, the sweep returned a pass rate consistent with the ratio, which is exactly what I was testing. The check had no independent footing at any point.

What would have caught it, and now does: the model-free bound in F2. Counting the share of blocks that ever reach the required R in the ledger requires no dispersion estimate, no distributional assumption and no simulator. It is the right first check for any pass-rate claim, and it should have been run before the simulation rather than after it.

## 7.3 What the verified engine says on my own parameters

Run through the verified engine, an iid normal stream with a 9.333R mean and an 18.446R dispersion gives **39.2 percent** pass at 1 percent risk, not 68.9. So even holding my own wrong parameters fixed, my simulator was overstating the pass rate by a factor of 1.76. The remaining gap was the missing mechanics: the phase transition, the daily loss limit and the window.

Matching the real skew and kurtosis with a Fleishman transform moves the answer by about one percentage point. **Shape is not the explanation.** The window and the mechanics are.

## 7.4 The corrected position

| source | 1.00 percent risk | 0.75 percent risk | status |
|---|---|---|---|
| my v1.0 sweep | 68.9 percent | 67.8 percent | **withdrawn, exceeds the bound** |
| verified engine on my v1.0 parameters | 39.2 percent | - | diagnostic only, parameters wrong |
| model-free bound, full span | 51.5 percent | 41.2 percent | **the ceiling** |
| model-free bound, decade | 57.4 percent | 44.3 percent | **the ceiling** |
| real stream, full span | 29.9 percent | 29.9 percent | **the number to use** |

The ordering is the useful result: the bound sits above the real stream and below my sweep, so the bound is what shows the sweep was impossible. The gap between the bound and the real stream, 51.5 against 29.9 at 1 percent risk, is the cost of the floor, the daily limit and the two-phase structure, and it is a quantity the programme never separated out.

## 7.5 The lesson recorded for the process

The same failure mode produced two of the errors corrected in this version: a number was taken from one context and used in another without checking that the two contexts shared a basis. The 0.412 ratio came from the six-cell book and was applied to the four-cell row (F6). The 18.446R dispersion came from dividing by a ratio and was used as a physical dispersion (7.1). Both were caught by comparing against a source that did not depend on the same assumption, which is the only kind of check that works.

---

# 8. Withdrawn claims register

## 8.1 Claims in the audited record

| claim | source | status |
|---|---|---|
| every published net edge and ratio, computed with the stop filled at exactly -1R | `03-TESTED.md` throughout | **withdrawn**; the honest fill gives the relative value cross +0.0455R and a ratio of 0.265 decade and 0.084 full span (F1) |
| "the direct test of what ratio would be needed did not reach a 70 percent pass rate at any ratio up to 10" | `00-README.md` | **withdrawn**, false as written (F7) |
| "There is no risk setting in between ... the two bars sit on opposite ends of the same dial" | `01-OBJECTIVES.md` s3 | **withdrawn**; true only of a ratio near 0.5 (F5) |
| the four-cell and six-cell figures in `01-OBJECTIVES.md` s3 | `01-OBJECTIVES.md` s3 | **withdrawn pending rebuild**: book unidentified, ratio unstated (F6) |
| "13.4 percent of the starting balance" | `01-OBJECTIVES.md` s2 | **corrected** to 13.0 percent (F3) |
| the firm's stated charge of $0.2883 an ounce, quoted as 1.44 to 1.60 basis points | `02-COSTS.md` s5 | **corrected**: a stale-price artefact; 0.77 bp today, 1.34 bp over 2021-2025 (F17) |
| "the ratio scales with the square root of the trade count ... about 14 times the trades" | `03-TESTED.md` | **withdrawn**, contradicted by the record's own two rows (F8) |
| "participation ratio of 21.8 effective pairs out of 28" | `03-TESTED.md` | **withdrawn**, exceeds the six-factor ceiling (F8) |
| "sits at the top of the cross's distribution at 0.562" as evidence | `03-TESTED.md` | **withdrawn**, a 0.37-sigma difference (F10) |
| the partial-target improvement, monotone in the fraction of the stretch | reported 13 December | **withdrawn**; every partial target is negative under an honest fill (F1) |
| "the audit's cost estimate was the outlier, not the build" | `02-COSTS.md` s3 | **stands**, the measured spreads are the better evidence |

## 8.2 Claims in my own version 1.0, recorded because an audit that hides its own retractions is worth less than one that does not

| claim | status | correction |
|---|---|---|
| 68.9 percent pass at 1.00 percent risk, 67.8 at 0.75 percent | **withdrawn**, exceeds the model-free bound | the dispersion was 1.4121 x sqrt(170.6) when the book has 55 trades; the empirical block dispersion is 24.15; the real stream gives 29.9 (section 7) |
| "the anchor row is internally inconsistent and no single mean and dispersion produces all three numbers" | **withdrawn**, the test was invalid | I imposed a 60-day ratio of 0.412 on a row that states no ratio, and that figure belongs to the six-cell book. A free two-parameter fit reproduces the row at a ratio near 0.17 (F6) |
| the anchor row's ratio is 0.412 | **withdrawn**, attribution error | `01-OBJECTIVES.md` s3 states no ratio for that row (F6) |
| "the breach figure is the prime suspect and the row cannot be reproduced" | **revised** | the row is reproducible at a ratio near 0.17 with a median 27 trading days short; it is unverifiable rather than false (F6) |
| "the reported ratio of 0.506 carries a one-sigma band of 0.40 to 0.61 on 60 blocks" | **revised** | with 97 blocks the band is 0.40 to 0.61 and the standard error is 0.108, not 0.15 (F10) |
| **every barrier table in versions 1.0 to 1.2**, in F5, F6 and F7 | **withdrawn**, a units bug | the scripts applied a per-calendar-day drift over a per-trading-day horizon, so the realised ratio was 0.845 of the intended ratio and the realised mean 0.714 of the intended mean. No table built on that simulator is quoted in this version (section 8.4) |
| the anchor row reproduces at a ratio near 0.17 | **revised** | the truncated fit gave 0.167; untruncated it is 0.133 on the single-barrier reading, or 0.275 on the two-phase reading (F6) |
| 70.5 percent pass at a 60-day ratio of 2.0 | **withdrawn**, 23.5 percent is correct | F5 and F7 (F5, F7) |

## 8.3 The pattern across all five retractions

Five claims were withdrawn on 13 December, two by the coordinating agent and three by me. They are recorded here as a class of error rather than four separate entries, because the pattern is the useful part.

| retracted claim | who made it | the comparison that failed |
|---|---|---|
| the gold $0.2883 charge is "2 to 2.9 times the measured spread", so the discrepancy dissolves | coordinating agent | a dollar-per-ounce charge converted at today's gold price, compared against a measurement taken across a sample spanning $1,200 to $3,725 gold |
| the Nasdaq cell must be recomputed on spread only now that index commission is zero | coordinating agent | a spread estimate compared against a spread-plus-commission estimate from a different source |
| the anchor row is internally inconsistent | me | a row from one book compared against a ratio belonging to a different book |
| 68.9 percent pass at 1 percent risk | me | a dispersion derived from a published ratio, compared against a per-trade dispersion measured on 55 trades per block rather than the 170.6 the arithmetic implied |
| 70.5 percent pass at a 60-day ratio of 2.0 | me | a per-calendar-day drift applied over a per-trading-day horizon, so the effective ratio was 0.845 of the stated one |

Every one is the same failure: a number taken from one context and compared against a figure from a different book, a different price level, a different granularity or a different basis, with no check that the two shared one. None was an arithmetic slip; all five were basis errors.

The check that catches this class is not more careful arithmetic. It is comparing against a source that does not depend on the same assumption, which is what the model-free bound in F2 does for pass rates and what the measured spreads do for costs. That is the methodological lesson of this audit and it belongs in the research roadmap, not only in the findings.

---

# 9. Open items and the data needed

| item | finding | what would settle it | who has it |
|---|---|---|---|
| Stop-fill correction for every other daily-bar family | F1 | the same three-convention comparison run per family | simulator workstream |
| Stop checked on the entry bar | F1 | re-run with an entry-bar stop check | simulator workstream |
| Carry-as-edge risk | F22 below | `data/rv_cross.csv` plus a policy-rate series for the seven currencies | not supplied |
| Swap rates, converting financing from modelled to measured | `06-COST-VALIDATION.md` s6 | the eight pairs, both directions, units visible | user has a demo account |
| True participation ratio and average trade correlation | F8 | `data/rv_cross_corr.csv`, eigenvalues of the correlation matrix | not supplied |
| Look-ahead and entry timing | F14 | `data/rv_cross_lookahead.csv` | not supplied |
| Rebuild of `01-OBJECTIVES.md` s3 | F6 | re-run with the book, ratio and dispersion named | workstream two |
| Index solve by the two-row method | F8b | superseded; factor algebra plus the honest-fill numbers are sufficient | - |

## F22. High, and OPEN. The edge may be carry exposure rather than mean reversion.

Financing is a spread between two legs, so the expected directional carry nets. But rate differentials are persistent, so the carry is not a symmetric cost: it is a persistent drift on the spread. If the spread a mean-reversion signal buys has a drift set by the rate differential, a two-sigma stretch will more often occur in the direction that loses to carry, and part of what the strategy harvests may be the carry pulling the spread back. That would make the edge a carry exposure in disguise, with a risk profile the programme never tested and concentrated in a rate regime it never sampled.

The test, pre-registered so it cannot be chosen after the fact:

1. For each trade compute the signed rate differential at entry, `d = (r_base - r_quote)_A - (r_base - r_quote)_B`, multiplied by trade direction so that positive means long the higher-yielding side.
2. Report the correlation between `d` and net R. A materially positive correlation is the carry hypothesis.
3. Split into with-carry and against-carry buckets and report mean net R in each. If the against-carry bucket is flat or negative while the with-carry bucket carries the whole edge, the edge is carry.
4. Recompute the 60-day ratio on the against-carry bucket alone. That is the number that would matter.

I cannot run this. It needs trade-level data and a policy-rate series, neither of which was supplied. It is recorded as an untested risk, not a dismissed one. Until it runs, the relative value cross should be described as a mean-reversion candidate with an unquantified carry exposure, and on the honest fill of F1 it is not a viable strategy in any case.

---

# 10. What this audit does not change

Worth stating explicitly, so the audit is not read as finding only what it went looking for.

- **The central conclusion stands, and is now better supported than before.** Nothing in the programme clears 70 percent pass with breach under 10 percent in 60 days. On an honest fill the best book's ratio is 0.265 over the decade and 0.084 over the full span, and at 1 percent risk no more than 51.5 percent of blocks ever reach the required 13R. The bar is near 2.0.
- **The relative value cross was the best family in the programme and is void.** Measured on minute data it nets -0.0036R, and the index cross -0.0768R. The fill convention, not the edge, was doing the work: three successive execution models gave +0.1697, +0.0455 and -0.0036.
- **NSXUSD New York range is now the leading candidate.** The only cell clearing the multiple-testing threshold on both anchors, it survives slippage with 3.53 bp of headroom, the daily-bar defect does not apply to it, and its one-minute fill error is under 5 percent of its net so it is quotable. Its weakness is a 26-trade-per-60-day sample and a cost basis that implies 1.92 bp rather than 1.1. **Options expiry week and month-end also stand**, at +0.0215R and +0.0150R, though expiry week replicates on only eight of fourteen instruments.
- **The rejected families in categories D, E and F of `03` are correctly rejected.** Both corrections make them worse.
- **The measured FX spreads are the best evidence in the programme** and should be kept as the primary basis.
- **The $5 commission assumption is retained.** F18 changes how it is applied per pair, not the figure.
- **The account-rules corrections do not change a verdict.** The additive 13.0 percent is worth 1.6R, and the minimum-trading-days change removes an outcome the 3 percent configuration cannot produce.

The single sentence that best summarises this audit: the programme was right that nothing qualifies, wrong about why, and wrong by more than the conclusion was ever worth, because the two families it ranked highest were voided not by their edges but by filling stops at prices the market would not have given them, and by a cap that hid a data error as readily as it flattered a fill.

## 8.4 The units bug, disclosed in full

Every barrier simulation I ran in versions 1.0 to 1.2 contained the same error. The drift was converted to a per-calendar-day rate, `mean60 / 60`, while the horizon was counted in trading days, `days x 5/7`. Over the window the realised mean was therefore `mean60 x 5/7`, which is 0.714 of the intended value, and the realised dispersion was `sd60 x sqrt(5/7)`, which is 0.845 of the intended value. The realised ratio was consequently 0.845 of the ratio the table claimed to be testing.

That is why F7's table could print 70.5 percent pass at a ratio of 2.0 while a correct run gives 23.5 percent, and why F6's table could print three numbers that cannot come from one run. The tables are withdrawn rather than corrected, because a table whose effective parameter is 15 percent away from its stated parameter cannot be repaired by adjusting a coefficient.

The closed-form two-barrier probability, `(1-e^(-2xb))/(1-e^(-2x(a+b)))`, is unaffected and is what this version uses for F6. It was checked by hand against both rows.

This is the third retraction of my own work in this audit, and it is the same class as the other two: a quantity converted on one basis and applied on another. The audit's own error rate is now three in one day, which is worth recording honestly, and it is the strongest available argument for the rule in section 1 of `07-RESEARCH-ROADMAP.md`: a check built on the same assumption as the thing it checks cannot fail, and every one of these three was caught by a check from outside the model.
