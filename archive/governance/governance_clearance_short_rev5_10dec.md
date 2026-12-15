# Governance clearance: the nineteen blockers, short form, Revision 5

10 December 2026. Documentary only. Authorises nothing.

One file in four parts. Part 1 is the findings. Part 2 is the amended short form. Part 3 is the change log. Part 4 is the final blocker and programme status.

Revision 5 makes three corrections, all mine. Part 1 gives the sources.

**Verdict, unchanged: clearance is blocked by both missing evidence and unresolved mathematical validity.** Each is independently sufficient and neither repair touches the other.

---

# PART 1. Findings

## 1.1 Theorem 1 was stated without its inner-test condition

**Confirmed error of omission.** Revision 4 Part 3.2 established that uniform fixed-M allocation satisfies the predictability condition and concluded that "the familywise error rate is therefore at most alpha, by the same argument, with no modification." The conclusion is correct only together with the theorem's second hypothesis, which Revision 4 did not carry into the sentence.

Theorem 1 of `11_alpha_spending_specification_10dec` is stated over two conditions: C1, predictable nonnegative allocation weights summing to at most one, and C2, conditional validity of the inner test, meaning that for every level the conditional probability of rejection given the null and the past is at most that level. The proof at `11` section 4.2 consumes both. Revision 4 verified C1 for the constant sequence and said nothing about C2.

C2 is not established for this programme, for any hypothesis. It is the same gap Gate B and the slot-level condition identify from the other direction. The equivalence is unaffected: the constant sequence is still a member of the gamma family and still satisfies C1 exactly. What is unaffected is also what is unusable, because C2 is the half that was never available.

## 1.2 The ledger paragraph was imprecise about charging and lapse

**Confirmed error.** Revision 4 Part 3.3 said the four quantities "degenerate but do not disappear" and gave the formulas, but it did not state the accounting convention, and one implication of its wording could be read as though unspent budget remained available.

The specification settles all four questions:

- **When the charge becomes permanent.** At stage 3, allocation. `11` section 7.3: "The allocation is assigned at stage 3. A slot s is charged to the hypothesis ... From that instant the charge is permanent unless the release rule of 7.5 applies, and C rises by alpha_i regardless of what happens later."
- **How early stopping is recorded.** A rejection at the first look consumes only the boundary amount but is charged the whole level. `11` section 3.2 clause (vii): "A hypothesis that rejects at its first look consumes only alpha_i f_i(t_{i,1}) at the boundary and is still charged the whole alpha_i." The status table at `11` section 7.6 records `rejected` as "Charged; the consumed part is S, the rest lapsed."
- **Whether unused alpha lapses.** Yes, always. `11` section 3.2 clause (vii): "So a small S_t never releases anything: the difference Lambda_t has lapsed, it has not been saved." The status table defines Lapsed as "charged, never consumed at a boundary, and not returned". `11` section 8 lists "Reading Lambda as available" among the prohibited inferences.
- **Whether an accessed hypothesis can ever release its allocation.** No. `11` section 7.4 records W3, `withdrawn_post_data`, as "No. Always lapses", and section 7.6 makes the nullness of `first_data_access_at` the release eligibility test.

Release is confined to W1 and W2, only for a reason in a closed list declared in advance, and the default in the absence of a declaration is lapse.

None of this is unresolved in the specification. What is unresolved is that none of it is implemented: there is no ledger.

## 1.3 I invented an approval requirement for blocker 16

**Confirmed error.** Revision 4 Part 1 and Part 3.4 said the blocker stays open partly because "the formal adoption of the Alpha-Spending procedure, in those terms, has not been recorded". That is a requirement I created. The blocker's original wording, `09_governance_audit` section 7 row 16, asks for "Adoption of Alpha-Spending with a declared gamma sequence as the register's procedure". It asks for a procedure to be the register's procedure and for the sequence to be declared. It does not ask for a naming ceremony, and no held document requires one.

Given the equivalence, a documented implementation of the approved uniform fixed-M policy, with the gamma sequence declared as the constant 1/M sequence, satisfies the original wording. The name is a label on a procedure, and the procedure is the one the owner approved. There is therefore no separate owner requirement to record an adoption under a particular name, and Revision 4 was wrong to make closure depend on one.

What genuinely remains for blocker 16 is the implementation, plus the maximum M, which is blocker 11's subject and not a new decision created here.

## 1.4 A consequence for blocker 16's classification

This follows from 1.3 rather than being a separate error. If no new owner approval is needed, then blocker 16 is not a pure owner decision, and part of what would clear it now exists in the record: the approved policy, and the proof that the policy is the constant-sequence instance. The item that does not exist is the implementation.

Under the record's own definition, that is PARTIALLY EVIDENCED rather than OPEN: part of the record exists, and the specific item the clearing column names does not. Revision 5 reclassifies it, and the roll-up moves from eleven open and eight partly evidenced to ten and nine. This is a classification change and not a closure. Blocker 16 remains unresolved and no blocker is closed.

---

# PART 2. The amended short form

## 2.1 The nineteen

Ten open, nine partially evidenced, none documentarily resolved. Partially evidenced means part of the record exists but the specific item that would clear it does not.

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
| 16 | Alpha-Spending with a declared gamma sequence as the register's procedure | Partly evidenced | A documented register implementation recording the declared constant sequence and the per-cell fields, plus the declared maximum. No new owner approval is needed beyond what has been given |
| 17 | No unread window exists on disk | Partly evidenced | New data: a new instrument, a longer history, or an unread window |
| 18 | The Design A bar is understated | Partly evidenced | A decision on which prior-look count is authoritative |
| 19 | The promotion gate is defined on the window itself | Partly evidenced | A gate defined on data not yet read |

Ten are owner decisions: 1, 3, 5, 6, 7, 8, 9, 11, 14 and 19. Three need a document that exists somewhere and has not been produced: 2, 4, 18. Two need data: 10 and 17, with 12 and 13 closing on acceptance. Two need implementation or a count: 15 and 16.

### Note on blocker 2

4,540 is the recorded increment between two running totals, 5,771 less 1,231, the counts taken on 8 December and 7 December respectively. 3,881 is a class of the documented total: the cells with neither a file nor a stated count, being 6,654 less the 2,773 recoverable union. So one is an increment and the other is a stock.

The claim that the block was the largest component of both distances has already been withdrawn, because a set of 4,540 cannot be a subset of a set of 3,881. That withdrawal stands.

The deductions that follow are conditional. If the recorded counts are treated as exact and as sharing a common basis, then the 4,540 cells lie inside the 6,654, at least 659 of them must carry a file or a stated count, and at least 13 must carry a file, since only 4,527 of the 6,654 have no file. Those figures are conditional arithmetic on the recorded numbers, not cell-level evidence.

Two things keep the blocker open. The four running totals have not been independently reconciled against the source rows that produced them. And the block is described as approximate in some source documents and as exact in another, so even the conditional arithmetic inherits the precision of the counts it rests on. If the two totals do not measure the same thing, the increment is not a count of new cells and the block has no defensible size at all.

### Note on blocker 16

The owner approved a policy: alpha 0.05, uniform allocation over a declared maximum M, per-slot level 0.05 divided by M, no unequal weighting, no adaptive reallocation. That policy is approved and is not in question.

Mathematically, uniform fixed-M allocation is the constant finite-prefix member of the gamma-allocation family. Setting the allocation weight to 1/M for each of the M slots sums to one, delivers level 0.05/M per slot, and satisfies the predictability condition trivially. Section 2.8 gives the argument.

That settles the blocker's mathematical limb. It does not settle the blocker. The register, the ledger and the per-cell fields do not exist: the schema is a specification and no code was written. And M remains undeclared with no allocation made, so none of the machinery has been exercised. A documented implementation recording the declared constant sequence, plus the declared maximum, is what closes it. No separate act of adoption under a particular name is required, and Revision 4 was wrong to ask for one.

## 2.2 Does any window qualify

No. Two gates, neither substituting for the other.

**Gate A, provenance.** Fails. There is no dated record fixing either window before its data were examined. The reads are documented: T483 onward, the T528 screen, the T537 pre-screen, T557, T646, T722, T733, T746, T749, T754 to T759. The promotion gate itself is defined on 2016-2025. There is no access log and the file inventory is not reconciled.

**Gate B, statistical validity.** Fails for every hypothesis on every element. No null law, no enumerated filtration, no derived or bounded null distribution, no treatment of dependence or non-stationarity, no verifier sign-off. This is the same condition the theorem needs as C2, and it is equally absent.

2013-2015 is a third spent window, not a fallback, and its bar is unsettled at 3.176, 3.2639 or 3.5411 depending on how the enumeration is done.

The count behind the 2016-2025 family is not established: 84, 101, 116 and 299 are each defensible readings sharing only 85 rows, and 451 rows state no window at all.

## 2.3 Slot-level validity and the release safeguard

**The safeguard.** No release or replacement decision may be informed by data from the incoming hypothesis's evaluation window. The approved release rule already requires release before data access with a documented reason, decision and authoriser; this adds the prohibition that the decision itself must not rest on data inside the window the incoming hypothesis will be tested on.

**It is procedural and it is not proof of statistical validity.** It does not establish the slot-level condition and it does not close Gate B. A control that keeps a decision away from data does not make the data independent of the decision.

**The slot-level condition remains unjustified.** The guarantee needs, for every possible occupant and slot, that the p-value stays super-uniform conditional on that hypothesis having landed in that slot. The assignment mechanism is specified as uniform allocation over a declared maximum, but the maximum is pending, the safeguard above is not yet written into the release procedure, no allocation has ever occurred, and no independence or conditional-null assumption is justified anywhere.

## 2.4 The six hypotheses

| Hypothesis | Specification status | Registration in principle | Testing |
|---|---|---|---|
| N101 | Not frozen | No | No |
| N102 | Restatement awaiting owner approval | No | No |
| N103 | Final | Yes | No |
| N104 | Final, WTI limitation to be recorded on the row | Yes | No |
| N105 | Final, reading-order condition to be recorded | Yes | No |
| N501 | Contested: exit-timestamp defect unfixed | No | No |

Eligible for registration in principle: three. Registered: zero. Allocated: zero. Preregistered: zero. Testable: zero.

Registration requires no declared slot and no declared maximum. Allocation does require a declared maximum, and it remains undeclared. A register implementation is still missing, so eligibility has not turned into a record entry.

The seven abandoned candidates, N201, N202, N203, N301, N302, N401 and N402, remain abandoned and unrun on the documents' own statements. There is no run log or register to confirm that evidentially, because neither exists.

## 2.5 Order of dependency

Governance clearance needs all nineteen, plus the access log, the register implementation, the N101 freeze and the N102 approval.

Hypothesis registration needs the freezes and a register to write into. Not the maximum, and not the window.

Allocation needs the declared maximum and the procedure. Without a maximum there is no per-slot level, so allocation is undefined rather than merely unpermitted.

Preregistration needs the per-cell fields and the level, neither of which exists.

First data access needs a qualifying window and a validity argument. Both, and neither substitutes for the other.

Testing needs an inner design and an inner-test validity argument, and neither has been established for any cell.

## 2.6 What is actually missing

**Documents that exist somewhere but are not produced:** the four running totals re-read against their rows, T409's run file, and the prior-look count for Design A.

**Records that do not exist and must be created:** an append-only access log; a register implementation with the ledger and per-cell fields; a dated provenance record fixing any future window before use; an independent sign-off per hypothesis.

**Mathematical arguments that do not exist:** a null law per hypothesis; an enumerated pre-test filtration; a derived or bounded null distribution; a stated treatment of dependence and non-stationarity; a selection-aware construction for each selection layer; and the inner-test conditional validity the theorem's C2 requires.

**Owner decisions:** the ten above, plus the declared maximum, plus the N501 exit fix.

## 2.7 The one-line position

The programme has a coherent governance specification and no evidence that satisfies it. The window is the binding constraint, because no amount of documentary work produces one that qualifies: Gate A needs a dated record that does not exist and Gate B needs a derivation that does not exist. The same missing derivation is the theorem's second condition, so the allocation procedure cannot deliver a guarantee even if it were fully implemented. Nothing here makes the programme testable, and nothing here closes a blocker or declares a maximum.

## 2.8 The equivalence and its condition

Take a declared maximum M and set gamma_s = 1/M for s = 1 to M, and gamma_s = 0 for s > M. Then each weight is nonnegative; the weights sum to one; the level for every allocated hypothesis is alpha/M; the weights are constants, hence measurable with respect to any information set, so the predictability condition holds trivially; and at most M hypotheses can ever be charged.

**Uniform fixed-M allocation is therefore the constant finite-prefix member of the gamma-allocation family.** It is a special case, not a different procedure.

**The guarantee that follows is conditional.** Theorem 1 needs two conditions: predictable weights, which the constant sequence supplies, and conditional validity of the inner test at the realised level, which it does not. The familywise error rate is at most alpha for this programme only if both hold. The first does. The second has not been established for any hypothesis in the programme, and nothing in this document establishes it. So the correct statement is: uniform fixed-M allocation delivers the programme-level guarantee whenever the inner tests are valid, and the inner tests are not valid, so the programme has no guarantee today.

What the equivalence does not carry, beyond C2:

- **It does not exercise the adaptive mechanism.** A constant sequence cannot move budget from a rejected hypothesis to a later one. That is a power difference and a consequence of the owner's choice, not a defect.
- **The finite prefix is admissible only because the family is finite.** The specification notes that a procedure intending to test indefinitely cannot put all its mass on a finite prefix. Declaring a maximum is exactly a statement that testing is not indefinite, so extending beyond M requires a new declared maximum and a separately justified allocation.

## 2.9 The ledger under a constant sequence

Under a constant sequence the four quantities are fully determined by the number of live allocations, k. Remaining allocation weight is 1 minus k/M. Cumulative alpha charged is k times 0.05/M. Remaining alpha budget is 0.05 times (1 minus k/M). Cumulative alpha consumed at boundaries depends on the outcomes and is recorded separately.

The accounting convention is fixed by the specification and does not change under a constant sequence:

- The charge is made at allocation and is permanent from that instant. It rises regardless of what the test later does.
- Early stopping does not refund anything. A hypothesis that rejects at its first look consumes only the boundary amount and is still charged the whole level; the difference is lapsed.
- Unused alpha lapses. It is charged, never consumed, and not returned. It is never available for a later hypothesis.
- An accessed hypothesis can never release its allocation. Release is confined to withdrawals before data access, for a reason in a closed list declared in advance, and the default absent such a declaration is lapse.

Under the approved policy, no reallocation and no recycling is permitted, so a constant sequence with no release is the consistent configuration. The ledger still has to be kept, because the register must show what has been charged and because the weight and the alpha quantity must never be conflated. None of it is implemented.

---

# PART 3. Change log

**3.1 Section 2.8, the theorem.** Old: "Theorem 1's proof consumes only the predictability condition and the conditional validity of the inner test. Both hold here. The familywise error rate is therefore at most alpha, by the same argument, with no modification." New: 2.8, which states the two conditions separately, verifies only the first, and says the guarantee is conditional on the second, which is not established. Reason: "Both hold here" was false; only predictability was verified. Source: `11_alpha_spending_specification_10dec` sections 4.1 and 4.2 for C1, C2 and the proof.

**3.2 Section 2.9, the ledger.** Old: the four quantities given without the accounting convention. New: 2.9, with the charge date, early-stopping treatment, lapse rule and the prohibition on release after access, each sourced. Reason: the old paragraph did not state the convention and its phrasing could be read as leaving unspent budget available. Source: `11` section 3.2 clauses (iv) and (vii), sections 7.3, 7.4, 7.6 and 8.

**3.3 Blocker 16 row and note.** Old: clearing required "record the formal adoption in those terms". New: clearing requires a documented register implementation with the declared constant sequence and the per-cell fields, plus the declared maximum, and states that no new owner approval is needed. Reason: the formal-adoption requirement was mine, not the blocker's. Source: `09_governance_audit` section 7 row 16 for the original wording; `11` section 13 item 9 for the absent implementation.

**3.4 Blocker 16 status.** Old: OPEN. New: PARTIALLY EVIDENCED. Reason: the record's own definition now fits, since the approved policy and the equivalence are documented and the implementation is what is missing. This is a classification change, not a closure.

**3.5 Counts.** The roll-up moves from eleven open and eight partly evidenced to ten and nine. The total is unchanged at nineteen and no blocker is resolved.

**3.6 Unchanged.** Sections 2.2, 2.3, 2.4, 2.5 and 2.6 carry over from revision 4, with one addition in 2.5 and 2.6 naming inner-test validity alongside the window argument. All six hypothesis statuses, all counts, the window findings, the release safeguard and the verdict are unchanged.

---

# PART 4. Final blocker and programme status

**Blockers.** Ten open, nine partially evidenced, none documentarily resolved. One status changed: blocker 16 from open to partly evidenced, on the reasoning in 1.3 and 1.4. No blocker was closed.

**Windows.** None qualifies. 2016-2025 remains RESERVED. 2013-2015 is a third spent window, not a fallback.

**Hypotheses eligible for registration in principle:** three, N103, N104 and N105. Registered, allocated, preregistered and testable: zero.

**Execution.** None authorised and none performed. No backtest, no new cell, no parameter optimisation, no price-data calculation, no reserved-window inspection, no allocation, no registration, no preregistration, no test, no trade, no blocker closure and no historical verdict change.

**Verdict, unchanged and not upgraded.** GOVERNANCE CLEARANCE BLOCKED BY BOTH. This revision removes one invented requirement and adds one missing condition, and neither moves the clearance question: the inner-test condition it now names was already the substance of Gate B, and the requirement it removes was never in the record.
