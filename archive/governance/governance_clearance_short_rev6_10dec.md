# Governance clearance: the nineteen blockers, short form, Revision 6

10 December 2026. Documentary only. Authorises nothing.

One file in five parts: findings, the corrected short form, the change log, the final status, and what the held documents cannot settle.

**Verdict, unchanged: clearance is blocked by both missing evidence and unresolved mathematical validity.** Each is independently sufficient and neither repair touches the other.

---

# PART 1. Findings

## 1.1 The theorem was stated as a necessary condition, and its failure as proof of invalidity

Two errors in one paragraph of Revision 5, section 2.8.

**"Only if both hold."** Theorem 1 at `11_alpha_spending_specification_10dec` section 4.2 is a sufficient-condition result: if C1 and C2 hold, the familywise error rate is at most alpha, by a union bound over true nulls. It establishes nothing in the other direction. Revision 5 wrote that the rate is at most alpha "for this programme only if both hold", which turns a sufficient condition into a necessary one.

**"The inner tests are not valid."** Revision 5 wrote that uniform fixed-M allocation delivers the guarantee "whenever the inner tests are valid, and the inner tests are not valid, so the programme has no guarantee today". The first half is right. The second infers mathematical invalidity from the absence of a validity argument, which does not follow: a condition not yet established may hold or fail. What is established is that C2 has not been shown for any hypothesis here, so the guarantee cannot be claimed.

The corrected wording is in 2.8 and is narrower than Revision 5's. What does not change: C2 is not established for any hypothesis, and it is the same condition Gate B identifies from the window side. The conclusion stands; only the reason is now stated correctly.

## 1.2 Blocker 16 goes back to open

**The source, verbatim.** `09_governance_audit_10dec` section 7, row 16:

> | 16 | Adoption of Alpha-Spending with a declared gamma sequence as the register's procedure | His decision | Approval of section 4, with the wealth ledger and the per-cell fields |

The type is a decision of his. The clearing requirement is his approval of section 4 together with the wealth ledger and the per-cell fields. Section 4 of the same document runs 4.1 to 4.12: the procedure, its error criterion, the allocation rule, four assumptions, dependence, adaptive generation, conditional super-uniformity, repeated looks, the register recording in 4.9 where the ledger and five fields are named, the rejected candidates, the relationship to the closed family, and the guarantee-today answer.

**What he approved.** At Telegram 12:36 today: "I approve B / B / A-with-conditional-B as the governing settings for future hypotheses." The three choices were the slot sequence, the release setting and the inner-testing setting. `adoption_record_and_cap_10dec_rev3` Part 1 records the same approval as the governing settings: alpha 0.05, uniform allocation over a declared maximum, release only before data access with reason, decision and authoriser, single look by default, group-sequential only with an established joint null law, anytime-valid only with a valid method, prospective from 10 December 2026.

That fixes the allocation family, the release setting and the look policy. It does not approve section 4 as the register's procedure and does not mention the wealth ledger or the per-cell fields.

| Item | State |
|---|---|
| 1. Approval of the statistical settings | **Given**, quoted above |
| 2. Approval or adoption of the complete register procedure | **Not recorded.** Nothing held approves section 4 as the register's procedure |
| 3. Implementation of the register, ledger and per-cell fields | **Does not exist.** `11` section 13 item 9: "The schema is a specification, not an implementation" |
| 4. Declaration of the maximum and the resulting gamma sequence | **Not done.** M is undeclared, which is blocker 11, and 1/M cannot be written before M |

Blocker 16 is OPEN, type his decision.

**What Revision 4 and Revision 5 each got wrong.** Revision 4 required a formal adoption "in those terms", a naming ceremony I invented and correctly withdrew. Revision 5 then over-corrected: having removed the invented ceremony it also removed the approval requirement the row states in plain words, and reclassified the blocker on the strength of that removal. The narrow position is the right one. No naming ceremony is required, because the row asks for a procedure to be the register's procedure and not for a particular name. His approval of section 4, with the ledger and the fields, is required, because the row says so.

The classification has moved twice today and stops here, because both halves of this one are quoted rather than argued: the clearing column above, and the approval above.

## 1.3 The ledger, exact, and one premise in the brief the record does not support

Revision 5's ledger paragraph was right in direction and imprecise in three places: it used "live allocations" for the count that fixes every quantity, it stated the lapse rule in a form that only holds for multi-look designs, and it asserted an approved no-reallocation policy.

**The premise that fails.** The brief refers to "the owner's approved no-reallocation/no-recycling policy". There is no such approval. He approved "release before data access only", which is the setting under which a slot can be recovered. `11` section 7.5 rule R* item 4: "It may be charged again, to at most one later hypothesis, and the ledger records both uses against the slot." And at Telegram 13:55 today he wrote: "The programme permits replacement of a hypothesis released before data access."

Two different operations are both called recycling and must not be merged. `09` section 4.3's "no reward and no recycling in the base procedure" means the wealth of a rejected hypothesis is not redistributed to a later one, which is the Online Fallback variant and is not in force. `11` section 7.5 permits a released slot to be charged again, which is release. The no-release configuration exists, `release_rule = "none"`, and it is my recommendation in `adoption_record_and_cap_10dec_rev3` Part 3 for one reason: there is no access log, so a release could not be audited. A recommendation of mine is not a policy of his.

**What is unresolved.** `release_rule` is a global immutable field that must be set before the first registration. No register exists, so it is unset, and the record does not say which value is in force.

**The lapse rule, corrected.** `11` section 3.2 clause (vii): "A hypothesis that rejects at its first look consumes only alpha_i f_i(t_{i,1}) at the boundary and is still charged the whole alpha_i." Under the approved single-look default there is one look, so f_i = 1, consumption equals the charge, and the gap does not arise on a rejected row at all. It arises on rows that never reject, and on multi-look designs if one is declared. Revision 5 stated the general rule as though it described the approved configuration. 2.9 states both.

## 1.4 Why partially evidenced does not hold

The counter-argument is that the approved settings are part of section 4's content, so part of the record exists. It fails on what the column asks for. The column asks for one act over three named objects, an approval of section 4, the wealth ledger and the per-cell fields. An approval is not divisible into separately satisfiable parts, and the approval that exists covers a narrower object. Applying the brief's own rule, a narrower approval cannot be read as partial satisfaction of a wider one; it is a precondition that is now met.

The practical test: if he approved nothing further, would blocker 16 be closer to cleared? No. The register would still have no approved procedure, no approved ledger and no approved fields.

---

# PART 2. The corrected short form

## 2.1 The nineteen

Eleven open, eight partially evidenced, none documentarily resolved. Partially evidenced means part of the record exists but the specific item that would clear it does not.

| # | Blocker, short label | Status | Who or what clears it |
|---|---|---|---|
| 1 | What RESERVED means | Open | Owner: one sentence, closed or a counted re-read |
| 2 | The 4,540 block and its relation to 3,881 | Partly evidenced | The four running totals re-read against their rows, or the block restated as unquantified |
| 3 | Whether the historical block may be an exception | Open | Owner: accept the exception or order reconstruction |
| 4 | T409's V1 number has no specification | Partly evidenced | T409's run file and inputs, or withdrawal |
| 5 | DEM in the session-block pair set | Open | Owner: substitute, drop the leg, or drop the family |
| 6 | Carry is off mission | Open | Owner: close by record, or lift the instruction |
| 7 | Turtle registered 8 instruments, ran 5 | Open | Owner: close on the five |
| 8 | N102's restatement and the ASX 200 option | Open | Owner: ratify, or authorise the data dependency |
| 9 | N501's mechanism, and whether it enters the maximum | Open | Owner: confirm M5, include or exclude N501 |
| 10 | N601 has no event calendar | Open | Data: a dated calendar with consensus and actual |
| 11 | The bar to declare for the next cycle | Open | Owner: a recorded choice with its basis |
| 12 | N104's WTI panel starts 2012 | Partly evidenced | A longer history, or acceptance |
| 13 | N101's four surviving limits | Partly evidenced | A euro-area total-return index on a synchronised close |
| 14 | Whether R901 to R903 are authorised as corrections | Open | Owner: authorise, labelled corrections |
| 15 | No defensible count of the 2016-2025 testing family | Partly evidenced | The row-to-cell mapping, or acceptance that the bar is a convention |
| 16 | Alpha-Spending with a declared gamma sequence as the register's procedure | Open | Owner: approval of section 4 as the register's procedure, with the wealth ledger and the per-cell fields. Also a declared maximum and an implementation |
| 17 | No unread window exists on disk | Partly evidenced | New data: a new instrument, a longer history, or an unread window |
| 18 | The Design A bar is understated | Partly evidenced | A decision on which prior-look count is authoritative |
| 19 | The promotion gate is defined on the window itself | Partly evidenced | A gate defined on data not yet read |

Eleven are owner decisions: 1, 3, 5, 6, 7, 8, 9, 11, 14, 16 and 19. Three need a document that exists somewhere and has not been produced: 2, 4 and 18. Four need data: 10 and 17, with 12 and 13 closing on acceptance. Two need a count or an implementation: 15 and 16, and 16 appears in both lists because it needs the approval above as well as the implementation.

### Note on blocker 2

4,540 is the recorded increment between two running totals, 5,771 less 1,231, taken on 8 and 7 December. 3,881 is a class of the documented total: the cells with neither a file nor a stated count, being 6,654 less the 2,773 recoverable union. One is an increment and the other is a stock.

The claim that the block was the largest component of both distances has been withdrawn, because a set of 4,540 cannot be a subset of a set of 3,881. That withdrawal stands.

The deductions are conditional. If the counts are exact and share a basis, then the 4,540 cells lie inside the 6,654, at least 659 of them carry a file or a stated count, and at least 13 carry a file, since only 4,527 of the 6,654 have no file. That is arithmetic on recorded numbers, not cell-level evidence.

Two things keep it open. The four totals have not been reconciled against the rows that produced them, and the block is approximate in some sources and exact in another, so the conditional arithmetic inherits the precision of the counts it rests on.

### Note on blocker 16

The blocker is an approval of the register's procedure, not a question about the mathematics of allocation. The mathematics is settled: uniform fixed-M allocation is the constant finite-prefix member of the gamma-allocation family, 2.8 gives the argument, and that member is the setting he chose.

What is missing is what the row names. Section 4 of `09` has never been approved as the register's procedure. The wealth ledger does not exist. The per-cell fields exist in three lists, `09` section 4.9, `04_register_design` section 4 and `11` section 9.1, and none of the three has been approved as the register's fields. The maximum is undeclared, so 1/M cannot be written.

What would clear it: his statement that section 4 is the register's procedure with the wealth ledger and the per-cell fields, naming which field set he is approving because three exist; a declared maximum; and an implementation. Adopting the procedure clears this blocker and nothing else. `11` section 13 item 7: "seventeen of them would survive adoption of the procedure unchanged."

## 2.2 Does any window qualify

No. Two gates, neither substituting for the other.

**Gate A, provenance.** Not satisfied. No dated record fixes either window before its data were examined. The reads are documented: T483 onward, the T528 screen, the T537 pre-screen, T557, T646, T722, T733, T746, T749, T754 to T759. The promotion gate itself is defined on 2016-2025. There is no access log and the file inventory is not reconciled.

**Gate B, statistical validity.** Not satisfied for any hypothesis on any element. No null law, no enumerated filtration, no derived or bounded null distribution, no treatment of dependence or non-stationarity, no verifier sign-off. This is the condition the theorem needs as C2. It is absent, and the absence of a validity argument is what the gate tests; the gate is not satisfied, which is not a demonstration that the tests are invalid.

2013-2015 is a third spent window, not a fallback, and its bar is unsettled at 3.176, 3.2639 or 3.5411 depending on the enumeration.

The count behind the 2016-2025 family is not established: 84, 101, 116 and 299 are each defensible readings sharing only 85 rows, and 451 rows state no window at all.

## 2.3 Slot-level validity and the release safeguard

**The safeguard.** No release or replacement decision may be informed by data from the incoming hypothesis's evaluation window. The approved rule already requires release before data access with a documented reason, decision and authoriser; this adds that the decision itself must not rest on data inside the window the incoming hypothesis will be tested on.

**It is procedural and it is not proof of statistical validity.** It does not establish the slot-level condition and does not close Gate B. A control that keeps a decision away from data does not make the data independent of the decision.

**The slot-level condition remains unjustified.** The guarantee needs, for every possible occupant and slot, that the p-value stays super-uniform conditional on that hypothesis having landed in that slot. The mechanism is specified as uniform allocation over a declared maximum, but the maximum is pending, the safeguard is not written into the release procedure, no allocation has occurred, and no independence or conditional-null assumption is justified anywhere.

## 2.4 The six hypotheses

| Hypothesis | Specification status | Registration in principle | Testing |
|---|---|---|---|
| N101 | Not frozen | No | No |
| N102 | Restatement awaiting owner approval | No | No |
| N103 | Final | Yes | No |
| N104 | Final, WTI limitation to be recorded on the row | Yes | No |
| N105 | Final, reading-order condition to be recorded | Yes | No |
| N501 | Contested: exit-timestamp defect unfixed | No | No |

Eligible for registration in principle: three. Registered, allocated, preregistered and testable: zero.

Registration requires no declared slot and no declared maximum. Allocation does require a declared maximum, and it remains undeclared. A register implementation is missing, so eligibility has not turned into a record entry.

The seven abandoned candidates, N201, N202, N203, N301, N302, N401 and N402, remain abandoned and unrun on the documents' own statements. No run log or register confirms that evidentially, because neither exists.

## 2.5 Order of dependency

Governance clearance needs all nineteen, plus the access log, the register implementation, the N101 freeze and the N102 approval.

Registration needs the freezes and a register to write into. Not the maximum, and not the window. Allocation needs the declared maximum and the procedure; without a maximum there is no per-slot level, so allocation is undefined rather than merely unpermitted. Preregistration needs the per-cell fields and the level. First data access needs a qualifying window and a validity argument, both, neither substituting for the other. Testing needs an inner design and an inner-test validity argument, and neither exists for any cell.

## 2.6 What is actually missing

**Documents that exist somewhere but are not produced:** the four running totals re-read against their rows, T409's run file, and the prior-look count for Design A.

**Records that do not exist and must be created:** an append-only access log; a register implementation with the ledger and per-cell fields; a dated provenance record fixing any future window before use; an independent sign-off per hypothesis.

**Mathematical arguments that do not exist:** a null law per hypothesis; an enumerated pre-test filtration; a derived or bounded null distribution; a stated treatment of dependence and non-stationarity; a selection-aware construction for each selection layer; and the inner-test conditional validity C2 requires.

**Owner decisions:** the eleven above, plus the declared maximum, plus the N501 exit fix.

## 2.7 The one-line position

The programme has a coherent governance specification and no evidence that satisfies it. The window is the binding constraint: no documentary work produces one that qualifies, because Gate A needs a dated record that does not exist and Gate B needs a derivation that does not exist. The same missing derivation is the theorem's second condition, so the allocation procedure cannot be claimed to deliver a guarantee even if fully implemented. Nothing here makes the programme testable, and nothing here closes a blocker or declares a maximum.

## 2.8 The equivalence and its condition

Take a declared maximum M and set gamma_s = 1/M for s = 1 to M, and gamma_s = 0 for s > M. Each weight is nonnegative; the weights sum to one; the level for every allocated hypothesis is alpha/M; the weights are constants, hence measurable with respect to any information set, so predictability holds trivially; and at most M hypotheses can ever be charged.

**Uniform fixed-M allocation is therefore the constant finite-prefix member of the gamma-allocation family.** It is a special case, not a different procedure.

**The guarantee follows when both conditions hold.** Theorem 1 needs two: predictable weights, which the constant sequence supplies, and conditional validity of the inner test at the realised level, which the constant sequence neither supplies nor is asked to supply. C1 holds for this programme. C2 has not been established for any hypothesis, and nothing here establishes it. The conclusion is that the programme cannot currently claim the theorem's familywise guarantee.

Read that for exactly what it is. It is a failure to establish the guarantee, not a proof that any inner test is invalid. An argument not made is not an argument refuted, and a test whose validity is unknown may be valid or may not. The theorem is a sufficient-condition result and establishes no necessity, so nothing follows from its inapplicability about what the error rate of any test here actually is. What follows is that nobody has shown it is controlled.

What the equivalence does not carry, beyond C2:

- **It does not exercise the adaptive mechanism.** A constant sequence cannot move budget from a rejected hypothesis to a later one. That is a power difference and a consequence of his choice, not a defect.
- **The finite prefix is admissible only because the family is finite.** Declaring a maximum is exactly a statement that testing is not indefinite, so extending beyond M requires a new declared maximum and a separately justified allocation.

## 2.9 The ledger under a constant sequence, stated exactly

**The count.** Let H_t be the set of hypotheses holding a charge at time t: allocated and not released. Let k(t) = |H_t|. This is not the number of open rows. A rejected row, a not-rejected row and a void row each keep their charge and stay in H_t, because `11` section 9.1 defines Q3 over live rows "including withdrawn, failed and void rows". The only way out of H_t is release under rule R*. So k is the number of charges outstanding, and 0 <= k <= M at every t.

**The four quantities.** With alpha = 0.05 and gamma_s = 1/M:

- Q1, remaining allocation weight: R^w_t = (M - k)/M. A pure number.
- Q2, remaining alpha budget: B_t = alpha(M - k)/M = 0.05(M - k)/M. The unallocated nominal budget, and the only quantity available for future allocation.
- Q3, cumulative alpha allocated: C_t = k alpha/M = 0.05k/M. Every charge not released, whether or not the row was tested, rejected, or looked at.
- Q4, cumulative alpha consumed at rejection boundaries: S_t = (alpha/M) times the sum of f_i at the crossing look over rows in H_t that rejected. Zero if nothing rejected.

The identities hold at every t and are the specification's own (`11` section 3.2): C_t + B_t = alpha exactly; C_t = alpha(1 - R^w_t) exactly; 0 <= S_t <= C_t; and Lambda_t = C_t - S_t >= 0 is lapsed and never available. At k = M, B_t = 0 and no further allocation is possible at any level.

**Lapse, per row.** A row that closes not rejected, or void, lapses its whole charge. A row that rejects lapses the charge minus what its spending function had accumulated at the crossing look. Under the approved single-look default there is one look, so f_i = 1, consumption equals the charge, and the lapsed amount on a rejected row is zero. The Q3 and Q4 split does its work on rows that never reject, and on multi-look designs if one is declared. The field `alpha_lapsed` is Q3 minus Q4 restricted to closed rows, so it aggregates exactly those amounts.

**A permitted withdrawal before data access.** W1 and W2 may be released, W3 never, and a release needs a reason from the closed list Lambda declared in advance. Two configurations exist and the record does not say which is in force.

- Under `release_rule = "R*"`: gamma_i becomes 0 with gamma_released true, the charge is reversed, C_t falls by alpha/M, B_t rises by the same amount, k falls by one, and the slot returns to the free pool. It may be charged again, to at most one later hypothesis, and the ledger records both uses against it. Invariants I1, no slot twice in H_t, and I2, weights in H_t sum to at most one, are preserved, which is Theorem 2 of `11` section 7.5. Release cannot recover budget from a row whose data have been accessed: Theorem 2(iv) bounds B_t at alpha minus the total charged to accessed rows, and that set only grows.
- Under `release_rule = "none"`: no release occurs. A W1 or W2 withdrawal lapses like any other charge, k is the number of rows ever allocated, and B_t is non-increasing forever.

**Can a released allocation be reused.** Under the specification as written, yes, once, to one later hypothesis, and only for a row that never accessed data. Under `release_rule = "none"` the question does not arise. No approved policy forbids reuse; see 1.3. The reason no release is contemplated today is the absent access log, and `11` section 13 item 5 records that R* is "proved safe, not proved wise" and that "none" remains available and stricter.

**What the formulas assume.** That gamma_s = 1/M for s <= M and zero after, which needs M declared; that f_i and the information-fraction definition are declared on the row before the first look, which the schema requires; and that S_t is bookkeeping about what the inner tests consumed, not evidence that any was valid. S_t says nothing about C2.

None of this is implemented. There is no register, no ledger, and no charge has ever been made.

---

# PART 3. Change log

Sections not listed carry over verbatim from Revision 5.

**3.1** 2.8: "at most alpha for this programme only if both hold" becomes "the guarantee follows when both conditions hold". Why: the theorem is a sufficient-condition result. Source `11` 4.2.

**3.2** 2.8: "the inner tests are not valid, so the programme has no guarantee today" becomes C2 not established, so the guarantee cannot be claimed, with the statement that this is a failure to establish and not proof of invalidity, and that the theorem's inapplicability says nothing about the actual error rate. Why: the old sentence inferred invalidity from an absent argument. Source `11` 13 item 2.

**3.3** 2.2: Gate B "Fails for every hypothesis on every element" becomes "Not satisfied for any hypothesis on any element", plus a sentence separating a gate not satisfied from a demonstration of invalidity. Why: same inference as 3.2.

**3.4** 2.7: "cannot deliver a guarantee" becomes "cannot be claimed to deliver". Why: same inference.

**3.5** 2.1, blocker 16 row: Partly evidenced, cleared by implementation and maximum with no further approval, becomes Open, cleared by approval of section 4 with the wealth ledger and per-cell fields, plus a declared maximum and an implementation. Why: the clearing column requires that approval and the approval on record covers three settings only. Source `09` 7 row 16; Telegram 12:36; adoption record Part 1.

**3.6** 2.1, note on blocker 16: rewritten. Old said the blocker was settled mathematically and needed only an implementation. New states that the mathematics was never its subject, that the row names an approval of section 4 with the ledger and the fields, that the field set must be named because two exist, and that adopting the procedure clears this blocker and nothing else. Why: the old note answered a question the row does not ask.

**3.7** 2.1, summary of who clears what: ten owner decisions becomes eleven, with 16 in both lists and the double count stated. Why: follows from 3.5.

**3.8** 2.9, the count: "the number of live allocations, k", undefined, becomes k = |H_t| with the explicit statement that closed rows stay in it, only release removes a row, and 0 <= k <= M. Why: the old wording could be read as counting open rows, which would make C_t fall when a row closed.

**3.9** 2.9, the quantities: three quantities in prose become all four with formulas, units, the four identities, Lambda, and the state at k = M. Why: Q1 and Lambda were named without being defined.

**3.10** 2.9, the lapse rule: the general early-stopping statement becomes the general rule plus the statement that under the single-look default f_i = 1, so a rejected row's lapse is zero and the lapse arises on rows that never reject. Why: the old sentence described multi-look designs, not the approved configuration. Source `11` 3.2 clause (vii).

**3.11** 2.9, the release paragraph: "under the approved policy, no reallocation and no recycling is permitted" becomes the two configurations stated separately with R*'s reversal, slot return, single reuse and invariants, plus the statement that no approved policy forbids reuse and the no-release position is my recommendation pending an access log. Why: the record contains no such approval. Source `11` 7.5 R* item 4; Telegram 13:55; adoption record Part 3.

**3.12** 2.9: added the paragraph on assumptions. Why: the formulas must state what they need.

**3.13** Part 1 replaced: Revision 5's findings recorded the opposite conclusion on blocker 16 and did not contain the theorem-wording error.

**3.14** Part 4 restates the counts at eleven and eight. Part 5 is new.

---

# PART 4. Final blocker and programme status

**Blockers.** Eleven open, eight partially evidenced, none documentarily resolved. One status changed: blocker 16 from partly evidenced back to open, on the reasoning in 1.2 and 1.4. No blocker was closed.

**Windows.** None qualifies. 2016-2025 remains RESERVED. 2013-2015 is a third spent window, not a fallback.

**Hypotheses eligible for registration in principle:** three, N103, N104 and N105. Registered, allocated, preregistered and testable: zero.

**Governing settings.** Adopted, prospective from 10 December 2026: alpha 0.05, uniform allocation over a declared maximum, release before data access only, single look by default, group-sequential only with an established joint null law, anytime-valid only with a valid method. The maximum is undeclared and `release_rule` is unrecorded.

**Execution.** None authorised and none performed. No backtest, no new cell, no parameter optimisation, no price-data calculation, no reserved-window inspection, no allocation, no registration, no preregistration, no test, no trade, no blocker closure and no historical verdict change.

**Verdict, unchanged and not upgraded.** GOVERNANCE CLEARANCE BLOCKED BY BOTH. This revision narrows two overstatements, restores one requirement it should never have removed, and makes the ledger exact. None of the three moves the clearance question.

---

# PART 5. What the held documents cannot settle

1. **Whether "section 4" in row 16 means section 4 of `09`.** The row names no document. I take it to be `09` section 4 from three internal references: its opening summary says the procedure is "specified in full in section 4", section 8 says Alpha-Spending "as specified in section 4" is valid for future hypotheses, and 6.2 contrasts it with "the procedure in section 4 of this document". That is an inference from cross-reference, not a statement in the row.

2. **Which field set an approval of "the per-cell fields" would cover.** Three exist. `09` 4.9 names five fields including `wealth_ledger`. `11` 9.1 rebuilds the budget block with twelve including `cumulative_alpha_allocated`, `alpha_lapsed` and `release_rule`, and `11` supersedes the earlier specification. `04_register_design` 4 carries a third list of per-cell columns. An approval that does not name one leaves the blocker open in a different place.

3. **Whether any approval exists outside the held record.** Nothing in the transcript approves section 4, the wealth ledger or the per-cell fields; the only approval today is the three settings at 12:36. I cannot establish that none exists elsewhere, and I do not treat silence as absence of an approval, only as absence of evidence for one.

4. **Which release configuration is in force.** `release_rule` must be recorded before the first registration and no register exists. The specification works unchanged under either value, and the choice is not mine.

5. **Whether an access log exists.** The adoption record states there is none and nothing held contradicts it. Without one, release cannot be audited and the safe configuration is no release, which is a recommendation, not a finding.

6. **The maximum.** Undeclared, and it is blocker 11's subject. Item 4 of the four-item separation cannot be completed by any documentary work.

No issue here was resolved by assumption. Where a document could not settle a question, this part says so rather than choosing.
