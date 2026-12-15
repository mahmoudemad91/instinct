# Revision 3.3. Slot-level FWER under reuse, and the scope of selection-aware inference

10 December 2026. Documentary audit only. Authorises nothing.

Three corrections to Revision 3.2, all mine:

1. Revision 3.2 did not establish the FWER guarantee under slot reuse. With random occupancy the set of hypotheses reaching access is random, and unconditional marginal validity of a hypothesis considered alone does not prove validity for a randomly chosen slot occupant. The guarantee is established below, and it identifies one missing condition.
2. Revision 3.2 was categorical about same-data selection. Naive testing after same-data selection is invalid. Selection-aware inference is not impossible, and the document should have said so.
3. Revision 3.2 claimed same-data selection was already excluded by B4 and B5. Their wording does not do that. The exclusion is a new requirement and is added openly as B6.

---

# 1. The slot-level FWER guarantee

## 1.1 Setup

M declared slots, level 0.05/M each. Each hypothesis h in the family has a p-value P_h computed from its own evaluation data. A_h is the event that h reaches first data access. O_i is the occupant of slot i at the moment of access, or empty.

E_i is the event that slot i produces a false rejection:

  E_i = { there is h with O_i = h, H_h true, P_h <= 0.05/M }.

Boole's inequality gives P( U_i E_i ) <= sum_i P(E_i) unconditionally, with no assumptions. The whole question is whether each P(E_i) is bounded by 0.05/M. With a fixed occupant and a valid p-value it is. With a random occupant it is not automatic, and that is the gap Revision 3.2 left open.

## 1.2 The assumptions that close it

**(S1) Occupancy is measurable before access.** Every release and replacement decision that determines O_i is made before any hypothesis accesses its evaluation data, and is a function only of information outside every evaluation window in the family.

**(S1') The missing condition.** A release or replacement decision must not be informed by data that lies inside the evaluation window of the hypothesis taking the slot. The existing rule "release before data access" does not by itself secure this. A release could be prompted by another hypothesis's result on a window that overlaps the incoming hypothesis's window. In that case O_i is not measurable with respect to the incoming hypothesis's own pre-access information, and the guarantee fails at that slot.

This is not a new allocation rule. It is a restriction on the evidence that may inform a release, and it should be written into the release procedure.

**(S2) Validity conditional on assignment.** For every h, P( P_h <= u | O_i = h, H_h ) <= u for all u. Conditional validity given the full pre-access filtration F_pre implies this, because O_i is F_pre-measurable under (S1) and (S1'). Independence of the assignment from P_h would also suffice, but nothing in the rules supplies independence.

**(S3) One access per slot.** A released hypothesis never accesses, and a hypothesis that accesses is permanent, so each slot has at most one occupant that ever reaches a test.

**(S4) At most M nulls access.** At most M slots, one access each.

## 1.3 The proof

Under (S1), (S1'), for each slot i and each h:

  P( E_i | F_pre ) = sum_h 1{O_i = h} 1{H_h true} P( P_h <= 0.05/M | F_pre )

  <= sum_h 1{O_i = h} 1{H_h true} 0.05/M     by (S2)

  <= 0.05/M.

Taking expectations, P(E_i) <= 0.05/M for every i. Summing over the M slots and applying Boole:

  P( U_{i=1..M} E_i ) <= sum_{i=1..M} P(E_i) <= M * 0.05/M = 0.05.

So the guarantee does extend to reuse, and the price is (S2). That is the substantive answer to the question, and it changes the classification in Revision 3.2: conditional validity is not merely a conservative internal standard across the board. It is the operative requirement for any slot that is reused, because the occupant of a reused slot is random and the union bound needs the p-value to be valid conditional on which hypothesis landed there.

For a slot that is never reused, the occupant is fixed before the data and marginal validity suffices, exactly as Revision 3.2 said.

## 1.4 What is still not established

The programme has no access log, so (S1) cannot be demonstrated and (S1') is not written into any procedure. The guarantee is therefore available in principle and unavailable in evidence. That reinforces the recommendation already recorded in Revision 3, Part 3: no release until an access log exists.

---

# 2. Same-data selection, stated correctly

Revision 3.2 wrote that a hypothesis selected on its own test data has no valid marginal null distribution and that "no rewording of the requirement supplies it". The first clause is true of naive testing. The second was too strong, and the categorical framing obscured four routes that do work.

**Route 1. Naive testing after same-data selection.** Invalid. The selection event is a function of the test data, so the nominal level is not the level. Nothing in this document permits it.

**Route 2. Selective inference conditioning on the selection event.** A post-selection p-value computed conditional on the selection region can be valid at its nominal level, provided the conditional null distribution is derived or bounded. The conditioning event here is a function of the full data and is not the pre-test filtration, so this is a different object from F_{i-1}, and it must be derived as such.

**Route 3. Multiplicity adjustment over the selection procedure.** If the hypothesis was chosen as the best of k candidates on the same data, an adjustment accounting for all k can be valid. The adjustment must cover the actual selection rule, not just the surviving hypothesis.

**Route 4. Sample splitting or independent confirmation.** Select on one part, test on a disjoint part. Valid, and the cheapest route in practice. It converts same-data selection into the disjoint-data case, which is already covered.

So the correct requirement is not a prohibition but a demand: a hypothesis selected on data not disjoint from its test data must name its selection-aware method from one of routes 2 to 4 and supply that method's validity argument. The burden is higher, and it is not a wall.

---

# 3. Replacement wording

## 3.1 Replaces the last two paragraphs of Section 1.2 of Revision 3.2

**Dependence and selection are different failures, and only one of them is closed by an adjustment.**

Arbitrary dependence between valid p-values is a statement about their correlation, and the union bound absorbs it.

Data-dependent selection on the test data is different. If H_i was chosen because its statistic looked good on the very data now used to test it, then a naively computed P_i is not a p-value under H_i: the selection event is a function of the test data, so its distribution differs from that of a pre-specified p-value, and P(P_i <= u) <= u fails in the marginal sense as well. The union bound cannot rescue that number, because the object it needs does not exist.

What can rescue the hypothesis is a different computation. Selective inference conditioning on the selection event, multiplicity adjustment covering the whole selection rule, or selection on one sample and confirmation on a disjoint one can each restore a valid p-value at its stated level. Those routes are not available by default, they are not implied by anything written here, and each must be named and derived before it is used. A hypothesis selected on its own evaluation data is therefore not automatically excluded. It is required to bring a selection-aware validity argument, and the absence of one is what excludes it.

## 3.2 Replaces Section 1.3 of Revision 3.2 in full

**When marginal validity survives selection.** It survives when the selection does not depend on the data being tested:

- The hypothesis was fixed before any data were examined.
- The hypothesis was selected using data disjoint from the test data, such as an earlier period or a different instrument.
- The hypothesis was selected on prior data and tested on fresh data arriving later, which is the natural online structure, provided the selection event is enumerated in the pre-test filtration.

It does not survive when the selection uses the test data, unless one of the selection-aware routes in Section 3.1 supplies a valid replacement p-value. Without such a route the naive number is not a p-value and neither the marginal nor the F-conditional form applies to it.

## 3.3 Replaces Section 1.4 of Revision 3.2

**What the filtration condition is, case by case.**

- **Fixed pre-specified single-look test, slot never reused.** Marginal validity suffices for the union bound. The conditional form is a conservative internal standard here, not a requirement.
- **Fixed pre-specified single-look test on a slot that may be reused.** Conditional validity given the assignment is required, because the occupant is random. This is where the conditional form earns its place.
- **Online selection on prior data, tested on fresh data.** Conditional validity given the pre-test filtration is a strong sufficient condition and covers the case, provided the selection event is enumerated in that filtration.
- **Same-data selection.** The pre-test filtration condition does not correct it, because the selection event is not in that filtration. A selection-aware method is required, per Section 3.1.
- **Sequential or anytime-valid testing.** The declared method must establish its own validity across looks; the single-look conditions do not carry over.

## 3.4 Replaces the final sentence of the Section 2.1 note in Revision 3.2

Nothing here weakens the safeguards against selection. The selection event must be enumerated in F_{i-1} under B2. A hypothesis selected on its own test data must supply a selection-aware validity argument under B6. It is not excluded by B4 or B5, which address dependence, non-stationarity and sequential validity respectively and say nothing about selection. It is excluded by the absence of a B6 argument.

## 3.5 New requirement, openly added

**B6. Selection-aware validity where selection is not disjoint.** Where the hypothesis was selected using data that is not disjoint from its evaluation data, the selection method must be named and its validity argument derived: selective inference conditioning on the selection event, multiplicity adjustment covering the full selection rule, or selection and confirmation on disjoint samples. The derivation must show the resulting p-value is valid at the level claimed. Where the selection is disjoint from the evaluation data, B6 is satisfied by stating that fact and identifying the disjoint sample.

B6 is new. Revision 3.2 did not contain it, and B4 and B5 do not imply it.

---

# 4. Verdict on Revision 3.2

**Revision 3.2 is accepted as the governance record with the replacements in Section 3 above.** Revision 3.3 supersedes it on those passages.

Three things changed materially:

- The slot-level FWER guarantee is now proved, and it rests on an assumption the rules did not previously secure: a release decision must not be informed by data inside the incoming hypothesis's evaluation window. That condition is missing from the release procedure and should be written into it.
- Conditional validity is reclassified. It is conservative for fixed, never-reused single-look tests, and it is the operative requirement for any reused slot. Revision 3.2 had it as conservative across the board, which was wrong.
- Same-data selection is a higher bar rather than a wall. Four routes are named and B6 requires one of them.

None of this makes the programme testable. No window passes Gate A, no hypothesis has a Gate B argument, and there is no access log, so even the release guarantee cannot be evidenced.

The two-gate structure stands. Gate A stands unchanged. Gate B stands with B1 as corrected in 3.2 and B6 added. The checklist and the earlier verdict stand: no current evaluation window satisfies both gates.

Alpha remains 0.05. Uniform allocation over a declared maximum stands. Slot-release rules stand. The single-look default and the group-sequential and anytime-valid conditions stand. Prospective scope from 10 December 2026 stands. The allocation cap remains pending. The six proposed hypotheses stand at four in final specification form. The nineteen governance blockers remain open. The 2016-2025 window remains RESERVED.

No backtests, no new cells, no experiments, no parameter optimization, no price-data calculations, no reserved-window inspection, no trading, no historical verdict changes, no allocations, no preregistration, no testing and no blocker closures were performed.
