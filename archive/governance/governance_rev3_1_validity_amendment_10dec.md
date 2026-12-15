# Amendment to Governance Revision 3

Revision 3.1, 10 December 2026. Documentary only. Authorises nothing.

Revision 3 was accepted as the current governance record subject to one correction: its eligibility gate conflated evaluation-window provenance with conditional statistical validity. That conflation was mine. Revision 3 required the window's "conditional validity" to be established from provenance, which is a category error: provenance can establish the history of a window, and no amount of history establishes that a p-value is super-uniform under its null.

This amendment does four things: gives the corrected rung 6 wording, explains the distinction, lists the evidence still missing, and states the verdict.

Nothing else in Revision 3 changes. The adopted settings, the eligibility ladder below rung 6, the slot-release rules, the prospective scope from 10 December 2026, the pending cap, the status of the six hypotheses and the nineteen open blockers all stand as written.

---

# 1. Corrected wording for Part 2, rung 6

This text replaces rung 6 of Revision 3 in its entirety.

**6. Verified before access.**

Before any evaluation data is touched, two gates must be independently documented and independently signed off. They are separate requirements with separate evidence, and neither substitutes for the other. A window that passes one and fails the other is not eligible.

**Gate A. Provenance and independence audit.**

Establishes research-history integrity, using only evidence created before the evaluation data were examined. Three findings are required:

  A1. The evaluation window was fixed by a rule or by a date range before its data were examined, and the record of that fixing is dated and precedes the data.
  A2. The window was not previously accessed, inspected, selected, or used to influence hypothesis generation, specification, parameter choices or any other research decision in this programme.
  A3. The provenance record is complete enough to establish the absence of prior programme contamination, with no unexplained gaps in the instrument, date and file history.

Gate A answers a historical question: was this window used before? It does not answer a statistical one. Passing Gate A says nothing about whether any p-value computed on that window is valid. A window can be perfectly untouched and still yield an invalid p-value, because validity depends on the null law and the test, not on the window's history.

Evidence: dated records, file lineage, commit history, register entries, and a named verifier who did not author the hypothesis and did not perform the original research.

**Gate B. Statistical-validity gate.**

Establishes that the proposed test has a defensible conditional-validity justification, established by derivation and stated assumptions rather than by inspection. For hypothesis H_i with p-value P_i, the required condition is

  P_{H_i}( P_i <= u | F_{i-1} ) <= u   for every u in [0,1],

where F_{i-1} is the pre-test information filtration: all prior data on the instrument, all previous test outcomes, the fact that H_i was selected from a larger pool and how, the allocation decisions, and every other piece of information available before the test is run.

Five elements must be documented in writing before access:

  B1. **The null hypothesis H_i as a joint law**, not a marginal statement. What is being assumed about the data-generating process under the null: the conditional mean structure, the conditional variance structure, the dependence across time and across instruments, and the stationarity or non-stationarity admitted.
  B2. **The filtration F_{i-1}**, enumerated, including the selection event that produced H_i. A hypothesis drawn from a search is selected on data, and that selection is part of the conditioning information whether or not it is written down.
  B3. **The test statistic and its null distribution conditional on F_{i-1}**, either derived exactly or bounded. "Approximately normal" is not a derivation unless the approximation is justified for this design.
  B4. **The treatment of dependence and non-stationarity**, pre-specified. If the statistic assumes independent observations and the data are serially or cross-sectionally dependent, the null distribution is wrong and the p-value is not valid.
  B5. **The testing method and its hypothesis-level validity.** If the method is sequential, it must deliver a valid sequential p-value or e-value under F_{i-1}. A nominal p-value at the crossing look is not sufficient merely because the test is sequential.

Evidence: mathematical derivation, stated design assumptions, or a calibration that is itself valid without touching the evaluation data. A named verifier who did not author the hypothesis must sign that B1 to B5 are stated and that the derivation supports the claimed super-uniformity.

**Ordering.** Gate A and Gate B are both satisfied before rung 7. Neither may be established by inspecting the evaluation data. If either gate cannot be established without inspecting that data, the window is not currently eligible, and no amount of subsequent inspection makes it eligible.

**One note on strictness.** The conditional form above is stronger than the adopted online procedure strictly requires. The online FWER result the programme relies on controls the familywise error rate under arbitrary dependence of the p-values, including dependence induced by selection, provided each p-value is valid under its own null in the unconditional sense. Conditional super-uniformity implies that and is therefore sufficient. It is not necessary. Requiring it is defensible as a deliberately conservative internal standard, and that is how it is recorded here. It is not a mathematical requirement of the adopted method, and a hypothesis that failed only the conditional form while satisfying the unconditional one would be a question for the owner rather than an automatic rejection. Stating this matters, because an over-strict gate that cannot be met is a gate that will eventually be worked around.

---

# 2. The distinction, stated plainly

**Provenance is about history. Validity is about the null law.**

Provenance asks: has anyone looked at this data before, and did anything in this programme get chosen because of it? It is answered with dated records and file lineage. It is a factual question about what happened.

Validity asks: if the null hypothesis were true, would a p-value this small arise at most u of the time, conditional on everything known before the test? It is answered with a derivation. It is a mathematical question about a probability statement.

The two come apart in both directions.

A window can be perfectly untouched and still produce an invalid p-value. Fresh data tested with a misspecified null gives a number that looks like a p-value and is not one. If returns are heteroskedastic and the test assumes constant variance, the nominal 5 percent is not 5 percent, whatever the window's history. If the observations overlap, independence is false. If the statistic was chosen after seeing which statistic worked elsewhere, the selection is in the conditioning set.

A window can be contaminated and still admit a valid test. Contamination matters for the hypothesis, not for the arithmetic. If a hypothesis were specified without reference to the window and the null law were correct, the p-value would be valid even if other research had used that data for other purposes. That is why contamination is a separate failure rather than a subset of invalidity. In practice both usually fail together, and in this programme both do.

What each can establish:

- **Documentary provenance can establish** that a window was fixed in advance, that it was not accessed, and that no specification decision depended on it. It cannot establish anything about a distribution.
- **Derivation and stated assumptions can establish** that a statistic is super-uniform under a named null conditional on a named filtration, subject to those assumptions holding. It cannot establish that the data satisfy the assumptions; that is an empirical question about the world, and the honest position is that it is assumed rather than verified.
- **Nothing can establish, without accessing the evaluation data, whether the realised data actually satisfy the null law's assumptions.** That is the unavoidable gap. It is closed by assumption, by design, or by a robustness argument that holds under a class of departures, not by inspection.
- **Dependence, non-stationarity, selection and misspecification** each break the validity argument in a specific way. Dependence makes the null variance wrong. Non-stationarity makes any fixed distributional claim false over the window. Selection puts data-dependent information into the conditioning set. Misspecification makes the nominal level nominal only. Each needs an answer written down before the test, not a reassurance after it.

**Can an untouched window ever satisfy both gates?** Yes, in principle, under a specified model. A window of genuinely fresh observations from a data-generating process whose null law is justified in advance, tested with a statistic whose null distribution is derivable exactly under that law, and with a filtration that contains nothing which breaks the conditional statement, would satisfy both. The simplest such route in this domain is a null under which the statistic's distribution is known exactly rather than asymptotically, with the departures from that null bounded in advance. A conditional model accommodating dependence would also do it if the model were fixed before the data and its adequacy argued rather than inspected.

The obstacle in this domain is that the null law for financial returns is not known. A zero-mean martingale difference is the weakest defensible null, and it is not enough on its own: it does not fix the conditional variance path, and it does not imply that the sign of a return is symmetric, so even a sign test needs an assumption beyond it. That is a real obstacle and not a drafting problem.

No window in our files satisfies both gates. I make no claim that such a window exists anywhere.

---

# 3. Checklist of evidence still missing

Gate A:

- [ ] A dated record fixing the evaluation window by rule or date range, created before its data were examined.
- [ ] An append-only access log showing the window was never accessed. Does not exist.
- [ ] A record showing no specification, parameter or design decision in this programme depended on the window. Fails: the promotion gate in `systems/backlog_prereg.md` is defined on the 2016-2025 window, so the dependence is documented.
- [ ] Complete file and instrument lineage for the window with no unexplained gaps. Partially available; 245 rows contain 2013-2015, and the file inventory is not reconciled.

Gate B:

- [ ] A joint null law stated per hypothesis, before testing. None stated.
- [ ] The filtration F_{i-1} enumerated, including the selection event. None enumerated.
- [ ] A test statistic whose null distribution is derived or bounded conditional on F_{i-1}. None derived.
- [ ] A pre-specified treatment of serial and cross-sectional dependence. None.
- [ ] A pre-specified treatment of non-stationarity, or a robustness argument that holds across the regimes present. None.
- [ ] A sequential method with hypothesis-level validity, if sequential testing is used. None, and the adopted settings already restrict group-sequential use to cases with an established joint null law.
- [ ] A named independent verifier's sign-off on B1 to B5. None.
- [ ] A written argument that the realised data plausibly satisfy the assumptions, made without inspecting the evaluation data. None.

Neither gate is satisfied for any hypothesis in the programme.

---

# 4. Verdict

**No current evaluation window satisfies both gates.**

Gate A fails on the documented record: the 2016-2025 window was never untouched, and the programme's own promotion gate is defined on it. Gate B fails for want of any stated null law, filtration or derived null distribution. Both failures are independent, so closing one would not make the window eligible.

**This correction does not make the programme testable.** It makes the reason for untestability precise. Revision 3 said the window's validity could not be established; that was vague. The accurate statement is that there is no window with clean provenance and no hypothesis with a validity argument, and these are two separate problems with two separate remedies.

The 2016-2025 window remains RESERVED.

Alpha remains 0.05. Uniform allocation over a declared maximum stands. The slot-release rules stand, including the recommendation of no release while no access log exists. The single-look default and the group-sequential and anytime-valid conditions stand. Prospective scope from 10 December 2026 stands. The allocation cap remains pending. The six proposed hypotheses stand at four in final specification form. The nineteen governance blockers remain open.

No backtests, no new cells, no experiments, no parameter optimization, no price-data calculations, no reserved-window inspection, no trading, no historical verdict changes, no allocations, no preregistration, no testing and no blocker closures were performed.
