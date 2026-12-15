# Next-stage research programme

Nine documents in the order he specified. Sections 1 to 7 and 9 written here; section 8 is being written separately by the agent that holds the verified FundingPips terms. No experiment was run in producing this file.

Status of the evidence behind it: every number quoted comes from the result files and the preregistration record (CLEAN_SWEEP_PREREG.md, sections 1 to 36), the family table (FAMILY_TABLE_v2.md), the strategy register (STRATEGY_REGISTER.md) and the raw result files under results/ and sr/. Where something is our own assertion rather than a checked artefact, this document says so in the same sentence.

---

## 1. Existing programme audit

### 1.1 What was actually built

Seven strategy families and 56 of his own mechanical definitions, on H4 and M30 bars, run through one engine with two independent implementations per rule.

| item | what it was |
|---|---|
| families | F1 candlesticks, F2 levels, F3 structure (BOS/CHoCH), F4 order blocks, F5 geometry, F6 opening range, F7 failed breakout |
| his shapes | 33 to 46 support and resistance, 47 to 62 breakout and consolidation, 63 to 101 liquidity, FVG, SMC and session |
| baseline | Donchian k=10, 1.5 ATR stop, 2.0 ATR target, published parameters, never tuned |
| cells | 2,103 family cells in the sparse grid, 343 dense cells on five survivors, 60 baseline configurations, 31 of his shapes in the third block |
| instruments | five discovery instruments (EURUSD, GBPUSD, USDJPY, XAUUSD, NSXUSD), eight unseen (SPXUSD, GRXEUR, UKXGBP, AUDUSD, USDCAD, USDCHF, EURJPY, GBPJPY) |
| timeframes | H4 for levels, structure, geometry, order blocks, failed breakout and every one of his shapes; M30 for the opening-range family |

### 1.2 Exact definitions

Every family rule is written as code in f1_a.py to f7_b.py with a parallel second implementation in the same file pair. Every one of his shapes is in sr/spec.py, sr/sr_a.py, sr/sr_b.py, sr/sr_a2.py, sr/sr_b2.py, sr/sr_a3.py and sr/sr_b3.py. The prose definition of each family is in CLEAN_SWEEP_PREREG.md at the section named in the family table, and of each shape in STRATEGY_REGISTER.md.

A definition is only as good as its weakest parameter. Every parameter grid was declared in the prereg before the run: zone tolerance 0.1, 0.25, 0.5 ATR; retest window 3, 6, 12 bars; consecutive count 2, 3, 4; impulse 1.5, 2.0, 3.0 ATR; regression window 20, 50, 100 bars; N-bar 10, 20, 40. The cell is the median configuration, not the best.

### 1.3 Data vendors and quality checks

Source: HistData.com, one-minute bar quotes, downloaded as annual zips, converted to London time, resampled to H4 and M30 with the open taken from the first minute and the close from the last.

Checks performed: duplicate timestamps removed, empty bars dropped, index sorted, per-instrument first and last bar recorded. Effective starts: EURUSD, GBPUSD, USDJPY and XAUUSD from 3 January 2010; NSXUSD from 14 November 2010, so 208 H4 bars exist in 2010 rather than a full year; gold before March 2009 is not available at this vendor at all, which is why the gold level cell could not be tested on the pre-2010 period.

A vendor defect was found and is recorded: the GRXEUR file contains a scale break on 15 June 2020, moving from 3065 to 16429 in one bar, a 1.37 log jump. Every GRXEUR figure in the third block and in the unseen-instrument Donchian run is that break. GRXEUR is excluded from every pooled figure in this programme. It is named here because the same defect could exist undetected in another instrument, and one check that would catch it is a maximum single-bar log return per instrument, which we did not run on the other twelve.

### 1.4 Execution and fill rules

Signal evaluated on a bar's close; entry at the open of the next bar. No rule may test a bar's close and fill on that same bar. This is enforced by construction in every implementation: the entry index is always the signal index plus one.

Exception, introduced for his shapes 77, 78, 82 and 99 because their definitions are a price rather than a moment: the fill is at a level inside a later bar. That is a predefined-price entry, allowed by his standard, and it is the only place in the programme where a fill is not at an open.

### 1.5 Exits

Fixed class throughout: stop at 1.5 ATR(14) Wilder from entry, target at 2.0 ATR from entry, maximum hold 200 bars, exit at the close if neither is touched. Two exceptions were run as declared variants: a structural stop with an ATR-scaled target (the X2 arm) and an ATR multiple of 2.5 in the harshness audit. Costs are deducted inside every R.

### 1.6 Cost assumptions

1.06 basis points round turn on every trade, converted to R by dividing by the stop distance in price. This is a vendor-grade figure for a retail spread plus commission on these instruments, not a measured round turn on his FundingPips account. It has never been reconciled against his actual fills, his account's spread at the hours these rules trade, or his commission schedule. Halving it to 0.53bp raises t by at most 0.20 and does not change any verdict; doubling it does not either.

### 1.7 Gap and same-bar handling

If a bar opens beyond the stop, the fill is at the open, not at the stop. If a bar touches both stop and target, the stop is taken. That second rule is a choice and it is conservative: it is the reason the intrabar measurement in section 1.12 exists. Gaps through the target fill at the open as well.

### 1.8 Overlap rules

One position per signal, and signals may overlap: a new trade can open while an earlier one is still live. There is no portfolio-level position limit, no correlation cap and no capital constraint in any family run. The FundingPips simulation is the only place those exist, and it was run separately on the surviving cells rather than inside the sweep.

### 1.9 Timezone and session definitions

All bars are built in Europe/London time. Sessions: Asian 00:00 to 07:00, London opening range 08:00 to 10:00, London session 08:00 to 16:00, New York opening range 13:30 to 14:30. The London-time convention is a choice: a Tokyo-anchored or UTC-anchored definition would move every session boundary and every session result in the third block. It has not been tested.

### 1.10 Trade counts

Every reported figure carries its trade count. Examples: the gold level cell 572 trades, the Tokyo cell 3,958, the Donchian Nasdaq long 974, the eight-instrument pooled level cell 2,755, the pooled Tokyo cell 21,540. No number appears in this programme without its count, and no count is below 30 for a reported statistic; below 30 the row is reported as thin with no number.

### 1.11 The mean-R and t calculations, exactly

R for one trade = (exit price - entry price) x direction / (1.5 x ATR at the signal bar) minus the cost in R. The mean is the arithmetic mean of those per-trade R values. The standard deviation is the sample standard deviation with n-1. t = mean / (sd / sqrt(n)). No annualisation, no weighting, no trimming, no winsorising.

This is a plain one-sample t against zero. It assumes trades are independent. They are not, and section 1.13 says what was and was not done about it.

### 1.12 Dependence and clustering

Trades overlap in time and cluster by regime. Nothing in the reported t accounts for that. What was done instead: a date-shift null (the same rule shifted by a random number of days, 200 replicates), a drift null (the same trade with a random entry inside the same session and the same holding period), a session null for the opening-range family, and a delay-decay test for the Tokyo cell. Those are all in the prereg with their results. What was not done: a block bootstrap, a HAC or Newey-West standard error, or a cluster-robust t by month or by year. Any of the four would be a legitimate correction and could only widen the interval. This is a real gap and it is the single biggest statistical weakness in the programme.

### 1.13 The multiple-testing derivation

The bar a cell had to clear was derived from the number of configurations actually run, not chosen. Bar(n) is the t a cell must reach so that the expected number of false discoveries across the whole search is below one: bar(20) 3.023 for a 20-cell family, bar(280) 3.748 per cell at 280 cells, bar(1,643) 4.170, bar(1,923) 4.206, bar(51,800) 4.899 for a best-in-grid figure across everything run.

This is a choice and could have been set differently: a Bonferroni correction over the same configuration count gives a similar number, a Benjamini-Hochberg false-discovery-rate control at 10 percent would be looser, and a per-family bar with no cross-family correction would be looser still. The programme used the strictest of the options it computed and reported the family-only figure (3.023) alongside, so that a reader who thinks the cross-family correction is too harsh can see what passes without it. One cell does: the gold level cell at t 3.12.

### 1.14 The two-implementation gate and its acceptance conditions

Every rule is implemented twice by different code paths: an array-construction version and a sequential loop version, sharing no signal logic. The gate passes only if, trade by trade, the two implementations agree on (a) the number of trades, (b) the entry price of every trade in order, and (c) the exit type of every trade. Agreement on the average is not agreement and is not accepted. A count difference with identical entry prices is treated as a filter difference and fails the gate.

Acceptance conditions, stated plainly: the gate compares count, entry price and exit type. It does not compare the intrabar ordering that produced the exit, so two implementations could agree on every trade and both be wrong about whether the stop or the target was touched first inside a bar. It does not compare position sizing, because there is none. It does not detect a shared misreading of the written definition: both implementations were written by the same person from the same spec, so a spec error survives the gate. Two such spec errors did survive it and were caught only by a null or by the second implementation's disagreement on a related rule (the E1 pivot wording and the F6 00:00 versus 08:00 range).

### 1.15 Discovery, validation and unseen separation

Discovery: the five original instruments, 2010-2025, all 2,103 family cells and all his shapes. Everything in FAMILY_TABLE_v2.md and STRATEGY_REGISTER.md was found there.

Unseen, cross-sectional: the eight additional instruments, 2015-2025, run once, rules frozen, no re-parameterisation.

Unseen, temporal: 2005-2009 for USDJPY, EURUSD and XAUUSD, of which gold has no usable data.

There was no separate validation slice between discovery and unseen for the family work. His standard asks for one and it was added only in the third block: 2015-2018 validation, 2019-2025 untouched out-of-sample. Every result before that block used a single unseen sample.

### 1.16 What is not recorded, and must not be presented as if it were

The fill rule was never quantified. The difference between filling at the trigger price and at the next open was identified in the harshness audit and recorded as not quantified rather than as zero. It remains unquantified.

The gate does not test intrabar ordering, as above.

The pooled bar was our choice and could have been set differently, as above.

The cost model is a vendor figure, not a measured round turn on his account.

The overlap rule means every trade count is inflated relative to what an account could actually hold; no family figure is net of position limits.

Dependence is unaddressed by any standard-error correction; only resampling nulls were used.

The 200-bar expiry is a choice with no sensitivity run.

The London-time session definitions have no alternative tested.

The instruments are five then eight, chosen by data availability and by being the ones his broker offers, not by any rule; a different instrument set would give a different answer and the eight-instrument control showed exactly that.

### 1.17 Confirmed facts

Every family is negative or zero at its pooled median. The best cell anywhere was the Donchian Nasdaq long at +0.1883R, t 5.00, and it failed out of sample at -0.0137R. His 56 shapes run between -0.21 and +0.0066 pooled on unseen instruments. The eight unseen instruments are worse than the five originals on every cell tested, which is the signature of a selected sample rather than a general effect. No rule in the programme produces the 0.32R per trade needed to reach 13R inside 60 days at the contractual 1 percent cap.

### 1.18 Unresolved questions

Whether the effect in the five originals is real and specific to them, or an artefact of the 2010-2015 period in those five. The evidence leans to artefact: the level cell is +0.10R over 2010-2025 and +0.0001R over 2015-2025 on the same five instruments.

Whether a dependency-aware standard error would leave any cell positive. Unknown; not computed.

Whether the cost model is close to his actual fills. Unknown; not measured.

Whether the Tokyo cell's pre-2010 result (+0.0659R, t 2.81, 1,247 trades, both sides positive) is a genuine instrument effect or a period effect. Unknown; one instrument, one period.

### 1.19 Methodological weaknesses, ranked

1. No dependence-aware inference. Every t in the programme is a plain one-sample t on overlapping trades.
2. A single discovery sample that was used repeatedly, with the cross-sectional unseen set introduced only after the discovery was complete.
3. Two spec errors survived the two-implementation gate, so the gate proves code agreement, not spec correctness.
4. The cost model is unmeasured.
5. Position limits and correlation caps are absent from every family figure.
6. Session definitions are single-valued and untested against alternatives.
7. Instrument selection is by availability, not by design.

### 1.20 Reproduction requirements

To reproduce any figure: the vendor zips (public), the build script (build_bars.py, build_oos.py), the family or shape module and its pair, the declared parameter, the cost constant, the ATR convention (Wilder 14), the session timezone (Europe/London) and the bar timeframe. All are in the repository. Nothing in this programme requires proprietary data.

To reproduce the gate: run both implementations and compare count, entry price per trade and exit type. Any disagreement fails the rule.

### 1.21 Corrective actions for the next programme

Add a block bootstrap or cluster-robust standard error to every reported t, and report it beside the plain t. Measure the actual round turn on his account before any further cost-based conclusion. Hold back a validation slice inside the discovery set rather than adding it later. Freeze the instrument set before looking at any result. Add an instrument-level data check (maximum single-bar log return, longest gap) to the build. Treat every session boundary as a declared parameter with a sensitivity run.

---

## 2. Missing evidence and reproducibility checklist

Each line is one thing that would have to exist for a claim to be independently reproducible. Status is what is true today.

| # | item | status |
|---|---|---|
| 1 | Raw vendor files, public and versioned | present, HistData annual zips, retrievable by anyone |
| 2 | Build script from raw to bars | present, build_bars.py and build_oos.py |
| 3 | Instrument inventory with effective start per instrument | present in the prereg and the family table |
| 4 | Per-instrument data integrity check | missing except for GRXEUR, which was caught by eye after producing a 1.05R artefact |
| 5 | Written definition of every rule | present for families and all 56 shapes |
| 6 | Parameter grid declared before the run | present for every family and every shape block |
| 7 | Second independent implementation per rule | present for every rule reported |
| 8 | Gate record per rule: count, entry prices, exit types | present in results/*_gate.csv and sr/out*.jsonl |
| 9 | Intrabar ordering test across implementations | missing, and not possible without a tick or minute replay |
| 10 | Fill assumption quantified, trigger price versus next open | missing, recorded as not quantified |
| 11 | Measured round-turn cost on his account | missing, a vendor figure is used |
| 12 | Position limits and correlation caps inside the sweep | missing by design, applied only in the FundingPips simulation |
| 13 | Dependency-aware standard error | missing, plain one-sample t only |
| 14 | Resampling nulls | present for four cells: drift, date-shift, session, delay-decay |
| 15 | Multiple-testing derivation with the configuration count | present, bar values 3.023 to 4.899 |
| 16 | Separate validation slice inside discovery | missing before the third block, added there as 2015-2018 |
| 17 | Unseen cross-sectional sample | present, eight instruments, run once with rules frozen |
| 18 | Unseen temporal sample | partial, USDJPY and EURUSD only, gold unavailable |
| 19 | Every reported figure carrying its trade count | present throughout |
| 20 | A record of every configuration run, including the ones not reported | present, results/*.csv hold all rows, not only survivors |
| 21 | The 200-bar expiry sensitivity | missing |
| 22 | Session-boundary sensitivity | missing |
| 23 | Instrument-set sensitivity | present once, as the five-original control against the eight unseen |
| 24 | A held-out set never touched by any decision | present for the eight instruments; absent for the five originals, which have been looked at repeatedly |

The four lines that matter most for his purposes are 4, 9, 10 and 13. The first is a data-quality gap that already produced one false result. The other three are the places where a different defensible choice could move a number, and none of them has been measured.

---

## 3. Previous strategy coverage and duplicate matrix

Every one of his 69 numbered strategies, in exactly one of six categories. No-result is not a positive result: a row in the not-run, gate-failed or covered category has no evidence either way and must not be read as a survivor.

Negative, pooled below zero with a t that rules out zero:
34 Resistance Rejection (-0.0582), 35 Support Breakout (-0.0387), 37 Break and Retest (-0.0253), 38 Role Reversal (-0.0248), 40 Multiple-Touch Resistance (-0.0540), 42 Previous Day Low Breakdown (-0.0364), 44 Previous Week Low Breakdown (-0.0477), 45 Round Number Rejection (-0.0466), 47 N-Bar Range Breakout (-0.0252), 48 Range Breakout (-0.1043), 49 Breakout and Retest (-0.0341), 50 Failed Breakout (-0.0490), 51 Bull Trap (-0.0781), 53 Compression Breakout (-0.0365), 54 Inside Bar Cluster (-0.2135), 56 Bull Flag (-0.0612), 57 Bear Flag (-0.0407), 60 First Pullback After Breakout (-0.0526), 61 Consecutive Range Expansion (-0.0305), 62 Failed Range Breakout (-0.0347), 65 Previous High Sweep (-0.0564), 69 Sweep + BOS (-0.0835), 71 Sweep + Displacement (-0.0241), 72 Internal Liquidity Sweep (-0.0437), 73 External Liquidity Sweep (-0.0272), 76 Bearish FVG (-0.0393), 77 FVG 50% Retracement (-0.0295), 78 FVG Full Fill (-0.0266), 79 Inverse FVG (-0.0410), 80 FVG + BOS (-0.0325), 82 Consequent Encroachment (-0.0295), 86 Breaker Block (-0.0368), 89 Balanced Price Range (-0.0771), 91 Asian High Sweep (-0.0779), 94 London False Breakout (-0.0375), 96 Previous Session High Sweep (-0.0548), 98 Daily Open Reclaim (-0.0377), 99 Opening Range Retest (-0.0432), 100 Session Reversal (-0.0317)

Near-zero, pooled above zero but inside the noise band of plus 0.02R:
41 Previous Day High Breakout (+0.0015, t +0.22), 66 Previous Low Sweep (+0.0046, t +0.41), 75 Bullish FVG (+0.0015, t +0.14), 92 Asian Low Sweep (+0.0066, t +0.58)

Not run, no evidence in either direction:
63 Equal High Sweep (not run, compute limit), 64 Equal Low Sweep (not run, compute limit)

Gate failed, two implementations disagreed, no number may be quoted:
46 Supply/Demand Retest, 87 Mitigation Block, 88 Displacement Retracement

Covered by an earlier family, tested there and not re-run:
74 Failed Swing Breakout (F7), 83 Bullish Order Block (F4), 84 Bearish Order Block (F4), 85 Order Block Retest (F4), 90 Asian Range Breakout (F6), 93 London Range Breakout (F6), 95 New York Opening Range Breakout (F6), 101 First-Hour Breakout (F6)

Partial coverage, a number exists but rests on fewer than seven usable instruments or on a thin sample:
41 Previous Day High Breakout (7), 48 Range Breakout (3), 54 Inside Bar Cluster (6), 66 Previous Low Sweep (6), 75 Bullish FVG (6), 89 Balanced Price Range (5), 91 Asian High Sweep (5), 92 Asian Low Sweep (5), 94 London False Breakout (5), 96 Previous Session High Sweep (4), 97 Previous Session Low Sweep (4), 98 Daily Open Reclaim (4), 99 Opening Range Retest (4), 100 Session Reversal (4)

Duplicate findings, where two of his shapes are the same rule written twice:
55 triangle breakout and 59 wedge breakout are identical to four decimal places: descending swing highs with ascending swing lows already implies a contracting range, so the extra wedge condition adds nothing.
50 failed breakout and 51 bull trap and 52 bear trap are one rule with two names: 50 applied to either boundary produces 51 and 52 on their respective sides.
37 break and retest and 38 role reversal were separated only by requiring a close back beyond the level in 38; without that they are the same shape.
77 FVG 50 percent retracement and 82 consequent encroachment are the same rule under two names and produce identical numbers.
63 and 64 equal high and equal low sweep are mirrors of each other, as are 65 and 66, 91 and 92, 96 and 97, and 41 to 44. Mirror pairs are reported separately because his list has them separately, but they are one hypothesis tested twice.

Overlap with the seven earlier families, stated so that no shape is double counted as new evidence:
F1 candlesticks covers his pin bar and engulfing ideas; F2 levels covers 33 to 36 and 41 to 45; F3 structure covers 69 and his PA-06; F4 order blocks covers 83 to 85; F5 geometry covers 55 and 59; F6 opening range covers 90, 93, 95 and 101; F7 failed breakout covers 74, 50, 51, 52 and 62.

Net position: 56 of 69 rows carry a number, 13 carry none, and of the 56 not one is positive outside its own noise. Two of his twelve shortlist experiments, PA-10 pin bar at a swing level and PA-12 double top and bottom, have never been run in any form.

---

## 4. Next programme research specification

### 4.1 The governing constraint, stated once and used everywhere

The target is 13R. It is 13R because the two phases require 8 percent and then 5 percent of the starting balance, and at 1 percent risk per trade each R is 1 percent, so 8 plus 5 equals 13 R in total.

The 1 percent cap is not our modelling choice. It is contractual: FundingPips Terms Appendix A, made binding by clause 9(b)(iv), caps risk at 1 percent per trade, trade idea or position and caps the largest losing trade at 1 percent of account size, with breach exposing termination and no refund under 9(d) and 9(e). The scope aggregates same-instrument same-direction positions and re-entries within ten minutes of a losing close, so the cap cannot be multiplied across correlated positions.

It follows that the research target is not 13R as a wish; it is the per-trade edge that reaches 13R inside 60 days at that cap. At the frequency the best rules actually trade, roughly 40 trades per 60 days, 13R in 60 days requires 0.32R per trade. The best figure measured anywhere in this programme, on the instruments and period where it was found, is +0.19R per trade, and out of sample it is +0.006R. The gap is a factor of six at best and a factor of fifty in practice.

Every hypothesis in section 5 is therefore judged against 0.32R at its own measured frequency, not against zero. A hypothesis that produces a statistically real +0.05R is a failure for this purpose and must be reported as one.

### 4.2 What the next programme will not do

It will not re-test any of the 69 shapes in his list, the seven families, or the Donchian baseline. All are closed. It will not run a search over a large grid and report the best cell: that is what produced the bar of 4.899 in the first place. It will not add instruments after seeing results.

### 4.3 What it will do

A small set of hypotheses, each declared before it is run, each with a mechanism, a direction of expected effect, a parameter grid fixed in advance, and a decision rule fixed in advance. Discovery on the five original instruments; validation on 2015-2018 within those five; untouched out-of-sample on the eight unseen instruments; and a temporal holdout on 2005-2009 where data exists.

### 4.4 Data requirements

The same vendor and build as the audit, with three additions: a per-instrument integrity check (maximum single-bar log return, longest gap, count of bars outside five standard deviations) run before anything else; GRXEUR either repaired or dropped permanently; and a documented decision on whether the eight unseen instruments remain the out-of-sample set or become part of discovery for a new hypothesis, since using them twice would destroy their status.

### 4.5 Gate and reporting requirements

Unchanged from the audit: written spec, two implementations, agreement on count, entry price per trade and exit type before any number counts, every figure with its trade count, distributions rather than summary statistics where the sample allows, and a dependency-aware standard error beside the plain t, which is the correction the audit says is missing.

### 4.6 Deliverable of the next programme

One table, one row per hypothesis, with: declared direction, measured effect, trade count, plain t, block-bootstrap t, out-of-sample effect, and a pass or fail against the 0.32R threshold. A hypothesis that fails is recorded and not repaired.

---

## 5. Prioritised new hypothesis register

His eight research directions were each tested against the register first. Two are already inside what we have run and are dropped. One is a duplicate of another. Five survive, and they are ordered by how much genuinely new information each carries and by whether the mechanism could plausibly produce an effect large enough to matter at 0.32R.

### Dropped, with the reason

Directional persistence is already inside the programme. N-bar range breakout (his 47), consecutive range expansion (61), and the whole of F1 and F2 test continuation after a directional move. A new persistence test would re-run a dead rule under a new name.

Range-state transitions are already inside the programme in their tradeable form: 48 range breakout, 53 compression breakout, 58 channel breakout and 55 and 59 triangle and wedge. The untradeable residue, whether a volatility state predicts the next state, has no mechanism that survives costs at 40 trades per 60 days.

Impulse-to-pullback sequences are the same hypothesis as pullback depth and duration and are merged into H4 below rather than tested twice.

### H1. Close location within a multi-bar range

What is genuinely different: nothing in the programme used the position of a close inside its own N-bar range as a continuous conditioning variable. Every rule tested a threshold crossing; none tested where inside the range the close sat.

Mechanism, as a hypothesis only: a close in the top or bottom fifth of the last N bars' range indicates acceptance of that extreme, and acceptance should persist for a few bars. A close in the middle indicates balance and should not.

Declared direction: positive for closes in the extreme quintile, in the direction of that extreme. If the effect is real it should be larger at N=10 than at N=40, and it should be visible on both sides of the market.

Why it could matter: the conditioning variable is continuous, so it can be binned and reported as a distribution rather than as a single threshold, which is the reporting standard this programme has been missing.

### H2. Multi-timeframe price agreement

What is genuinely different: every rule so far was single-timeframe. Nothing tested whether two timeframes agreeing adds anything to one.

Mechanism, as a hypothesis only: agreement between an H4 state and a daily state should raise follow-through and disagreement should lower it, because the same flow is being observed at two scales.

Declared direction: positive when the two agree, and the effect should be monotone in the degree of agreement. If agreement adds nothing, the two states will be independent and the effect will be flat across the agreement buckets.

Why it could matter: it is the only direction in his list that changes the data structure rather than the pattern, so it cannot be a re-description of a dead shape.

### H3. Loss of follow-through after persistence

What is genuinely different: the programme tested whether persistence continues. Nothing tested whether it stops.

Mechanism, as a hypothesis only: a trend that has run for k consecutive periods attracts the late crowd and exhausts, so continuation probability should fall as k rises, and at some k the fade becomes the better side.

Declared direction: negative on continuation as k rises, which means positive on a fade at high k. This is a declared direction, not a search: if the measured relationship is flat or rising, the hypothesis is dead and is not re-cut.

Why it could matter: it is the only surviving hypothesis whose declared direction is opposite to the momentum family that has already failed, so a positive result would be genuinely new rather than another measurement of the same effect.

### H4. Pullback depth and duration

What is genuinely different: his shape 60 tested the first pullback to a broken boundary, a binary event. This tests pullback depth as a fraction of the preceding impulse and duration in bars, as a continuous pair, with no boundary and no breakout requirement.

Mechanism, as a hypothesis only: a shallow, short pullback inside a strong impulse indicates the impulse is intact; a deep or long pullback indicates it is not.

Declared direction: positive for shallow and short, negative for deep and long, with the turning point declared in advance as the depth bucket where the sign changes rather than chosen afterwards.

### H5. Intraday directional drift without a pattern

What is genuinely different: the session shapes 91 to 101 tested patterns at session boundaries. This tests the average signed return by hour of day, with no pattern, no range and no sweep.

Mechanism, as a hypothesis only: if there is a persistent hour-of-day drift on these instruments, it should appear as a stable sign per hour across years.

Declared direction: not declared in advance, because the honest answer is that we do not know which hours, and declaring one would be a guess dressed as a hypothesis. This hypothesis is therefore ranked last and, if it is run at all, it is run as a descriptive census whose result cannot be a trading rule without a second, separately declared test on data it has not seen.

### Rank order and the threshold each must clear

H1 first: new variable, continuous, cheap to test, plausible frequency. H2 second: new data structure, highest information content, lower frequency. H3 third: the only opposite-direction hypothesis. H4 fourth: partly covered, but the continuous form is new. H5 last: descriptive only.

Every one of them is judged against 0.32R per trade at its measured frequency, and against 0.32R on the unseen instruments specifically. A hypothesis that reaches +0.10R with a t of 6 still fails this programme, and the report will say so in the same sentence as the number.

---

## 6. Exact mechanical definitions

Written so that two programmers working separately would produce the same trades. No phrase in this section depends on judgement. Where a value is a parameter, its grid is given; where a quantity is not yet known, the gap is named rather than filled with a guess.

Common to all five: H4 bars built in Europe/London time from one-minute quotes; ATR is Wilder 14 on H4; stop is 1.5 ATR from entry; target is 2.0 ATR from entry; maximum hold 200 bars, exit at the close; entry at the open of the bar after the signal bar; cost 1.06 basis points round turn deducted inside R; one trade per signal, overlaps permitted.

### H1. Close location within a multi-bar range

Signal at bar t. Let H = the highest high of bars t-N to t-1 inclusive and L = the lowest low of the same bars. Let q = (close[t] - L) / (H - L), computed only when H > L. Signal long if q >= 0.8, short if q <= 0.2, no signal otherwise.
Parameters: N in 10, 20, 40. Grid is three cells. Median cell is N=20.
Expected trades: an estimate of 250 to 400 per instrument per ten years, to be confirmed by a signal census before any trade simulation. The census is a count of signals, not a backtest, and it will be run only with his approval.
Data requirement: H4 OHLC only. No session, no news, no volume.
Duplicate check: not covered by any of the 69 shapes or the seven families. F2 used level crossings, not the position of a close inside its own range. Nearest neighbour is his 36 resistance breakout, which is a threshold crossing at a single price rather than a quintile of the range, and 47, which is a breakout of an N-bar extreme rather than a location inside it.
Second reading, implemented and labelled: q computed against the current bar's own high and low instead of the prior N bars. Both readings run; both reported.

### H2. Multi-timeframe price agreement

Two states. Fast state on H4: +1 if close > the 50-bar high of the previous 50 bars, -1 if close < the 50-bar low, 0 otherwise. Slow state on the daily series built from the same one-minute data: the same rule with 50 daily bars.
Signal at bar t: long if fast = +1 and slow = +1, short if fast = -1 and slow = -1, no signal if either is 0 or they disagree.
Parameters: the 50-bar lookback in 20, 50, 100 on both timeframes, moved together, three cells.
Expected trades: an estimate of 40 to 120 per instrument per ten years. This is the lowest-frequency hypothesis in the register and the estimate is the least reliable of the five; it is a named gap to be filled by the census.
Data requirement: H4 and daily bars from the same source and the same timezone conversion.
Duplicate check: no rule in the programme used two timeframes. Nearest neighbour is 47 at two horizons run separately, which is not agreement testing because the two states were never combined into one decision.

### H3. Loss of follow-through after persistence

Define a persistence count k at bar t as the number of consecutive H4 bars, ending at t, whose closes are each above the previous close, or each below it. Signal at bar t: short if k >= K and the run is upward, long if k >= K and the run is downward.
Parameters: K in 4, 6, 8. Three cells.
Expected trades: an estimate of 60 to 150 per instrument per ten years.
Data requirement: H4 closes only.
Duplicate check: 61 consecutive range expansion tests expanding ranges, not consecutive directional closes, and it trades with the run rather than against it. F1 tests reversal candles, which is a different trigger and does not condition on run length.

### H4. Pullback depth and duration

Define an impulse at bar t as the largest absolute move from a swing low to a swing high, or the reverse, completed within the last M bars, where a swing is a pivot with two bars either side. Let depth d = (impulse extreme - current close) / impulse size, and duration u = the number of bars since the impulse extreme.
Signal at bar t: long if the impulse was upward and d is in the shallowest third and u <= U; short if the impulse was downward and the same conditions hold mirrored.
Parameters: M in 10, 20, 40; U in 3, 6, 12; both moved independently, six cells. The depth thirds are fixed at 0 to 0.33, 0.33 to 0.66 and 0.66 to 1.0 of the impulse and are not a parameter.
Expected trades: an estimate of 100 to 250 per instrument per ten years.
Data requirement: H4 OHLC, pivot rule fixed at two bars either side, identical to the pivot rule used in F2 and F3 so that the two are comparable.
Duplicate check: his 60 first pullback is binary, requires a broken boundary and takes only the first retracement. This takes any depth in the shallowest third inside a window, with no boundary.

### H5. Intraday directional drift, descriptive only

For each hour of the London day, compute the mean signed return of the H4 or M30 bar starting in that hour, per instrument, per year.
Parameters: none. This is a census, not a rule.
Expected trades: not applicable. The output is a table of means and counts by hour, instrument and year.
Data requirement: bars with a reliable hour stamp, which the London-time build provides.
Duplicate check: the session shapes 91 to 101 all condition on a pattern at a session boundary; this conditions on nothing.
Status: descriptive. No trading rule may be derived from it without a separate declaration and a test on data the census did not use.

---

## 7. Statistical validation protocol

### 7.1 The threshold every hypothesis is judged against

0.32R per trade at the frequency the hypothesis actually trades, which is what 13R inside 60 days requires at the contractual 1 percent cap and about 40 trades per 60 days. A hypothesis that clears zero, or clears a conventional significance level, and does not clear 0.32R, has failed this programme. The report states both numbers in the same sentence: the measured effect and the distance to 0.32R.

Where a hypothesis trades fewer than 40 times per 60 days, the required per-trade edge rises and is stated for that hypothesis at its own frequency: 13R divided by its trades per 60 days.

### 7.2 The gate

Unchanged. Written spec, two independent implementations, agreement on trade count, entry price per trade and exit type, before any statistic is computed. A rule that fails the gate has no number.

### 7.3 Data separation

Discovery: the five original instruments, 2010-2025.
Validation: 2015-2018 within the same five, used once per hypothesis to check the discovery effect is not a period artefact.
Untouched out-of-sample: the eight unseen instruments, 2015-2025. Used once per hypothesis. Once a hypothesis has been run on them, it may not be modified and re-run; a modified version is a new hypothesis with no out-of-sample data left.
Temporal holdout: 2005-2009 for USDJPY and EURUSD, gold unavailable.

### 7.4 Nulls

Each hypothesis carries a matched null built before the run: the same trades with the trigger replaced by a random draw that keeps everything else, the same direction, the same session, the same holding period and the same stop and target. A date-shift null is run alongside it. The hypothesis must beat the 95th percentile of both, not the mean.

### 7.5 Multiple testing

The bar is computed by the same derivation used for the first programme, from the number of configurations actually run, and fixed before any run. With five hypotheses and roughly fifteen cells it will land close to the 3.023 used for a twenty-cell family; the exact value will be declared in the preregistration for the next stage and not after the results.

### 7.6 Dependence

Every t is reported twice: the plain one-sample t and a block-bootstrap t resampling by month, with 1,000 replicates. The block bootstrap is the correction the audit names as missing. If the two disagree by more than 30 percent, the block-bootstrap figure governs.

### 7.7 Reporting rules

Every figure carries its trade count. Distributions are reported, not only means. Direction splits are reported for every positive result. A negative result is reported with the same prominence as a positive one. No cell is re-run after it has been seen. No hypothesis is re-cut after a failure.

### 7.8 Stopping rules

The programme stops when the five hypotheses are answered, or earlier if the first two both fail the 0.32R threshold on the unseen instruments, since a third would then be measuring the same absence.

---

## 8. FundingPips challenge simulation specification

Being written separately by the agent that holds the verified FundingPips terms. Not duplicated here.

---

## 9. Experiment ledger template

One row per experiment, filled before the run and never edited afterwards except to append the result fields. The ledger is the audit trail; if a row is missing, the result does not exist.

Fields, in order: ledger id; date declared; hypothesis id; one-line description; written spec reference; parameter grid; cell to be reported; instruments; date range; timeframe; engine version; cost constant; stop and target rule; expiry; null design; bar for this experiment; number of configurations in the grid; two-implementation gate status; trade count; mean R; plain t; block-bootstrap t; direction split; effect on the unseen set; distance to the 0.32R threshold; verdict; and, in a final column, what would have refuted it.

Rules for the ledger: a row is opened before the run and closed after it; a row with no gate status cannot carry a number; a row that was run and abandoned is kept with the reason; and the count of closed rows must equal the number of configurations used in the multiple-testing derivation, or the bar is wrong and must be recomputed.

Fields deliberately not in the ledger: the best cell, the second-best cell, and any ranking within a grid. Reporting the maximum of a grid is what produced the 4.899 bar and it is not repeated.
