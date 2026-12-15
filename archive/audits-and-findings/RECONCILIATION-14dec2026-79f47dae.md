# Reconciliation of the night's simulator numbers

Audit, 14 December 2026. Independent rebuild from the four raw trade files. Nothing in this
document is taken from either reported implementation; both were rebuilt from their source and
are reproduced digit for digit before any rule is changed. That reproduction is the check that
the audit engine is measuring the same thing as the builds it is auditing.

Engine: `audit_engine.py` (attached). Data: the four `*_trailed*.csv` files, 11,490 trades,
2010-01-27 to 2025-12-31, plus `oos2026_trades` (663 trades, 2026-01-06 to 2026-11-13).

Contract specs used: gold 100 oz per lot (0.01 lot = 1 oz), Nasdaq 20 units per lot
(0.01 lot = 0.2 units), priced at $3,821 gold and 25,000 NDX.

---

## 1. B1 minimum risk at $10,000

**Competing figures.** $47.88 = 0.48% of $10,000. $76.08 = 0.76% of $10,000.

**Recomputed** from B1's own `risk_bp`, at $3,821 gold, 0.01 lot = 1 oz:

| sample | n | median bp | 0.01-lot risk | % of $10k | % of $5k |
|---|---|---|---|---|---|
| full sample 2010-2025 | 3,012 | 113.70 | $43.45 | 0.434 | 0.869 |
| last 200 of that file | 200 | 125.34 | $47.89 | 0.479 | 0.958 |
| last 500 of that file | 500 | 116.07 | $44.35 | 0.444 | 0.887 |
| 2024-2025 only | 382 | 122.55 | $46.83 | 0.468 | 0.937 |
| 2026 file, median | 164 | 199.13 | $76.09 | 0.761 | 1.522 |
| 2026 file, mean | 164 | 230.93 | $88.24 | 0.882 | 1.765 |

**Cause.** The same statistic on two different samples. $47.88 is the median of the last 200 B1
trades in the historical file, used as a stand-in for "current regime" at a point when no 2026
rows existed. $76.08 is the median of the 2026 file, which arrived later. Neither is a
miscalculation. The error is that the two were then used interchangeably as "today".

**Correct figure.** For sizing a live account now, **$76.09 per 0.01 lot**. That is 0.76% of
$10,000 and 1.52% of $5,000 — 2.34x the 0.65% per-trade target on a $5,000 account, not 0.96%.
$43.45 is the right number for the 16-year average stop, and $47.89 only for the tail of the
pre-2026 sample.

**Withdraw:** "B1's minimum position at today's gold risks $47.88 = 0.48% of $10,000 and 0.96% of
$5,000." Replace with $76.09 / 0.76% / 1.52%.

Related: 2026 B1 stops are 75% wider than the 16-year median (199 bp vs 114 bp) and 59% wider than the last-200 median. B1 today is a
different cell from B1 in the sample, and every result in this document that uses historical
`risk_bp` with today's prices understates B1's floor problem.

---

## 2. Why $5,000 produces more passes than $10,000

**Verified.** 45 passes / 87 attempts (51.7%) at $5,000 and 39 / 69 (56.5%) at $10,000 reproduce
exactly in the audit engine from the published code's own parameters.

**Mechanism.** The linear sizer is scale-free: risk = account x R x multiplier, and the multiplier
is a fraction of the distance to a floor that is 10% of the account. With no lot constraint, a
$5,000 account and a $10,000 account produce *identical* results to the digit (verified: 39 passes,
65 attempts, 148 days per pass at both sizes). The only scale-dependent element is the 0.01-lot
floor, and a fixed dollar minimum is a larger share of a smaller account. So at $5,000 more trades
are forced above the intended risk, the equity path moves faster in both directions, attempts
resolve sooner (median pass 35 days vs 38; 127 vs 148 calendar days per pass), 26% more attempts
fit into the same 16 years, and the total number of passes rises even though the per-attempt pass
rate falls. The smaller account does not win more often. It takes more shots.

**Code-level finding, and it is the important one.** The published lot build computes
`unit = px*bp/10000*(20 if k=='NDX' else 1)` and then `lots = max(0.01, round(tgt/unit,2))`,
`risk = lots*unit`. For the Nasdaq the 20 is the units per lot, so `unit` is the risk of one full
lot and `lots` is in lots. For gold the corresponding factor is 100 (ounces per lot) and the code
uses 1, so `unit` is the risk of **one ounce, i.e. 0.01 lot**, and is then treated as the risk of a
full lot. Gold's minimum position in that build is therefore 0.01 x $76.09 = **$0.76**, not $76.09.
The gold leg ran effectively unconstrained; the only real floor in the published $5,000 result was
on the Nasdaq.

**What the correct contract does** (same code, gold factor 100):

| build | $5,000 all four | $10,000 all four |
|---|---|---|
| published (gold floor 100x too low) | 87 att, 45 pass (51.7%), 4 breach (4.6%), 127 d/pass | 69 att, 39 pass (56.5%), 1 breach (1.4%), 148 d/pass |
| corrected gold contract | 139 att, 54 pass (38.8%), **27 breach (19.4%)**, 105 d/pass | 70 att, 36 pass (51.4%), 2 breach (2.9%), 161 d/pass |
| corrected, 5% daily limit | 121 att, 54 pass (44.6%), 4 breach (3.3%), 106 d/pass | 73 att, 39 pass (53.4%), 0 breach, 148 d/pass |

At $5,000 the corrected model carries 1.87% of minimum-position risk on the median day and 3.05%
at the 90th percentile, so the 3% daily limit sits at the 90th percentile of the book's own daily
exposure. 26 of the 27 breaches are daily-limit breaches, not floor breaches.

**Does it survive a different lot-rounding convention?** Yes, the direction does: $5,000 produces
more passes under round-to-nearest (54 vs 36), floor (48 vs 33) and ceiling (68 vs 54). What does
not survive is the breach rate that made it acceptable.

**Statistical status.** 45 vs 39 is 6 +/- 9.2 on Poisson counts. On its own that difference is not
significant, and the per-attempt rate moves the other way (51.7% vs 56.5%, difference -4.8pp,
standard error 8.0pp). The mechanism is real; the specific pair of numbers is inside the noise.

**Withdraw:** "45 vs 39, faster and riskier: 4.6% breach vs 1.4%, both inside his 10% bar."
Correct: at $5,000 and a 3% daily limit the breach rate is **19.4%**, outside the bar. The 5% daily
variant brings it to 3.3% without losing a single pass (54 either way).

---

## 3. B1 removal under continuous versus lot-constrained sizing

R = 0.65, no time cap, per-trade `risk_bp`, prices $3,821 / 25,000.

| sizing | account | A3+NDX | A2+A3+NDX | all four |
|---|---|---|---|---|
| continuous, 3% daily | 5k or 10k (identical) | 58.6% / 0.0% / 340 d | 59.6% / 0.0% / 170 d | 60.0% / 1.5% / 148 d |
| lot, published gold unit | 5,000 | 52.3% / 4.5% / 250 d | 48.6% / 5.6% / 164 d | 51.7% / 4.6% / 127 d |
| lot, published gold unit | 10,000 | 56.8% / 0.0% / 276 d | 52.5% / 0.0% / 186 d | 56.5% / 1.4% / 148 d |
| lot, correct gold contract | 5,000 | 49.2% / 1.6% / 189 d | 45.5% / 9.1% / 143 d | 38.8% / 19.4% / 105 d |
| lot, correct gold contract | 10,000 | 52.5% / 0.0% / 276 d | 53.8% / 1.5% / 165 d | 51.4% / 2.9% / 161 d |
| lot, correct, 5% daily | 5,000 | 50.0% / 0.0% / 189 d | 47.6% / 2.4% / 144 d | 44.6% / 3.3% / 106 d |
| lot, correct, 5% daily | 10,000 | 52.5% / 0.0% / 276 d | 53.8% / 0.0% / 165 d | 53.4% / 0.0% / 148 d |

Cells are pass% / breach% / calendar days per pass.

**Reconciliation.** Three separate statements are in play and each is true in its own build.

1. *53.0% -> 55.2% at $10,000 "with continuous sizing"* is not continuous sizing. Its stated
   mechanism is B1's minimum position, which only exists under a lot constraint. Under genuine
   continuous sizing the sizer is scale-free and removing B1 is a wash: 60.0% -> 59.6%, a
   difference of 0.4 points on 65 and 57 attempts.
2. *Under lot sizing with the correct gold contract*, removing B1 does improve the per-attempt
   pass rate at both sizes (+2.4 points at $10,000, +6.7 at $5,000) and cuts breach, which is the
   direction of the 53.0 -> 55.2 claim. But it costs calendar speed: at $5,000 with the 5% daily
   limit, all four cells run 106 days per pass against 144 without B1; at $10,000, 148 against 165.
   So "B1 makes things worse" is true on the pass-rate axis and false on the speed axis. That is
   the whole of the contradiction, and it is not a contradiction.
3. *The one build where removing B1 hurt on every measure* (51.7% -> 48.6% at $5,000) is the build
   with the 100x gold floor error. With no forced risk on B1, removing it only removes a
   positive-expectancy, low-correlation cell.

**Withdraw:** the framing "with continuous sizing, removing B1 improves 53.0 to 55.2". Both
numbers come from a lot-floored build; under continuous sizing there is no improvement to report.
Also withdraw "B1 must be dropped" as a general conclusion: it holds for the 3% daily variant at
$5,000, and it reverses on the speed axis at the 5% daily variant, which is the configuration
actually chosen.

---

## 4. The difference between the two implementations

Both builds reproduce exactly. One-rule-at-a-time decomposition, R = 0.55, $5,000, continuous:

| config | attempts | pass | pass% | breach | at 90-day cap |
|---|---|---|---|---|---|
| A as built (file order, cap inclusive) | 45 | 29 | 64.4% | 1 | 80 att, 28 pass, 35.0% |
| B pairfam order (Nasdaq first) | 37 | 24 | 64.9% | 1 | 82 att, 29 pass, 35.4% |
| C cap exclusive instead of inclusive | 45 | 29 | 64.4% | 1 | 80 att, 28 pass, 35.0% |
| D no phase-2 daily baseline reset | 52 | 16 | 30.8% | 21 | - |
| E stall threshold 0.05 | 30 | 22 | 73.3% | 0 | - |
| F stall threshold 0.15 | 57 | 33 | 57.9% | 0 | - |
| G no stall check at all | 6 | 5 | 83.3% | 0 | - |

**Within-day trade ordering is the entire cause.** Both builds sort by date. Build A sorts by
(date, file index) giving A2, A3, B1, Nasdaq; build B sorts by (date, pair, family) giving Nasdaq
first, then A2, A3, B1. That one change takes 45 attempts / 29 passes to 37 / 24 at no cap and
80 / 28 to 82 / 29 at the 90-day cap — the two pairs exactly, including the 64.9% and 35.4%.

**The cap boundary contributes nothing to the pass counts.** 35.0% either way at build A's
ordering, 35.4% either way at build B's. It changes which attempts are labelled stall rather than
timeout (2 vs 3), and it moves the median pass length (36 vs 42 days; 41 vs 29 days), because an
attempt that would pass on day 90 is cut at 90 under the exclusive reading and a fresh attempt
passes instead. Total passes are conserved; the distribution of attempt lengths is not.

**The daily baseline reset at the phase transition contributes nothing, because both builds do it.**
It is worth knowing what would have happened if they had not: carrying the pre-reset day opening
balance into phase 2 gives 30.8% pass and 40.4% breach instead of 64.4% and 2.2%. It is the single
most consequential rule in the model, an order of magnitude larger than any of the four candidates
in the brief, and it happens to be the one both builds got the same way.

**The stall rule contributes nothing.** Both check `multiplier <= 0.10` before the trade, and
checking after trade N is identical to checking before trade N+1, so the placement cannot matter.
The threshold is not free (0.05 gives 73.3% on 30 attempts, 0.15 gives 57.9% on 57), but both use
0.10.

**Withdraw:** the framing that the two builds disagree by 0.4-0.5 points on a shared model. They
disagree because they iterate the same day's trades in a different order. Any comparison between
them at the third decimal is meaningless until that is fixed. The 35.4% and 35.0% are the same
model, and so are the 64.9% and 64.4%.

---

## 5. The claimed 90-day throughput invariance

Continuous sizing, $5,000, file ordering, no lot constraint. "Passes" is the count over the whole
16-year sample; "d/pass" is mean attempt length divided by pass rate.

| cap | R 0.55 passes / pass% / d-per-pass | R 0.65 | R 0.80 |
|---|---|---|---|
| none | 29 / 64.4% / 200 | 39 / 60.0% / 148 | 42 / 50.6% / 137 |
| 30 | 29 / 14.8% / 184 | 41 / 20.0% / 130 | 44 / 21.0% / 121 |
| 45 | 26 / 19.8% / 207 | 36 / 25.7% / 149 | 49 / 31.0% / 110 |
| 60 | 25 / 23.6% / 219 | 42 / 35.3% / 132 | 46 / 35.4% / 120 |
| 90 | 28 / 35.0% / 203 | 36 / 40.0% / 158 | 46 / 41.1% / 124 |
| 120 | 27 / 42.2% / 212 | 32 / 43.8% / 179 | 49 / 49.0% / 117 |
| 180 | 30 / 52.6% / 191 | 35 / 53.8% / 165 | 42 / 50.0% / 137 |

Under lot sizing at $5,000 (correct gold, R 0.65) the counts run 47, 48, 48, 52, 54, 54 for caps
30, 45, 60, 90, 120, 180 against 54 with no cap, and days per pass 105-116 throughout.

**Verdict: true in substance, false as stated.** The claim as written is about the number of
passes. That number is not conserved: it moves between 25 and 30 at R 0.55, 32 and 42 at R 0.65,
42 and 49 at R 0.80. It moves in both directions and it moves by up to 18%.

What is conserved is calendar throughput: 184-219 days per pass at R 0.55 across every cap from 30
to 180 against 200 with no cap; 105-116 under lot sizing at $5,000. A cap buys no speed. That is
the real finding, and it is the one that matters for the decision.

**Where it breaks.** The mechanism in the claim is not quite right. A cut is not a free re-deal:
it discards the attempt's accumulated P&L and restarts at par, so an attempt that was 7% down gets
a fresh +8% target and an attempt that was 7% up loses its progress. Those effects do not cancel
exactly. They nearly do at R 0.55, and they do not at R 0.65 or 0.80, where the count moves by up
to seven passes. It also breaks completely in the metric people will quote: per-attempt pass rate
falls from 64.4% with no cap to 14.8% at a 30-day cap and 23.6% at 60.

**Withdraw:** "a 90-day cap produces the same number of passes over the sample as no cap." Replace
with "a cap does not change calendar days per pass, and it does not increase the number of passes
over a fixed sample; it converts per-attempt probability into attempt count at roughly constant
throughput."

---

## 6. The 60-day pass probability

**The three figures and what each one actually is.**

*25.3%* reproduces exactly: 23 of 91 calendar-aligned, non-overlapping 60-day blocks from
2011-01-01 to 2025-12-31, on the **three-cell book** (A2 + A3 + Nasdaq, no B1) at R 0.65, with the
pairfam ordering. 23/91 = 25.27%. Wilson 95% interval 17.5-35.1.

*26.1%* does not reproduce as a 2011-2025 rolling figure under any book, ordering or risk I
tested. Those give 22.9% to 31.1%. It does coincide exactly with the **2026** rolling figure at
R 0.65. The label is unreliable: this is most likely a 2026 number that was reported as a
full-sample one.

*40.4%* does not reproduce at all. On the 2026 file: 24.1% (rolling, R 0.55), 26.1% (rolling,
R 0.65), 33.3% (2 of 6 calendar blocks, Wilson 9.7-70.0). The tell is in the source file itself:
40.4% is identical at every risk from 0.25% to 1.00%, then drops to 20.9% above 1.00%. A pass
probability that does not move at all when risk moves by a factor of four is an artefact of the
block pool, not a property of the strategy.

**Correct figures**, four-cell book, rolling daily starts (the question "if I open a challenge on
any given day, what is the chance it passes within 60 days"), with a 60-day block bootstrap
interval because the rolling windows overlap:

| book | risk | point | 95% interval |
|---|---|---|---|
| 4-cell, full sample | 0.55% | 27.1% | 21.9 - 32.5 |
| 4-cell, full sample | 0.65% | 30.7% | 25.4 - 36.2 |
| 3-cell, full sample | 0.55% | 22.9% | 17.7 - 29.0 |
| 3-cell, full sample | 0.65% | 27.7% | 22.3 - 34.1 |
| 4-cell, 2026 only | 0.55% | 24.1% | naive 21.0-27.5; ~5 independent blocks, honest range ~10-70 |
| 4-cell, 2026 only | 0.65% | 26.1% | naive 22.9-29.6; honest range ~10-70 |

**Which construction answers which question.**
- Calendar blocks: "if I open at each fixed 60-day boundary". Valid as a block-level frequency.
  Not a start-today probability, and the blocks are not independent attempts because in reality
  attempts chain from whatever equity the last one left.
- Rolling starts: the decision question. The naive interval is about five times too narrow because
  consecutive windows share almost all their trades; the block bootstrap is the interval to quote.
- Chained 60-day-cap attempts (the b2b construction): 28.4% at R 0.55 on 109 attempts. Answers
  "if I re-open immediately after each 60-day failure".
- 2026 only: answers "current regime", but the file holds 311 days and therefore about five
  independent 60-day blocks. Any point estimate from it has an interval wide enough to contain the
  full-sample figure.

Every construction lands between 24% and 31%. Nothing in this data supports 40%, and 2026 is not
evidence of a materially higher 60-day pass rate than 2011-2025.

**Withdraw:** the 40.4% for 2026, and 26.1% as a full-sample figure.

---

## The table

| # | claim | previous figure | correct figure | cause | status |
|---|---|---|---|---|---|
| 1 | B1 minimum position at today's gold | $47.88 = 0.48% of $10k, 0.96% of $5k | $76.09 = 0.76% of $10k, 1.52% of $5k | $47.88 is the median of the last 200 trades of the 2010-2025 file, used as a current-regime proxy; the 2026 file's median stop is 199 bp, 59% wider | corrected |
| 1b | B1 full-sample minimum | - | $43.45 (0.43% of $10k) | full-sample median stop 113.7 bp | confirmed as a 16-year average, not as today |
| 2 | $5,000 produces more passes than $10,000 | 45 vs 39 | 45 vs 39 reproduces; direction confirmed under every rounding convention, but 6 +/- 9.2 is not significant | fixed dollar lot floor is a larger share of a smaller account, so more trades are forced above target risk, attempts resolve faster (127 vs 148 d/pass) and 26% more attempts fit | confirmed in mechanism, not significant in magnitude |
| 2b | breach rate at $5,000 | 4.6% | 19.4% at the 3% daily limit; 3.3% at 5% | the published build's gold `unit` is the risk of a 0.01 lot treated as the risk of a full lot, so gold's floor is 100x too low and forced over-risk never fires | corrected |
| 3 | B1 removal, continuous vs lot | 53.0 -> 55.2 (continuous) vs mixed at $5,000 | continuous: 60.0 -> 59.6, a wash. Corrected lot: pass rate improves +2.4 / +6.7 but days per pass worsens 148 -> 165 and 106 -> 144 | the 53.0/55.2 pair is a lot-floored build mislabelled as continuous; the "worse at $5,000" case is the build with the gold floor error | corrected |
| 4 | two builds differ by 0.4-0.5 points | 35.4 vs 35.0; 64.9 vs 64.4 | both pairs are the same model under two within-day orderings (file order vs Nasdaq-first) | trade ordering is the whole gap; cap boundary 0.0pp, phase-2 daily reset 0.0pp (both agree; would have been 33.6pp), stall placement 0.0pp, stall threshold 0.0pp (both use 0.10) | confirmed, cause identified |
| 5 | 90-day cap leaves the pass count unchanged | same number of passes | calendar throughput is invariant (184-219 d/pass at R 0.55; 105-116 under lot sizing); the pass count is not, moving up to 18% both ways | a cut discards accumulated P&L and restarts at par, so it creates and destroys passes; the two effects nearly cancel at R 0.55 and do not at 0.65-0.80 | corrected |
| 6 | 60-day pass probability | 25.3% / 26.1% / 40.4% | full sample 30.7% [25.4-36.2] at 0.65%, 27.1% [21.9-32.5] at 0.55%; 2026 26.1% with a ~10-70% honest interval | 25.3% is 23/91 calendar blocks on the 3-cell book at 0.65 (reproduced); 26.1% is a 2026 number; 40.4% is an artefact of a five-block pool and is flat across the whole risk grid | 25.3% confirmed for its own construction; 26.1% and 40.4% corrected |
| - | 70% in 60 days | unreachable | unreachable | maximum across every construction is ~31% | confirmed |

---

## What this changes for the decision

1. **$5,000 at 0.65% with the 3% daily limit is not inside the 10% bar.** The correct breach rate
   is 19.4%, not 4.6%. The 4.6% came from a gold lot floor that was 100 times too low.
2. **The 5% daily variant is not an optimisation, it is what makes $5,000 viable.** Same 54 passes,
   same 44.6% per attempt, breach 3.3% instead of 19.4%, 106 days per pass.
3. **A $5,000 account cannot run 0.65%.** At 2026 stop widths the minimum positions imply 0.53%
   (A3), 0.89% (A2), 1.52% (B1) and 0.42% (Nasdaq). The book's effective risk is 1.0-1.5%, and the
   median day already carries 1.87% of minimum-position risk against a 3% daily limit that sits at
   the 90th percentile of daily exposure.
4. **On speed, keeping B1 beats dropping it** once the gold contract is right: 106 days per pass
   with all four cells against 144 without, at $5,000 and the 5% daily limit. Dropping B1 buys 3
   points of per-attempt pass rate and 0.9 points of breach and costs 38% of the calendar. The
   earlier "B1 must be dropped" holds only for the 3% daily variant.
5. **The 90-day cap is neither a help nor a cost.** It does not buy throughput and it does not
   cost passes. The decision about it can be made on other grounds (a real deadline) without a
   simulation penalty either way.

Caveats. Everything above is a hybrid: historical R outcomes priced at today's contract sizes.
The 2026 file is the only same-regime data and it is one year, 663 trades, 311 days. The daily
limit is tested on realised post-trade equity only; an intra-trade path through the floor is not
in these files, and that is the channel most likely to make the breach rates above too low.
