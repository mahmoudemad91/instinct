# Adaptive testing and multiplicity: what the historical programme can and cannot claim

Audit of item 1 of the brief received 10 Dec 2026 02:39 (Telegram 87986350). Documentary work only: no backtests, no parameter optimisation, no holdout inspection. Every claim below is traceable to a row in `trial_ledger-3111c0ea.csv`, to one of the nine attached project documents, or to a named paper.

---

## 1. The answer in six lines

1. Dynamic Bonferroni is not a valid FWER procedure when the family size is a function of the results. The arithmetic works; the randomness of the count is what breaks it.
2. The historical programme's family size was a function of the results. The record shows it directly, not by inference.
3. Optional stopping is *not* the defect here. Under a fixed family with a fixed Bonferroni threshold, early stopping costs nothing in FWER. It becomes fatal only in combination with a running threshold, which is the case in this record.
4. None of the four procedures you listed is available retrospectively. Three of them require a commitment made before the results were seen, and that commitment was not made.
5. The honest statement is that the historical verdicts are selection-biased, that the 4.3 bar is a per-verdict threshold and not a 5 percent programme guarantee, and that the trial count of at least 6,654 is a lower bound on a correction that cannot now be completed.
6. One of the four procedures can govern the next cycle, and only if the family is closed now and never extended. That is stated in section 6 as a commitment, not a claim.
7. The family for any 2016-2025 claim is larger than the number of new cells. The window itself was read 116 times before this cycle began, and those reads belong in the correction. Section 3.5 gives the arithmetic and the limit.

---

## 2. The record shows the family was not fixed

A fixed-family correction requires that the set of tests be settled before any of their results is seen. This programme did not operate that way. The practices below are each documented, with the row that documents them.

| Practice | Where it appears | Why it breaks a fixed-family correction |
|---|---|---|
| Hypothesis generation driven by results already seen | The 13 cells in the new universe were written after reading all 764 ledger rows. T704 to T713 (the carry-to-trend trio, the PIT rank family, the quintile sort) were written after the direction document was read. T566 was a proxy instrument chosen because the named one was unavailable. | The hypotheses that exist are the ones the data suggested. The count is a dependent variable. |
| Adaptive expansion of the family mid-run | T543 stated 126 cells across 14 instruments. T549 then ran 333 cells across 37 instruments, extending coverage because a lead had appeared. T550 then ran a 189-cell mirror arm to test that lead. T525's nine yen cells were found *inside* the grid and only later restated at T758. | The number of tests grew because of what the earlier tests showed. The final count was unknown at the start and unknowable from the start. |
| Screening on the evaluation window | T528 is a parameter screen on the live book, run on validation 2016-2025, across 12 width and exit combinations. T537 is a pre-screen of three candidate mechanisms on the same data. | A screen that reads the evaluation window makes the later verdict on that window a selection from a larger set, not a single test. |
| Criterion changed after a result | T645 replaced the previous promotion bar with a new one. T666 states in its own first line that the pass bar was amended after seeing a result. T708 and T711 established that the median gate was defective in both directions and replaced it. T728 added a geometry test after T726. | Changing the test statistic after seeing the number is the clearest form of adaptive testing. The old verdicts and the new verdicts are not comparable and cannot be pooled into one family. |
| Data-dependent continuation and closure | Families were closed on the night they were run (T515, T574, T575 to T599). A family was extended when it produced a lead (T549) and abandoned when it did not. | Stopping or continuing on the basis of the result is what an alpha-spending or online procedure exists to price. Here it was unpriced. |
| Post-hoc withdrawal of examined results | T575 withdrew 24 rows after a look-ahead defect was found in the stored gate series. | A withdrawn test is still a test that was run and read. Removing it from the count understates the family. The register in the companion document keeps these in the count for exactly this reason. |
| Repeated inspection of the same window | The 2016-2025 window was read at T483 onward for the two-leg book, at T528 for the screen, at T557 for the cut comparison, at T646 for the ordinary-day audit, at T722 for the rank form, at T733, T746 and T749 for the three-window verdicts, and at T754 to T759 for RSI(2). | Each read is an opportunity to learn from that window. The window is no longer a holdout for any family that was tested on it. This is item 4's first question and is answered in the appendix of the hypothesis audit. |

One point deserves emphasis because it is the one that would have been avoidable. The 764-row ledger is itself a catalogue of 764 opportunities to notice a pattern. Any hypothesis written after reading it is, in the technical sense, a hypothesis generated from the data. That does not make the hypothesis wrong. It makes its p-value wrong, and it makes the count of tests larger than the number of cells that will be run.

---

## 3. Dynamic Bonferroni: the arithmetic

### 3.1 The procedure as described

Recompute the threshold from the current count: reject test *t* if its p-value is at most alpha divided by M_t, where M_t is the number of tests so far.

### 3.2 What it protects when M is fixed

If M is fixed and known before the first test, the union bound gives

    P(any false rejection) <= sum over tests of (alpha / M) = alpha.

This holds for any dependence between the tests. It is the strongest thing Bonferroni offers and the reason it is still the default.

### 3.3 What it does when M grows

If M_t increases with t, the total permitted error is the sum of the running thresholds:

    sum over t of (alpha / M_t) = alpha x H(M)

with H the harmonic number. With one new test per step:

| Tests run | Total permitted false-positive probability |
|---|---|
| 5 | 0.114 |
| 13 | 0.159 |
| 14 | 0.163 |
| 26 | 0.193 |
| 50 | 0.225 |
| 100 | 0.259 |

The nominal 5 percent becomes 16 percent over the 13 cells you intend to run and 26 percent over 100. The error is not a rounding matter.

There is a sharper version of the same point. The first test under this rule has M = 1, so its threshold is alpha itself. A programme that starts with one test and grows has given its earliest tests the laxest thresholds, and those are exactly the tests whose results drive what gets tested next.

### 3.4 Where the break actually is

The arithmetic above assumes M_t is a *random variable* determined by results. That is the only case where the rule fails. Two cases that are often confused with it are fine:

- **M known in advance.** If you commit before the first test to running 13 cells and set 0.05/13 from the start, the fact that you *call* the count "current" changes nothing. That is fixed Bonferroni and it is valid.
- **M known in advance but tests added later.** If you commit to 13, run 13 at 0.05/13, and then add a 14th at 0.05/14, the 14th is not covered. The family guarantee covers the 13 and only the 13.

So the failure condition is precise: **a threshold recomputed from a count that the results can change.** In this programme the count was changed by the results in at least five documented ways (T549's expansion, T550's mirror arm, T645's new bar, T666's amended bar, T708 and T711's replaced gate). The dynamic rule was therefore invalid here, and no arithmetic rearrangement repairs it after the fact.

### 3.5 The family includes the window looks, not only the cells

This section was added after the holdout-provenance sweep reported at 02:41.

The correction above counts hypotheses. A 2016-2025 claim is also a claim about a *window*, and the window has been read before. The sweep found 116 of 764 ledger rows reporting a statistic on 2016-2025, 84 naming it, 61 calling it held out, 25 calling it validation, and the promotion gate itself defined on it. Those reads are tests against the same data with the same instruments. A correction that counts the new cells and ignores the prior reads is correcting the smaller of the two numbers.

The arithmetic, for a family of 6 new cells:

| Family | M | Threshold, one-sided 5 percent |
|---|---|---|
| The 6 new cells alone | 6 | 2.394 |
| 6 new cells plus the 116 window reads | 122 | 3.346 |
| The historical documented count | 6,654 | 4.328 |

So the choice for the next cycle is between two defensible statements and one indefensible one:

- **Defensible, closed family on a fresh window:** six cells at 2.394. The guarantee is real for those six tests. It is only available if the evaluation window has not been read, which on this data it has.
- **Defensible, closed family on the spent window:** six cells plus 116 prior reads at 3.346. The guarantee is real and it is a guarantee about *these six tests given that this window has already been searched 116 times*. It is the honest version of a re-read.
- **Indefensible:** six cells at 2.394 evaluated on a window read 116 times, reported as out-of-sample. This is the inheritance error in a new costume: the number of tests is understated, so the threshold is too lax, and the description of the window is wrong as well.

**What this correction does not do.** It does not remove the structural problem the sweep identified. The 13 hypotheses were generated from a record that is full of window outcomes on the same instruments, so where a hypothesis rests on the record disagreeing with the literature, the record's disagreement is itself a measurement on the evaluation window. Counting 116 prior looks prices the *search*, not the *generation*. A family generated from a searched window starts with a lower prior probability of containing a true effect, and no multiplicity correction restores that prior. It is a property of the set, recorded as such, and it is why the register carries `eval_window_prior_reads` on every cell rather than only on the family.

**What it does to the practical decision.** The ten-year window is still the better-powered choice: the corrected threshold rises from 2.394 to 3.346 while the observations rise by a factor of 3.3, so the required edge ratio for a daily cell falls from 0.116 on a three-year window to 0.067 on the ten-year one. Section 10 of the hypothesis audit shows that table. Being better powered is not the same as being out of sample, and the two must not be conflated in the write-up.

---

## 4. Optional stopping: what it does and does not break

You listed optional stopping as one of the reasons a historical verdict cannot inherit the guarantee. The precise position is worth stating, because it changes what the repair has to be.

**Under a fixed family with a fixed threshold, optional stopping does not inflate FWER.** Each test is conducted at alpha/M. If you stop early because a test passed, the probability that *some* test in the family falsely passed is still bounded by the sum of the per-test levels, by the union bound, whatever the stopping rule. What early stopping does damage is the *estimate*: the effect size of the test you stopped on is biased upward, and the reported statistic is no longer unbiased for the effect.

**Under a running threshold, optional stopping is fatal.** The stopping rule selects the tests that ran while M was small, which are the tests with the laxest thresholds. The harmonic sum in 3.3 is then not just an upper bound on error, it is an achievable error, because the process can be arranged to stop after the laxest tests.

In this record the stopping behaviour is visible (families closed the night they were run, extended when a lead appeared) and the threshold was recomputed from the count. The combination is the invalid one. The single practice of "stop when you have an answer" is not, on its own, what removed the guarantee.

This matters for the repair. If the next cycle closes its family and fixes the threshold, early stopping is permitted and does not need a spending function. If the next cycle keeps a running count, no stopping rule saves it.

---

## 5. The four procedures against the conditions that actually hold

Conditions are listed first, then each procedure is scored against them.

The conditions a valid procedure needs, in the abstract:

- **C1.** The set of hypotheses is fixed before any of their data is examined, or the procedure explicitly prices the cost of adding hypotheses.
- **C2.** Each hypothesis's error budget is committed before its result is known.
- **C3.** The number and timing of looks at each hypothesis is fixed in advance, or the procedure prices additional looks.
- **C4.** The dependence structure between tests is either arbitrary (and the procedure is valid under arbitrary dependence) or known.

| Procedure | Controls | Needs | Valid under adaptive family size? | Available for the history? |
|---|---|---|---|---|
| Fixed maximum family size (Bonferroni at a pre-declared M_max) | FWER at alpha for a closed family of at most M_max tests, under any dependence | C1, C2. M_max declared before the first test. | No. Adding a test beyond M_max voids the guarantee for the family. | No. The final size is unknown and, on the evidence, at least 6,654. A cap cannot be declared retrospectively. |
| Alpha spending / group sequential | Type I error for **one** hypothesis across a fixed set of interim looks, via a pre-specified spending function | C2, C3. Spending function and look schedule fixed in advance. It does not address multiplicity across hypotheses on its own; it must be combined with a family correction. | It is not a multiplicity procedure, so the question does not apply cleanly. It handles looks, not tests. | No. Looks were nightly and data-dependent. There is no pre-specified spending function, and one cannot be invented after the looks happened. |
| Online FWER control (alpha-wealth procedures: alpha-investing and its generalisations) | Error rate over an *arbitrary, possibly infinite, adaptively ordered* sequence of hypotheses. Alpha-investing controls the expected proportion of false discoveries (mFDR); the generalised alpha-investing family gives familywise-type control. | C2 only. Each hypothesis's level must be set, and its alpha-wealth spent, before its p-value is seen. Wealth is finite and is not replenished for free. | **Yes. This is the only class built for it.** | No, for the past: the levels were never committed before the results. **Yes, for the future**, which is the only place it can be used. |
| Dynamic Bonferroni (threshold = alpha / current count) | Nothing, when the count is a function of the results. Equal to fixed Bonferroni when the count is fixed in advance. | C1 with a count that cannot move. | No. Section 3.3 gives the arithmetic. | No. |

Two consequences follow directly.

The class that matches the problem, online FWER control, is also the class that cannot be applied backwards. Its validity comes from spending a budget *before* seeing each result. The historical tests were run with no budget, so there is no budget to spend and nothing to reconstruct. This is not a limitation of effort or of data availability. It is a property of the procedure.

The class that is easy to apply backwards, fixed Bonferroni at a large M, requires an M that was never declared and cannot now be recovered. Section 7 of the register document shows why: the count is known only as a lower bound.

---

## 6. What can be claimed, and by whom

### 6.1 Statements the programme may make about the history

- "The programme examined at least 6,654 distinct trials and applied a 4.3283 promotion bar derived from that count under a Bonferroni-style correction."
- "That count is a lower bound. The true number is larger and is not recoverable."
- "Because the family size changed in response to results, the correction is not a valid FWER procedure for the programme as a whole. The bar is a per-verdict threshold, not a 5 percent guarantee."
- "Verdicts reached under different bars (before and after T645, T666, T708, T711) are not a single family and cannot be pooled into one correction."
- "Any verdict produced on a window that had already been read for selection is a selection, not an out-of-sample confirmation."

### 6.2 Statements the programme may not make

- "The programme is significant at the 5 percent level after correcting for 6,654 trials." The correction was not validly applied, so the number does not carry the meaning the sentence needs.
- "The family is FWER-controlled." It is not, and no re-derivation makes it so.
- "The 13 new cells inherit the 4.3 bar, so their verdicts are programme-level significant." They inherit the bar as a threshold. They do not inherit a guarantee.

### 6.3 The guarantee available to the next cycle

A real FWER guarantee is available for the next cycle, and it costs one commitment: **close the family before the first cell is run, and never extend it.**

Concretely:

1. Declare the family: the cells that will be run this cycle, by cell ID, before any of them is run. The hypothesis audit retains 6 cells (N101 to N105 and N501) from the 13, and removes 7 as underpowered. If the evaluation window is one that has already been read, the family also carries those prior reads: 122 rather than 6 on 2016-2025, which is section 3.5. Both numbers are declarable and neither is large; a declared family of either size is a strength, and an undeclared one is the defect.
2. Set the threshold once: alpha divided by M_max, held constant for every cell in the family. No recomputation.
3. One look per cell. If a cell needs an interim look, that is an alpha-spending design and must be declared with its spending function before the first look.
4. Any hypothesis generated after this point is not in this family. It goes into an online procedure with its own recorded alpha-wealth spend, under its own label, and is never pooled with the closed family's verdicts.
5. If a cell is withdrawn after its result is examined, it stays in the count. If it is replaced, the replacement is a new cell and the family grows, which voids the guarantee for the whole family and must be recorded as such.

Point 5 is where the historical programme failed most often, and it is the cheapest one to hold to. A withdrawn result is still a result.

### 6.4 What the guarantee costs, and how it differs from the historical bar

The historical bar is a one-sided 5 percent Bonferroni threshold: t = Phi^-1(1 - 0.05/M). At M = 6,654 that is 4.3283, which reproduces the ledger's figure exactly and confirms the formula the programme was using.

At M_max = 6 the same formula gives **t = 2.394**. That is the number that carries a genuine 5 percent familywise guarantee for a closed family of six, and it is much laxer than 4.3283. The difference is not a loosening of standards. It is the arithmetic of having actually closed a family instead of carrying 6,654 tests that were never closed.

The trap to avoid is applying 4.3283 to the new cells. That number is the threshold for a family of at least 6,654, and using it on six new cells would be the inheritance this audit says is invalid: it would dress a six-test family in the clothes of a six-thousand-test one. Either the new cells are their own closed family at 2.394, or they are part of the historical family at 4.3283, and they cannot be the second without the historical family being closed, which it never was.

There is a real cost to the smaller number, and it should be named. The 13 new cells were generated by reading the historical record, so they are not a priori hypotheses. A closed family of six that was suggested by a 6,654-test search has a lower prior probability of containing a true effect than six hypotheses written before any data were seen. The FWER guarantee is real but it is a guarantee against the six tests being run, not against the six hypotheses having been chosen well. Section 7 of the hypothesis audit shows both bars in the power table so the choice is visible rather than assumed.

---

## 7. What would have been required

For the record, so that the same defect is not rebuilt:

1. A pre-registration timestamp and a hash of the specification, per cell, before the data are touched. The programme has this for some cells (the 78 preregistered rows) and not for others (438 run rows, 24 withdrawn).
2. A declared maximum family size, fixed at the start of the family and not revised.
3. A declared number of looks per cell.
4. A rule for what happens when a cell is withdrawn or replaced, written down before the first withdrawal. The rule the register adopts is that withdrawal never removes a cell from the count.
5. A single statistic per cell, fixed before the run, with any change recorded as a new cell rather than an amendment. T645, T666, T708 and T711 are the four places this was not done, and each is a place where the family's meaning changed silently.

---

## 8. References

Each was retrieved and checked during this work; URLs are as returned by the search tool.

- Foster, D. P. and Stine, R. A. (2008). Alpha-investing: a procedure for sequential control of expected false discoveries. *Journal of the Royal Statistical Society: Series B*, 70(2), 429-444. https://doi.org/10.1111/j.1467-9868.2007.00643.x
- Generalised alpha-investing: definitions, optimality results, and application to public databases. https://arxiv.org/abs/1307.0522
- Online control of the familywise error rate. *Statistical Methods in Medical Research*, 2021. https://doi.org/10.1177/0962280220983381 (preprint: https://arxiv.org/html/1910.04900v2)
- Lan, K. K. G. and DeMets, D. L. (1983). Discrete sequential boundaries for clinical trials. *Biometrika*, 70(3), 659-663. https://doi.org/10.1093/biomet/70.3.659
- Lan, K. K. G. and DeMets, D. L. (1994). Interim analysis: the alpha spending function approach. *Statistics in Medicine*, 13, 1341-1352. https://doi.org/10.1002/sim.4780131308
- Harvey, C. R., Liu, Y. and Zhu, H. (2016). ... and the cross-section of expected returns. *Review of Financial Studies*. https://doi.org/10.1093/rfs/hhv059 (cited in the literature note; the t > 3.0 hurdle there is the same argument applied to a fixed but very large family)
- Bailey, D. H. and Lopez de Prado, M. (2014). The deflated Sharpe ratio. *Journal of Portfolio Management*, 40(5), 94-107. https://doi.org/10.3905/jpm.2014.40.5.094

The last two are included because they are the standard published answer to "how large does a t-statistic need to be when you have searched a lot", and both reach the same conclusion this audit reaches by a different route: the hurdle rises with the search, and a hurdle computed from a search that is still growing does not settle.
