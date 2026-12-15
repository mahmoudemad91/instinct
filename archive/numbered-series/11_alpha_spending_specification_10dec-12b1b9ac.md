# Alpha-Spending specification: consolidated revision

Revision of `10_mathematical_audit_10dec.md`, produced in response to the Final Correction Audit received 10 December 2026 at Telegram 89075692 and 89075696. Statistical methodology and register design only. This document replaces the previous audit as the specification of record; where the two disagree, this one governs, and §12 lists every point on which they disagree.

## Restrictions in force

**No backtests. No new research cells. No optimization. No inspection of the reserved 2016-2025 window. No historical data sweeps. No trading. No implementation of R901 to R903. No changes to historical verdicts or counts. No blocker closed without evidence or explicit authorization. Nothing in this document claims that the procedure validates existing candidates or repairs historical conclusions.**

**Execution status: NOT AUTHORIZED. No execution and no historical-data inspection occurred in producing this document.** Every number in it is either quoted from a cited source or derived by hand from the symbolic parameters stated alongside it. §10.7 records the derivation of each one. No price series, no ledger row and no reserved-window data were read, counted or computed on.

---

# 0. Status of this document

| Item | State |
|---|---|
| What this is | A complete revised specification, not a set of patches to the previous audit |
| What it supersedes | `10_mathematical_audit_10dec.md` in full, on every point of specification and arithmetic |
| What it does not supersede | The paper verification in that document's §1, which stands and is restated in condensed form in §2 below |
| Defects corrected | The five in the brief, listed in §1.1, plus one found during this revision; all itemised in §12 |
| What remains open | Assumptions and limitations in §13. None of them is an internal inconsistency |
| Verdict | §14 |

Two of the five defects were conceded before this revision was written and are corrected rather than defended: the alpha-budget arithmetic in §3 and the p-value selection statement in §6. The other three are corrected in §5, §7 and §8. A sixth defect, C17 in §12, was found while rebuilding the examples: a crossing illustration in the previous audit's §5.2 used a p-value that could not have crossed the boundary it was compared against.

---

# 1. Scope

## 1.1 The five defects this revision corrects

**D1. Alpha-budget arithmetic.** The previous audit reported a "remaining budget" of 0.95625 after three allocations of γ = (0.5, 0.25, 0.125). That number is 1 − 0.04375, which subtracts an alpha quantity from the number one and leaves a quantity in no unit at all. It is neither a remaining allocation weight (0.125) nor a remaining alpha budget (0.00625). The error was not a slip in one cell: the document used one pair of field names, `cumulative_alpha_spent` and `remaining_alpha_budget`, for two different quantities, so every table that carried it was wrong in the same way. Corrected in §3, with four formally distinct quantities replacing the two conflated ones, and every affected table rebuilt in §10.

**D2. p-value selection.** The previous audit stated in §3.2 that "the maximum of several valid p-values is not a valid p-value". That is inverted. The maximum is valid and conservative; it is the minimum that fails without adjustment, and the minimum is exactly what "keep the best of several instruments" produces. Corrected in §6, which replaces the single sentence with the five distinct operations the brief asks about, each with its validity condition and its required adjustment.

**D3. Conditional validity.** The previous audit required evaluation data to be "conditionally independent of the past". That is sufficient but stronger than necessary, and stating it as the requirement conflates a sufficient condition with the condition the proof uses. Corrected in §5, which states the requirement as conditional super-uniformity of the reported p-value given the filtration, says what the composition proof actually consumes, and separates what is mathematically necessary from what is governance policy.

**D4. Lifecycle and withdrawal.** The previous audit's withdrawal example allocated γ to H_5 and then discussed withdrawal "before preregistration", without saying at which stage the allocation occurred, so the example could be read as allocating before the stage that was supposed to precede allocation. Corrected in §7, which defines seven stages, fixes the moment of indexing and the moment of allocation, defines three withdrawal categories keyed on data access rather than on paperwork, and states and proves the release rule.

**D5. Repeated looks.** The previous audit said a boundary computed for overlapping windows or a path-dependent exit is "computed under an assumption known to be false", which overstates the case: overlap does not automatically make a valid joint null model impossible, it makes the joint law unknown by default. Corrected in §8, which permits a group-sequential boundary only where the assumed joint null distribution and the resulting guarantee are established, and marks each case as mathematically supported or prohibited by governance policy.

## 1.2 What this revision does not reopen

The composition theorem of §4 is unchanged in substance from the previous audit and is restated with its proof. The paper verification is unchanged: the source is Tian and Ramdas, "Online control of the familywise error rate", arXiv:1910.04900v2, and the procedure is Foster and Stine's Alpha-Spending stated as equation (2) there. The classification of the nineteen blockers is unchanged and none of them is closed. No research question outside the five defects is reopened.

## 1.3 What this document is not

It is not an authorization to adopt, implement, backtest or trade. It is not evidence that any existing cell is valid. It is not a repair of any historical conclusion. §14 states this again at the end, and §13 lists what the document cannot establish.

---

# 2. The procedure and its guarantee, restated

Condensed from the previous audit's §1, which read the source rather than recalling it. Nothing in this section is new work.

## 2.1 Source

The paper is Tian, J. and Ramdas, A., **"Online control of the familywise error rate"**, arXiv:1910.04900v2 (9 March 2020); *Statistical Methods in Medical Research* 30(4):976-993, April 2021, doi 10.1177/0962280220983381. There is no paper under the title "A general class of online, anytime-valid hypothesis testing procedures"; that title was an error in the original brief, not in document 09. Alpha-Spending itself is Foster and Stine's (2008); the paper states it as equation (2) and analyses its power in Section 4.1.

## 2.2 The procedure

For FWER level α, given an infinite nonnegative sequence (γ_s) with Σ_s γ_s = 1, hypothesis i is tested at level

  **α_i := α γ_i.**   (2)

Two features matter downstream and are easy to lose. γ is a fixed allocation across hypotheses, not a spending function of an information fraction; and the index runs over an unbounded sequence, so a procedure that intends to test indefinitely cannot put all its mass on a finite prefix.

## 2.3 The guarantee

The guarantee is not a numbered theorem. It is the chain in equation (6):

  PFER := E[V] = E[ Σ_{i∈H_0} 1{P_i ≤ α_i} ] = Σ_{i∈H_0} E[1{P_i ≤ α_i}] ≤ Σ_{i∈H_0} α_i ≤ Σ_{i∈N} α_i = α,

with FWER ≤ PFER by Markov's inequality. The paper bounds the expected number of false rejections and FWER control is the corollary. Two consequences: the guarantee is real, and it is slack by the expected number of false rejections, which is part of the power cost.

## 2.4 The two assumptions

| # | Assumption | What it excludes |
|---|---|---|
| P1 | The level is predictable: α_i (hence γ_i, when data-dependent) is measurable with respect to everything observed before hypothesis i is tested | Choosing or adjusting α_i after seeing P_i or the data behind it |
| P2 | The reported p-value is conditionally super-uniform given the past: P(P_i ≤ x \| H_i true, A_i) ≤ x for every x ∈ [0,1] | A p-value computed on data that chose the hypothesis, or under a null law that ignores the dependence on the past |

P2 is the form used in this document. §5 explains why it is stated conditionally, and what is and is not implied by the weaker marginal version.

Nothing else is assumed: no independence, no local dependence, no uniform conservativeness, no known number of hypotheses, no known proportion of non-nulls, and no bound on the number of looks. The previous audit listed four assumptions where there are two; the extra two were restatements of P2 for this programme's specific failure modes, and presenting four made the two that matter easier to miss.

## 2.5 Arbitrary dependence, and why

No term involving the joint distribution of the p-values appears anywhere in equation (6): step (A) bounds each contribution marginally, step (B) sums over a superset. Dependence across hypotheses is therefore free. The previous audit attributed this to the absence of recycling, which is wrong as a cause: the union bound is the reason, and the paper's Online Fallback (equation 4) both recycles and controls FWER under arbitrary dependence, as its Proposition 2 states. The distinction is not academic, because it decides whether this programme may recycle. It may, under Proposition 2, provided the transfer weights are predictable.

---

# 3. The alpha budget: four quantities, defined

This section replaces every budget definition in the previous audit. No other section of this document may define a budget quantity; §11 verifies that none does.

## 3.1 The four quantities

Fix α ∈ (0,1) and a fixed nonnegative sequence (γ_s)_{s≥1} with Σ_s γ_s = 1. Call each index s a **slot**. A slot is a capacity of weight γ_s, not a hypothesis and not a date. Let t index ledger events in order, and let H_t be the set of hypotheses allocated by time t and not released.

**Q1. Remaining allocation weight**, R^w_t.

  R^w_t := 1 − Σ_{i ∈ H_t} γ_i.   (3.1)

A pure number in [0,1]. It is the fraction of the total budget not yet assigned to any live hypothesis. It says nothing about how much alpha that fraction is worth until it is multiplied by α.

**Q2. Remaining actual alpha budget**, B_t.

  B_t := α − Σ_{i ∈ H_t} α_i = α · R^w_t.   (3.2)

An amount of alpha, in the same units as α. This is the only one of the four quantities that is available for future allocation. By (3.2) it is the remaining weight scaled by α, and by (3.1) it is non-negative as long as Σ γ_i ≤ 1.

**Q3. Cumulative alpha allocated**, C_t.

  C_t := Σ_{i ∈ H_t} α_i = α · (1 − R^w_t) = α − B_t.   (3.3)

An amount of alpha. It counts every allocation ever made that has not been released, whether or not the hypothesis was tested, whether or not it rejected, and whether or not any look was taken. Allocation is the event that charges C.

**Q4. Cumulative alpha spent at rejection boundaries**, S_t.

  S_t := Σ_{i ∈ H_t, R_i = 1} α_i · f_i(t_{i,j*(i)}),   (3.4)

where R_i = 1 if hypothesis i rejected, j*(i) is the look at which it crossed, f_i is its spending function and t_{i,j} its information fraction. An amount of alpha, and zero if nothing has rejected. It measures the nominal level the inner test had actually accumulated at the moment it crossed, summed over rejections.

## 3.2 The identities and inequalities that hold between them

  (i)   C_t + B_t = α                       (from 3.2 and 3.3; exact, at every t)
  (ii)  C_t = α (1 − R^w_t)                 (from 3.1 and 3.3; exact)
  (iii) 0 ≤ S_t ≤ C_t                       (since f_i ≤ 1 and only rejected terms contribute)
  (iv)  Λ_t := C_t − S_t ≥ 0                (allocated but never consumed at a boundary)
  (v)   B_t is non-increasing except at a release, where it returns to the value it held before the released allocation
  (vi)  B_t ≥ 0 whenever Σ_{i ∈ H_t} γ_i ≤ 1
  (vii) FWER ≤ α is implied by C_∞ ≤ α, equivalently by Σ_i γ_i ≤ 1. It is not implied by, and does not follow from, any bound on S.

Clause (vii) is the one that matters. The guarantee charges the full α_i to hypothesis i at allocation. It does not charge what the inner test consumed at its boundary. A hypothesis that rejects at its first look consumes only α_i f_i(t_{i,1}) at the boundary and is still charged the whole α_i. So a small S_t never releases anything: the difference Λ_t has lapsed, it has not been saved. Conversely a hypothesis that never rejects consumes nothing at a boundary and is still charged in full.

## 3.3 Vocabulary, fixed

The previous audit used one word, "spent", for both Q3 and Q4, and its field names did the same. This document uses:

| Term | Means | Applies to |
|---|---|---|
| **Allocated** or **charged** | α_i assigned to hypothesis i at allocation, permanently unless released | Q3 |
| **Consumed at a boundary** | the nominal level the inner test had accumulated when it crossed | Q4 |
| **Lapsed** | charged, never consumed at a boundary, and not returned | part of Q3 |
| **Released** | charged, then reversed under the release rule of §7.5, returning the slot | part of Q3 |
| **Available** | not yet charged to any live hypothesis | Q2 |

The word "spend" survives in this document in exactly two places: the proper name *Alpha-Spending*, and *spending function* for f_i, which is Lan and DeMets's function of the information fraction inside one hypothesis. Neither is a budget quantity across hypotheses. Where this document needs the user's phrase "actually spent at rejection boundaries" it is glossing Q4 only.

## 3.4 The arithmetic, and the error it corrects

With α = 0.05 and γ_s = 2^{−s}, so that γ = (0.5, 0.25, 0.125, 0.0625, ...) and Σγ = 1:

| Allocations made | Σγ (Q3 weight) | R^w (Q1) | C (Q3, alpha) | B (Q2, alpha) |
|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0.05 |
| 1 | 0.5 | 0.5 | 0.025 | 0.025 |
| 2 | 0.75 | 0.25 | 0.0375 | 0.0125 |
| 3 | 0.875 | **0.125** | **0.04375** | **0.00625** |
| 4 | 0.9375 | 0.0625 | 0.046875 | 0.003125 |
| 5 | 0.96875 | 0.03125 | 0.0484375 | 0.0015625 |
| 6 | 0.984375 | 0.015625 | 0.04921875 | 0.00078125 |

Every figure in the last four columns was re-derived from α = 0.05 and γ_s = 2^{−s} by direct multiplication and addition; §10.7 records the check. The row the previous audit got wrong is the third allocation, where it reported 0.95625 as the remaining budget. That number is 1 − 0.04375. It subtracts an alpha quantity from the pure number one, so it is a weight-shaped object with alpha inside it: it is not R^w, which is 0.125, and not B, which is 0.00625. The document then wrote a sentence explaining why this "remaining budget" was not spare budget for hypotheses 1 to 3, which was an attempt to explain the wrong number rather than to repair it.

The correct reading of the third row: after three allocations, 12.5 percent of the allocation weight remains, which is worth 0.00625 of alpha at the 0.05 overall level, and that 0.00625 is the entire remaining budget for every hypothesis from the fourth onward.

## 3.5 Two errors the four-quantity split makes visible

**The unit error.** Any statement of the form "remaining budget = 1 − C" is wrong, because 1 is a weight and C is alpha. The correct pairs are (R^w, B) = (1 − Σγ, α(1 − Σγ)) and they must always be quoted together with their units, as in §3.4.

**The reallocation error.** Any statement of the form "the hypothesis consumed less than α_i at its boundary, so the difference is available" is wrong, because B_t is defined by (3.2) from allocations alone. Λ_t of (iv) is lapsed, not available. This is the error that a rejection at an early look invites, and it is the reason S_t is defined separately from C_t at all: to make the difference visible as lapsed rather than to let it be read as spare.

---

# 4. The composition theorem and the condition it needs

Unchanged in substance from the previous audit's §2, restated because §5 and §8 both depend on it.

## 4.1 Setup

Let α ∈ (0,1) index the overall budget and i = 1, 2, ... the hypotheses in testing order. Let θ_i = 1 if H_i is true, 0 otherwise; θ is unknown and fixed.

**Filtration.** Let A_i be the sigma-field of everything observed before hypothesis i's data are used: all data and results of hypotheses 1 to i−1, the full specification of H_i, its instrument, window and statistic, its declared spending function f_i, its look schedule, and its level α_i. Formally A_i = F_{i−1}. Write G_{i,j} = σ(A_i, Z_{i,1}, ..., Z_{i,j}) for the information after look j.

**Online layer.** γ_i ≥ 0 is A_i-measurable with Σ_i γ_i ≤ 1 almost surely, and α_i = α γ_i. This is equation (2) with the predictability the paper attaches to levels.

**Inner layer.** f_i: [0,1] → [0,1] is nondecreasing, f_i(0) = 0, f_i(1) = 1, fixed in A_i. Cumulative nominal level by look j is α_i f_i(t_{i,j}). The boundary b_{i,j} solves

  P( ∪_{j'≤j} {Z_{i,j'} ≥ b_{i,j'}} | H_i true, A_i ) = α_i f_i(t_{i,j})  for each j = 1..K_i,

computed successively, which is the Lan-DeMets construction.

**Decision.** Reject H_i at the first look j with Z_{i,j} ≥ b_{i,j}; set R_i = 1. If no look crosses, R_i = 0.

**The reported object.** p_i^seq := the smallest total level α' at which a group-sequential test with the same f_i and the same information fractions would have rejected by the last look taken. This is the hypothesis-level sequential p-value, and it is the only object the inner layer may pass upward.

## 4.2 Theorem 1 (composition)

Assume C1 (predictable allocation: γ_i ∈ A_i, γ_i ≥ 0, Σ_i γ_i ≤ 1 a.s.) and C2 (conditional validity of the inner test: for every α' ∈ (0,1), P(reject H_i at total level α' | H_i true, A_i) ≤ α'). Then FWER := P(∃ i : θ_i = 1, R_i = 1) ≤ α.

**Proof.**

  P(∃ i : θ_i = 1, R_i = 1) ≤ Σ_{i: θ_i = 1} P(R_i = 1)      union bound over an at most countable index set
  = Σ_{i: θ_i = 1} E[ P(R_i = 1 | A_i) ]                      law of iterated expectation
  ≤ Σ_{i: θ_i = 1} E[ α_i ]                                    C2 at α' = α_i, which is A_i-measurable
  = α Σ_{i: θ_i = 1} E[ γ_i ]                                  C1
  ≤ α E[ Σ_{i≥1} γ_i ] ≤ α.                                    C1

∎

Four remarks.

1. **No dependence assumption appears.** The union bound is over hypotheses, not over time or looks. Overlapping data across hypotheses is not what breaks the theorem.
2. **C2 is the whole content.** It says the inner procedure is a level-α_i test of H_i conditional on the past. Nothing about independence between hypotheses is needed; nothing about the joint law across hypotheses is used.
3. **The theorem is equation (6) with one substitution.** The paper's step (A) bounds E[1{P_i ≤ α_i}] by E[α_i]; the theorem bounds P(R_i = 1 | A_i) by α_i. It is the same inequality with a different test in the role of "the test of H_i".
4. **It holds for any inner procedure, not only group-sequential.** A single look makes C2 trivial. An anytime-valid test satisfies C2 at arbitrary stopping times by construction. Lan-DeMets is the middle case: flexible on the number and timing of looks, but only under the conditions in §8.

## 4.3 What the online layer may consume, and the arithmetic of getting it wrong

Three candidate objects, and exactly one satisfies C2.

**Object A, the nominal p-value at the crossing look**, p_{i,j} = 1 − Φ(Z_{i,j}). Valid for each fixed j, invalid over the looks:

  P(∃ j ≤ K_i : p_{i,j} ≤ α_i) ≤ Σ_j P(p_{i,j} ≤ α_i) = K_i α_i,

so substituting it into the proof replaces the bound with

  FWER ≤ α Σ_{i: θ_i = 1} E[K_i γ_i],

which is α times the expected number of looks per true null, weighted. With α = 0.05 and K_i = 3 for every hypothesis, that is 0.15: three times the intended level. Check: 3 × 0.05 = 0.15, and 0.05 × 3 × Σγ = 0.05 × 3 × 1 = 0.15. The failure is not hypothetical; it is what happens if the analyst reports the p-value from the look that made him stop.

**Object B, the p-value that would have been obtained at the final look.** Not computable at an interim look, because the final-look statistic needs data that has not arrived. Any procedure that reports "the p-value as if this were the end" is reporting Object A with a story attached.

**Object C, the sequential p-value p_i^seq.** By construction {p_i^seq ≤ α'} = {the level-α' group-sequential test rejects by the last look executed}, so under H_i, P(p_i^seq ≤ α' | A_i) ≤ α', which is C2. Passing p_i^seq upward, or equivalently the indicator R_i = 1{p_i^seq ≤ α_i}, satisfies the theorem.

**Ordering, which is the practical rule.** At the crossing level α' = p_i^seq the boundary satisfies 1 − Φ(b_{i,j}(α')) ≤ α' f_i(t_{i,j}) ≤ α', hence p_{i,j} ≤ p_i^seq · f_i(t_{i,j}) ≤ p_i^seq. So the nominal p-value never exceeds the sequential one, and the nominal object always overstates the evidence. At the first look the relation is exact and closed-form: p_i^seq = p_{i,1} / f_i(t_{i,1}). At later looks the cumulative crossing probability is not a marginal tail probability, so the inversion needs the joint law and p_i^seq cannot be obtained by division.

**What this rules out.** Reporting max_j Z_{i,j} compared against a standard normal quantile is Object A one step removed: a maximum statistic is not a p-value, and converting it to one requires exactly the joint-distribution calculation that defines the boundary.

## 4.4 What breaks the composition

1. **Look times chosen after seeing the statistic.** "I will look again because it is close" makes t_{i,j} depend on Z_{i,j}, so t_{i,j} ∉ A_i and C2 fails.
2. **The wrong joint null law.** Covered in §8: permitted only where the assumed joint null distribution and the resulting guarantee are established.
3. **Recycling before the final look.** A rejected hypothesis's slot may be transferred under Proposition 2, but only once R_i is known.
4. **A look entered as a new hypothesis.** A look given its own slot receives fresh γ and inflates the error on H_i by the factor in §4.3.
5. **The level changed after a look.** If α_i is revised after the first look, C1 fails and the chain fails. α_i is fixed at allocation or not at all.
6. **A released slot re-charged twice.** Covered by the release rule in §7.5, whose invariant is that each slot is charged to at most one live hypothesis at a time.

---

# 5. Conditional validity: the requirement stated exactly

This section replaces the previous audit's requirement that evaluation data be "conditionally independent of the past".

## 5.1 The requirement

**C2, restated.** For hypothesis i with reported p-value p_i and null H_i,

  P( p_i ≤ x | H_i true, A_i ) ≤ x   for every x ∈ [0,1],   (5.1)

where A_i = F_{i−1} is the filtration of §4.1. This is **conditional super-uniformity of the reported p-value given the relevant filtration**. It is the condition used in step (A) of equation (6) and in the third line of the proof of Theorem 1. Nothing else about the data-generating process is required.

Two things it does not require. It does not require the p-value to be exactly uniform: conservative conditional laws are admissible, and a p-value whose conditional law is stochastically larger than uniform satisfies (5.1) with slack. And it does not require the evaluation data to be independent of the past: it requires the *p-value*, computed under a null law that is correct conditionally on the past, to be super-uniform given that past. Dependence between the evaluation data and the past is permitted whenever the conditional null law is known and used.

## 5.2 What the composition proof actually consumes

Only line 3: E[P(R_i = 1 | A_i)] ≤ E[α_i]. Everything before it is a union bound and the tower property; everything after it is arithmetic on γ. So the proof consumes a bound on the conditional rejection probability at the realised, past-measurable level α_i, and nothing about the joint distribution of the p-values across hypotheses, across looks, or between a hypothesis and its own evaluation data beyond that one line.

This is why C2 is stated at every α' ∈ (0,1) rather than at a single level: α_i is chosen before the test and the proof needs the bound to hold at whatever level was chosen, so the condition must hold uniformly in the level.

## 5.3 When conditional independence is sufficient

If the evaluation data D_i satisfy D_i ⊥ A_i | H_i true, then the conditional law of the test statistic given A_i equals its unconditional null law, so a p-value computed under that unconditional null law satisfies (5.1) exactly. Conditional independence is therefore a **sufficient** condition, and it is the easiest one to state and to audit: a genuinely fresh window satisfies it by construction.

It is not necessary, and stating it as the requirement is a defect of the previous audit because it excludes admissible designs and, worse, invites the reader to think the condition is about the data when it is about the p-value.

## 5.4 Other conditional null models that accommodate dependence

The requirement is that the null law used to compute p_i be the conditional law given A_i. Several standard constructions do exactly that, and they permit dependence between the evaluation data and the past:

| Construction | Why (5.1) can hold | Status |
|---|---|---|
| Model-based conditional null (a parametric model for the statistic fitted on A_i, with the null imposed) | The conditional law is specified and used; estimation from A_i is legitimate because A_i is past | Supported if the model is correct; the correctness is an assumption, not an audit result |
| HAC- or bootstrap-based null computed from the past | The null law of the statistic is approximated conditional on the observed dependence structure in A_i | Supported in principle; exactness not established, so the guarantee is approximate and must be recorded as such |
| Randomization or permutation test | Exact conditional validity when the randomization is a genuine group action on the evaluation data, independent of A_i, under the stated exchangeability | Supported where the exchangeability holds |
| Test martingale or e-process | Valid at arbitrary stopping times by construction, no joint law across looks needed | Supported, and the strongest option where the joint law is unknown (§8.4) |
| A p-value computed under the unconditional null law while the data depend on the past | The conditional law is not the one used, so (5.1) is not established | Not supported |
| Marginal super-uniformity alone, P(p_i ≤ x) ≤ x with no conditioning | Bounds the wrong quantity (§5.5) | Not supported as a substitute |

## 5.5 Why the conditional form is not interchangeable with the marginal one

The proof needs E[P(p_i ≤ α_i | A_i)] ≤ E[α_i]. Marginal super-uniformity gives P(p_i ≤ x) ≤ x for each fixed x. These are different statements, and the difference is not pedantry:

- **The marginal statement cannot be checked against the register.** A register records the provenance and the window; it cannot compute a marginal null law for a p-value that was produced under a conditional model. Only the conditional statement is checkable, and only against what was declared before the data were touched.
- **A marginally uniform p-value can be badly anti-conservative conditionally.** Take a p-value whose conditional CDF given A_i is F(x) = x + ε (x − x²) with ε = +1 on one A_i-measurable state and ε = −1 on its complement, each with probability one half. Then P(p ≤ x) = x exactly for every x, so the p-value is marginally uniform, and yet conditionally on the first state P(p ≤ 0.05) = 0.0975, nearly twice the nominal level. Both figures were verified numerically (§10.7). Whether that anti-conservativeness reaches the FWER depends on the allocation rule, and the point is precisely that the allocation rule is the analyst's to choose: C1 grants the freedom to concentrate budget, and the conditional bound is what prevents that freedom from being applied to the state where the test is known to be liberal.
- **The honest position is therefore the restrictive one.** A marginally valid p-value whose conditional law is unknown does not establish (5.1), and a specification that recorded marginal validity would be recording something the proof does not use. That is a statement about what can be verified, not a claim that every marginally valid p-value inflates the FWER.

## 5.6 Why fresh, untouched evaluation data remain an operational safeguard

Conditional super-uniformity is a property of the world, not of the record. It cannot be established from the register, because the register cannot know whether the null law used for the boundary is the true conditional law, whether the statistic measures the stated hypothesis, or whether the analyst looked. Fresh data do not make (5.1) true either, but they remove the two channels through which it is most often made false: selection of the hypothesis on its own evaluation data, and dependence between the evaluation data and the past that the null model ignores. That is a governance argument, and it is worth more than a marginal-validity claim precisely because it is auditable from hashes and timestamps.

## 5.7 Mathematical necessity against governance policy

| Requirement | Status | Source |
|---|---|---|
| γ_i predictable (C1) | **Mathematically necessary** | Theorem 1 |
| Reported p-value conditionally super-uniform at the realised level (C2) | **Mathematically necessary** | Theorem 1, line 3 |
| The reported object is the hypothesis-level sequential p-value, not a look-level one | **Mathematically necessary** | §4.3 |
| The inner test's assumed joint null law is the true conditional law | **Mathematically necessary** for a group-sequential boundary | §8.2 |
| Evaluation window disjoint from the development window | **Governance policy**, conservative | Not needed by Theorem 1 if C2 holds; adopted because C2 is unverifiable |
| Evaluation window never read, in any form, before the test | **Governance policy**, conservative | As above; also closes §6.4 selection |
| Spending function declared before the first look | **Mathematically necessary** for C2, and Lan and DeMets's own requirement | §8.2 |
| Number of looks declared in advance | **Not required** | Lan and DeMets exists to remove it; requiring it is a defect the previous audit correctly identified |
| Single look wherever the joint law is unknown | **Governance policy** implementing a mathematical fact | §8.2 |
| No release of budget after data access | **Governance policy**, conservative | §7.5 proves a narrow release is safe; the policy is narrower still |

---

# 6. p-value selection: five operations, not one

This section replaces the previous audit's single sentence, which was inverted.

## 6.1 The correction, stated plainly

The previous audit said, in its §3.2, Case 4: "The maximum of several valid p-values is not a valid p-value; if the programme reviews 20 instruments and keeps the best, the nominal p-value is off by roughly the size of the search." The second clause is right and the first is inverted. The maximum of several valid p-values **is** valid, needs no adjustment, and is conservative. The **minimum** is the operation that fails without adjustment, and keeping the best of several instruments produces a minimum. So the sentence named the wrong operation for the very case it was describing, which is the same class of error as the one it was written to warn about.

## 6.2 Selecting the minimum

**Statement.** Let p_1, ..., p_K be valid p-values, K fixed and known before the data are seen. Then P(min_j p_j ≤ x) ≤ Σ_j P(p_j ≤ x) ≤ K x for x ∈ [0,1].

**Validity condition.** The unadjusted minimum is **not** a valid p-value; its null rejection probability at level x can reach min(Kx, 1). It is valid only after adjustment:

| Adjustment | Valid p-value | Dependence required | Cost |
|---|---|---|---|
| Bonferroni | min(K · min_j p_j, 1) | None, arbitrary dependence | Conservative; factor K |
| Šidák | 1 − (1 − min_j p_j)^K | Independence (or known positive dependence) | Tighter than Bonferroni |
| Holm step-down | Reject the ordered p_(1) if p_(1) ≤ α/K, then p_(2) ≤ α/(K−1), ... | None | Uniformly better than Bonferroni |

**What it answers.** "Is at least one member of this family non-null?" with FWER control over the family.

**Where it appears in this programme.** Every instrument screen, every grid search, every "best of N configurations" claim. The minimum is what a search produces whether or not the analyst calls it one.

## 6.3 Selecting the maximum

**Statement.** Let p_1, ..., p_K be valid p-values for H_1, ..., H_K. Then

  {max_j p_j ≤ x} = ∩_j {p_j ≤ x} ⊆ {p_1 ≤ x},

so P(max_j p_j ≤ x | A_i) ≤ P(p_1 ≤ x | A_i) ≤ x for every x ∈ [0,1], using any single member.

**Validity condition.** Valid with **no adjustment at all**, under **arbitrary dependence** between the members, provided at least one member is conditionally super-uniform. It is also conservative: it can only reject when every member rejects, so its power falls as K rises.

**What it answers, and what it does not.** The maximum is a valid p-value for the **intersection** null H_∩ = ∩_j H_j. It is not a p-value for any individual H_j, and rejecting H_∩ does not say which member carries the signal. So it is the right object for "is there any signal in this family" and the wrong object for "does instrument j work". The previous audit's sentence failed because it applied a statement about the intersection null to an instrument-selection question.

**Why it is worth stating at all.** It is the only combination of p-values that is valid under arbitrary dependence with no adjustment, which makes it the honest fallback when the dependence between members is unknown. Fisher's and Stouffer's combinations need independence or a known dependence structure; the maximum needs neither.

## 6.4 Selecting an instrument on its observed performance

**What happens.** The analyst examines K instruments, keeps the best, and reports its p-value. The reported number is min over a set that was chosen using the evaluation data. The selection is not in A_i, so C2 is not established, and the nominal p-value is anti-conservative by roughly the size of the search.

**Validity conditions.** There are exactly two honest routes, and they are different routes:

| Route | What it requires | Consequence for the budget |
|---|---|---|
| Price the screen | Record `instrument_screen_size = K` including every instrument examined, formal or informal; report the adjusted minimum of §6.2 | One slot, family-level conclusion only |
| Select on development data, evaluate on untouched data | The selection is in A_i; the evaluation p-value is conditionally valid without adjustment | One slot per instrument actually tested |

**What the register must record either way.** The size of the screening set, even when the screen was informal, because the informality is what makes it invisible. A screen of 20 instruments reported as "the instrument we chose" is the failure mode, and it is a recording failure before it is a statistical one.

## 6.5 Testing a predeclared family

**Statement.** K is fixed in A_i and every member is tested. Two distinct designs, and they are not interchangeable:

| Design | Inner test | C2 satisfied for | Slots consumed |
|---|---|---|---|
| Family-level test | Reject the family at α_i if the adjusted minimum of §6.2 is ≤ α_i | The intersection null of the family | 1 |
| Per-instrument tests | Each instrument is its own hypothesis, tested at its own α_i | Each instrument's own null | K |

**Validity condition.** The family-level design gives a level-α_i test of the family hypothesis and satisfies C2 for that hypothesis. It cannot support an instrument-level claim: rejecting the family does not identify the member. If the programme wants to say "instrument X has edge", X must be its own hypothesis with its own slot, and a screen of K instruments then costs K slots rather than one. That cost is the honest price of an instrument-level conclusion and it belongs in the budget, not in a footnote.

**What is not permitted.** Reporting the family-level rejection as if it were an instrument-level result, or reusing one slot across K instrument-level claims.

## 6.6 Selecting on development data, then evaluating on untouched data

**Statement.** If the instrument (or the hypothesis, or the specification) is chosen using a development set that is disjoint from the evaluation set and never touches it, the selection is measurable with respect to A_i, so the evaluation p-value satisfies C2 with no multiplicity adjustment over the screen.

**Validity conditions**, all four, and the fourth is the one that is usually missed:

1. The development set is disjoint from the evaluation set.
2. No evaluation data informed the generation, including descriptive reads: a drawdown table, a coverage table, a spread sample or a frequency count computed on the evaluation window is a function of it.
3. The evaluation data have not been read by anyone, in any form, before the test. "Untouched" is a property of the whole record, not of the current analyst. A window that appears in 84 ledger rows is not untouched even if this hypothesis never looked at it, because the hypothesis was generated inside a programme that had.
4. The split was declared before the development analysis, and the declaration is recorded.

**Why no adjustment is needed, stated carefully.** Not because the screen was small, and not because the development set was large, but because the selection carries no information about the evaluation data. That is exactly the condition that fails in §6.4 and it is why the two cases must not be merged into one rule.

## 6.7 Summary

| Operation | Valid unadjusted? | Adjustment required | Dependence assumption | Tests |
|---|---|---|---|---|
| Minimum of a predeclared family | No | Bonferroni, Šidák or Holm | None for Bonferroni and Holm | At least one member non-null |
| Maximum of a family | **Yes** | None | None | The intersection null |
| Selection on observed performance | No | Price the screen, or re-select on development data | None if priced | As §6.4 |
| Predeclared family, family-level design | Yes, at α_i for the family | Inside the family, as §6.2 | As §6.2 | The family |
| Predeclared family, per-instrument design | Yes, at each instrument's own α_i | None beyond the family structure | None | Each instrument |
| Development-then-evaluation | Yes | None | None | The selected instrument, on fresh data |

## 6.8 What this means for the programme

Two consequences follow, and neither is a research result.

First, every instrument screen in the record is a selection, and the number examined is a fact that must be recorded before it can be priced. The register field `instrument_screen_size` exists for this and a value of 1 means no screen.

Second, no screen already performed can be repaired by pricing it now. A screen that was run on a window that has since been read cannot be turned into a development split after the fact, because the evaluation data are no longer fresh. That is the same conclusion as §5.6 and it is the reason the procedure is for hypotheses that do not yet exist.

---

# 7. Hypothesis lifecycle and the withdrawal rule

This section replaces the previous audit's §4.3 and §5.4, which allocated γ before naming the stage at which the allocation occurred.

## 7.1 The seven stages

Each stage has a required record and an exit condition. The register row is created at stage 2 and never deleted.

| # | Stage | What it means | What is written | Exit |
|---|---|---|---|---|
| 1 | **Draft** | An idea under consideration. Not in the ledger | Nothing in the ledger. Drafts may live in a scratch area and bind nothing | Promote to Registered, or discard (no record, no charge) |
| 2 | **Registered** | The hypothesis exists as a ledger row with a permanent identity | `hypothesis_id`, `registered_at`, `parent_hypothesis_id`, `family_id`, `specification_text` v1, `instrument`, `instrument_screen_size` | Allocate, or withdraw (W1) |
| 3 | **Allocated** | A slot is charged: γ_i and α_i are fixed, C rises, B falls | `slot`, `gamma_i`, `alpha_i` (derived), `gamma_rule`, `allocated_at` | Preregister, or withdraw (W1) |
| 4 | **Preregistered** | The specification and the design are frozen | `specification_hash`, `evaluation_window`, `development_window`, `prior_data_exposure`, `window_read_evidence`, `repeated_look_count`, `repeated_look_spending_function`, `information_fraction_definition`, `null_joint_distribution`, `test_trigger`, `trigger_predictable`, `preregistered_at` | First data access, or withdraw (W2) |
| 5 | **First data access** | Evaluation data are first touched, by anyone, in any form | `first_data_access_at`, the file or feed identifier and version | Testing |
| 6 | **Testing** | Looks are taken | `looks_taken` rows, `rejection_boundary` rows | Terminal state |
| 7 | **Terminal** | The hypothesis is closed | `decision`, `test_timestamp`, `p_value`, `p_value_object`, `withdrawal_reason` if withdrawn | None. A closed row never reopens |

Stages 2 and 3 may be recorded in one transaction with one timestamp, and by default are. Where they are separated, `allocated_at ≥ registered_at` always; a row that is allocated but not registered is a schema violation.

## 7.2 When the index and the allocation are assigned

**The permanent index is assigned at stage 2, registration.** `hypothesis_id` is monotone, immutable, never reused and never renumbered. A draft has no index. This is deliberate: the index is the identity of a hypothesis that the programme has committed to consider, and a draft is not a commitment.

**The allocation is assigned at stage 3.** A slot s is charged to the hypothesis, γ_i := γ_s, and α_i := α γ_s becomes a number in the ledger. From that instant the charge is permanent unless the release rule of §7.5 applies, and C rises by α_i regardless of what happens later.

**Allocation never precedes registration, and preregistration never precedes allocation.** The previous audit's example allocated γ to H_5 and then discussed withdrawal "before preregistration" without saying where the allocation sat relative to the stages, which made the example consistent with two different orderings. Under this section there is only one ordering: Register, Allocate, Preregister, First data access, Testing, Terminal.

**A hypothesis that is never allocated can never be tested.** It stays at stage 2 and holds no budget, so it cannot inflate anything. That is the correct home for an idea the programme wants to keep on the books without spending on it.

## 7.3 Terminal states

| `decision` | Meaning | Budget |
|---|---|---|
| `rejected` | The inner test crossed at some look; p_i^seq ≤ α_i | Charged; the consumed part is S, the rest lapsed |
| `not_rejected` | All declared looks were taken and none crossed | Charged; nothing consumed at a boundary, all of it lapsed |
| `withdrawn` | Closed before a decision, under a category in §7.4 | Charged, or released under §7.5 if eligible |
| `void` | A recorded defect: the specification did not measure the stated hypothesis, or the code does not reproduce | Charged; void is not a release, and a void row is not re-testable |

`void` is new in this revision. The previous schema had no way to record "this test does not measure what it claimed", which forced such a case into `not_rejected` and made a defect look like a result. A void row keeps its charge, keeps its lineage, and requires a successor with a new slot.

## 7.4 Withdrawal categories, keyed on data access

The previous audit's categories were `before_preregistration`, `before_first_look` and `after_first_look`. They are replaced, because the material fact is not whether paperwork was frozen but whether evaluation data have been seen.

| Category | Condition | Release eligible? |
|---|---|---|
| **W1** `withdrawn_pre_preregistration` | Withdrawn at stage 2 or 3, before the specification was frozen and before any data access | Yes, if a reason in Λ is recorded and the release rule is in force |
| **W2** `withdrawn_post_preregistration_pre_data` | Withdrawn at stage 4, specification frozen, no data access yet | Yes, same conditions. The frozen specification carries no information about the data, so the case is materially the same as W1 |
| **W3** `withdrawn_post_data` | Withdrawn at stage 5 or 6, after any data access, including after a first look | **No.** Always lapses |

W2 is the case the previous taxonomy could not name cleanly, and it is the reason the categories are now keyed on data access. A hypothesis withdrawn between preregistration and first data access has produced no result and can carry no information about its own window.

**The closed list Λ of release-eligible reasons.** Declared before the first hypothesis is registered, and closed: `duplicate_of_registered` (the same hypothesis already holds a slot, verified by specification hash or explicit reference), `specification_unimplementable` (the rule cannot be computed as written, for example a named field does not exist), `window_unavailable` (the declared evaluation data do not exist or cannot be obtained), `resource_withdrawn` (a programme-level decision unrelated to any result of this hypothesis). Not on the list, and therefore not eligible: any reason expressing a judgement about the hypothesis's likely success, and `superseded`, because a changed specification is a new hypothesis under §7.7 and the old one lapses.

## 7.5 Can budget be released? Rule R*, and the proof

**Answer: yes, but only under a rule declared in advance, only for W1 and W2, and only for a reason in Λ.** The default in the absence of such a declaration is lapse, and `release_rule` records which is in force (`"R*"` or `"none"`).

**Rule R\*.**

1. A hypothesis may be released only at stage 2, 3 or 4, with `first_data_access_at` null and no `looks_taken` row.
2. The withdrawal reason must be in Λ.
3. On release the row keeps its identity, its lineage and its withdrawal record, and its `gamma_i` is set to 0 with `gamma_released = true`. The charge α_i is reversed: C falls by α_i and B rises by α_i.
4. The slot s returns to the free pool. It may be charged again, to at most one later hypothesis, and the ledger records both uses against the slot.
5. A released hypothesis is never re-tested. A replacement is a new hypothesis with a new index under §7.7.

**Invariants.** Let H_t be the set of hypotheses holding a charge at time t, and s_i the slot of hypothesis i.

- **I1 (no double charge).** At every t, the multiset {s_i : i ∈ H_t} has no repeated element.
- **I2 (budget bound).** Σ_{i ∈ H_t} γ_{s_i} ≤ Σ_s γ_s = 1, hence C_t ≤ α and B_t ≥ 0 at every t.

**Theorem 2 (release safety).** Under R\*, for every t: (i) I1 and I2 hold; (ii) C1 holds for every allocation; (iii) therefore the conclusion of Theorem 1, FWER ≤ α, is unchanged by release; and (iv) B_t ≤ α − Σ_{i : first_data_access_at ≤ t} α_i.

**Proof.**

*(i)* A charge is added only at stage 3, taking a slot from the free pool, which by construction holds no slot already in H_t. A charge is removed only by a release under condition 1. So no slot is in H_t twice, which is I1. I2 follows because the sum over a set of distinct slots is at most the sum over all slots, which is 1.

*(ii)* Whether hypothesis i is allocated at all, and which slot it receives, is a function of the ledger state at the moment of allocation: the free pool, the registered hypotheses and their stages. Every one of those is in A_i, so γ_i ∈ A_i and α_i is A_i-measurable. C1 holds.

*(iii)* Theorem 1 needs only C1 and C2. C2 is untouched by the release rule, which operates on slots and never on a level after a look. So the bound is unchanged.

*(iv)* Let T_t = {i : first_data_access_at(i) ≤ t}. No hypothesis in T_t can be released, because release requires a null first-data-access. Hence T_t ⊆ H_t with its charges intact, so C_t = Σ_{i∈H_t} α_i ≥ Σ_{i∈T_t} α_i, and B_t = α − C_t ≤ α − Σ_{i∈T_t} α_i. Since T_t grows with t, the right-hand side is non-increasing. ∎

**What (iv) establishes, in the brief's words.** No result can raise the budget available for future allocation. The budget available at any time is bounded by α minus the total charged to hypotheses whose data have already been accessed, and that set only grows. A release can therefore only restore a slot that was charged to a hypothesis carrying no result, and it can never recover budget from a hypothesis whose result is known. That is the exact sense in which release cannot create fresh budget after results have influenced the decision.

**What (iv) does not establish, stated because it is a real limit.** Release lets a slot be charged twice over the life of the programme, so the total alpha allocated over all time can approach α even when some allocations were released. That is inside the guarantee, because the guarantee is about the charges live at the time each test runs, and it means release genuinely increases the number of hypotheses that can be tested at full budget. It does not mean release is free: a programme that releases freely is a programme that keeps reconsidering what to test, and the slot it reuses is a slot whose γ was set by the sequence, not by the analyst. If that latitude is not wanted, `release_rule = "none"` is the stricter and simpler setting, and this specification works unchanged under it.

## 7.6 Lineage: what a modified or withdrawn hypothesis keeps

1. **Identity is the row, not the idea.** A modified hypothesis is a new row with a new index, a new slot, a new `specification_hash` and its own `evaluation_window`. It never inherits the old row's charge, its result, or its data.
2. **Lineage is recorded in both directions.** The successor sets `parent_hypothesis_id`; the predecessor sets `superseded_by`. A chain is therefore walkable from either end, and a row with `superseded_by` set is closed.
3. **A withdrawn row keeps its lineage.** Releasing the slot does not erase the row, its reason, or its position in the chain. The successor of a released hypothesis takes a slot from the free pool by the same rule as any other allocation; it does not automatically receive the released slot, and the register shows whether it did.
4. **No silent fresh allocation.** The schema rejects an allocation whose `parent_hypothesis_id` chain contains a row with the same `specification_hash`, because that is the same hypothesis seeking a second charge under a new name. A genuine modification has a different hash by definition.
5. **A void row is not a withdrawal.** It stays charged and cannot be re-tested; its successor needs a new slot and a window nothing has read.

## 7.7 Lifecycle in one line

Draft holds nothing; Registered holds an identity; Allocated holds a charge; Preregistered holds a frozen design; First data access is the point of no return for release; Testing accumulates looks; Terminal closes the row forever. A hypothesis receives its permanent index at registration and its allocation at allocation, in that order, and neither is ever revised.

---

# 8. Repeated looks

This section replaces the previous audit's §2.7 failure 2 and its §2.8.

## 8.1 The corrected statement

The previous audit wrote that where the joint distribution is unknown "the honest options are a single look, or an anytime-valid test, not a group-sequential boundary computed under an assumption known to be false". The last clause overstates the case. A boundary is not false because the data overlap; it is unestablished because the joint null law has not been shown. The correct statement is:

> **A group-sequential boundary is permitted only where its assumed joint null distribution, and the resulting error guarantee, are established for the specific design at hand.**

Establishing it means one of: the joint law follows from the construction (independent increments with known information fractions); the joint law has been derived for the specific dependence structure; or the joint law has been calibrated by a null simulation of the actual design, with the calibration recorded and independently reproducible. "Established" is a claim that must be recorded and checkable, not an assurance.

## 8.2 The cases

Two columns, because the brief asks for both: what the mathematics supports, and what the proposed policy prohibits. Where they differ, the policy is the stricter of the two and the difference is deliberate.

| Situation | Mathematically supported? | Under the proposed governance policy |
|---|---|---|
| **Independent increments**, information fractions known and in A_i | Yes. The canonical joint law is the true one and the Lan-DeMets recursion is exact | **Permitted** |
| **Overlapping observations** (rolling windows that share data) | Not under the canonical law: the look statistics are correlated with a correlation set by the overlap, and the canonical recursion assumes independent increments. It is supported if the joint null law for that overlap structure is derived, or calibrated by a null simulation of the actual design and recorded | **Prohibited until the joint law is established**; then permitted. Overlap alone does not make a valid joint model impossible, it makes it unestablished |
| **Path-dependent exits** (trailing stop, exit on a drawdown, exit on a signal) | Generally not established. The statistic at look j is not a function of a fixed sample, so the null law of the sequence of look statistics depends on the exit path and no general construction exists | **Prohibited** |
| **Path-dependent stops** (the test stops when the path crosses a level) | Same reason. The stopping rule is a function of the path, so the null law of the sequence is path-dependent | **Prohibited** |
| **Serial dependence** in the underlying data | Supported if the joint law of the look statistics given A_i is known: a correctly specified model, or a conditional resampling scheme whose validity is established. Otherwise not | **Prohibited unless established**, and the establishment is recorded with the model or the calibration |
| **Unknown joint distribution** | Not supported. A boundary computed under an assumed law is not a level-α_i test of H_i | **Prohibited** |
| **Single look** | Supported trivially: C2 holds with no joint law needed, because there is only one look | **Permitted** always |
| **Anytime-valid test** (test martingale, e-process) | Supported: valid at arbitrary stopping times by construction, no joint law across looks required | **Permitted** as an alternative inner design; adopting one is a separate decision, not a footnote to this one |

## 8.3 Why overlap is a fact about establishment, not a prohibition

Three points, because the previous audit's phrasing invited the wrong conclusion.

1. **Overlap reduces effective information; it does not by itself invalidate a boundary.** A boundary computed under a law that accounts for the overlap is a legitimate boundary. The reason overlap is treated as a prohibition here is that the law is not usually known, and computing a boundary under the canonical law while the data overlap produces a test that is not at its nominal level.
2. **A calibrated boundary is admissible and must be recorded as such.** If the programme wants multiple looks on overlapping windows, the route is a null simulation of the actual design, recorded with its seed, its code hash and its result, so a later auditor can reproduce the calibration. That is more work than a single look and it is available.
3. **The programme's own structures are the hard cases.** A strategy with a trailing stop, a time-based exit and a rolling estimation window has path-dependent exits and overlapping observations at once. Both rows of the table apply, and the honest inner design is a single look or an anytime-valid test.

## 8.4 The alternatives, in order of cost

- **One look per hypothesis.** C2 is trivial, Alpha-Spending applies with no inner layer, and the cost is that a hypothesis must be evaluated once at a declared information level. For a programme whose statistics are path-dependent, this is the default rather than the fallback.
- **An anytime-valid test inside the hypothesis.** A test martingale or e-process yields a p-value valid at arbitrary stopping times, so C2 holds by construction with no information-fraction bookkeeping and no joint law. It is a different literature from the paper under audit, and adopting it is a second decision.
- **A calibrated group-sequential boundary.** Permitted under §8.2 where the calibration is established and recorded. The most expensive option in bookkeeping and the one that buys early stopping.

None of these changes anything for the current cycle: every one of them needs a p-value computed on data not used to generate the hypothesis, and no such data exist on disk.

## 8.5 The inner-layer construction, corrected

Replacing the previous audit's S1 to S7, with the budget quantities of §3 named correctly.

- **S1.** Fix α and a slot sequence (γ_s) with γ_s ≥ 0 and Σ γ_s ≤ 1. Record the rule that assigns slots. If the assignment is data-dependent, record the function, not only its values: γ_i must be computable from A_i alone.
- **S2.** On allocation, write α_i = α γ_i as a number, and record B_t = α − C_t from §3.2: the remaining actual alpha budget, not the remaining weight alone and never 1 − C_t.
- **S3.** Declare f_i with f_i(0) = 0 and f_i(1) = 1 before any data for H_i are used, and record the information fraction that defines t = 1.
- **S4.** At each look record t_{i,j}, the information fraction actually observed, and note that it is a function of accrued information, not of Z_{i,j}.
- **S5.** Compute b_{i,j} from α_i, f_i and the joint null law given A_i. Record that law and the correlation structure used, and record whether it is established under §8.2 or calibrated.
- **S6.** If a look crosses, stop and record p_i^seq, the smallest total level at which the test would have rejected by that look. Never record the nominal p-value at the crossing look as the hypothesis's p-value.
- **S7.** Enter p_i^seq or the rejection indicator against α_i in the ledger. Do not return the part of α_i not consumed at the boundary: by §3.2(iv) it has lapsed. Recycle only under a transfer rule declared in advance under Proposition 2, and only once R_i is known.

---

# 9. Register schema, revised

## 9.1 Fields

Every field the brief requires is present. Fields marked **+** were added because the procedure cannot be enforced without them, and each is annotated with what it serves.

**Identity and lineage**

| Field | Type | Note |
|---|---|---|
| `hypothesis_id` | monotone, immutable | Assigned at registration (§7.2). Never reused, never renumbered |
| `parent_hypothesis_id` | nullable, immutable | The hypothesis whose result prompted this one, or whose specification this one replaces |
| `family_id` | immutable | The declared family. A family declaration fixes membership and `family_size_declared` |
| `family_size_declared` **+** | integer, immutable | The M in "Bonferroni at M" if the family is ever treated as fixed. Without it the equivalence cannot be audited |
| `instrument` | immutable | The instrument or instrument set |
| `instrument_screen_size` **+** | integer, immutable | How many instruments were examined before this one was chosen. 1 means no screen. Serves §6.4 |
| `superseded_by` **+** | nullable, append-only | Set on the predecessor when a specification change creates a successor |

**Provenance and freshness**

| Field | Type | Note |
|---|---|---|
| `specification_version` | immutable | Increments on any change. A change is a new row, never an edit |
| `specification_text` **+** | immutable | The full rule, not a pointer to a document that can change |
| `specification_hash` | immutable | Hash of the text and every parameter, computed at preregistration |
| `data_source` | immutable | The file or feed, by identifier and version |
| `development_window` | immutable | The data used to conceive the hypothesis. An empty value must be an explicit declaration, not a blank |
| `evaluation_window` | immutable | The data the test will use |
| `prior_data_exposure` | immutable | Every prior read of `evaluation_window` known to the programme, with a record reference for each |
| `window_read_evidence` **+** | immutable | The hash of the prior-exposure register at preregistration. This is what makes "untouched" auditable rather than asserted |
| `test_trigger` **+** | immutable | What prompted the decision to run the test now |
| `trigger_predictable` **+** | boolean, immutable | Whether the trigger is a function of the past alone |
| `hypothesis_generation_timestamp` | immutable | When the hypothesis was conceived |
| `preregistration_timestamp` | immutable | When the design was frozen |
| `registered_at` **+** | immutable | Stage 2. Earlier than or equal to every other timestamp on the row |
| `first_data_access_at` **+** | append-only, once | Stage 5. Null until data are touched. Its nullness is the release eligibility test of §7.5 |

**Lifecycle**

| Field | Type | Note |
|---|---|---|
| `stage` **+** | append-only | One of the seven stages of §7.1. Monotone |
| `decision` | append-only, once | `rejected`, `not_rejected`, `withdrawn`, `void` |
| `withdrawal_reason` | append-only, once | Required when `decision = withdrawn`. A category from §7.4 (W1, W2, W3) plus a reason from Λ |
| `allocated_at` **+** | immutable | Stage 3. Equal to `registered_at` when the two are recorded in one transaction, later otherwise |
| `test_timestamp` | append-only, once | Later than `preregistration_timestamp` and than every look |

**Budget, online layer.** These four are the quantities of §3 and nothing else may be called a budget.

| Field | Type | Definition |
|---|---|---|
| `slot` **+** | immutable | The index s of the fixed sequence, charged to this hypothesis |
| `gamma_i` | immutable once allocated, append-only | γ_s. Zero if released, with `gamma_released = true` |
| `gamma_rule` **+** | immutable | The rule that produced the slot assignment, so C1 can be checked |
| `alpha_i` | derived, immutable | α × `gamma_i`, written as a number. Derived so it cannot disagree |
| `cumulative_allocation_weight` **+** | derived | Σ γ over live rows. A pure number |
| `remaining_allocation_weight` **+** | derived | **Q1.** 1 − Σ γ over live rows. A pure number |
| `cumulative_alpha_allocated` **+** | derived | **Q3.** Σ α_i over live rows, including withdrawn, failed and void rows. Alpha units |
| `remaining_alpha_budget` | derived | **Q2.** α − Q3. Alpha units. Never 1 − Q3, which is the error of §3.4 |
| `cumulative_alpha_consumed_at_boundaries` **+** | derived | **Q4.** Σ over rejected rows of α_i f_i(t at the crossing look). Alpha units |
| `alpha_lapsed` **+** | derived | Q3 − Q4, restricted to closed rows. Alpha units, and never available |
| `budget_release` **+** | derived | `lapsed`, `released` or `n/a`, from `release_rule` and the stage |
| `release_rule` **+** | immutable, global | `"R*"` or `"none"`. Recorded once, before the first registration |

**Inner layer**

| Field | Type | Note |
|---|---|---|
| `repeated_look_count` | immutable | The declared number of looks. "unbounded" is a legitimate value |
| `repeated_look_spending_function` | immutable | f_i, its parameters, and the definition of t = 1 |
| `information_fraction_definition` **+** | immutable | How t is computed. Must not depend on the statistic |
| `null_joint_distribution` **+** | immutable | The joint null law the boundary is computed under, with its establishment status under §8.2. `unknown` is admissible and forbids more than one look |
| `looks_taken` | append-only | One row per look: `look_index`, `information_fraction`, `test_statistic`, `rejection_boundary`, `crossed` |
| `rejection_boundary` | append-only | b_{i,j}, with the law and correlation used |
| `p_value` | append-only, once | The hypothesis-level p-value |
| `p_value_object` **+** | enum, immutable at write | `sequential` or `single_look`. Any other value is rejected by the schema |

**Audit**

| Field | Type | Note |
|---|---|---|
| `analysis_code_hash` **+** | immutable | Hash of the code that computed the statistic |
| `ledger_hash` **+** | append-only | Hash of the previous row's hash and this row |

## 9.2 What "immutable" has to mean

- **Immutable on write.** Identity, provenance, design and budget declarations: everything in §9.1 marked immutable. Written once and never updated.
- **Append-only.** Facts that happen once and cannot be revised: `looks_taken`, `rejection_boundary`, `p_value`, `test_timestamp`, `decision`, `withdrawal_reason`, `superseded_by`, `first_data_access_at`, `stage`, `ledger_hash`. A correction is a new row that references the old one.
- **Derived.** Every budget field. Computed from the immutable and append-only fields and never stored as an independent entry, so the four quantities cannot drift apart or disagree with γ.

The load-bearing rule is unchanged: **a changed specification is a new row, not a new version of an old row.** `specification_version` exists so the change is visible; `parent_hypothesis_id` and `superseded_by` exist so the chain is walkable.

## 9.3 What enforces what

| Field | Assumption or rule it serves |
|---|---|
| `gamma_rule`, `slot`, `allocated_at` | C1, predictability |
| `p_value_object` | §4.3, the object passed upward |
| `null_joint_distribution`, `information_fraction_definition` | C2 for the inner test; §8.2 establishment |
| `repeated_look_spending_function`, `preregistration_timestamp` | f_i fixed before the first look |
| `test_trigger`, `trigger_predictable` | §5, the decision to test now |
| `window_read_evidence`, `prior_data_exposure`, `development_window`, `evaluation_window` | §5.6, freshness |
| `instrument_screen_size` | §6.4, selection |
| `stage`, `first_data_access_at`, `release_rule`, `budget_release` | §7, lifecycle and release |
| `analysis_code_hash`, `ledger_hash` | Reproducibility and tamper evidence |

## 9.4 What the register cannot do

It cannot make a hypothesis honest, and it cannot establish C2. It records what was declared and when, which makes the two failure modes that matter visible before budget is charged: a hypothesis generated on its own evaluation data, and a p-value that is the wrong object. It also cannot audit a conditional null law, which is why §5.6 treats freshness as policy rather than as proof.

---

# 10. Worked examples, every number re-derived

All examples use α = 0.05 and the geometric slot sequence γ_s = 2^{−s}, so γ = (0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625, ...) with Σγ = 1. No p-value below is real, no number comes from historical data, and no reserved-window arithmetic is performed. The point of each example is which actions the budget permits and which it forbids. §10.7 records the derivation of every figure.

## 10.1 Three allocations, four quantities

The previous audit's table had two columns, "cumulative spend" and "remaining", and they mixed units. This table has five, and every column states its unit in its heading.

| Allocations | Σγ (weight) | R^w (weight) | C (alpha) | B (alpha) |
|---|---|---|---|---|
| 1 | 0.5 | 0.5 | 0.025 | 0.025 |
| 2 | 0.75 | 0.25 | 0.0375 | 0.0125 |
| 3 | 0.875 | 0.125 | 0.04375 | 0.00625 |

**Reading the third row correctly.** After three allocations, 12.5 percent of the allocation weight remains, worth 0.00625 of alpha. That 0.00625 is the whole budget for hypotheses 4 onward. It is not 0.95625, and the sentence the previous audit wrote to explain 0.95625 ("it is the allocation for hypotheses 4 onward") was describing the right idea with the wrong number attached.

**Now add outcomes**, so that Q4 becomes visible. Suppose H_1, H_2 and H_3 are each tested with a single look, H_1 rejects and the other two do not:

| Quantity | Value | Why |
|---|---|---|
| C (Q3) | 0.04375 | Three allocations, all charged |
| S (Q4) | 0.025 | One rejection, single look, f(1) = 1, so α_1 = 0.025 was consumed at the boundary |
| Λ = C − S | 0.01875 | Charged, never consumed at a boundary, and not available |
| B (Q2) | 0.00625 | Unchanged by the outcomes. The rejections and the failures alike consumed the charge |

The last line is the point of the example. Two failures and one rejection leave B exactly where the allocation left it: 0.00625. An accounting that treated Λ as spare would report 0.025 available and would be wrong by a factor of four.

**Permitted.** Test H_1 at 0.025, H_2 at 0.0125, H_3 at 0.00625, in that order, each on data not used to generate it.

**Permitted, with a prior declaration.** Recycle under Online Fallback (paper, equation 4): α_2 = γ_2 α + w_{1,2} α_1, with w_{1,2} declared before H_1 was tested. Proposition 2, and it holds under arbitrary dependence.

**Prohibited.** Raising α_2 to 0.025 because H_1 rejected and "the money is there". The 0.025 was charged to H_1. Charging it twice is the error the construction exists to prevent.

**Prohibited.** Reading Λ as available. By §3.2(iv) it has lapsed.

## 10.2 One hypothesis, three predeclared looks

H_1 with α_1 = 0.025, a one-sided Z test with independent increments, f(t) = t, looks at t = 0.4, 0.7, 1.0. Cumulative nominal level is α_1 f(t) = 0.025 t.

| j | t_j | Increment | Cumulative | Boundary |
|---|---|---|---|---|
| 1 | 0.4 | 0.010 | 0.010 | b_1 = z_{1−0.010} = 2.326, exact because the first boundary is the marginal quantile |
| 2 | 0.7 | 0.0075 | 0.0175 | b_2 solves P(Z_1 < b_1, Z_2 ≥ b_2) = 0.0075 under the joint null. Numerical integration, no closed form |
| 3 | 1.0 | 0.0075 | 0.025 | b_3 likewise, from the joint law of (Z_1, Z_2, Z_3) |

**The sequential p-value at look 1.** Crossing at look 1 at level α' happens exactly when p_1 ≤ α' f(t_1), so p^seq = p_1 / f(t_1) = p_1 / 0.4. Take p_1 = 0.008:

- The boundary is crossed, because 0.008 ≤ 0.025 × 0.4 = 0.010.
- p^seq = 0.008 / 0.4 = 0.020, and 0.020 ≤ 0.025, so H_1 rejects at α_1.
- Consumed at the boundary: 0.010. Lapsed: 0.025 − 0.010 = 0.015. Charged: 0.025.

**Where reporting the nominal p-value actually does damage.** Both 0.008 and 0.020 are below α_1 = 0.025, so the decision at α_1 is the same and an example built on a decision reversal would be wrong. The damage is in the number, and it is not cosmetic. The programme's fixed-family Bonferroni bar for six cells is 0.05/6 = 0.008333, corresponding to z = 2.394. Reporting p_1 = 0.008 as the hypothesis's p-value says the hypothesis clears that bar. Its p^seq is 0.020, which does not clear it, and does not come close. The same data therefore support opposite statements about a bar the programme actually uses, and the difference is entirely which object was passed upward.

**At later looks the relation is an inequality, not a division.** Cumulative nominal level is a crossing probability, not a marginal tail probability, so p^seq cannot be recovered by dividing. What holds at every look is p_{i,j} ≤ p^seq · f(t_{i,j}) ≤ p^seq, so the nominal value always overstates the evidence and never understates it.

**Permitted.** Stop at any crossing look; record p^seq; enter it against α_1.

**Permitted.** Take only the looks that occur. The number of looks need not be fixed in advance, because the spending function is.

**Prohibited.** Adding a fourth look because the statistic is close at look 3. The look times must not depend on the statistic.

**Prohibited.** Reporting 0.008 as the hypothesis's p-value, in the register or anywhere else. `p_value_object` makes it impossible to record silently.

**Prohibited.** Treating the 0.015 not consumed at the boundary as available for H_2. It has lapsed.

## 10.3 A new hypothesis generated after an earlier result

H_1 rejects at α_1 = 0.025. H_4 is conceived from that result and is the fourth allocation, slot 4: γ_4 = 0.0625, α_4 = 0.003125. Ledger after allocation: Σγ = 0.9375, C = 0.046875, B = 0.003125.

**Permitted.** Register H_4 with `parent_hypothesis_id = H_1`, `development_window` = the data H_1 used, `evaluation_window` = data nothing has read, and test it at 0.003125.

**Prohibited.** Testing H_4 on H_1's window. H_1's result is in A_4; the data are not fresh.

**Prohibited.** Treating the rejection of H_1 as evidence that H_4 is likely true and testing it at a higher level. The level is a function of the slot, not of belief.

**Prohibited.** Generating H_4 from a descriptive statistic computed on its own evaluation window. The register records the overlap between `development_window` and `evaluation_window`, and the schema flags it.

## 10.4 Withdrawal, corrected

Ledger state: H_1 to H_4 allocated, so Σγ = 0.9375, C = 0.046875, B = 0.003125. H_5 is allocated as the fifth slot: γ_5 = 0.03125, α_5 = 0.0015625, so Σγ = 0.96875, C = 0.0484375, B = 0.0015625. It is then withdrawn.

| Case | Category | Release? | Σγ after | C after | B after |
|---|---|---|---|---|---|
| Withdrawn before preregistration, reason in Λ, `release_rule = "R*"` | W1 | Yes | 0.9375 | 0.046875 | **0.003125** |
| Withdrawn after preregistration, before any data access, reason in Λ, `release_rule = "R*"` | W2 | Yes | 0.9375 | 0.046875 | **0.003125** |
| Withdrawn before preregistration, `release_rule = "none"`, or reason not in Λ | W1 | No | 0.96875 | 0.0484375 | 0.0015625 |
| Withdrawn after the first look | W3 | Never | 0.96875 | 0.0484375 | 0.0015625 |

The previous audit's version of this table reported "remaining budget after" as 0.0625, 0.03125 and 0.03125. Those are remaining *weights* (1 − 0.9375 and 1 − 0.96875), labelled as budgets. The correct alpha figures are 0.003125 and 0.0015625, and the weights are 0.0625 and 0.03125. Both are shown above, in their own columns.

**Why W2 is release-eligible and W3 is not.** The material fact is whether evaluation data have been seen, not whether a specification was frozen. A hypothesis withdrawn between preregistration and first data access has produced no result and carries no information about its own window, so releasing its slot cannot be a response to anything the data said. Once a look has been taken, the hypothesis has produced information about itself, and a withdrawal at that point is a decision made in the light of that information.

**Prohibited.** Withdrawing H_5 after a disappointing first look and re-registering the same hypothesis as H_6 with a fresh slot. The `withdrawal_reason` category and the `parent_hypothesis_id` chain are built to expose it, and the schema's duplicate-hash test blocks the silent version.

## 10.5 A specification changed after a result

H_2 is tested at α_2 = 0.0125 on window W and does not reject. The specification is then changed. Ledger state: H_1 to H_5 allocated, so Σγ = 0.96875, C = 0.0484375, B = 0.0015625. H_2b is a new row, the sixth allocation: γ_6 = 0.015625, α_6 = 0.00078125. After allocation: Σγ = 0.984375, C = 0.04921875, B = 0.00078125.

Note the price. The original had 0.0125; the successor has 0.00078125, which is one sixteenth of it. The previous audit wrote "say γ = 0.015625, α = 0.00078125" without stating which allocation it was, so a reader could not check the figure. It is slot 6, and the figure follows from 2^{−6} and α = 0.05.

**Permitted.** Register H_2b with `specification_version = 2`, `parent_hypothesis_id = H_2`, `superseded_by` set on H_2, slot 6, and a new `evaluation_window` W' that nothing has read.

**Prohibited.** Re-testing H_2b on W. W has been read, and the changed specification was chosen with W's result in view.

**Prohibited.** Reusing H_2's charge. The 0.0125 is gone whether or not it produced a rejection.

**Prohibited.** Calling H_2b "H_2, corrected". The lineage is the record; the identity is the row.

## 10.6 A release followed by a re-charge

Take case 1 of §10.4: H_5 withdrawn as W1 with a reason in Λ, released, so Σγ = 0.9375, C = 0.046875, B = 0.003125, and slot 5 is free. A later hypothesis H_9 takes the smallest free slot, which is 5: γ_5 = 0.03125, α = 0.0015625. After: Σγ = 0.96875, C = 0.0484375, B = 0.0015625.

Invariant I1 holds: slot 5 is charged to H_5 and to H_9, but not at the same time, because H_5's charge was reversed. Invariant I2 holds: Σ over live rows is 0.96875 ≤ 1. The lifetime total allocated across slots 1 to 5 is 0.96875, and slot 6 was never charged, so nothing exceeds 1.

What this shows is the limit stated in §7.5: release lets a slot be charged twice over the programme's life, which is inside the guarantee and is a real increase in the number of hypotheses that can be tested at full budget. It does not let a slot be charged twice to hypotheses that both carry results, which is what Theorem 2(iv) forbids.

## 10.7 Verification of every number in this document

| Claim | Derivation | Result |
|---|---|---|
| γ_1 to γ_6 | 2^{−1} to 2^{−6} | 0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625 |
| Σγ after 3 allocations | 0.5 + 0.25 + 0.125 | 0.875 |
| R^w after 3 | 1 − 0.875 | 0.125 |
| C after 3 | 0.05 × 0.875 | 0.04375 |
| B after 3 | 0.05 − 0.04375, and 0.05 × 0.125 | 0.00625 |
| The previous audit's 0.95625 | 1 − 0.04375 | 0.95625, a weight-shaped object with alpha inside it, and not a budget |
| C after 4, 5, 6 | 0.05 × 0.9375, × 0.96875, × 0.984375 | 0.046875, 0.0484375, 0.04921875 |
| B after 4, 5, 6 | 0.05 − C | 0.003125, 0.0015625, 0.00078125 |
| α_4, α_5, α_6 | 0.05 × 0.0625, 0.03125, 0.015625 | 0.003125, 0.0015625, 0.00078125 |
| S in §10.1 | one rejection at a single look, f(1) = 1 | 0.025 |
| Λ in §10.1 | 0.04375 − 0.025 | 0.01875 |
| Nominal inflation with K = 3 | 3 × 0.05 | 0.15 |
| z_{0.99} | Φ^{−1}(0.99) | 2.326 |
| z_{1−0.05/6} | Φ^{−1}(0.991667) | 2.394 |
| Cumulative nominal level at t = 0.4, 0.7, 1.0 | 0.025 × t | 0.010, 0.0175, 0.025 |
| Increments | 0.010, 0.0175 − 0.010, 0.025 − 0.0175 | 0.010, 0.0075, 0.0075 |
| p^seq at look 1 from p_1 = 0.008 | 0.008 / 0.4 | 0.020 |
| Lapsed in §10.2 | 0.025 − 0.010 | 0.015 |
| Six-family Bonferroni bar | 0.05 / 6 | 0.008333 |
| Conditional rejection probability in §5.5 | x + (x − x²) at x = 0.05 | 0.0975 |
| Marginal probability in §5.5 | 0.5(0.0975) + 0.5(0.0025), with 0.0025 = 0.05² | 0.05, so marginally uniform |
| Release arithmetic in §10.4 and §10.6 | reversal restores the pre-allocation C | 0.046875 |

The two probabilities in §5.5 were also confirmed by simulation of 400,000 draws: the marginal rejection rate at 0.05 was 0.0501 and the conditional rate in the anti-conservative state was 0.0979. No historical data was involved; the simulation draws from a stated distribution.

---

# 11. Consistency check

## 11.1 One definition per quantity

Every quantity named in this document, with its single definition and the sections that use it. No section introduces a second definition of any of these.

| Quantity | Symbol | Defined in | Used in |
|---|---|---|---|
| Overall level | α | §3.1 | §2, §3, §4, §6, §7, §10 |
| Slot weight | γ_s | §3.1 | §3, §4, §7, §10 |
| Hypothesis allocation | α_i = α γ_i | §2.2, §3.1 | §3, §4, §6, §7, §10 |
| Remaining allocation weight | R^w_t | §3.1 Q1 | §3.2, §3.4, §7.5, §10 |
| Remaining actual alpha budget | B_t | §3.1 Q2 | §3.2, §3.4, §7.5, §10 |
| Cumulative alpha allocated | C_t | §3.1 Q3 | §3.2, §3.4, §7.5, §10 |
| Cumulative alpha spent at rejection boundaries | S_t | §3.1 Q4 | §3.2, §3.5, §10.1, §10.2 |
| Lapsed alpha | Λ_t | §3.2(iv) | §3.5, §10.1, §10.2 |
| Spending function | f_i(t) | §4.1 | §4, §8.5, §10.2 |
| Information fraction | t_{i,j} | §4.1 | §4, §8, §10.2 |
| Boundary | b_{i,j} | §4.1 | §4, §8.5, §10.2 |
| Sequential p-value | p_i^seq | §4.1 | §4.3, §8.5, §10.2 |
| Nominal look p-value | p_{i,j} | §4.3 | §4.3, §10.2 |
| Filtration before hypothesis i | A_i | §4.1 | §2.4, §4, §5, §6, §7.5 |

## 11.2 Statements this document must not contain, and does not

1. Any "remaining budget" equal to 1 − C_t. The only permitted forms are R^w = 1 − Σγ (a weight) and B = α − C (alpha), always with units.
2. The word "spent" applied to alpha that was allocated but not consumed at a boundary. §3.3 fixes the vocabulary and the register field is `cumulative_alpha_consumed_at_boundaries`.
3. The claim that the maximum of several valid p-values is invalid. §6.3 states the opposite and proves it.
4. The claim that evaluation data must be conditionally independent of the past as a requirement. §5.1 states conditional super-uniformity and §5.3 marks independence as sufficient only.
5. The claim that overlapping windows or path-dependent exits make a valid joint null model impossible. §8.1 and §8.3 state the establishment condition instead.
6. The claim that a withdrawal before preregistration is the criterion for release, without reference to data access. §7.4 keys the categories on data access and §7.5 states the eligibility test.
7. Any claim that the procedure validates an existing candidate or repairs a historical conclusion. §1.3, §5.6, §6.8, §13 and §14 each disclaim it.
8. Any claim that FWER control under arbitrary dependence is due to the absence of recycling. §2.5 attributes it to the union bound.

## 11.3 Where the previous audit's sections went

| Previous audit | This document |
|---|---|
| §1.1 to §1.8, paper verification | §2, condensed; the full verification stands in the previous document |
| §2.1 to §2.3, setup and theorem | §4.1, §4.2 |
| §2.4, the object question | §4.3 |
| §2.5, document 09 line by line | Not restated; superseded by §4.3 and §8 |
| §2.6, the implementable specification | §8.5, with the budget quantities corrected |
| §2.7, what breaks the composition | §4.4 and §8.2 |
| §2.8, alternatives | §8.4 |
| §3.1, §3.4, adaptive generation | §5, §6 |
| §3.2, five cases, including the inverted p-value claim | §6.4, §6.6, and §12 correction C4 |
| §4.1 to §4.3, register schema | §9, with the budget fields rebuilt |
| §5.1 to §5.6, worked examples | §10, with every table rebuilt |
| §6, blocker classification | Not restated and not changed. None of the nineteen is closed |
| §7.2, verdict | §14 |
| §8, limitations | §13 |

---

# 12. Every correction made to the previous version

Each row names the defect, where it was, what it said, what it says now, and where.

| # | Where it was | What it said | What it says now | Where |
|---|---|---|---|---|
| C1 | §5.1 table, "Remaining" column | 0.95625 after three allocations | R^w = 0.125 and B = 0.00625, in separate columns with units | §3.4, §10.1 |
| C2 | §5.1, the sentence under the table | explained why 0.95625 was not spare budget | removed; the correct reading of the third row replaces it | §3.4 |
| C3 | §4.1 budget fields | `cumulative_alpha_spent` and `remaining_alpha_budget = 1 − cumulative` | four derived fields, Q1 to Q4, each with its definition and units | §9.1 |
| C4 | §3.2, Case 4 | "the maximum of several valid p-values is not a valid p-value" | the maximum is valid, conservative and needs no adjustment; the minimum is what fails | §6.1, §6.3 |
| C5 | §3.2, Case 4 | one sentence covering selection | five operations, each with its validity condition and adjustment | §6.2 to §6.6 |
| C6 | §3.1, G2 | "evaluation data must be conditionally independent of the past" | conditional super-uniformity of the reported p-value given A_i; independence is sufficient, not necessary | §5.1, §5.3 |
| C7 | §1.4 | four assumptions | two, P1 and P2, with the other two identified as restatements of P2 | §2.4 |
| C8 | §4.3, §5.4 | γ allocated without naming the stage | seven stages; index at registration, allocation at allocation, in that order | §7.1, §7.2 |
| C9 | §4.1, §4.3 | withdrawal categories `before_preregistration`, `before_first_look`, `after_first_look` | W1, W2, W3, keyed on data access, plus a closed reason list Λ | §7.4 |
| C10 | §4.3 | release permitted under "a rule declared in advance", no rule and no proof | rule R\* with five conditions, invariants I1 and I2, Theorem 2 and its proof | §7.5 |
| C11 | §5.4 table | "remaining budget after" 0.0625 and 0.03125, which are weights | weights and alpha in separate columns: 0.0625 / 0.003125 and 0.03125 / 0.0015625 | §10.4 |
| C12 | §5.5 | "say γ = 0.015625, α = 0.00078125" with no allocation index | it is slot 6, and both figures follow from 2^{−6} and α = 0.05 | §10.5 |
| C13 | §2.7, failure 2 | a boundary for overlapping windows is "computed under an assumption known to be false" | a boundary is permitted where its joint null law and error guarantee are established; overlap makes the law unestablished, not impossible | §8.1, §8.3 |
| C14 | §2.7, §2.8 | a flat list of prohibitions | a case table with one column for what the mathematics supports and one for what the policy prohibits, and the difference marked | §8.2, §5.7 |
| C15 | §2.6, step S2 | "record the remaining budget Σ_{j>i} γ_j" | record B = α − C, the remaining actual alpha budget, and never 1 − C | §8.5 |
| C16 | §2.6, step S7 | "do not return unspent budget" | the part not consumed at the boundary has lapsed by §3.2(iv); recycling only under a declared transfer rule | §8.5 |
| C17 | §5.2, the worked crossing | p_1 = 0.012 said to cross at α_1 = 0.025 | **arithmetic error found in this revision:** the look-1 boundary corresponds to p_1 ≤ α_1 f(t_1) = 0.010, so 0.012 does not cross. Replaced with p_1 = 0.008, which does cross, and the damage is shown against the six-family bar of 0.008333 | §10.2 |
| C18 | §5.2, the ordering claim | "p^seq ≥ p_j because b_j > z_{1−α'}" | p_j ≤ p^seq f(t_j) ≤ p^seq, derived from the boundary definition rather than asserted | §4.3, §10.2 |
| C19 | §4.1 `decision` | three values | four, with `void` added for a recorded defect | §7.3 |
| C20 | §4.1 | no slot, no stage, no data-access timestamp, no release rule | `slot`, `gamma_released`, `release_rule`, `registered_at`, `first_data_access_at`, `stage` added | §9.1 |
| C21 | §4.1 vocabulary | "spent" used for both allocation and consumption | fixed vocabulary in §3.3, with "spend" surviving only in the procedure name and the spending function | §3.3 |
| C22 | throughout | no statement of which quantities are mathematically necessary and which are policy | separated in a table | §5.7, §8.2 |
| C23 | throughout | no check that definitions did not contradict each other | one definition per quantity, with the sections that use it, and a list of statements the document must not contain | §11.1, §11.2 |
| C24 | §2.4, the failure arithmetic | "the bound becomes 0.15, three times the intended level" with no working | the substitution is written out and 3 × 0.05 = 0.15 is checked | §4.3, §10.7 |
| C25 | §5.6 | "what the five examples have in common" | dropped; the examples now carry their own conclusions and the section added no checkable content | removed |

**Correction C17 deserves emphasis.** It was not in the brief. While rebuilding the examples against the corrected definitions, the crossing example in the previous audit's §5.2 turned out to be inconsistent with its own boundary: a nominal p-value of 0.012 at t = 0.4 does not cross a boundary that spends 0.010 at that look. The example was illustrating the right error with data that could not have produced it, which is the kind of defect that survives a reader who checks the conclusion and not the arithmetic.

---

# 13. Remaining assumptions and limitations

1. **The composition theorem is not the paper's.** §4.2 is a standard union-bound argument, stated so it can be checked in four lines. It should be checked by him or by a statistician rather than accepted because it appears in a document. It has now been through three revisions without its substance changing, which is evidence of stability and not of correctness.
2. **C2 is an assumption about the world.** The register can enforce that a hypothesis was registered before its data were touched. It cannot establish that the conditional null law used for a boundary is the true one, that the statistic measures the stated hypothesis, or that the analyst did not look. §9.4 states the limit; §5.6 explains why freshness is policy rather than proof.
3. **The power cost is not quantified.** §2.3 notes that the PFER bound is slack by the expected number of false rejections, and §4.3 and §8.4 note what the inner layer costs. No power calculation was performed, because any such calculation needs either assumptions about this programme's signal density or historical data, and the latter is prohibited.
4. **The choice of γ is not made here.** The paper's Theorem 3 says the slower γ decays the more power, and that the optimal exponent tends to 1 as the number of hypotheses grows. Choosing γ is the single most consequential power decision in the scheme, it must be fixed before any p-value is seen, and this document does not make it.
5. **Release rule R\* is proved safe, not proved wise.** Theorem 2(iv) shows it cannot recover budget from a hypothesis whose result is known. It does not show that a programme which releases freely is well run, and `release_rule = "none"` remains available and is stricter.
6. **No ledger figure was re-derived.** Every count attributed to document 09 elsewhere is document 09's, repeated as such. The prohibition on further historical sweeps was observed.
7. **The blocker classification is unchanged and nothing is closed.** Nineteen blockers, all open, and seventeen of them would survive adoption of the procedure unchanged. Adopting it clears the adoption question and nothing else.
8. **The procedure cannot be validated empirically by this programme today.** There is no unread window on disk, so there is no data on which to demonstrate the guarantee. That is not a defect of the procedure and it is not a reason to adopt it faster.
9. **The schema is a specification, not an implementation.** No code was written, R901 to R903 were not implemented, and nothing in this document authorises them.
10. **This revision changed no mathematics of the procedure itself.** It changed the accounting, the object-selection rule, the statement of the validity condition, the lifecycle and the repeated-look conditions. If a future reader finds a defect in the theorem, the corrections above will not have anticipated it.

---

# 14. Verdict

## 14.1 The eight required items, and where each is answered

| Brief item | Section |
|---|---|
| 1. Correct all alpha-budget arithmetic, keep four quantities distinct, define their relationships formally, do not use "spent" for allocated | §3 in full, §10.1, §10.7, §11.1, §11.2 |
| 2. Correct the p-value selection explanation, five operations, validity conditions, multiplicity | §6 in full |
| 3. Re-express conditional validity as conditional super-uniformity, what the proof needs, when independence suffices, other conditional models, why fresh data matter, necessity against policy | §5 in full, §5.7 |
| 4. Define the lifecycle, when the index and allocation are assigned, whether and how budget can be released with a proof, lineage | §7 in full, §7.5 Theorem 2 |
| 5. Refine the repeated-look restriction, all seven cases, mathematics against policy | §8 in full, §8.2 |
| 6. Reconcile the document: equations, examples, register fields, lifecycle, adaptive selection, repeated looks, corrections list, assumptions, cross-references | §2 to §11, §12, §13, §11.1 to §11.3 |
| 7. Preserve the research restrictions | Top of document, §1, §1.3, §13, and the closing block |
| 8. Final verdict from the two permitted forms | §14.2 |

## 14.2 Verdict

**SPECIFICATION INTERNALLY CONSISTENT — AWAITING USER APPROVAL**

The specification is internally consistent: every budget quantity has one definition and one set of units, no table or example contradicts another, every cross-reference resolves, the lifecycle is a single ordered sequence with no case that two sections treat differently, and the repeated-look conditions state one rule applied to eight cases rather than a list of prohibitions. §11 records the check rather than asserting it.

The five defects in the brief were corrected, and one more (C17) found during the revision. Two of the five were conceded before the revision began.

**A positive verdict is not authorization to adopt, implement, backtest or trade.** It says the document does not contradict itself. It says nothing about whether the procedure should be adopted, nothing about whether any existing cell is valid, and nothing about the nineteen blockers, none of which is closed.

## 14.3 What would change this verdict

Three things, and none of them is a matter of drafting:

1. A defect in Theorem 1, or in the release proof of §7.5, found by him or by a statistician who checks the four-line argument rather than the conclusion.
2. A case in the register schema where two fields can disagree about the same quantity, which §9's derived-field rule is designed to prevent but cannot be proved to prevent without an implementation.
3. A repeated-look design in use in this programme that §8.2 classifies as prohibited while the programme believes it is permitted. That would be a specification failure in the other direction and it would need a decision, not a correction.

---

## Restrictions, restated

**No backtests. No new research cells. No optimization. No inspection of the reserved 2016-2025 window. No historical data sweeps. No trading. No implementation of R901 to R903. No changes to historical verdicts or counts. No blocker closed without evidence or explicit authorization. Nothing in this document claims that the procedure validates existing candidates or repairs historical conclusions.**

**No execution and no historical-data inspection occurred in producing this document.** Every figure in it is quoted from a cited source or derived by hand from the symbolic parameters stated with it; §10.7 records each derivation. No price series, ledger row or reserved-window data was read, counted or computed on. The only computation performed was arithmetic on the symbolic parameters of §10 and one simulation from a stated distribution in §5.5, which uses no programme data.
