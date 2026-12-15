# Research roadmap

Version 1.0, 13 December 2026. Companion to `04-AUDIT-FINDINGS-v1.2.md` and `06-COST-VALIDATION.md`.

This is the forward plan. It is written after the audit, not before it, so it says what the programme has learned rather than what it hoped to find. It contains no view on whether to fund a challenge; that is the user's decision and it does not belong here.

## The position the roadmap starts from

Four things are now established and everything below follows from them.

1. **Nothing in 34 families clears the gate**, and on an honest fill the best family's 60-day ratio is 0.221, against a bar near 2.0.
2. **The two families the programme ranked highest are void on execution, not on edge.** The FX relative value cross nets -0.0036R and the index cross -0.0768R once stops are filled where the market actually filled them.
3. **A model-free bound caps what any risk setting can achieve on this book.** At 1 percent risk, at most 51.5 percent of blocks over the full span ever reach the 13R the target requires.
4. **Four published claims were withdrawn in one day**, two by the coordinating agent and two by the auditor, and all four were basis errors rather than arithmetic errors.

---

## 1. The basis-error class, and the rule that prevents it

This is the first item because it is the only one that improves every future result rather than one family. The four retractions share one shape: a number taken from one context and compared against a figure from a different book, price level, granularity or basis, with no check that the two shared one.

| retracted claim | the comparison that failed | the check that would have caught it |
|---|---|---|
| the gold charge is 2 to 2.9 times the measured spread, so the discrepancy dissolves | a dollar-per-ounce charge converted at one gold price, against a spread measured across a sample spanning $1,200 to $3,725 | convert a fixed dollar charge at the price of each date in the sample, not at one price |
| the Nasdaq cell must be recomputed on spread only | a spread estimate compared against a spread-plus-commission estimate from a different source | read what the existing document says the figure represents before correcting it |
| the anchor row is internally inconsistent | a row from one book compared against a ratio belonging to another book | check that the row states the statistic being tested; if it does not, the row is unverifiable, not false |
| 68.9 percent pass at 1 percent risk | a dispersion derived by dividing by a ratio, compared against a per-trade dispersion on a different trade count | run a bound that does not use a dispersion estimate before running any simulation |

### The rule, stated operationally

**Every quantity carries its basis, and no two quantities are compared until both bases are written down and shown to match.** In practice that is four habits, in the order they should be applied.

1. **Declare the basis next to the number, not in a footnote.** A basis has at least these parts: the unit (R, basis points, percent of balance, dollars), the aggregation (per trade, per block, mean of reciprocals, median), the population (which book, which instruments, which window), the price or rate level if the quantity depends on one, and the construction (which engine, which bar granularity, which fill). A number without those is not comparable to anything.
2. **Before any comparison, ask which of the two bases could differ, and check that one first.** The four failures above were all detectable by naming the differing element: price level, figure definition, book identity, trade count.
3. **Prefer a check that does not share the assumption.** This is the habit that actually catches the class, because a check built on the same assumption cannot fail. Three such checks now exist in the programme and each should be a standing gate:
   - the **model-free bound** for any pass-rate claim, counted in the ledger, no distribution and no simulator;
   - the **measured spread** for any cost claim, as against a declared or modelled one;
   - the **second independent implementation** for any quoted result, which is the user's own rule and is what surfaced the stop-fill defect.
4. **Re-derive any number that came from dividing by another number.** A quantity produced by division and then reused as a physical parameter has no interpretation. That is exactly how 18.446R was created and then treated as a dispersion.

### What this means for how work is reported

A result is not reportable until it carries its basis, its sample window and the check that does not share its assumption. In this programme that would have prevented all four retractions and, more importantly, it would have prevented the two voided families from being ranked first for as long as they were.

---

## 2. The fill convention, declared in every future result

The stop-fill defect was not a costing error and not a statistical one. It was an undeclared execution assumption, and it changed a family's sign. Every future result therefore declares its execution model, as a required field rather than a note.

### The declaration

| field | values that must be stated |
|---|---|
| engine and data | minute archive, daily bars, tick, and the vendor |
| stop test | high and low of each bar, or the close only |
| fill level | the stop level, the worse of the level and the bar open, the first minute close beyond the level, or a modelled slippage |
| target test and fill | the same four questions |
| entry day | whether the stop is tested on the bar the position was opened |
| share of trades at exactly +/-1R | reported always, as a diagnostic, see below |
| session and timezone | which session defines the bar, and the rollover time |

### The data the programme actually has, instrument by instrument

| instrument | intrabar data | consequence |
|---|---|---|
| the eight FX pairs | minute archives | full treatment available |
| XAUUSD | minute archives | full treatment available |
| NSXUSD, SPXUSD, JPXJPY, UKXGBP, GRXEUR | minute archives | full treatment available |
| ES, NQ, RTY (continuous futures) | none | only the daily-bar convention; treat any result on them as provisional |
| WTI, Brent | not established | treat as provisional until checked |

The rule that follows: **use intrabar data wherever it exists, and where it does not, say so and treat the result as provisional rather than quoting it as measured.**

### The diagnostic that came out of the audit

A capped stop is a symmetric truncation, so it suppresses data errors in both tails as readily as it suppresses slippage. The month-end family carried a print of +331.09R, implying a 273 percent move in ten sessions, which the cap booked at +1R and made invisible. **A high share of trades at exactly plus or minus one R is a data-integrity warning, not evidence of a clean bounded distribution.** It should be reported with every result, and any family above roughly a third should be re-read before it is quoted. The book cells sit between 30 and 55 percent and the cause there is the fill level, but the diagnostic is the same and it is cheap.

---

## 3. What is actually left to test, with its honest expected value

Ordered by expected value, not by interest. Expected value here means the chance the test changes what the programme knows, multiplied by how much it would change.

### 3.1 The Nasdaq cell's cost basis. High value, cheap, do it first.

The leading candidate. Its recorded cost of 0.0520R at a 37 bp median risk distance implies an all-in of 1.92 bp, while `02-COSTS.md` states 1.1 bp. If 1.1 is right the net is 0.236R rather than 0.2140R, so the published figure is conservative. Settling this costs one measurement and it either confirms the only surviving candidate or weakens it. Its other weakness, a 26-trade-per-60-day sample, cannot be fixed by measurement.

### 3.2 Metals and energy relative value, nine pairs. High value, genuinely untested.

This is the one block the audit could not classify. The fill note records a test-period ratio of +0.715 for the nine-pair book and marks it SUSPECT, not re-measured. It is the only family in the record that is neither void nor resolved, and the metals block has minute data available for XAUUSD at least. Worth re-measuring under the honest fill before anything is built on it. Expect it to fall: every other daily-close spread family did.

### 3.3 Options expiry week. Moderate value, and the honest question is narrower than the record's.

It stands at +0.0215R with a ratio of 0.221 over the decade and 0.371 over the recent window, and it is the best surviving ratio in the programme. But it replicates on only eight of fourteen instruments, and more than half the mean comes from NSXUSD and JPXJPY. So the question is not "is there an expiry-week effect" but "is there a US and Japanese index effect, and is it the same mechanism or two different ones". That is a smaller and more answerable question, and it needs a ratio near 2.0 rather than 0.221 to be useful, which no amount of re-framing will supply.

### 3.4 Month-end. Low value, and the reason is trade count.

It stands at +0.0150R after excluding one bad print, with a median of +0.2620R and a 5 percent trimmed mean of +0.0720R. It has 27 trades per 60 days, which at 0.25 percent risk is 0.61 percent a year. The constraint is the calendar: there are only twelve month-ends a year and no construction changes that. More history would tighten the estimate without changing what it can deliver in 60 days.

### 3.5 The two FX book cells. Low value, and only a re-run can speak.

A1 and A2 have edges of +0.0237R and +0.0172R, and their one-minute fill error is 15 to 20 percent and 10 to 15 percent of that. Both already die on a 1.0 basis point slippage charge. A re-run would settle the fill but not the cost, so it is unlikely to change a verdict. Worth doing for the record rather than for a decision.

### 3.6 The gold cells. Low value.

Three cells, all quotable, all either dead on slippage or down to 0.31 bp of headroom, and all made worse by the price-corrected gold charge. No test is needed to reach a verdict.

### 3.7 The two mechanisms that are falsified, recorded so nobody rebuilds them

| mechanism | why it is closed |
|---|---|
| the FX and index relative value cross, including the wider universe | void on execution, -0.0036R and -0.0768R on minute data, before any cost question. The wider universe was the record's one named route forward and it inherits the same fill, so it is closed too |
| partial targets on the relative value construction | every partial target is negative under an honest fill, -0.037R at 50 percent of the stretch and -0.084R at 25 percent. The monotone improvement that was reported was the optimistic stop locking in small wins against understated losses |

Also closed, and worth recording for the same reason: the carry-as-edge test in F22 is pre-registered and deliberately unrun, because the family is void on fills and there is no surviving edge for a carry exposure to explain.

---

## 4. What data would be needed to go further, and what it would buy

The honest answer is that no plausible data purchase closes the gap, and the roadmap should say so rather than imply otherwise.

**More instruments in currency space buys nothing.** Eight pairs on seven currencies span six independent degrees of freedom, so the 28 combinations were never 28 bets. A twenty-currency universe would raise the ceiling from six to something larger but the record's own arithmetic already showed the marginal pair is weaker, and the whole block is void on fills.

**More instruments in index space buys little.** The five valid index pairs span three markets and one style factor, so the ceiling is about three and the effective count about two. The measured index pair is void on fills.

**Intrabar data for the futures would buy a fair test of the ES and NQ pairs**, which currently can only be run on daily bars. That is worth having for completeness, but the one index pair that could be measured properly came out at -0.0768R, so the prior is poor.

**Longer history buys precision, not edge.** The programme already has 97 blocks and uses 60. Using all 97 would tighten every estimate by about a quarter, which matters for a ratio near the bar and not at all for a ratio of 0.221.

**What would actually be needed is a different question, not more data.** The best surviving ratio is 0.221 and the bar is near 2.0, so the programme needs an edge about nine times larger per unit of risk, or about 80 times the trade count at the same edge. Neither is a data-acquisition problem. The productive direction is a different class of signal, not a larger version of this one, and the roadmap should not pretend that more of the same instruments is the path.

---

## 5. The acceptance gate, unchanged

The gate is the user's and it is not the roadmap's to move.

A candidate passes only if, **on the same portfolio in the same simulation**:

1. P(both phases complete within 60 calendar days) >= 0.70;
2. P(breach of either loss limit) < 0.10;
3. both measured on the verified account rules, with phase 2 opening a fresh account at the initial balance, so the target is additive at 13.0 percent;
4. the fill convention declared and honest, with intrabar data used wherever it exists and the entry-day stop tested;
5. slippage and financing charged, with financing measured rather than modelled where a swap rate can be obtained;
6. costs marked measured, modelled or assumption, with no modelled cost described as measured;
7. two independent implementations agreeing before any number is quoted;
8. the sample window stated with every figure, and a model-free bound computed before any simulation;
9. audited more than once, by different hands.

### What would have to be true for a candidate to pass

Working back from the gate, in the order the constraints bind:

- **A 60-day ratio near 2.0 at the book's own dispersion.** That is what the barrier arithmetic requires for a 70 percent pass rate with breach under 10 percent. The record's working figure of 1.9 was reached by a circular route but it is approximately the right number, which is the one thing about it that survives.
- **Or a bound that permits it.** At 1 percent risk, at most 51.5 percent of blocks over the full span reach the 13R target, so a candidate must be a book where a far higher share of blocks reach it. That means roughly doubling the edge per block, not raising the risk.
- **Enough independent bets to make the ratio stable.** The bound is a ceiling on the pass rate, so a candidate near it has no margin for the sampling error on a ratio estimated from 97 blocks, whose standard error is about 0.11.
- **No dependence on a tail.** Six of the seven families the record called fat-tailed were indistinguishable from noise once multiple testing was accounted for, and the one that survived did so because it was the best of 1,193 trials.

Stated plainly: a candidate must be a book with roughly twice the edge per block that the best surviving family has, on a ratio near 2.0, with an honest fill and charged financing, and it must survive a bound that needs no simulator. Nothing in the record is within an order of magnitude of that, and the roadmap's job is to say so before anyone spends money on the next iteration.

---

## 6. What the programme has learned

Four things, and they are worth more than the 34 closed families.

1. **A result that improves monotonically in a direction it should not is a defect signal.** That is what exposed the stop-fill convention, and it was found by the research loop itself rather than by an outside reader.
2. **An undeclared execution assumption can change the sign of a result**, and a cap can hide a data error as readily as it flatters a fill. Both were true of the same convention.
3. **A check built on the same assumption as the thing it checks cannot fail.** The model-free bound, the measured spread and the second implementation are the three checks in this programme that do not share an assumption, and each one found something.
4. **The most expensive errors were basis errors, not analysis errors.** All four retractions were a number compared against a figure from a different book, price level, granularity or basis. That is a process failure with a process fix, and the fix is section 1 of this document.
