# Governance clearance: the nineteen blockers, short form, Revision 7

10 December 2026. Documentary and specification review only. Authorises nothing.

One file in five parts: findings, the corrected short form with the full accounting model, the change log, unresolved specification ambiguities, and the final status.

**Verdict, unchanged: clearance is blocked by both missing evidence and unresolved mathematical validity.** Each is independently sufficient and neither repair touches the other.

---

# PART 1. Findings

Six defects in Revision 6, all mine. Each is corrected in Part 2 and logged in Part 3.

**1.1 C_t was called cumulative when it is net.** Revision 6 wrote "cumulative alpha allocated: C_t = k alpha/M". Under rule R* a charge can be reversed, so C_t falls at a release and cannot be a gross historical total. `11` section 3.2 clause (v) says so directly: "B_t is non-increasing except at a release, where it returns to the value it held before the released allocation", and B_t = alpha − C_t. The specification's own field name, `cumulative_alpha_allocated`, carries the same misnomer. The gross quantity does not exist in the specification at all, and 2.9 now defines it as a derived quantity and says that it is not a field.

**1.2 C_t − S_t was called lapsed at every t.** It is not. Lambda_t contains the charges on rows that are still open and may yet reject, so calling the whole of it lapsed pre-judges a terminal status that has not arrived. The specification is loose here too: section 3.2 clause (vii) says "the difference Lambda_t has lapsed, it has not been saved", while its own field `alpha_lapsed` is defined in section 9.1 as "Q3 − Q4, restricted to closed rows", which is narrower. Revision 6 repeated the loose reading. 2.9 separates three things: unconsumed, which is true of every charged row immediately and means not available for reallocation; lapsed, which is true only of a terminal row that did not consume its charge; and a row's own remaining level, which is neither.

**1.3 The M-bound was stated in the wrong unit.** Revision 6 said "at most M hypotheses can ever be charged" in 2.8 and permitted a released slot to be charged again in 2.9. Under R* those cannot both hold. The bound is not on charges over all time. It is on charges held at one time, and separately on hypotheses that reach data access, and those two are the only bounds the guarantee needs. 2.9 gives the correct bound for each of the five units and states that the constant sequence is defined over slot indices, not over events or hypotheses.

**1.4 The full-capacity sentence was unconditional.** "At k = M, no further allocation is possible at any level" is true only until a permitted release returns a slot. Under R* capacity can come back; under "none" it never does. Corrected in 2.9.

**1.5 The change log said two field sets where the findings said three.** A residue of a patch applied to the note and Part 5 but not to the log. Corrected in 3.6, and the count is three in every place.

**1.6 The safeguard carried no status.** It was described as a safeguard without saying that it is a proposal and not yet part of the release procedure. It is now labelled S1' throughout and marked proposed.

---

# PART 2. The corrected short form

## 2.1 The nineteen

Eleven open, eight partially evidenced, none documentarily resolved. Partially evidenced means part of the record exists but the specific item that would clear it does not. Dependencies overlap: a blocker can need an owner decision and an implementation at once, so the counts below classify blockers, they do not partition them, and the lists of who clears what do not sum to nineteen.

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
| 16 | Alpha-Spending with a declared gamma sequence as the register's procedure | Open | Owner: approval of section 4 as the register's procedure with the wealth ledger and the per-cell fields, naming the field set. Then a declared maximum, then an implementation |
| 17 | No unread window exists on disk | Partly evidenced | New data: a new instrument, a longer history, or an unread window |
| 18 | The Design A bar is understated | Partly evidenced | A decision on which prior-look count is authoritative |
| 19 | The promotion gate is defined on the window itself | Partly evidenced | A gate defined on data not yet read |

Eleven are owner decisions: 1, 3, 5, 6, 7, 8, 9, 11, 14, 16 and 19. Three need a document that exists somewhere and has not been produced: 2, 4 and 18. Four need data: 10 and 17, with 12 and 13 closing on acceptance. Two need a count or an implementation: 15 and 16. Blocker 16 appears in two of those groups because it needs an owner approval, a declared maximum and an implementation, and the groups are therefore not exclusive.

### Note on blocker 2

4,540 is the recorded increment between two running totals, 5,771 less 1,231, taken on 8 and 7 December. 3,881 is a class of the documented total: the cells with neither a file nor a stated count, being 6,654 less the 2,773 recoverable union. One is an increment and the other is a stock.

The claim that the block was the largest component of both distances has been withdrawn, because a set of 4,540 cannot be a subset of a set of 3,881. That withdrawal stands.

The deductions are conditional. If the counts are exact and share a basis, then the 4,540 cells lie inside the 6,654, at least 659 of them carry a file or a stated count, and at least 13 carry a file, since only 4,527 of the 6,654 have no file. That is arithmetic on recorded numbers, not cell-level evidence.

Two things keep it open. The four totals have not been reconciled against the rows that produced them, and the block is approximate in some sources and exact in another, so the conditional arithmetic inherits the precision of the counts it rests on.

### Note on blocker 16

The blocker is an approval of the register's procedure, not a question about the mathematics of allocation. The mathematics is settled: uniform fixed-M allocation is the constant finite-prefix member of the gamma-allocation family, 2.8 gives the argument, and that member is the setting he chose.

Three items clear it, in this order, and the row needs all three. First, his approval of section 4 of `09` as the register's procedure, with the wealth ledger and the per-cell fields, naming which field set he is approving, because three lists exist: `09` section 4.9, `04_register_design` section 4 and `11` section 9.1. Second, a declared maximum, which is blocker 11's subject. Third, an implementation. The approval on record at Telegram 12:36 is three statistical settings and covers none of the three.

Adopting the procedure clears this blocker and nothing else. `11` section 13 item 7: "seventeen of them would survive adoption of the procedure unchanged."

## 2.2 Does any window qualify

No. Two gates, neither substituting for the other.

**Gate A, provenance.** Not satisfied. No dated record fixes either window before its data were examined. The reads are documented: T483 onward, the T528 screen, the T537 pre-screen, T557, T646, T722, T733, T746, T749, T754 to T759. The promotion gate itself is defined on 2016-2025. There is no access log and the file inventory is not reconciled.

**Gate B, statistical validity.** Not satisfied for any hypothesis on any element. No null law, no enumerated filtration, no derived or bounded null distribution, no treatment of dependence or non-stationarity, no verifier sign-off. This is the condition the theorem needs as C2. It is absent, and the absence of a validity argument is what the gate tests; the gate is not satisfied, which is not a demonstration that the tests are invalid.

2013-2015 is a third spent window, not a fallback, and its bar is unsettled at 3.176, 3.2639 or 3.5411 depending on the enumeration.

The count behind the 2016-2025 family is not established: 84, 101, 116 and 299 are each defensible readings sharing only 85 rows, and 451 rows state no window at all.

## 2.3 Slot-level validity and the release safeguard

**S1', proposed, not in force.** No release or replacement decision may be informed by data from the incoming hypothesis's evaluation window. The approved rule already requires release before data access with a documented reason, decision and authoriser; S1' adds that the decision itself must not rest on data inside the window the incoming hypothesis will be tested on. It is a proposal until it is written into the release procedure, and nothing here should be read as though it already is.

**It is procedural and it is not proof of statistical validity.** It does not establish the slot-level condition and does not close Gate B. A control that keeps a decision away from data does not make the data independent of the decision.

**The slot-level condition remains unjustified.** The guarantee needs, for every possible occupant and slot, that the p-value stays super-uniform conditional on that hypothesis having landed in that slot. The mechanism is specified as uniform allocation over a declared maximum, but the maximum is pending, S1' is not in force, no allocation has occurred, and no independence or conditional-null assumption is justified anywhere.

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

Take a declared maximum M and set gamma_s = 1/M for each slot index s = 1 to M, and gamma_s = 0 for s > M. Each weight is nonnegative; the weights sum to one; the level for every allocated hypothesis is alpha/M; the weights are constants, hence measurable with respect to any information set, so predictability holds trivially; and at most M hypotheses can hold a charge at one time, and at most M can ever reach data access.

**Uniform fixed-M allocation is therefore the constant finite-prefix member of the gamma-allocation family.** It is a special case, not a different procedure. The sequence is defined over slot indices. It is not defined over allocation events and not over hypotheses, and 2.9 keeps those units apart.

**The guarantee follows when both conditions hold.** Theorem 1 needs two: predictable weights, which the constant sequence supplies, and conditional validity of the inner test at the realised level, which the constant sequence neither supplies nor is asked to supply. C1 holds for this programme. C2 has not been established for any hypothesis, and nothing here establishes it. The conclusion is that the programme cannot currently claim the theorem's familywise guarantee.

Read that for exactly what it is. It is a failure to establish the guarantee, not a proof that any inner test is invalid. An argument not made is not an argument refuted, and a test whose validity is unknown may be valid or may not. The theorem is a sufficient-condition result and establishes no necessity, so nothing follows from its inapplicability about what the error rate of any test here actually is. What follows is that nobody has shown it is controlled.

What the equivalence does not carry, beyond C2:

- **It does not exercise the adaptive mechanism.** A constant sequence cannot move budget from a rejected hypothesis to a later one. That is a power difference and a consequence of his choice, not a defect.
- **The finite prefix is admissible only because the family is finite.** Declaring a maximum is exactly a statement that testing is not indefinite, so extending beyond M requires a new declared maximum and a separately justified allocation.

## 2.9 The ledger, stated exactly, under both release configurations

### 2.9.1 The units, and the bound in each

Five things can be counted and they are not interchangeable. Confusing them is what produced the contradiction in Revision 6.

| Unit | Bound | Why |
|---|---|---|
| Slot indices | exactly M, fixed, never renumbered | The sequence has M terms. A released slot keeps its index and is not retired |
| Allocation events over all time | unbounded under R*; at most M under "none" | Under R* a slot may be charged again after a permitted release. `11` section 7.5 rule R* sets no limit on how often; the adoption record recommends at most two releases per slot as an operational limit, which is a recommendation and not a rule |
| Distinct hypotheses ever allocated | unbounded under R*; at most M under "none" | A replacement is a new hypothesis with a new index, `11` section 7.6 item 1 |
| Hypotheses that reach first data access | at most M under both | A row that has accessed data can never release, so it keeps its slot forever, and slots are distinct by invariant I1. At most M distinct slots means at most M such rows |
| Hypotheses actually tested | at most M under both | Testing follows first data access |

The guarantee needs the fourth and fifth bounds, not the second or third. A hypothesis released before data access produced no p-value and is not counted in the theorem's accounting at all. That is why reuse is safe: the sum the union bound takes runs over tested hypotheses, each at level alpha/M, and there are at most M of them.

### 2.9.2 The quantities

Notation. alpha is the target level. M is the declared maximum, undeclared in fact and symbolic here. gamma = 1/M. A row is charged at allocation and its charge is a = alpha/M. H_t is the set of rows allocated and not released at t, which includes rows that have closed: `11` section 9.1 defines Q3 over live rows "including withdrawn, failed and void rows". A row is open if it has not reached a terminal state and has not been released.

| Quantity | Symbol | Definition | Unit | Changes when |
|---|---|---|---|---|
| Allocation events | N_t | count of allocations made up to t | count | +1 at each allocation, never falls |
| Gross allocation | G_t | N_t alpha/M | alpha | +alpha/M at each allocation, never falls. **Not a field in the specification** |
| Alpha returned | Rel_t | the sum of alpha/M over rows released by t | alpha | +alpha/M at each permitted release, never falls. No aggregate field; derivable from `gamma_released` and `budget_release` |
| Charges outstanding | k(t) | the number of rows in H_t | count | +1 at allocation, −1 at release, unchanged at a terminal outcome |
| Current charges, Q3 | C_t | k(t) alpha/M | alpha | +alpha/M at allocation, −alpha/M at release. **Net, not gross** |
| Open charges | O_t | the sum of alpha/M over rows open at t | alpha | +alpha/M at allocation, −alpha/M at release, −alpha/M at a terminal outcome. Not a field; equals Lambda_t minus Lapsed_t |
| Consumed at boundaries, Q4 | S_t | the sum over rejected rows in H_t of (alpha/M) f_i at the crossing look | alpha | rises only at a rejection, never falls |
| Lapsed | Lapsed_t | the sum over terminal unreleased rows of the charge less what was consumed | alpha | rises only when a row goes terminal without consuming its whole charge, never falls. This is the field `alpha_lapsed` |
| Unconsumed | Lambda_t | C_t − S_t = O_t + Lapsed_t | alpha | moves with C_t and S_t |
| Remaining alpha budget, Q2 | B_t | alpha − C_t | alpha | −alpha/M at allocation, +alpha/M at release. The only amount available for a future hypothesis |
| Remaining allocation weight, Q1 | R^w_t | 1 − k(t)/M | pure number | −1/M at allocation, +1/M at release |
| A row's own remaining level | for row i | (alpha/M)(1 − f_i(t)) | alpha | falls as that row's looks are taken. Not a cross-hypothesis quantity and not a budget |

**The identity that ties them.** Every charge ever made is, at time t, in exactly one of four states: held and open, returned, consumed at a boundary, or lapsed. So

> G_t = C_t + Rel_t = O_t + S_t + Lapsed_t + Rel_t.

That is a partition of gross allocation, and it holds at every t under both configurations. The specification's own identities are the special cases: C_t + B_t = alpha exactly, and 0 <= S_t <= C_t.

### 2.9.3 Unconsumed is not lapsed

Three different statements were run together in Revision 6 and in the specification's prose.

- **Unconsumed** is a property of every charged row from the moment of allocation. The charge is not available for any other hypothesis. For an open row with looks still to come, part of it is still available to that row.
- **Lapsed** is a property of a terminal row only. It is the charge less what was consumed at a boundary, and it is written when the row reaches a terminal state. `11` section 9.1 defines the field as Q3 minus Q4 "restricted to closed rows".
- **A row's own remaining level** is neither. It is what the spending function leaves for that row's later looks, and it is spent or lost inside that row, never returned to the pool.

`11` section 3.2 clause (vii) says "the difference Lambda_t has lapsed, it has not been saved". For an open row the second half is true, the charge is not saved, and the first half is premature. The field definition is the precise statement and the prose is loose. That disagreement is listed in Part 4.

### 2.9.4 The six cases, under the single-look default

With one declared look, f_i = 1 at that look, so a crossing consumes the whole charge.

| Case | Charge | Consumed at boundary | Lapsed | Charge reversed | Effect on k |
|---|---|---|---|---|---|
| Allocated, not yet at first look | alpha/M | 0 | 0 | no | in H_t, open |
| Open with a future declared look | alpha/M | whatever earlier looks consumed, 0 under single look | 0 | no | in H_t, open |
| Closes without rejection | alpha/M | 0 | alpha/M | no | stays in H_t, terminal |
| Rejects at the declared boundary | alpha/M | alpha/M | 0 | no | stays in H_t, terminal |
| Withdrawn before data access, released under R* | alpha/M | 0 | 0 | alpha/M | leaves H_t |
| Withdrawn before data access, no release, or release_rule "none" | alpha/M | 0 | alpha/M | no | stays in H_t, terminal |

Under a multi-look design the rejected row's consumed amount is (alpha/M) f_i at the crossing look and its lapsed amount is the remainder. The four quantities are unchanged in kind; only the split between S and Lapsed moves.

### 2.9.5 Under release_rule = "R*"

At allocation: k rises by one, C_t rises by alpha/M, B_t falls by alpha/M, G_t rises by alpha/M.

At a permitted release: the row must be W1 or W2, that is at stage 2, 3 or 4 with `first_data_access_at` null, the reason must be in the closed list Lambda, and `release_rule` must be "R*". Then gamma_i becomes 0 with `gamma_released` true, k falls by one, C_t falls by alpha/M, B_t rises by alpha/M, Rel_t rises by alpha/M, and G_t is unchanged. The slot returns to the free pool and may be charged again to at most one later hypothesis, with both uses recorded against the slot. Invariants I1, no slot twice in H_t, and I2, the weights in H_t sum to at most one, are preserved, which is Theorem 2 of `11` section 7.5.

At a terminal outcome: k is unchanged, C_t is unchanged, and the charge moves from O_t to S_t or to Lapsed_t or partly both.

Release cannot recover budget from a row whose data have been accessed. Theorem 2(iv) bounds B_t at alpha minus the total charged to accessed rows, and that set only grows.

**Full capacity.** While k(t) = M, B_t = 0 and no allocation is possible. Under R* that state can end: a later permitted pre-access release returns a slot, k falls to M − 1, and B_t becomes alpha/M. Capacity is restored only by a release that satisfies every condition above, and never by a terminal outcome.

### 2.9.6 Under release_rule = "none"

At allocation: as above. At a withdrawal: no release is possible at any stage, so a W1 or W2 withdrawal lapses its charge exactly as a W3 withdrawal does, k does not fall, and the slot is never recharged. N_t, k and C_t are then the same count of rows, Rel_t is identically zero, G_t = C_t, and B_t is non-increasing forever. While k = M, no allocation is possible and that state is permanent.

The specification works unchanged under this setting, `11` section 13 item 5: R* is "proved safe, not proved wise", and "none" remains available and stricter. Which value is in force is not recorded, because `release_rule` must be set before the first registration and no register exists.

### 2.9.7 Two examples, symbolic

Both use a declared maximum M and a level alpha, with gamma = 1/M, and neither uses a numerical value for either. Charges are written in units of alpha/M.

**R\*.** Allocate H1 to slot a and H2 to slot b, with a and b distinct. H1 is withdrawn at stage 3 with a reason in Lambda, `first_data_access_at` null, and released. Allocate H3 to slot a. Test H2 at its single declared look, no crossing. Test H3 at its single declared look, crossing.

| Step | N_t | Rel_t | k | C_t | B_t | S_t | Lapsed_t | O_t |
|---|---|---|---|---|---|---|---|---|
| H1 allocated | 1 | 0 | 1 | 1 | M−1 | 0 | 0 | 1 |
| H2 allocated | 2 | 0 | 2 | 2 | M−2 | 0 | 0 | 2 |
| H1 released | 2 | 1 | 1 | 1 | M−1 | 0 | 0 | 1 |
| H3 allocated to slot a | 3 | 1 | 2 | 2 | M−2 | 0 | 0 | 2 |
| H2 closes, no crossing | 3 | 1 | 2 | 2 | M−2 | 0 | 1 | 1 |
| H3 closes, crossing | 3 | 1 | 2 | 2 | M−2 | 1 | 1 | 0 |

Final check: G = C + Rel = 2 + 1 = 3 = N, and G = O + S + Lapsed + Rel = 0 + 1 + 1 + 1 = 3. Three allocation events, two hypotheses tested, both bounds respected: two events reached data access, which is at most M for any M at least 2.

**"none".** Allocate H1 to slot a and H2 to slot b. H1 is withdrawn at stage 3 with a reason in Lambda. No release is possible. Test H2 at its single look, no crossing.

| Step | N_t | Rel_t | k | C_t | B_t | S_t | Lapsed_t | O_t |
|---|---|---|---|---|---|---|---|---|
| H1 allocated | 1 | 0 | 1 | 1 | M−1 | 0 | 0 | 1 |
| H2 allocated | 2 | 0 | 2 | 2 | M−2 | 0 | 0 | 2 |
| H1 withdrawn, lapses | 2 | 0 | 2 | 2 | M−2 | 0 | 1 | 1 |
| H2 closes, no crossing | 2 | 0 | 2 | 2 | M−2 | 0 | 2 | 0 |

Final check: G = C = 2 = N, and G = O + S + Lapsed + Rel = 0 + 0 + 2 + 0 = 2. The withdrawn row keeps its slot, so at M = 2 no third hypothesis could ever be allocated: k reached M and B is zero permanently. That is the difference the setting makes, shown without choosing it.

### 2.9.8 What the formulas assume, and what they do not establish

They assume that gamma = 1/M for each of the M slots, which needs M declared; that f_i and the information-fraction definition are declared on the row before the first look, which the schema requires; and that a release, if any, satisfies every condition of R*. They establish nothing about C2. S_t is bookkeeping about what inner tests consumed, not evidence that any inner test was valid, and a large S_t is not a guarantee.

None of this is implemented. There is no register, no ledger, and no charge has ever been made.

---

# PART 3. Change log

Sections not listed carry over from Revision 6 unchanged.

**3.1** 2.9 heading and 2.9.1: the single paragraph on the count becomes five units with the bound for each. Why: "at most M can ever be charged" and "a released slot may be charged again" cannot both hold, and the fix is to say which unit each bound belongs to.

**3.2** 2.8: "at most M hypotheses can ever be charged" becomes "at most M hypotheses can hold a charge at one time, and at most M can ever reach data access", plus the statement that the sequence is defined over slot indices. Why: same contradiction, at the other place it appeared.

**3.3** 2.9.2: the four quantities become twelve rows with definition, unit and when each changes, including gross allocation, returned alpha, open charges, lapsed and a row's own remaining level. Why: the brief's seven quantities were not separable in Revision 6's four, and three of them have no field in the specification, which the table now says.

**3.4** 2.9.2: added the partition identity G_t = C_t + Rel_t = O_t + S_t + Lapsed_t + Rel_t. Why: it is what makes the seven quantities checkable against each other rather than a list.

**3.5** 2.9.3: new. Why: Revision 6 called C_t − S_t lapsed at every t, which pre-judges terminal status for open rows. The section separates unconsumed, lapsed and a row's own remaining level, and records that `11` section 3.2 clause (vii) is loose where the field definition is precise.

**3.6** 2.9.4: new table of the six cases under the single-look default, with charge, consumption, lapse, reversal and effect on k for each. Why: the brief asks for the treatment of each case and Revision 6 gave it in prose that mixed them.

**3.7** 2.9.5: added the full-capacity qualification. Why: "no further allocation is possible at any level" was unconditional and false under R*, where a permitted release restores capacity.

**3.8** 2.9.6: new, separating the "none" configuration. Why: Revision 6 described it in one sentence inside the release paragraph, and the brief asks for equations that work under both.

**3.9** 2.9.7: new, two symbolic examples with the running quantities and a final check of the identity. Why: brief deliverable 2, and the check is what shows the identity holds rather than asserts it.

**3.10** 2.9.8: renamed and extended from "what the formulas assume" to include what they do not establish. Why: S_t is easily read as evidence about validity and is not.

**3.11** 3.6 of the previous log: "the field set must be named because two exist" becomes three, matching the findings, the note and Part 4. Why: a patch was applied in two places and missed in the third. This is the inconsistency the brief identifies.

**3.12** 2.1 note on blocker 16: the clearing path is stated as three items in a fixed order, the same three that appear in the table. Why: the table, the findings and the note described the same requirement in three slightly different shapes.

**3.13** 2.1: added the statement that dependencies overlap and the groups do not sum to nineteen. Why: blocker 16 needs an owner approval, a maximum and an implementation at once, and the summary lists read as though they partitioned the set.

**3.14** 2.3: the safeguard is labelled S1' and marked proposed and not in force, in the heading and in the text. Why: it is a proposal, and unlabelled it reads as an adopted control.

**3.15** Part 4: new, listing the ambiguities in the specification itself rather than in this document.

**3.16** Unchanged: 2.2 apart from its Gate B wording, 2.4, 2.5, 2.6, 2.7, the note on blocker 2, all six hypothesis statuses, the window findings and the verdict.

---

# PART 4. Unresolved specification ambiguities

These are places where the held documents do not settle a question. None is resolved here, and none is resolved by assumption.

1. **The label on Q3.** `11` section 3.1 and section 9.1 call C_t "cumulative alpha allocated" while defining it over a set that shrinks at a release, and section 3.2 clause (v) has B_t rising at a release, which means C_t falls. The quantity is net current charge. Whether the field should be renamed, or a gross field added beside it, is a specification decision. This document uses C_t as net and defines gross separately, and says the gross quantity has no field.

2. **Lambda_t against `alpha_lapsed`.** Section 3.2 clause (vii) calls C_t − S_t lapsed at every t. Section 9.1 defines the field as Q3 minus Q4 restricted to closed rows. The two cannot both be the definition of lapsed. This document follows the field and treats the clause as loose prose, which is an interpretation and not a reading the specification compels.

3. **Whether "section 4" in blocker 16 means section 4 of `09`.** The row names no document. I take it to be `09` section 4 from three internal references: the opening summary says the procedure is "specified in full in section 4", section 8 says Alpha-Spending "as specified in section 4" is valid for future hypotheses, and 6.2 contrasts it with "the procedure in section 4 of this document". That is an inference from cross-reference, not a statement in the row, and it stays unresolved.

4. **Which field set an approval of "the per-cell fields" would cover.** Three lists exist: `09` section 4.9 with five fields including `wealth_ledger`; `11` section 9.1 with a twelve-field budget block including `cumulative_alpha_allocated`, `alpha_lapsed` and `release_rule`; and `04_register_design` section 4 with a third set of per-cell columns. An approval that does not name one leaves the blocker open in a different place.

5. **Whether any approval exists outside the held record.** Nothing in the transcript approves section 4, the wealth ledger or the per-cell fields; the only approval today is the three settings at 12:36. I cannot establish that none exists elsewhere, and I do not treat silence as absence of an approval, only as absence of evidence for one.

6. **Which release configuration is in force.** `release_rule` must be recorded before the first registration and no register exists. This document does not choose between R* and "none"; it gives the equations for both and states the consequence of each.

7. **Whether an access log exists.** The adoption record states there is none and nothing held contradicts it. Without one, release cannot be audited, and the safe configuration is no release, which is a recommendation and not a finding.

8. **The maximum.** Undeclared, and it is blocker 11's subject. Every formula here is symbolic in M for that reason, and the constant sequence cannot be written down until M is.

9. **How many releases a slot may have.** R* sets no limit. The adoption record recommends two per slot index as an operational bound and states the reason is legibility, not statistics. A recommendation is not a rule, so the number of allocation events over all time is unbounded on the documents held.

---

# PART 5. Final status

**Blockers.** Eleven open, eight partially evidenced, none documentarily resolved, none closed. Blocker 16 is open, type his decision, cleared by an owner approval of section 4 with the wealth ledger and the per-cell fields, a declared maximum and an implementation.

**Windows.** None qualifies. 2016-2025 remains RESERVED. 2013-2015 is a third spent window, not a fallback.

**Hypotheses eligible for registration in principle:** three, N103, N104 and N105. Registered, allocated, preregistered and testable: zero.

**Governing settings.** Adopted, prospective from 10 December 2026: alpha 0.05, uniform allocation over a declared maximum, release before data access only, single look by default, group-sequential only with an established joint null law, anytime-valid only with a valid method. The maximum is undeclared. `release_rule` is unset.

**Implementation.** No register, no ledger, no access log. S1' is proposed and not in force.

**Execution.** None authorised and none performed. No backtest, no new cell, no parameter optimisation, no price-data calculation, no reserved-window inspection, no allocation, no registration, no preregistration, no test, no trade, no blocker closure and no historical verdict change.

**Verdict, unchanged and not upgraded.** GOVERNANCE CLEARANCE BLOCKED BY BOTH. This revision corrects the accounting model and one contradiction inside it. It does not touch the clearance question, because the accounting is not what blocks clearance: the absent window and the absent inner-test validity argument are.
