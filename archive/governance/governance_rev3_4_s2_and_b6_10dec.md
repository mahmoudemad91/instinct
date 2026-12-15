# Revision 3.4. The slot-level proof and B6, corrected

10 December 2026. Documentary audit only. Authorises nothing.

Two corrections to Revision 3.3, both mine:

1. The proof mixed two formulations. S2 was stated as validity conditional on slot assignment, and Section 1.3 then used validity conditional on the full pre-access filtration, which does not follow from it. Option A is taken here: S2 is kept as stated and the proof is done directly by partitioning over occupants.
2. B6 treated disjoint samples as though they delivered independence. They do not. B6 now demands a demonstrated argument, and it now covers the second selection layer, the slot assignment itself.

---

# 1. Corrected S2 and the corrected proof

## 1.1 The assumptions, stated once

**(A1) At most one occupant reaches access in each slot.** A released hypothesis never accesses, and a hypothesis that accesses is permanent. So the events {O_i = h} over h are mutually exclusive for each fixed i, with an additional "empty" case.

**(A2) A hypothesis occupies at most one slot.** A single allocation per hypothesis. This is not needed for the bound; it is needed for the accounting.

**(A3) S2 holds for every possible occupant.** For every h and every slot i in which h could land, and for all u in [0,1]:

  P( P_h <= u | O_i = h, H_h ) <= u.

**(A4) At most M slots.** So Boole applies over M terms.

## 1.2 What each assumption is for

(A1) and (A4) are structural and follow from the release rules already adopted.

(A3) is the substantive assumption and it is the only one that could fail. It is not implied by marginal validity: a hypothesis considered alone can have a valid p-value and still have an inflated one conditional on being the hypothesis that landed in the slot. That is the exact gap identified in the previous round, and it is closed by assumption here rather than by proof, because it cannot be proved from the allocation rules alone.

Two things make (A3) credible, and they are grounds for believing it rather than premises of the bound:

- **Occupancy determined before access.** If the event {O_i = h} is a function of information that does not include h's evaluation data, conditioning on it does not move the distribution of P_h under H_h.
- **Release not informed by overlapping data.** This is the condition added in Revision 3.3: a release decision must not be informed by data inside the evaluation window of the incoming hypothesis. Without it, {O_i = h} could depend on data overlapping h's test data, and (A3) could fail even though release formally preceded access.

Revision 3.3 placed these in the proof. They belong in the justification of (A3), which is where they now sit.

## 1.3 The proof

Fix a slot i and let alpha = 0.05/M. By (A1) the events {O_i = h} are mutually exclusive, so:

  P(E_i) = sum_{h : H_h true} P( O_i = h ) * P( P_h <= alpha | O_i = h, H_h )

  <= sum_{h : H_h true} P( O_i = h ) * alpha      by (A3)

  <= alpha * sum_{h : H_h true} P( O_i = h )

  <= alpha,       since the sum of mutually exclusive probabilities is at most 1.

So P(E_i) <= 0.05/M for every slot i. Applying Boole's inequality across the M slots:

  P( union_{i=1..M} E_i ) <= sum_{i=1..M} P(E_i) <= M * 0.05/M = 0.05.

No conditional statement about the full filtration appears anywhere in this argument, and none is needed.

## 1.4 Where the conditional form still earns its place

(A3) is a conditional statement, just not the one Revision 3.3 wrote into the proof. It is conditional on assignment. For a slot that is never reused the occupant is fixed before the data, {O_i = h} carries no information about P_h, and (A3) reduces to marginal validity. For a reused slot the occupant is random and (A3) is strictly stronger than marginal validity.

That is the whole classification, and it now rests on one assumption instead of two mixed ones.

---

# 2. Corrected B6

## 2.1 What was wrong

Revision 3.3 offered "selection and confirmation on disjoint samples" as though disjointness delivered validity. It does not. Two samples can be disjoint in time and remain dependent through serial correlation across the boundary, through common factors, and through volatility regimes that span both. Two different instruments are not independent merely for being different. Disjointness is a necessary housekeeping condition, not a validity argument.

Revision 3.3 also corrected only the first selection layer. A hypothesis can survive a candidate search on one sample and still be selected again into a slot. Correcting the search does not correct the assignment.

## 2.2 Replacement wording for B6

**B6. Selection-aware validity.**

Two selection layers must be addressed separately. Layer one is the search that produced the hypothesis. Layer two is the slot assignment that placed it in an allocated slot.

For layer one, where the hypothesis was selected using data not disjoint from its evaluation data, the selection method must be named and its validity argument derived. One of the following must be supplied, with the derivation shown:

  a. **Conditional validity given the selection sample.** The evaluation p-value is valid conditional on the selection sample, with the conditioning argument stated and the relevant dependence structure addressed rather than assumed away.
  b. **Independence under a justified sampling model.** Independence between the selection sample and the evaluation sample is claimed only under a stated model that makes it true, with the mixing or separation assumption named. Disjointness of dates or of instruments is not such a model and is not sufficient on its own.
  c. **A conditional or selective-inference construction.** A post-selection p-value computed conditional on the selection region, with the conditional null distribution derived or bounded.
  d. **Multiplicity adjustment covering the full selection rule**, not only the surviving hypothesis.

For layer two, the resulting p-value must satisfy (A3) with respect to the slot-assignment process: it must remain valid conditional on the hypothesis having been assigned to that slot. Where a slot is reused, this is a separate requirement from layer one and is not implied by it. If the assignment can depend on data overlapping the evaluation window, (A3) fails and the hypothesis does not pass, whatever its layer-one argument.

Where both selection layers are disjoint from the evaluation data, B6 is satisfied by stating that fact, identifying both disjoint samples, and naming the sampling assumption under which disjointness implies the needed independence. If no such assumption can be named, B6 is not satisfied.

B6 is new to this record. Revision 3.2 did not contain it, and B4 and B5 do not imply it.

---

# 3. The assumptions the guarantee rests on, in plain terms

The familywise guarantee under reuse holds if four things are true.

One hypothesis at a time can reach access in a given slot, which the release rules already ensure.

There are at most as many slots as the declared maximum, which is definitional.

Each hypothesis's p-value is valid conditional on that hypothesis having landed in the slot it landed in. This is the load-bearing assumption and it is the only one that is not structural.

And that conditional validity is credible, which requires that the slot assignment be settled before the hypothesis's evaluation data is touched, and that no release decision be informed by data inside the incoming hypothesis's evaluation window.

If the third fails, the guarantee fails and no amount of correct bookkeeping restores it. If the fourth fails, the third becomes doubtful, and there is nothing in the record to show it does not fail, because there is no access log.

---

# 4. Verdict on Revision 3.3

**Revision 3.3 is accepted with the proof and B6 replaced as above.** Revision 3.4 supersedes it on those two sections only.

The two-gate structure stands. Gate A stands unchanged. Gate B stands with B1 as corrected in 3.2, B2 to B5 unchanged, and B6 as corrected here. The release condition identified in 3.3 stands and is now located in the justification of (A3) rather than in the proof.

The substantive position is unchanged: no window passes Gate A, no hypothesis has a Gate B argument, there is no access log, and the release guarantee cannot be evidenced. Nothing here makes the programme testable.

Alpha remains 0.05. Uniform allocation over a declared maximum stands. Slot-release rules stand. The single-look default and the group-sequential and anytime-valid conditions stand. Prospective scope from 10 December 2026 stands. The allocation cap remains pending. The six proposed hypotheses stand at four in final specification form. The nineteen governance blockers remain open. The 2016-2025 window remains RESERVED.

No backtests, no new cells, no experiments, no parameter optimization, no price-data calculations, no reserved-window inspection, no trading, no historical verdict changes, no allocations, no preregistration, no testing and no blocker closures were performed.
