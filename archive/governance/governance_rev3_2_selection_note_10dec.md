# Revision 3.2. Selection validity and the union bound

10 December 2026. Documentary audit only. Authorises nothing.

Scope: the final note in Section 1 of Revision 3.1. Nothing else is reopened.

---

# 1. The mathematical finding

## 1.1 The union bound needs only marginal validity

With M declared slots and a fixed level 0.05/M per slot, let N be the set of hypotheses that are null when tested, so |N| <= M. Then

  FWER = P( U_{i in N} { P_i <= 0.05/M } ) <= sum_{i in N} P( P_i <= 0.05/M ) <= |N| * 0.05/M <= 0.05.

Assumptions required: each P_i is super-uniform under its own null, marginally, with the probability taken over all randomness; and |N| <= M. Nothing else. No independence between p-values, no conditional super-uniformity, no joint null law. The inequality is Boole's and it is indifferent to the dependence structure. It is conservative rather than tight, which is a power question and not a validity question.

So for a fixed set of hypotheses tested once each at a common level, marginal validity is sufficient and is the operative requirement. On this point Revision 3.1 was correct.

## 1.2 Dependence and selection are different failures

Arbitrary dependence between valid p-values is a statement about their correlation. The union bound absorbs it.

Data-dependent selection is a different thing. If H_i was chosen because its statistic looked good on the very data now used to test it, then P_i is not a p-value under H_i at all. The selection event is a function of the test data, so the distribution of P_i given selection is not the distribution of a pre-specified p-value, and P(P_i <= u) <= u fails in the marginal sense as well. The union bound cannot rescue it, because the object it needs does not exist.

This is the sentence in Revision 3.1 that was too broad. I wrote that the online procedure controls under arbitrary dependence provided each p-value is unconditionally valid, and concluded that conditional super-uniformity is therefore stronger than necessary. The premise is right and the conclusion does not follow. "Arbitrary dependence" in that result means correlation among valid p-values. It does not mean arbitrary selection. A procedure that tolerates any correlation still requires each p_i to be a p-value, and selection on the test data is precisely what stops it being one.

## 1.3 When marginal validity survives selection

It survives when the selection does not depend on the data being tested:

- The hypothesis was fixed before any data were examined.
- The hypothesis was selected using data disjoint from the test data, such as an earlier period or a different instrument.
- The hypothesis was selected on prior data and tested on fresh data arriving later, which is the natural online structure, provided the selection event is enumerated in the pre-test filtration.

It does not survive when the selection uses the test data. Then neither the marginal form nor the F-conditional form is available, because the conditioning event is not in F_{i-1}. That case needs selection-aware inference, a disjoint selection sample, or a holdout, and no rewording of the requirement supplies it.

## 1.4 What the filtration condition is

- **A deliberately conservative internal standard** for ordinary fixed single-look testing of pre-specified hypotheses under uniform allocation. Here marginal validity suffices and the conditional form is stronger than the method needs.
- **A requirement of the adopted procedure** only in the sense that the procedure assumes validity. For a pre-specified hypothesis that assumption is marginal.
- **A genuine requirement** under adaptive selection on non-disjoint data, under sequential or anytime-valid designs where the null law across looks is what delivers validity, and wherever the owner has imposed it as an internal standard.

## 1.5 Joint null law

For ordinary fixed single-look testing under uniform allocation, a valid marginal null distribution for the test statistic is sufficient. The union bound never needs the joint law across hypotheses, even when two hypotheses are tested on the same data.

A joint law is required where the method uses it: sequential designs, where validity comes from the joint distribution across looks; anytime-valid methods, where the object is a process rather than a single statistic; and any procedure that operates on the joint distribution of the p-value vector.

So B1 as written over-specifies. It should require the null law the declared method needs, and no more.

---

# 2. Replacement wording

This text replaces the final note in Section 1 of Revision 3.1. B2 to B5 stand unchanged. B1 is replaced as set out in 2.2.

## 2.1 The note

**One note on what the adopted method requires.**

The union bound over the M declared slots needs only that each null p-value be super-uniform under its own null, integrating over all randomness. It needs neither independence nor conditional super-uniformity. For a hypothesis fixed before the data, or selected on data disjoint from the data it is tested on, the marginal condition is therefore the operative requirement, and the conditional form above is a deliberately conservative internal standard rather than a requirement of the method.

Two qualifications, neither of them small.

First, arbitrary dependence between valid p-values is not the same thing as selection. The union bound is indifferent to how the p-values are correlated. It is not indifferent to how the hypotheses were chosen. A hypothesis selected because its statistic looked good on the data now being tested has no valid marginal null distribution either, so neither the marginal nor the conditional form is available to it. That case requires selection-aware inference, a disjoint selection sample or a holdout. No wording of this requirement supplies it, and this document does not claim that it does.

Second, the conditional form conditions on F_{i-1}, which is information available before the test. It therefore covers a hypothesis selected on prior data and tested on fresh data, provided the selection event is enumerated in F_{i-1}. It does not cover selection that uses the test data itself, because that event is not in F_{i-1}, and conditioning on the pre-test filtration cannot remove it.

The conditional form is genuinely required where the hypothesis was selected on data not disjoint from the test data, where the method is sequential or anytime-valid and validity comes from the null law across looks, and wherever the owner has imposed it as an internal standard. It is conservative for ordinary fixed single-look testing of pre-specified hypotheses under uniform allocation.

Nothing here weakens the safeguards against selection. The selection event must be enumerated in F_{i-1} under B2, and a hypothesis selected on its own test data remains ineligible under B4 and B5 and under this note.

## 2.2 B1, replaced

**B1. The null law the declared method requires.** For ordinary fixed single-look testing under uniform allocation, a marginal null distribution for the test statistic, stated as a joint law of the data under the null only to the extent the statistic's distribution needs it. For sequential designs, anytime-valid methods, or any procedure operating on the joint distribution of the p-value vector, the joint null law across looks or across hypotheses, stated in full. The requirement is whatever the declared method's validity argument actually consumes, stated in advance, and not more.

---

# 3. Verdict on Revision 3.1

**Revision 3.1 is accepted as the governance record, with the Section 1 note replaced by 2.1 and B1 replaced by 2.2.** Revision 3.2 supersedes it on those two points only.

The two-gate structure stands. Gate A, the provenance audit, stands unchanged. Gate B stands with the corrected B1. The checklist and the verdict stand: no current evaluation window satisfies both gates, and the two failures are independent.

The error corrected here was mine, and it ran in the direction of permissiveness: I had implied that unconditional validity would cover selection, which would have let a hypothesis selected on its own evaluation data pass the gate. That is the failure mode the gates exist to prevent, and the note now says so explicitly.

Alpha remains 0.05. Uniform allocation over a declared maximum stands. Slot-release rules stand. The single-look default and the group-sequential and anytime-valid conditions stand. Prospective scope from 10 December 2026 stands. The allocation cap remains pending. The six proposed hypotheses stand at four in final specification form. The nineteen governance blockers remain open. The 2016-2025 window remains RESERVED.

No backtests, no new cells, no experiments, no parameter optimization, no price-data calculations, no reserved-window inspection, no trading, no historical verdict changes, no allocations, no preregistration, no testing and no blocker closures were performed.
