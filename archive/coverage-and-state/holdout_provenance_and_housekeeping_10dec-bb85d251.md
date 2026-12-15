# Holdout provenance and the historical housekeeping plan

Items 4 and 5 of the brief in Telegram 87986350. **Read-only.** No backtest, no parameter optimisation, no
holdout data inspected, no trading. I read the decision record, the ledger and the files on disk; I did not
compute anything from market data. The 2016-2025 window stays **RESERVED** whatever this document finds.

Two headline answers before the detail.

**The window is not untouched.** It has been this programme's validation set from the start: 116 of the 764
ledger rows report a statistic computed on 2016-2025, and the promotion gate itself is defined on it. So
"reserved" can now only mean no further inspection from here. It cannot mean never seen.

**Three of the five unclosed families cannot reach power.** At the current bar a cell needs an edge ratio of
0.24 to 0.67 in Turtle, month-end and carry, against the 0.08 to 0.14 this programme has actually measured.
Running those three would add 24 cells and could only return not enough evidence. The other two, session
blocks and volatility scaling, can reach power.

---

# Part A: has anything already used 2016-2025

## A1. What "used" means here, in four separate senses

The question is not whether the window was looked at. It is what each look was used for. Four categories,
because they carry different consequences.

| # | sense | consequence |
|---|---|---|
| 1 | **measured on** the window (a statistic reported) | the window is no longer pristine for that instrument and construction |
| 2 | **used to reach a verdict** (a family kept or killed) | the selection of which families survive is window-informed |
| 3 | **used to set a specification** (a parameter, a weight, an instrument) | the object being tested is partly fitted to the window |
| 4 | **used to generate the next hypothesis** | a new cell is not blind even if it is fresh |

## A2. Sense 1 and 2: the window has been the validation set throughout

The gate every candidate is judged against is written on the window. From the standing queue
(`systems/backlog_prereg.md`, 9 December):

> Gates a candidate must clear to be reported. Held-out mean above +0.0678R after cost on 2016-2025, and at
> least 15 trades per 60 CALENDAR days.

That is sense 1 and sense 2 together: the number that decides whether a family is reported is a 2016-2025
number. Counted from the ledger, **116 of 764 rows report a 2016-2025 statistic** (84 mention the window by
date, 61 say "held out", 25 say "validation 2016"; the union is 116). Examples across the week: T557 (gate
cut robustness, validation 2016-2025), T558, T562, T564 (each "train 2005-2015 then validation 2016-2025"),
T559 (96 cells, same split), T605, T612, T614, T615, T649, and the whole challenge simulation chain.

The predecessor programme did the same before this week. Its handoff records walk-forward out-of-sample
testing on the window as standard practice: index ORB and the double-bottom and level families are all
"walk-forward OOS 2016-2025, purge 7d" (HANDOFF, rounds 30, 30b, 33), the EURGBP candidate was tested "OOS
2019-2026", the FOMC family on "62 events 2016-12..2024-12", and the index data itself is
"2514 daily bars 2016-12-05..2026-12-04".

So the honest statement is not that the window was protected and then used. It was never protected.

## A3. Sense 3: specification decisions that used window information

This is the load-bearing list, and it is short because most decisions were made properly.

| when | decision | what it used from the window | assessment |
|---|---|---|---|
| 9 Dec 06:32 (T625) | three-arm allocation, cable 1.0 / yen 0.5 / EURUSD 1.0 | *"EURUSD gets full weight because its own held-out edge, +0.0840R, is above cable's +0.0678R"* | **Informed by the window, not fitted to it.** The same message shows equal weight 1.0/1.0/1.0 would have produced 8.42R per 60 days against the chosen 6.17R, so the chosen weights were not the best on the held-out frontier. The holdout was read to justify a convention; it was not optimised. |
| 9 Dec 06:32 onward | the three-arm book as the reference structure | held-out edge and correlation of every arm | every later "does this add" question is asked against a baseline whose allocation was justified on held-out edges |
| this week, continuously | which families to keep running | the +0.0678R held-out bar and the held-out means of every candidate | sense 2, structural |
| this week | instrument set of the book (GBPUSD, GBPJPY, EURUSD, USDJPY) | chosen on 2005-2025 results, which contain the window | the instrument selection is window-informed |
| this week | cost model | FXCM 2023 spread data and live 2025-26 quotes | the cost inputs are measured inside the window |
| 9 Dec | 2023 data patch to the book | fills the book's 2023 gap | the traded book's own history now includes patched 2023 data |

One further instance is documented in the spec itself rather than in a message. `S-london-orb-jpy.md`, the
honesty note:

> The rule has no free parameters, so nothing was fitted, but the choice of instrument (JPY pairs) was made
> after seeing seven pairs, and that selection is part of the multiple-testing count.

## A4. What was done cleanly, and should not be tarred with the same brush

Fairness matters for a decision this size. Four decisions I checked came out clean on the record:

| decision | evidence that it did not use the window |
|---|---|
| blend weight and risk level (T553) | *"the cell was chosen on training and reported blind on validation"*: 25 cells evaluated on training 2005-2015 only, selection rule stated before the run |
| the prior_R gate cut 0.9074 | T557: *"0.9074 (fitted on 2005-2014)"*. The cut was fitted before the window starts. The gate was then closed for a different reason (the look-ahead defect and the point-in-time failure), not for provenance. |
| the 4.3 bar | its inputs are a count of tests and a stated level. The count includes cells scored on 2016-2025, so the window affects the count, but no window outcome enters the number. |
| the Friday rule and phi | resolved in T763: inclusion was chosen on a stated non-result ground, and phi is an a priori scenario value |

## A5. What the record cannot tell you

- **The predecessor has no dated decision log.** `HANDOFF` is a 109 KB summary of results, not a record of
  when each choice was made. Its decisions can be shown to be window-inclusive in their reporting; whether a
  particular parameter was chosen because of a 2016-2025 number cannot be established from it.
- **Nothing records what a person had read at the moment they formed a hypothesis.** Message timestamps date
  the decisions, not the reading. This is the sense-4 problem below.
- **I did not and cannot date the files.** 2,125 of the 2,127 cell-level results sit in files rewritten on
  9 December, so a file cannot be attributed to a run date (established in the cell inventory).

## A6. The sense-4 problem, which no amount of sweeping fixes

The 13 new hypotheses were generated on 10 December from a record that contains 2016-2025 outcomes on the
same instruments. A hypothesis that says "the literature and the record disagree about momentum" is not
blind to the window: the record's side of that disagreement is a window measurement. The same applies to any
family chosen because the record shows it was never tested, if the reason it looks promising comes from
having seen how neighbouring families behaved on the window.

This is a structural limit, not a criticism of how the hypotheses were written. It has one practical
consequence: **no verdict from this programme can be described as a clean out-of-sample test on an instrument
whose 2016-2025 outcomes have already been read.** For the FX majors that is essentially all of them.

## A7. What RESERVED can mean from here

| it can mean | it cannot mean |
|---|---|
| no further inspection of 2016-2025 outcomes from this moment | that the window was never inspected |
| new cells are computed on data that ends before 2016 | that a positive result is out-of-sample for the instrument |
| the design's own holdout claim is limited to constructions never computed on the window | a five percent guarantee inherited from that isolation |

The practical reading: the window is spent for FX majors and for the index families the predecessor tested.
It is genuinely unspent only where neither programme ever computed a result, and establishing that list is a
separate job from this one.

---

# Part B: the historical housekeeping plan

Nothing below has been run. Status is as the ledger stands today.

## B1. The seven items as registered

| item | ledger | registered specification | status today |
|---|---|---|---|
| Turtle | T001-T016 | S1: 20-day entry / 10-day exit / 2N stop / skip-after-winner, 8 instruments. S2: 55-day entry / 20-day exit / 2N stop, 8 instruments. No free parameters, all fixed by source. | 16 rows `preregistered`, never closed. Tranche 1 on 8 Dec ran 5 cells of each: S1 -0.228R, t -3.88; S2 +0.032R, t 0.29 |
| session blocks | T041-T052 | S5: published GMT 4-hour blocks, long USD 08-12 against EUR/CHF/DEM, short USD 12-16 against CHF/DEM/JPY and 16-20 against EUR; legs long-only, short-only and combined. S6: the combined leg restricted to Monday and Thursday. | 12 rows `preregistered`, never run |
| month-end | T061-T064 | S9: position into the 16:00 London fix on the last business day, exit after the fix. The equity-direction variant is recorded as blocked, no equity history. | 4 rows `preregistered`, never run |
| volatility scaling | T065-T066 | S10: scale exposure by c / previous-month realised variance, c set so unconditional vol matches the unscaled book. | 2 rows `preregistered`, never run |
| carry | T067-T070 | S14b: rank on the 3-month rate differential, long top third / short bottom third, monthly, equal weight in leg; k = n/3, k = 3, k = 1, and a flat-cost sensitivity. 327 months, 1999-07 to 2026-10. | 4 rows `preregistered`, never run |
| opening-range V1 engine | T489, T506 | S40 V1: partial 50% at 2R on the frozen ORB rule, corrected clock. | T489 `blocked`: neither reading of the spec reproduces the ledger. T506 `blocked`: the engine is withdrawn for look-ahead and retired, not repaired |
| VWAP deviation | T614, T615 | `prereg_vwap.md`: 5-minute bars inside 08:00-16:00 London, time-weighted average from 08:00, z on a 12-bar scale, first bar above k in 1.5/2.0/2.5/3.0, stop at the entry bar's extreme on the deviation side, exits at the average, 1R and 16:00, 3 pairs x 3 exits x 4 thresholds x 2 arms = 72 cells. | T614 `dead on cost, two builder defects of mine`: the threshold was hard-coded at 3.0 so all four k cells were the same trades, and the 1-pip minimum risk inflated R. T615: the session-extreme stop is degenerate, 13 cells above 95% win |

## B2. What closing or rebuilding each one requires, and what it costs

| item | what closure requires | cells added | can it reach power |
|---|---|---|---|
| Turtle | a closure row citing the tranche result, and a decision on the 5-versus-8 cell gap between the registration and what was run | 0 if closed by record, 16 if run to the registration | **no** |
| session blocks | a decision on DEM, which has not traded since 2002 and is in the published pair set; then a pre-registration and the run | 12 | **yes** |
| month-end | a closure row; the equity variant stays blocked | 0 by record, 4 if run | **no** |
| volatility scaling | a pre-registration of the paired overlay test, then the run | 2 | **yes** |
| carry | a closure row, because it is off mission by your own instruction, and the predecessor already found cable carry real gross and worthless net | 0 by record, 4 if run | **no** |
| ORB V1 engine | **first** resolve the T409 discrepancy, then a new engine as a documented experiment | 9 (the USDJPY nine) or 126 (the full grid) | **yes** |
| VWAP at the registered spec | a faithful builder of `prereg_vwap.md`, then the run | 72 | **no** |

## B3. Power, on the numbers the record and the files give

A cell clears the bar when its edge ratio, mean divided by standard deviation per trade, reaches
4.3283 / sqrt(n). The programme has measured edge ratios of 0.08 to 0.14 on real families. That is the
comparison column.

| item | observations per cell | source of n | edge ratio needed | verdict |
|---|---|---|---|---|
| Turtle S1 | 90 | measured, tranche 1: 449 trades over 5 cells | **0.456** | cannot. Would need 1,873 to 2,927 trades a cell |
| Turtle S2 | 42 | measured, tranche 1: 211 over 5 | **0.668** | cannot |
| month-end | 252 | estimated from the spec: 12 a year over 21 years | **0.273** | cannot |
| carry | 327 | documented in T067: 327 months | **0.239** | cannot at monthly frequency |
| VWAP | 510 | measured: T614 reports 4,593 trades across 9 pair-exit cells | **0.192** | cannot |
| session blocks | ~4,852 | estimated from the spec: one trade per block per day over the mp_daily span | **0.062** | **can** |
| volatility scaling | 5,046 | the book's trade days, paired overlay | **0.061** | **can** |
| ORB V1 rebuild | 4,000 | measured: 35,994 trades over the nine USDJPY cells | **0.068** | **can** |

Two caveats stated rather than buried. The session-block figure is an estimate from the specification, not a
measurement, because the family has never been run. And "cannot reach power" means cannot clear a 4.33 bar
in this cycle at the edge ratios this project has actually produced; it is not a statement that the
mechanism is false.

## B4. Where a rebuild would change the hypothesis

Your instruction is that a necessary specification change is a separate documented experiment, not a repair.
Three of the seven need one.

1. **ORB V1 engine.** The hypothesis, a 50% partial at 2R, is unchanged. What is missing is the specification:
   T409 reports a paired difference of +0.117R, t 5.37, on 1,866 development trades, and neither stated
   reading of the rule reproduces it (T489: -0.0063R, t -0.88 with the stop unchanged; -0.0092R, t -1.09 with
   the stop moved to breakeven). So the ledger row carries a detail the row does not state. **No engine
   should be built until that discrepancy is resolved**, because a rebuild now would be fitting an engine to
   a number whose spec is unknown. Resolving it is record work: read T409's inputs and find the missing
   detail, or declare T409's V1 number unreproducible and withdraw it.
2. **VWAP.** `prereg_vwap.md` is the registered specification and it was never implemented: the builder
   hard-coded k = 3.0, so the four threshold cells were one cell, and the 1-pip risk floor broke the R series.
   Implementing the registered spec is not a change of hypothesis, it is the first actual test of it. The v2
   stop is a change and must stay a separate experiment, as it already is.
3. **Session blocks.** The published pair set names DEM, which has not traded since 2002. Any run must
   substitute EUR or drop the leg, and that substitution is a specification change to be documented and
   counted, not a silent fix.

## B5. Recommended execution order, and what each step does to the bar

Current count 6,654 and bar 4.3283. The count is a lower bound, so every bar below is a floor.

| step | action | cells | count after | bar after |
|---|---|---|---|---|
| 1 | close by record: Turtle, month-end, carry (three closure rows citing existing evidence) | 0 | 6,654 | 4.3283 |
| 2 | volatility scaling, paired overlay, pre-registered | 2 | 6,656 | 4.3283 |
| 3 | session blocks, after the DEM decision, pre-registered | 12 | 6,668 | 4.3287 |
| 4 | resolve the T409 discrepancy; then the ORB V1 engine on the nine USDJPY cells | 9 | 6,677 | 4.3290 |
| 5 | VWAP at its registered specification | 72 | 6,749 | 4.3314 |
| — | *if you instead mean run everything to its registration* | +24 more (Turtle 16, month-end 4, carry 4) | 6,773 | 4.3322 |

Order is by information per cell. Step 1 costs nothing and clears three families. Step 2 is two cells with
the best sample in the programme. Step 3 is the only unclosed family that can actually clear the bar. Step 4
is blocked on record work and should not be started before it. Step 5 is last because it cannot clear the
bar this cycle and will return not enough evidence at a cost of 72 cells.

**The recommendation, plainly:** close Turtle, month-end and carry by record rather than running them. Their
24 cells would move the bar by 0.0008 and cannot produce a verdict, which is a cost with no information
attached. Your own rule from item 3, retain as considered and underpowered, is the right disposition for all
three. That leaves session blocks as the only real closure in the set, with volatility scaling as a cheap
second.

## B6. Unresolved blockers

| # | blocker | what would clear it |
|---|---|---|
| 1 | the T409 V1 number has no reproducible specification | read T409's inputs, or withdraw the number |
| 2 | DEM in the session-block pair set | your decision: substitute EUR, drop the leg, or drop the family |
| 3 | carry conflicts with your standing instruction that it is off mission and not to be built | your decision: close by record, or lift the instruction |
| 4 | Turtle registration is 8 instruments a family; the tranche ran 5 | close on the 5, or run the remaining 3 a family |
| 5 | the count is a lower bound, so every bar above is a floor | the register, which is with the discovery agent |
| 6 | whether item 5 means plan or runs | already asked; plan only until you answer |
| 7 | the window is spent for FX majors | nothing clears it; it is a fact to carry into how results are described |

---

## Appendix: the two questions the record answers differently from the way the brief assumes

**"The five unclosed families" are not five families of equal standing.** Two of them, Turtle and month-end,
were already tested and found dead by the predecessor programme on overlapping specifications (Turtle System
2 out of sample: 1,315 trades, -0.148R, t -5.03; month-end dollar flows: DEAD). This week's tranche then ran
Turtle again at 5 cells a family and found the same. Closing them is a bookkeeping act, not a research one.

**"Rebuild the two defective constructions" is one rebuild and one first test.** The VWAP construction was
never tested: the builder did not implement its own pre-registration. The ORB V1 construction was tested, and
the number it produced cannot be reproduced from the specification that is supposed to have produced it.
Those are different problems and they need different work.
