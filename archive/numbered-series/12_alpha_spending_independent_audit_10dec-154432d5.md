# Alpha-Spending: independent audit and consolidated specification

Independent re-derivation and consolidated correction of `11_alpha_spending_specification_10dec.md`. Prepared 10 December 2026 in response to the Final Governance Specification Challenge received at Telegram 89477409 and 89477413.

The author of the attached document is not the author of this one, and its verdict is not treated as evidence. Every figure below was recomputed from the formulas by a program written for this audit, every theorem was re-checked line by line, and every place where a change was necessary is marked. Section 8 lists, item by item, what was adopted unchanged and what was changed.

## Execution status and restrictions

**No execution occurred. No historical data was inspected.**

**No backtests. No new cells or experiments. No optimization. No price-data calculations. No inspection or reuse of the reserved 2016-2025 window. No trading. No changes to historical verdicts. No changes to the historical trial ledger. No automatic adoption or execution. No blocker is closed.**

Nothing in this document claims that the procedure validates an existing candidate, repairs a historical multiplicity claim, or authorizes any research. The 2016-2025 window remains RESERVED. The only computation performed was arithmetic and elementary probability on symbolic parameters, in a scratch script that reads no file on disk.

---

# 0. What was audited, and how

## 0.1 The object of the audit

The attached document, `11_alpha_spending_specification_10dec.md` (982 lines), which claims the verdict SPECIFICATION INTERNALLY CONSISTENT and supersedes `10_mathematical_audit_10dec.md`. Its own account of its corrections is not evidence. The audit therefore:

1. Recomputed every number in its tables, examples and derivation log from alpha = 0.05 and gamma_i = 2^-i, in a program, not by reading its arithmetic.
2. Re-derived the composition argument from its statement rather than accepting its proof.
3. Re-checked each of the five p-value operations against the definition of a p-value, including the two the document reverses relative to its predecessor.
4. Re-checked the release proof, which is the one place where a guarantee can fail silently.
5. Rebuilt the lifecycle table so that every one of the nine states the brief names appears as a state, not as a footnote.
6. Checked the document for statements that contradict its own definitions, and for figures that its own formulas do not produce.

## 0.2 What the audit found

The arithmetic of section 1 is correct, including the corrected third row. The p-value section is correct in substance, and its reversal of the predecessor's sentence is right. The conditional-validity section states the correct condition. Two defects remain, and both are in the release argument rather than in the arithmetic:

- **A1. The guarantee's hypothesis is misstated under release.** The attached document's condition C1 asserts sum_i gamma_i <= 1 over every allocation ever made. Under its own release rule that sum can exceed 1, so C1 as written is false, and its proof of release safety cites C1 without noticing. The conclusion (FWER <= alpha) is nonetheless true, but it needs a different hypothesis: the sum over hypotheses that are actually tested, which release keeps at most 1 because data access permanently bars release. Section 4.5 states and proves this properly.
- **A2. One figure contradicts its own formula.** In its section 10.6 the lifetime total allocated across slots 1 to 5 is given as 0.96875. The same example charges slot 5 twice, at 0.03125 each, so the lifetime total is 0.9375 + 0.0625 = 1.0. The conclusion it draws ("nothing exceeds 1") is true, but not for the reason stated, and the stated reason is the one that fails in general.

Neither defect changes a level, an allocation, or a decision rule. Both are corrections of statement, and both are marked in section 8.

## 0.3 Notation fixed once

alpha = 0.05 is the overall level. Slots are indexed s = 1, 2, ... with weights gamma_s = 2^-s, so gamma = (0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625, ...) and sum_s gamma_s = 1. Hypothesis i, when allocated, receives one slot s(i) and the level alpha_i := alpha * gamma_{s(i)}. The set H_t is the set of hypotheses holding a charge at ledger time t. Filtration and conditional statements are in section 3.

---

# 1. The alpha budget: six quantities, one guarantee

## 1.1 The quantities, with units

A **slot** is a capacity of weight gamma_s. It is not a hypothesis and not a date. Six quantities are in play, and they are not interchangeable. Each is defined at ledger time t.

| # | Quantity | Symbol | Definition | Unit | Range |
|---|---|---|---|---|---|
| 1 | Cumulative allocation weight | W_t | sum over live hypotheses of gamma_{s(i)} | pure number | [0, 1] |
| 2 | Remaining allocation weight | R_t | 1 - W_t | pure number | [0, 1] |
| 3 | Cumulative alpha allocated | C_t | sum over live hypotheses of alpha_i = alpha * W_t | alpha | [0, alpha] |
| 4 | Remaining actual alpha budget | B_t | alpha - C_t = alpha * R_t | alpha | [0, alpha] |
| 5 | Cumulative alpha charged to hypotheses that accessed data | A_t | sum over live hypotheses with first_data_access_at <= t of alpha_i | alpha | [0, C_t] |
| 6 | Alpha spent at rejection boundaries | S_t | sum over rejected hypotheses of alpha_i * f_i(t at the crossing look) | alpha | [0, C_t] |

Quantities 1 and 2 are weights. Quantities 3 to 6 are amounts of alpha. Writing 1 - C_t, or reporting 0.95625 after three allocations, mixes the two and produces a number in no unit at all. That is the defect the predecessor document carried and the attached document removes.

One further quantity is needed to state the guarantee exactly, and it is derived rather than new:

| # | Quantity | Symbol | Definition | Unit |
|---|---|---|---|---|
| 7 | Cumulative alpha charged to hypotheses actually tested | T_t | sum over live hypotheses with at least one look taken of alpha_i | alpha |

Because a hypothesis cannot be tested without its data having been accessed, and cannot have accessed data without having been allocated, the nesting holds at every t:

  T_t <= A_t <= C_t <= alpha,   and   S_t <= C_t.   (1.1)

## 1.2 The identities

  (i)    W_t + R_t = 1                     exact, all t
  (ii)   C_t + B_t = alpha                 exact, all t
  (iii)  C_t = alpha * W_t = alpha * (1 - R_t)      exact, all t
  (iv)   B_t = alpha * R_t                 exact, all t
  (v)    S_t <= C_t                        since f_i <= 1 and only rejected rows contribute
  (vi)   L_t := C_t - S_t >= 0             allocated, never consumed at a boundary
  (vii)  T_t <= A_t <= C_t                 by the lifecycle nesting of (1.1)

Two consequences follow immediately and both are load-bearing.

**Allocation is the charging event, not the test.** C_t rises when a slot is charged, at stage 3 of the lifecycle, before any data exist. A hypothesis that is never tested, never looked at, or never rejected has still charged its alpha_i.

**Consumption at a boundary is a different quantity from the charge.** A hypothesis that rejects at its first look consumes alpha_i * f_i(t_1) at the boundary and is charged the full alpha_i. L_t = C_t - S_t is the part charged and never consumed. It has **lapsed**. It is not available, it is not spare, and it is not returned. Any accounting that reads L_t as spare budget reports 0.025 available where 0.00625 is available, an error of a factor of four in the example of section 6.6.

## 1.3 The first three allocations, recomputed

With alpha = 0.05 and gamma_s = 2^-s, the table below was produced by direct multiplication and accumulation in a script, not copied from the attached document. Every figure agrees with the attached document's version of this table, which was checked row by row.

| Allocations made | W_t (weight) | R_t (weight) | C_t (alpha) | B_t (alpha) |
|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0.05 |
| 1 | 0.5 | 0.5 | 0.025 | 0.025 |
| 2 | 0.75 | 0.25 | 0.0375 | 0.0125 |
| **3** | **0.875** | **0.125** | **0.04375** | **0.00625** |
| 4 | 0.9375 | 0.0625 | 0.046875 | 0.003125 |
| 5 | 0.96875 | 0.03125 | 0.0484375 | 0.0015625 |
| 6 | 0.984375 | 0.015625 | 0.04921875 | 0.00078125 |

The four figures the brief requires after three allocations reconcile exactly: W_3 = 0.875, R_3 = 0.125, C_3 = 0.04375, B_3 = 0.00625. The per-hypothesis levels are alpha_1 = 0.025, alpha_2 = 0.0125, alpha_3 = 0.00625, alpha_4 = 0.003125, alpha_5 = 0.0015625, alpha_6 = 0.00078125.

Quantities 5 and 6 depend on what happened, not only on how many allocations were made, so they are reported separately. Three cases after the same three allocations:

| State after three allocations | A_3 (accessed) | S_3 (boundaries) | T_3 (tested) |
|---|---|---|---|
| No hypothesis has touched data | 0 | 0 | 0 |
| All three accessed data, none tested yet | 0.04375 | 0 | 0 |
| All three tested at one look, H_1 rejected | 0.04375 | 0.025 | 0.04375 |
| All three tested, H_1 and H_2 rejected | 0.04375 | 0.0375 | 0.04375 |

In every row B_3 = 0.00625. Outcomes move S_t and nothing else.

## 1.4 Which quantity the FWER guarantee uses

The guarantee is

  FWER = P(there exists i with H_i true and R_i = 1) <= sum over true nulls of P(R_i = 1) <= sum over true nulls of E[alpha_i] <= alpha * E[sum over tested i of gamma_i] <= alpha,

and the sum that appears is over hypotheses that are **tested**. So:

**The guarantee uses the cumulative alpha allocated, restricted to hypotheses that are actually tested: T_t, at the end of the programme.** It does not use S_t, and it does not use B_t. The three statements that follow are the ones the brief is testing for:

- Allocation is not spending. C_t counts every charge, tested or not.
- Spending at a boundary is not the charge. S_t counts what the inner test had accumulated when it crossed, which is at most alpha_i and usually less.
- The guarantee is charged at allocation, and it is collected at the moment of testing. A hypothesis charged and never tested contributes nothing to the error probability and is nonetheless not refundable, because the accounting cannot know in advance which charges will be tested.

The chain T_t <= A_t <= C_t <= alpha is what makes the bound work: T is the relevant total, A is the total that release can never reduce, and C is the total the register carries. Bounding any one of them by alpha bounds the others. Bounding S_t by alpha bounds nothing, because S_t can be zero while C_t is at alpha.

## 1.5 The error the attached document corrects, traced

0.95625 = 1 - 0.04375. It subtracts an alpha amount from the pure number one. The correct pair is (R_3, B_3) = (0.125, 0.00625). The number 0.95625 is neither. The document's diagnosis of its own predecessor is correct and its replacement figures are correct.

## 1.6 Two traps the six-quantity split makes visible

**Unit trap.** Any statement of the form "remaining budget = 1 - C_t" is wrong. The permitted forms are R_t = 1 - W_t, a weight, and B_t = alpha - C_t, an amount of alpha. Both must be quoted with units.

**Reallocation trap.** Any statement of the form "the hypothesis consumed less than alpha_i at its boundary, so the difference is available" is wrong, because B_t is a function of allocations alone. L_t has lapsed. This is the error an early rejection invites, and it is why S_t is defined at all: to make the lapsed part visible rather than to let it be read as spare.

---

# 2. p-values and instrument selection: five formal rules

The predecessor document stated that "the maximum of several valid p-values is not a valid p-value". That is inverted, and the attached document reverses it correctly. This section works the whole thing out rather than flipping a sentence, because the case the sentence was trying to describe, keeping the best of several instruments, is the minimum, and the two operations answer different questions.

Throughout, a p-value is a statistic p for which P(p <= x | H true, A) <= x for every x in [0,1], where A is the information available before the test is run (section 3).

## 2.1 Rule 1: one valid p-value

**Rule.** For a single predeclared hypothesis H, with statistic T computed on data not used to choose H, report p = sup{x : T not in the level-x rejection region}, and require P(p <= x | H true, A) <= x.

**Validity condition.** The rejection region must be predeclared, the data must not have been used to choose H, the statistic or the level, and the null law used to compute p must be the conditional law given A.

**Adjustment.** None.

**What it tests.** H, and only H.

## 2.2 Rule 2: multiple instruments under an intersection null

**Rule.** Let H_1 to H_K be a predeclared family with K fixed before the data. The intersection null is H_int = intersection of H_j. Two designs exist and they are not interchangeable:

| Design | Inner test | Valid claim | Slots consumed |
|---|---|---|---|
| Family-level | Reject H_int at level alpha_i if the adjusted minimum of rule 4 is <= alpha_i | "At least one member is non-null" | 1 |
| Per-instrument | Each H_j is its own hypothesis at its own alpha_j | "Member j is non-null", with FWER over the family | K |

**Validity condition.** K is fixed in A. The adjustment inside the family is one of those in rule 4. The family-level design is a level-alpha_i test of H_int and satisfies the composition condition for H_int.

**Adjustment.** Inside the family, always, for a family-level claim. None beyond the family structure for per-instrument claims, provided each instrument has its own slot.

**What it tests.** Either the intersection, or each member separately. What is not permitted is reporting a family-level rejection as an instrument-level result, or reusing one slot for K instrument-level claims. That reuse is the single most common way a multiplicity claim is overstated, and it is a budget error before it is a statistical one.

## 2.3 Rule 3: selecting the best-performing instrument

**What happens if it is done naively.** The analyst examines K instruments, keeps the one with the best observed performance, and reports its p-value. That number is a minimum over a set chosen using the evaluation data. The selection is not in A, so the conditional validity condition fails, and the reported p-value is anti-conservative by roughly the size of the search.

**Three honest routes, and no fourth.**

| Route | What it requires | Cost |
|---|---|---|
| Price the screen | Record the number examined, K, including informal examinations, and report the adjusted minimum of rule 4 | One slot, family-level conclusion only |
| Select on development data, evaluate on untouched data | The selection is in A; the evaluation p-value is conditionally valid with no adjustment | One slot per instrument actually tested |
| Selection-aware null | Compute p as the probability, under a joint null law established for the screen, that the maximum statistic over the K instruments is at least the observed maximum | One slot, instrument-level conclusion, but the joint law must be established (section 5) |

The third route is the one that is usually forgotten: it is the only route that supports an instrument-level claim from a screen without fresh evaluation data. It is exact when the joint null distribution of the K statistics is known or calibrated, and it is worthless otherwise: a maximum statistic compared against a standard normal quantile is not a p-value, and converting it into one requires exactly the joint calculation that defines the null.

**Adjustment.** Required in route 1 and inside route 3. Not required in route 2.

**What it tests.** Route 1 tests the family. Route 2 tests the selected instrument on fresh data. Route 3 tests "the best of K exceeds what the screen would produce under the null", which is a real hypothesis but is not the same hypothesis as "instrument j has edge".

**What the register must record either way.** The size of the screening set, even when the screen was informal, because informality is what makes a screen invisible. A screen of 20 instruments reported as "the instrument we chose" is a recording failure before it is a statistical one.

## 2.4 Rule 4: selecting the smallest p-value

**Statement.** Let p_1 to p_K be valid p-values with K fixed in A. Then P(min_j p_j <= x) <= sum_j P(p_j <= x) <= K x. The unadjusted minimum is therefore **not** a valid p-value: its null rejection probability at level x can reach min(Kx, 1).

**Adjustments.**

| Adjustment | Valid p-value | Dependence required | Cost |
|---|---|---|---|
| Bonferroni | min(K * min_j p_j, 1) | none, arbitrary dependence | factor K |
| Sidak | 1 - (1 - min_j p_j)^K | independence, or known positive dependence | tighter than Bonferroni |
| Holm step-down | reject ordered p_(1) if p_(1) <= alpha/K, then p_(2) if p_(2) <= alpha/(K-1), and so on | none | uniformly at least as powerful as Bonferroni |

**Validity condition.** K fixed before the data. If K was not fixed, the minimum is not adjustable by these formulas, because there is no K to divide by; the screen size must be recorded and used, or route 2 or 3 of rule 3 must be used instead.

**What it tests.** "At least one member of the family is non-null", with FWER control over the family.

**Where it appears in this programme.** Every instrument screen, every grid search, every "best of N configurations" claim. The minimum is what a search produces whether or not the analyst calls it one.

## 2.5 Rule 5: taking the maximum

**Statement.** Let p_1 to p_K be valid p-values. Then

  {max_j p_j <= x} = intersection over j of {p_j <= x} is contained in {p_1 <= x},

so P(max_j p_j <= x | A) <= P(p_1 <= x | A) <= x, using any single member.

**Validity condition.** Valid with no adjustment, under arbitrary dependence between the members, provided at least one member is conditionally super-uniform. It is conservative: it can only reject when every member rejects, so its power falls as K rises.

**What it tests, and what it does not.** The maximum is a valid p-value for the **intersection** null H_int = intersection of H_j. It is not a p-value for any individual H_j, and rejecting H_int does not say which member carries the signal. It is the right object for "is there any signal in this family" and the wrong object for "does instrument j work". The predecessor document's sentence failed because it applied a statement about the intersection null to an instrument-selection question.

**Why it is worth stating.** It is the only combination of p-values that is valid under arbitrary dependence with no adjustment, which makes it the honest fallback when the dependence between members is unknown. Fisher's and Stouffer's combinations need independence or a known dependence structure; the maximum needs neither.

## 2.6 The five operations, side by side

| Operation | Valid unadjusted | Adjustment | Changes the hypothesis tested | Dependence assumption |
|---|---|---|---|---|
| One p-value, predeclared | yes | none | no | none |
| Family under an intersection null, family-level design | yes, for H_int | inside the family (rule 4) | yes, to H_int | none for Bonferroni and Holm |
| Select the best-performing instrument | no | price the screen, or split, or selection-aware null | yes, to a data-defined hypothesis | none if priced |
| Minimum of a predeclared family | no | Bonferroni, Sidak or Holm | no, if the adjustment is applied | none for Bonferroni and Holm |
| Maximum of a family | yes | none | yes, to H_int | none |

The two rows that matter for the programme are the third and the fifth. Best-of-several is a minimum in disguise, and it needs an adjustment or a split. The maximum needs nothing, and answers a different question.

## 2.7 Numeric check of the two cases

With K = 2 independent uniform p-values and x = 0.05:

- P(min <= 0.05) = 1 - 0.95^2 = 0.0975, which is 1.95 times the nominal level.
- Bonferroni: P(2 * min <= 0.05) = P(min <= 0.025) = 1 - 0.975^2 = 0.049375, which is at or below 0.05.
- P(max <= 0.05) = 0.05^2 = 0.0025, far below 0.05, which is the conservatism the rule describes.

These three figures were computed in the audit script and agree with the attached document's account.

---

# 3. Conditional validity: the exact condition

The predecessor document required evaluation data to be "conditionally independent of the past". That is sufficient and stronger than necessary, and stating it as the requirement hides what the proof actually uses. The attached document replaces it correctly. This section states the condition, gives the filtration and the probability statement explicitly, and separates what is mathematically necessary from what is policy.

## 3.1 The filtration

Let i = 1, 2, ... index hypotheses in testing order. Let theta_i = 1 if H_i is true, fixed and unknown.

**A_i**, the information available before hypothesis i's data are used, is the sigma-field generated by:

- all data and results of hypotheses 1 to i-1, including every look taken and every p-value reported;
- the full specification of H_i: instrument, evaluation window, statistic, null law, spending function f_i, look schedule, information fraction definition;
- the slot assignment and the level alpha_i;
- the ledger state, including which slots are free and which hypotheses have accessed data.

Formally A_i = F_{i-1}. For the looks inside hypothesis i, write G_{i,j} = sigma(A_i, Z_{i,1}, ..., Z_{i,j}) for the information after look j, and let tau_i be the look at which the test stops.

## 3.2 The condition, stated as a conditional probability

**C2 (conditional super-uniformity).** For the p-value p_i that the inner procedure reports, and for every x in [0,1],

  P( p_i <= x | H_i true, A_i ) <= x   almost surely.   (3.1)

Equivalently, in the form the proof consumes: for every level alpha' in (0,1) that is A_i-measurable,

  P( reject H_i at total level alpha' | H_i true, A_i ) <= alpha'.   (3.2)

The two forms are equivalent when p_i is defined as the smallest total level at which the procedure would have rejected, because then {p_i <= alpha'} = {the level-alpha' procedure rejects}. The condition is required at every alpha' and not only at alpha_i because alpha_i is chosen before the test and the proof needs the bound at whatever level was chosen.

**Note on the stopping time.** The condition is stated at the realised stopping time tau_i, not at a fixed look. A procedure that satisfies (3.2) only at a pre-fixed look does not satisfy it. Group-sequential boundaries are constructed so that it holds at the stopping time; a single look satisfies it trivially; a test martingale satisfies it at arbitrary stopping times by construction.

## 3.3 What the composition proof consumes

The proof has four lines. Only one of them uses C2.

1. Union bound over hypotheses: P(exists a false rejection) <= sum over true nulls of P(R_i = 1). Uses nothing but countable subadditivity.
2. Tower property: P(R_i = 1) = E[P(R_i = 1 | A_i)]. Uses nothing but the definition of conditional expectation.
3. **Conditional bound: P(R_i = 1 | A_i) <= alpha_i. This is C2, at the realised level alpha_i, which is A_i-measurable.**
4. Arithmetic on the allocation: sum over true nulls of E[alpha_i] = alpha * sum of E[gamma_i] <= alpha.

So the proof consumes a bound on the conditional rejection probability at the realised, past-measurable level. It consumes nothing about the joint distribution of p-values across hypotheses, nothing about the joint distribution across looks beyond what C2 already encodes, and nothing about the relationship between the evaluation data and the past beyond the conditional null law used to compute p_i.

## 3.4 Conditional independence: sufficient, not necessary

If the evaluation data D_i satisfy D_i independent of A_i given H_i true, then the conditional law of the statistic given A_i equals its unconditional null law, so a p-value computed under that unconditional law satisfies (3.1) exactly. Conditional independence is therefore **sufficient**, and it is the easiest condition to state and to audit, because a genuinely fresh window satisfies it by construction.

It is **not necessary**, and stating it as the requirement is a defect for two reasons. It excludes admissible designs that use a correctly specified conditional null law, and it invites the reader to think the condition is about the data when it is about the p-value. The proof never mentions the data; it mentions P(R_i = 1 | A_i).

## 3.5 Conditional null models that do accommodate dependence

The requirement is that the null law used to compute p_i be the conditional law given A_i. Several standard constructions do exactly that, and they permit dependence between the evaluation data and the past:

| Construction | Why (3.1) can hold | Status |
|---|---|---|
| Model-based conditional null: a parametric model for the statistic fitted on A_i, with the null imposed | The conditional law is specified and used; estimation from A_i is legitimate because A_i is past | supported if the model is correct; correctness is an assumption, not an audit result |
| HAC or bootstrap null computed from the past | The null law is approximated conditional on the dependence structure observed in A_i | supported in principle; exactness not established, so the guarantee is approximate and must be recorded as such |
| Randomization or permutation test | exact conditional validity when the randomization is a genuine group action on the evaluation data, independent of A_i, under the stated exchangeability | supported where the exchangeability holds |
| Test martingale or e-process | valid at arbitrary stopping times by construction, no joint law across looks needed | supported, and the strongest option where the joint law is unknown |
| Unconditional null law while the data depend on the past | the conditional law is not the one used, so (3.1) is not established | not supported |
| Marginal super-uniformity alone | bounds the wrong quantity (section 3.6) | not supported as a substitute |

## 3.6 Why the marginal statement is not a substitute

The proof needs E[P(p_i <= alpha_i | A_i)] <= E[alpha_i]. Marginal super-uniformity gives P(p_i <= x) <= x for each fixed x. These are different statements, and the difference is exact rather than pedantic.

**A checked example.** Let the past take one of two states, each with probability one half, and let the conditional CDF of p given A be

  F_+(x) = 2x - x^2 on the first state,   F_-(x) = x^2 on the second.

Both are genuine distribution functions on [0,1]: F(0) = 0, F(1) = 1, and the densities 2 - 2x and 2x are non-negative on [0,1]. The marginal CDF is

  0.5(2x - x^2) + 0.5(x^2) = x   for every x,

so p is exactly marginally uniform. Conditionally, at x = 0.05:

  F_+(0.05) = 0.05 + 0.05 - 0.0025 = 0.0975,   F_-(0.05) = 0.0025.

The p-value is marginally uniform and conditionally rejects at nearly twice the nominal level in one of the two states. The audit script confirmed both figures and the identity of the marginal for five values of x. Whether that anti-conservativeness reaches the FWER depends on the allocation rule, and that is the point: the allocation rule is the analyst's to choose, and the conditional bound is what prevents the freedom to concentrate budget from being applied to the state in which the test is known to be liberal.

**The honest position.** A marginally valid p-value whose conditional law is unknown does not establish (3.1), and a specification that recorded marginal validity would be recording something the proof does not use. That is a statement about what can be verified, not a claim that every marginally valid p-value inflates the FWER.

## 3.7 Fresh data: an operational safeguard, not a mathematical requirement

Conditional super-uniformity is a property of the world. It cannot be established from the register, because the register cannot know whether the null law used for the boundary is the true conditional law, whether the statistic measures the stated hypothesis, or whether the analyst looked.

Fresh, untouched evaluation data do not make (3.1) true either. What they do is remove the two channels through which it is most often made false: selection of the hypothesis on its own evaluation data, and dependence between the evaluation data and the past that the null model ignores. That is a governance argument, and it is worth more than a marginal-validity claim precisely because it is auditable from hashes and timestamps.

## 3.8 Necessity against policy

| Requirement | Status | Why |
|---|---|---|
| gamma_i predictable, A_i-measurable (C1a) | mathematically necessary | used in line 4 of the proof |
| Sum over tested hypotheses of gamma_i <= 1 (C1b) | mathematically necessary | used in line 4 of the proof; see section 4.5 |
| p_i conditionally super-uniform at the realised level (C2) | mathematically necessary | line 3 of the proof |
| The reported object is the hypothesis-level sequential p-value, not a look-level one | mathematically necessary | otherwise C2 is false at the stopping time |
| The inner test's assumed joint null law is the true conditional law | mathematically necessary for a group-sequential boundary | the boundary is a level-alpha' test only under that law |
| Spending function declared before the first look | mathematically necessary for C2 | f_i must be in A_i |
| Evaluation window disjoint from the development window | governance policy, conservative | not needed by the theorem if C2 holds; adopted because C2 is not verifiable |
| Evaluation window never read, in any form, before the test | governance policy, conservative | as above; also closes the selection route of rule 3 |
| Number of looks declared in advance | not required | Lan-DeMets exists to remove the requirement |
| Single look wherever the joint law is unknown | governance policy implementing a mathematical fact | section 5 |
| No release of budget after data access | mathematically necessary under the stated release rule, and stricter still as policy | section 4.5 |

"Necessary" in this table means required by the argument of section 6.8.2. It is not a claim that no weaker condition could ever suffice for some other argument; it is a claim that this argument, at this level of generality, uses exactly these.

---

# 4. Hypothesis lifecycle and the withdrawal rule

## 4.1 Nine states and the transitions between them

Every state below is a state of the register row. The row is created at Registered and never deleted. Draft is the only state with no row.

| # | State | Entered when | What is written | Permitted exits |
|---|---|---|---|---|
| 1 | **Draft** | An idea is under consideration | nothing in the ledger; drafts bind nothing | to Registered, or discard with no record and no charge |
| 2 | **Registered** | The hypothesis is admitted to the ledger and receives its permanent identity | hypothesis_id, registered_at, parent_hypothesis_id, family_id, specification_text v1, instrument, instrument_screen_size | to Allocated, or to Withdrawal (W1) |
| 3 | **Allocated** | A slot is charged | slot, gamma_i, alpha_i, gamma_rule, allocated_at | to Preregistered, or to Withdrawal (W1) |
| 4 | **Preregistered** | The design is frozen and hashed | specification_hash, evaluation_window, development_window, prior_data_exposure, window_read_evidence, repeated_look_count, spending function, information_fraction_definition, null_joint_distribution, test_trigger, trigger_predictable, preregistered_at | to First data access, or to Withdrawal (W2) |
| 5 | **First data access** | Evaluation data are first touched, by anyone, in any form | first_data_access_at, data source identifier and version | to Testing. Withdrawal is no longer release-eligible |
| 6 | **Testing** | The first look is taken | looks_taken rows, rejection_boundary rows | to Rejection, Non-rejection, or Withdrawal (W3) |
| 7 | **Rejection** | A look crosses its boundary | decision = rejected, test_timestamp, p_value, p_value_object = sequential | none; terminal |
| 8 | **Non-rejection** | All declared looks are taken and none crosses | decision = not_rejected, test_timestamp, p_value | none; terminal |
| 9 | **Withdrawal** | The hypothesis is closed before a decision, under a category of 4.4 | decision = withdrawn, withdrawal_reason, withdrawal category, budget_release | none; terminal |
| 10 | **Void** | A recorded defect: the specification did not measure the stated hypothesis, or the code does not reproduce | decision = void, defect record | none; terminal, charged, not re-testable |

Two orderings are fixed and cannot be varied:

- **registered_at <= allocated_at <= preregistration_timestamp <= first_data_access_at <= test_timestamp.** A row that violates the first inequality is a schema violation. Allocation may be recorded in the same transaction as registration, and by default is; the timestamps are then equal.
- **No state is skipped except that Testing may pass directly to Rejection at the first look**, and Draft may pass to Registered only by creating the row.

## 4.2 When the permanent index and the allocation are assigned

**The permanent index is assigned at state 2, registration.** hypothesis_id is monotone, immutable, never reused, never renumbered. A draft has no index. The index is the identity of a hypothesis the programme has committed to consider; a draft is not a commitment.

**The allocation is assigned at state 3, allocation.** A slot s is charged, gamma_i := gamma_s, and alpha_i := alpha * gamma_s becomes a number in the ledger. From that instant the charge stands unless the release rule of 4.5 applies, and C_t rises by alpha_i regardless of what happens later.

**Why allocation precedes preregistration and not the reverse.** The level must be fixed before the design is frozen, so that the design cannot be shaped to fit a level. Both must precede data access, and that is the requirement the theorem uses; the internal order is a governance choice, stated here so that no example can be read two ways. The predecessor document's withdrawal example allocated gamma to a hypothesis and then discussed withdrawal "before preregistration" without saying where the allocation sat, which made the example consistent with two orderings.

**A hypothesis that is never allocated can never be tested.** It stays at state 2 and holds no budget, so it cannot inflate anything. That is the correct home for an idea the programme wants on the books without charging for it.

## 4.3 Terminal states and what each does to the budget

| decision | Meaning | Charge | Consumed at a boundary | Lapsed |
|---|---|---|---|---|
| rejected | a look crossed; p^seq <= alpha_i | full alpha_i | alpha_i * f_i(t at the crossing look) | the remainder |
| not_rejected | all declared looks taken, none crossed | full alpha_i | 0 | full alpha_i |
| withdrawn | closed before a decision | full alpha_i, or reversed under 4.5 if eligible | 0 | full alpha_i if not released |
| void | a recorded defect | full alpha_i | 0 | full alpha_i |

Void exists because a schema without it forces "this test does not measure what it claimed" into not_rejected, which makes a defect look like a result. A void row keeps its charge, keeps its lineage, and requires a successor with a new slot.

## 4.4 Withdrawal categories, keyed on data access

The material fact is not whether paperwork was frozen. It is whether evaluation data have been seen.

| Category | Condition | Release eligible |
|---|---|---|
| **W1** withdrawn_pre_preregistration | withdrawn at state 2 or 3, before the design is frozen and before any data access | yes, if the reason is in Lambda and release_rule is in force |
| **W2** withdrawn_post_preregistration_pre_data | withdrawn at state 4, design frozen, no data access | yes, on the same conditions |
| **W3** withdrawn_post_data | withdrawn at state 5 or 6, after any data access, including after a first look | never |

W2 is the case the predecessor's taxonomy could not name cleanly. A hypothesis withdrawn between preregistration and first data access has produced no result and can carry no information about its own window, so releasing its slot cannot be a response to anything the data said.

**The closed list Lambda of release-eligible reasons**, declared before the first registration and not extendable:

1. `duplicate_of_registered`, where the same hypothesis already holds a slot, verified by specification hash or explicit reference;
2. `specification_unimplementable`, where the rule cannot be computed as written, for example a named field does not exist;
3. `window_unavailable`, where the declared evaluation data do not exist or cannot be obtained;
4. `resource_withdrawn`, a programme-level decision unrelated to any result of this hypothesis.

Not on the list, and therefore not eligible: any reason expressing a judgement about the hypothesis's likely success, and `superseded`, because a changed specification is a new hypothesis under 4.7 and the old one lapses.

## 4.5 Release: rule R*, invariants, and the corrected safety theorem

**Answer to the brief's question: yes, an allocation can be released, but only under a rule declared in advance, only for W1 and W2, and only for a reason in Lambda. If no such rule is declared, the default is lapse, and `release_rule = "none"` is a complete and stricter setting under which nothing in this document changes.**

**Rule R\*.**

1. A hypothesis may be released only at state 2, 3 or 4, with first_data_access_at null and no looks_taken row.
2. The withdrawal reason must be in Lambda.
3. On release the row keeps its identity, its lineage and its withdrawal record; gamma_i is set to 0 with gamma_released = true; C_t falls by alpha_i and B_t rises by alpha_i.
4. The slot returns to the free pool and may be charged again to at most one later hypothesis, with both uses recorded against the slot.
5. A released hypothesis is never re-tested. A replacement is a new hypothesis with a new index under 4.7.

**Invariants.** Let H_t be the set of hypotheses holding a charge at time t and s(i) the slot of hypothesis i.

- **I1 (no double charge).** At every t, the multiset {s(i) : i in H_t} has no repeated element.
- **I2 (budget bound).** Sum over H_t of gamma_{s(i)} <= sum over s of gamma_s = 1, hence C_t <= alpha and B_t >= 0 at every t.

**Theorem 2 (release safety, corrected).** Under R\*, at every t: (i) I1 and I2 hold; (ii) the hypotheses that are ever tested hold distinct slots permanently, so the sum of gamma_i over tested hypotheses is at most 1; (iii) every gamma_i is A_i-measurable; (iv) consequently FWER <= alpha by Theorem 1; and (v) B_t <= alpha - A_t, where A_t is the charge on hypotheses that have accessed data and is non-decreasing in t.

**Proof.**

*(i)* A charge is added only at state 3, taking a slot from the free pool, which by construction contains no slot already in H_t. A charge is removed only by a release under condition 1. So no slot appears twice in H_t, which is I1; I2 follows because a sum over distinct slots is at most the sum over all slots.

*(ii)* This is the step the attached document does not take, and it is the one the guarantee needs. A hypothesis that has accessed data can never be released, because R\* condition 1 requires first_data_access_at to be null. So its slot stays charged to it permanently. Two tested hypotheses cannot share a slot, because sharing requires the earlier charge to have been released, and release requires no data access, which excludes testing. Hence the tested hypotheses hold distinct slots and their weights sum to at most the total weight, which is 1. **Note what this does not say:** the sum over every allocation ever made can exceed 1. It does not follow that the guarantee fails, because a hypothesis that is never tested contributes zero to the error probability; but it does follow that the condition must be stated over tested hypotheses and not over all allocations. Section 4.6 gives the counterexample.

*(iii)* Whether hypothesis i is allocated at all, and which slot it receives, is a function of the ledger state at the moment of allocation: the free pool, the registered hypotheses and their states. Every one of those is in A_i, so gamma_i is A_i-measurable. A release decision is likewise a past event and cannot depend on data that do not yet exist, because R\* forbids release after data access.

*(iv)* Theorem 1 needs predictability and a conditional level bound; (ii) supplies the weight condition and (iii) supplies predictability. C2 is untouched by the release rule, which operates on slots and never on a level after a look.

*(v)* Every hypothesis that has accessed data is still in H_t with its charge intact, so A_t <= C_t and B_t = alpha - C_t <= alpha - A_t. Since the set of hypotheses that have accessed data grows with t, the right-hand side is non-increasing. ∎

**What (v) establishes, in the brief's words.** No result can raise the budget available for future allocation. The budget available at any time is at most alpha minus the total charged to hypotheses whose data have already been accessed, and that set only grows. A release can therefore only restore a slot that was charged to a hypothesis carrying no result. It cannot recover budget from a hypothesis whose result is known.

**What release is for, stated exactly.** Release does not create budget and it does not let a slot be tested twice. Its only effect is to stop a withdrawn hypothesis from wasting a slot, so that the slot can go to a hypothesis that will actually be tested. The number of hypotheses that can be tested at a given level is unchanged by the release rule; what changes is how many of the slots are used on hypotheses that produce a result.

## 4.6 The counterexample to the attached document's condition C1

The attached document states C1 as: gamma_i >= 0 is A_i-measurable and sum over all i of gamma_i <= 1 almost surely. Under its own release rule that is false.

Take H_1 allocated slot 1 (0.5), withdrawn before data access for a reason in Lambda, released. H_2 then takes slot 1 (0.5) and is tested. H_3 takes slot 2 (0.25) and is tested. Then:

- sum over every allocation ever made = 0.5 + 0.5 + 0.25 = 1.25, which exceeds 1;
- sum over tested hypotheses = 0.5 + 0.25 = 0.75, which is at most 1;
- at every time t, the live charges sum to at most 1.

The conclusion FWER <= alpha holds, because the tested set is what enters the union bound. The document's proof cites C1 for a step it does not establish. The repair is to split C1 into C1a (predictability) and C1b (the sum over tested hypotheses is at most 1), and to prove C1b from R\* and I1, which is what Theorem 2(ii) above does. No level, allocation or decision rule changes.

## 4.7 Lineage

1. **Identity is the row, not the idea.** A modified hypothesis is a new row with a new index, a new slot, a new specification_hash and its own evaluation_window. It never inherits the old row's charge, result or data.
2. **Lineage is recorded in both directions.** The successor sets parent_hypothesis_id; the predecessor sets superseded_by. A chain is walkable from either end, and a row with superseded_by set is closed.
3. **A withdrawn row keeps its lineage.** Releasing a slot does not erase the row, its reason or its position in the chain. The successor of a released hypothesis takes a slot from the free pool by the same rule as any other allocation; it does not automatically receive the released slot, and the register shows whether it did.
4. **No silent fresh allocation.** The schema rejects an allocation whose parent chain contains a row with the same specification_hash, because that is the same hypothesis seeking a second charge under a new name. A genuine modification has a different hash by definition.
5. **A void row is not a withdrawal.** It stays charged, cannot be re-tested, and its successor needs a new slot and a window nothing has read.

---

# 5. Repeated looks and overlapping windows

## 5.1 The requirement

The predecessor document wrote that a boundary computed for overlapping windows is "computed under an assumption known to be false". That overstates the case. A boundary is not false because the data overlap; it is unestablished because the joint null law has not been shown. The correct statement is:

> A group-sequential boundary is permitted only where its assumed joint null distribution, and the resulting error guarantee, are established for the specific design at hand.

Establishing it means one of three things, and the claim must be recorded and checkable rather than asserted:

1. **Derivation.** The joint null law follows from the construction, as with independent increments and known information fractions.
2. **Derivation for the specific dependence.** The joint law has been derived for the actual dependence structure, for example a known autocorrelation model for the look statistics.
3. **Calibration.** The joint law has been established by a null simulation of the actual design, with the seed, the code hash and the resulting boundary recorded so that a later auditor can reproduce the calibration.

## 5.2 The cases

Two columns, because the brief asks for both: what the mathematics supports, and what the proposed policy permits. Where they differ, the policy is the stricter of the two and the difference is deliberate.

| Situation | Mathematically supported | Under the proposed policy |
|---|---|---|
| Independent increments, information fractions known and in A_i | yes: the canonical joint law is the true one and the Lan-DeMets recursion is exact | permitted |
| Overlapping observations, rolling windows that share data | not under the canonical law, because the look statistics are correlated with a correlation set by the overlap and the recursion assumes independent increments; supported if the joint null law for that overlap structure is derived or calibrated and recorded | prohibited until the joint law is established, then permitted. Overlap alone does not make a valid joint model impossible; it makes the law unestablished |
| Path-dependent exits, such as a trailing stop or an exit on a drawdown | generally not established: the statistic at look j is not a function of a fixed sample, so the null law of the sequence depends on the exit path, and no general construction exists | prohibited |
| Path-dependent stops, where the test stops when the path crosses a level | same reason: the stopping rule is a function of the path | prohibited |
| Serial dependence in the underlying data | supported if the joint law of the look statistics given A_i is known, through a correctly specified model or a conditional resampling scheme whose validity is established | prohibited unless established, with the model or the calibration recorded |
| Unknown joint distribution | not supported: a boundary computed under an assumed law is not a level-alpha_i test | prohibited |
| Single look | supported trivially: C2 holds with no joint law, because there is only one look | permitted always |
| Anytime-valid test, such as a test martingale or e-process | supported: valid at arbitrary stopping times by construction, no joint law across looks needed | permitted as an alternative inner design; adopting one is a separate decision |

## 5.3 Overlap is a fact about establishment, not a prohibition

1. **Overlap reduces effective information; it does not by itself invalidate a boundary.** A boundary computed under a law that accounts for the overlap is a legitimate boundary. Overlap is treated as prohibited here only because the law is not usually known, and computing a boundary under the canonical law while the data overlap produces a test that is not at its nominal level.
2. **A calibrated boundary is admissible and must be recorded as such.** If the programme wants multiple looks on overlapping windows, the route is a null simulation of the actual design, recorded with its seed, its code hash and its result, so that a later auditor can reproduce it. That is more work than a single look and it is available.
3. **The programme's own structures are the hard cases.** A strategy with a trailing stop, a time-based exit and a rolling estimation window has path-dependent exits and overlapping observations at once. Both rows of the table apply, and the honest inner design is a single look or an anytime-valid test.

## 5.4 The alternatives when the requirement cannot be demonstrated

In order of cost:

- **One look per hypothesis.** C2 is trivial, the composition applies with no inner layer, and the cost is that a hypothesis must be evaluated once at a declared information level. For a programme whose statistics are path-dependent, this is the default rather than the fallback.
- **An anytime-valid test inside the hypothesis.** A test martingale or e-process yields a p-value valid at arbitrary stopping times, so C2 holds by construction with no information-fraction bookkeeping and no joint law. It is a different literature and adopting it is a second decision.
- **A calibrated group-sequential boundary.** Permitted under 5.2 where the calibration is established and recorded. The most expensive in bookkeeping, and the only one of the three that buys early stopping.

None of these changes anything for the current cycle: every one of them needs a p-value computed on data not used to generate the hypothesis.

## 5.5 What must be recorded for a boundary to count as established

A boundary is established only if the row carries:

1. the joint null law assumed, by name and parameters;
2. the correlation or dependence structure used, and its justification, derived or calibrated;
3. for a calibration, the seed, the code hash, the number of replications and the resulting boundaries, in a form an auditor can reproduce;
4. the information fraction definition, which must be a function of accrued information and not of the statistic;
5. the spending function and the declaration timestamp, earlier than the first look.

A row with `null_joint_distribution = unknown` is admissible and forbids more than one look. That single rule is what makes the whole table enforceable.

---

# 6. Consolidated specification

This section is the normative specification. Where any earlier section of this document or any earlier document disagrees with it, this section governs. The budget quantities are defined in section 1.1 and restated in the table below together with the register field that carries each; the two statements are the same definitions and this table governs if they were ever to differ. Every other term is defined once, here.

## 6.1 Definitions

| Term | Symbol | Definition | Unit |
|---|---|---|---|
| Overall level | alpha | 0.05 for this programme, fixed | alpha |
| Slot | s | an index of a fixed non-negative sequence; a capacity of weight gamma_s | none |
| Slot weight | gamma_s | 2^-s; sum over s of gamma_s = 1 | pure number |
| Hypothesis level | alpha_i | alpha * gamma_{s(i)}, fixed at allocation | alpha |
| Live hypothesis | H_t | a hypothesis holding a charge at time t | set |
| Allocation weight | W_t | sum over H_t of gamma_{s(i)} | pure number |
| Remaining weight | R_t | 1 - W_t | pure number |
| Allocated alpha | C_t | sum over H_t of alpha_i | alpha |
| Remaining budget | B_t | alpha - C_t | alpha |
| Accessed charge | A_t | sum over hypotheses in H_t with first_data_access_at <= t of alpha_i | alpha |
| Tested charge | T_t | sum over hypotheses in H_t with at least one look of alpha_i | alpha |
| Boundary spend | S_t | sum over rejected hypotheses of alpha_i * f_i(t at the crossing look) | alpha |
| Lapsed alpha | L_t | C_t - S_t | alpha |
| Spending function | f_i(t) | non-decreasing, f_i(0) = 0, f_i(1) = 1, fixed in A_i | none |
| Information fraction | t_{i,j} | accrued information at look j over planned total, a function of information only | none |
| Boundary | b_{i,j} | the value solving P(union over j' <= j of {Z_{i,j'} >= b_{i,j'}} | H_i true, A_i) = alpha_i f_i(t_{i,j}) | statistic |
| Sequential p-value | p_i^seq | the smallest total level at which a group-sequential test with the same f_i and information fractions would have rejected by the last look taken | none |
| Nominal look p-value | p_{i,j} | the marginal tail probability at look j; never the hypothesis-level p-value | none |
| Filtration | A_i = F_{i-1} | everything observed before hypothesis i's data are used (section 3.1) | sigma-field |

The nesting T_t <= A_t <= C_t <= alpha and S_t <= C_t holds at every t and is the only relation between the six budget quantities that the specification relies on.

## 6.2 The allocation algorithm

Run once per hypothesis, in this order. Steps 2 and 3 may be one transaction.

1. **Register.** Create the row. Assign hypothesis_id (monotone, immutable). Record instrument, instrument_screen_size, family_id, parent_hypothesis_id, specification_text v1. State = Registered.
2. **Choose the slot.** Take the smallest slot in the free pool. The rule that selects the slot is recorded in gamma_rule and must be a function of the ledger state alone. If the rule is data-dependent, record the function, not only its value.
3. **Charge.** Write slot = s, gamma_i = gamma_s, alpha_i = alpha * gamma_s. C_t rises by alpha_i, B_t falls by alpha_i. State = Allocated.
4. **Declare the inner design.** Record f_i, the information fraction definition, the number of looks (an integer or "unbounded"), the joint null law and its establishment status, and the test trigger with its predictability flag. Hash the whole row. State = Preregistered.
5. **Check the gates before any data access.** All of the following must hold, or the hypothesis does not proceed:
   - alpha_i and f_i were written before any data for H_i were used;
   - the evaluation window is disjoint from the development window;
   - prior_data_exposure lists every prior read of the evaluation window, and window_read_evidence is the hash of that register at this moment;
   - the joint null law is established under 5.5, or the design is a single look, or the test is anytime-valid;
   - the trigger is a function of the past alone.
6. **First data access.** Record first_data_access_at, the source identifier and its version. From this instant release is impossible and W3 replaces W1 and W2. State = First data access.
7. **Test.** Take looks as declared. At each look record t_{i,j}, Z_{i,j}, b_{i,j}, and whether it crossed. Stop at the first crossing. State = Testing, then a terminal state.
8. **Close.** Write decision, test_timestamp, p_value, p_value_object. If rejected, p_value is p_i^seq and p_value_object is `sequential`. State = Rejection, Non-rejection or Withdrawal.
9. **Do not return the unconsumed part.** L_t has lapsed. Recycle only under a transfer rule declared in advance and only once the rejection indicator is known.

**Invariants the algorithm maintains.** No slot is charged to two live hypotheses (I1). Sum over live charges of gamma is at most 1 (I2). No level is revised after the first look. No look is added because a statistic is close.

## 6.3 The within-hypothesis testing interface

The inner layer receives from the ledger and returns to it exactly these objects. Nothing else crosses the boundary.

**Inputs, all fixed before any data access for H_i:** alpha_i; f_i and its parameters; the information fraction definition and the planned total; the number of looks or "unbounded"; the joint null law and its establishment status; the statistic and its null law given A_i.

**At each look j:** the information fraction t_{i,j} actually accrued, computed from information and not from the statistic; the statistic Z_{i,j}; the boundary b_{i,j}, computed from alpha_i, f_i and the joint null law; the crossing indicator.

**Outputs, exactly one of:** the sequential p-value p_i^seq and the rejection indicator 1{p_i^seq <= alpha_i}; or, for a single-look design, the single p-value, which is its own sequential p-value.

**Prohibited outputs.** The nominal p-value at the crossing look; any function of the maximum statistic that has not been converted through the joint null law; any "p-value as if this were the final look"; any revised level.

**The relation between the two objects.** At the crossing level alpha' = p_i^seq, the boundary satisfies 1 - Phi(b_{i,j}(alpha')) <= alpha' f_i(t_{i,j}), and crossing means p_{i,j} <= 1 - Phi(b_{i,j}), so

  p_{i,j} <= p_i^seq * f_i(t_{i,j}) <= p_i^seq.

The nominal p-value never exceeds the sequential one, so reporting it always overstates the evidence. At the first look the relation is exact: p_i^seq = p_{i,1} / f_i(t_{i,1}). At later looks the cumulative crossing probability is not a marginal tail probability, so the inversion needs the joint law and division does not recover p_i^seq.

## 6.4 Lifecycle and withdrawal rules, normative

The nine states and their transitions are those of section 4.1; they are not restated here and no second table exists. The rules that apply to them are:

- **R1.** A hypothesis receives its permanent index at registration and its allocation at allocation, in that order, and neither is ever revised.
- **R2.** A hypothesis that is never allocated is never tested and holds no budget.
- **R3.** A hypothesis whose data have been accessed can never be released, whatever the reason for withdrawal.
- **R4.** Release is available only at states 2, 3 and 4, only for a reason in the closed list Lambda of section 4.4, and only when release_rule = "R*". Otherwise the charge lapses.
- **R5.** A released slot may be charged to one later hypothesis, and the ledger records both uses.
- **R6.** A modified specification is a new row with a new index and a new slot. The predecessor keeps its charge, its result and its lineage.
- **R7.** A closed row never reopens. A correction is a new row that references the old one.
- **R8.** The guarantee is unaffected by release, by the argument of Theorem 2, because a slot can be tested at most once.

## 6.5 The immutable register schema

**Identity and lineage**

| Field | Type | Note |
|---|---|---|
| hypothesis_id | monotone, immutable | assigned at registration; never reused |
| parent_hypothesis_id | nullable, immutable | the hypothesis whose result prompted this one, or whose specification it replaces |
| superseded_by | nullable, append-only | set on the predecessor when a change creates a successor |
| family_id | immutable | the declared family |
| family_size_declared | integer, immutable | the M in "Bonferroni at M", so the adjustment is auditable |
| instrument | immutable | the instrument or instrument set |
| instrument_screen_size | integer, immutable | how many instruments were examined before this one was chosen; 1 means no screen |
| specification_text | immutable | the full rule, not a pointer to a document that can change |
| specification_hash | immutable | hash of the text and every parameter |
| specification_version | immutable | increments on any change; a change is a new row |

**Provenance and freshness**

| Field | Type | Note |
|---|---|---|
| data_source | immutable | file or feed, by identifier and version |
| development_window | immutable | the data used to conceive the hypothesis; an empty value is an explicit declaration, not a blank |
| evaluation_window | immutable | the data the test will use |
| prior_data_exposure | immutable | every prior read of the evaluation window, with a record reference for each |
| window_read_evidence | immutable | hash of the prior-exposure register at preregistration; this is what makes "untouched" auditable rather than asserted |
| test_trigger | immutable | what prompted the decision to test now |
| trigger_predictable | boolean, immutable | whether the trigger is a function of the past alone |
| registered_at | immutable | state 2; earlier than or equal to every other timestamp on the row |
| allocated_at | immutable | state 3; equal to registered_at when recorded in one transaction |
| preregistration_timestamp | immutable | state 4 |
| first_data_access_at | append-only, once | state 5; null until data are touched, and its nullness is the release eligibility test |

**Lifecycle**

| Field | Type | Note |
|---|---|---|
| stage | append-only | one of the states of 4.1; monotone |
| decision | append-only, once | rejected, not_rejected, withdrawn, void |
| withdrawal_reason | append-only, once | a category (W1, W2, W3) plus a reason from Lambda |
| budget_release | derived | lapsed, released or not applicable |
| release_rule | immutable, global | "R*" or "none"; recorded once before the first registration |
| test_timestamp | append-only, once | later than preregistration_timestamp and than every look |

**Budget, all derived**

| Field | Definition | Unit |
|---|---|---|
| slot | the index s charged to this hypothesis | none |
| gamma_i | gamma_s; zero if released, with gamma_released = true | pure number |
| gamma_rule | the rule that produced the slot assignment | none |
| alpha_i | alpha * gamma_i, written as a number and derived so it cannot disagree | alpha |
| cumulative_allocation_weight | W_t | pure number |
| remaining_allocation_weight | R_t | pure number |
| cumulative_alpha_allocated | C_t | alpha |
| remaining_alpha_budget | B_t = alpha - C_t; never 1 - C_t | alpha |
| cumulative_alpha_accessed | A_t | alpha |
| cumulative_alpha_tested | T_t | alpha |
| cumulative_alpha_consumed_at_boundaries | S_t | alpha |
| alpha_lapsed | L_t = C_t - S_t, restricted to closed rows; never available | alpha |

**Inner layer**

| Field | Type | Note |
|---|---|---|
| repeated_look_count | immutable | an integer, or "unbounded" |
| repeated_look_spending_function | immutable | f_i, its parameters, and the definition of t = 1 |
| information_fraction_definition | immutable | how t is computed; must not depend on the statistic |
| null_joint_distribution | immutable | the joint null law and its establishment status under 5.5; "unknown" forbids more than one look |
| looks_taken | append-only | one row per look: look_index, information_fraction, test_statistic, rejection_boundary, crossed |
| rejection_boundary | append-only | b_{i,j}, with the law and correlation used |
| p_value | append-only, once | the hypothesis-level p-value |
| p_value_object | enum, immutable at write | sequential or single_look; any other value is rejected by the schema |

**Audit**

| Field | Type | Note |
|---|---|---|
| analysis_code_hash | immutable | hash of the code that computed the statistic |
| ledger_hash | append-only | hash of the previous row's hash and this row |

**What "immutable" must mean.** Immutable fields are written once and never updated. Append-only fields are facts that happen once and cannot be revised; a correction is a new row referencing the old one. Every budget field is derived from the immutable and append-only fields and is never stored as an independent entry, so the quantities cannot drift apart or disagree with gamma. The load-bearing rule is that **a changed specification is a new row, not a new version of an old row**.

## 6.6 Worked examples

Every figure below was computed in the audit script from alpha = 0.05 and gamma_s = 2^-s. No p-value is real, no number comes from historical data, and no reserved-window arithmetic is performed. The point of each example is which actions the budget permits and which it forbids.

### Example 1. Three allocations, then three single-look tests with one rejection

| Quantity | Symbol | Value | Register field |
|---|---|---|---|
| Cumulative allocation weight | W_3 | 0.875 | cumulative_allocation_weight |
| Remaining allocation weight | R_3 | 0.125 | remaining_allocation_weight |
| Cumulative alpha allocated | C_3 | 0.04375 | cumulative_alpha_allocated |
| Remaining actual alpha budget | B_3 | 0.00625 | remaining_alpha_budget |
| Accessed charge | A_3 | 0.04375 | cumulative_alpha_accessed |
| Tested charge | T_3 | 0.04375 | cumulative_alpha_tested |
| Boundary spend | S_3 | 0.025 | cumulative_alpha_consumed_at_boundaries |
| Lapsed | L_3 | 0.01875 | alpha_lapsed |

Levels: alpha_1 = 0.025, alpha_2 = 0.0125, alpha_3 = 0.00625.

H_1 rejects at a single look with f_1(1) = 1, so its boundary consumption is 0.025; H_2 and H_3 do not reject and consume nothing. B_3 is 0.00625 both before and after the outcomes, because B_t is a function of allocations alone. An accounting that read L_3 = 0.01875 as spare would report 0.025 available and would be wrong by a factor of four.

**Permitted.** Test H_1, H_2, H_3 at their own levels, in that order, each on data not used to generate it.
**Permitted with a prior declaration.** Recycling under the paper's online fallback: alpha_2 = gamma_2 alpha + w_{1,2} alpha_1, with w_{1,2} declared before H_1 was tested.
**Prohibited.** Raising alpha_2 because H_1 rejected. The 0.025 was charged to H_1 and cannot be charged twice.
**Prohibited.** Reading L_3 as available. It has lapsed.

### Example 2. One hypothesis, three predeclared looks

H_1 with alpha_1 = 0.025, a one-sided Z test with independent increments, f(t) = t, looks at t = 0.4, 0.7, 1.0. Cumulative nominal level is 0.025 t.

| j | t_j | Increment | Cumulative | Boundary |
|---|---|---|---|---|
| 1 | 0.4 | 0.010 | 0.010 | b_1 = z_{0.99} = 2.3263, the marginal quantile, exact at the first look |
| 2 | 0.7 | 0.0075 | 0.0175 | b_2 solves P(Z_1 < b_1, Z_2 >= b_2) = 0.0075 under the joint null; numerical, no closed form |
| 3 | 1.0 | 0.0075 | 0.025 | b_3 likewise, from the joint law of the three statistics |

Take an observed nominal p_1 = 0.008 at look 1.

- It crosses, because 0.008 <= 0.025 * 0.4 = 0.010.
- p_1^seq = 0.008 / 0.4 = 0.020, which is <= 0.025, so H_1 rejects at alpha_1.
- Consumed at the boundary: 0.010. Lapsed: 0.015. Charged: 0.025.

**Where reporting the nominal p-value does damage.** Both 0.008 and 0.020 are below 0.025, so the decision at alpha_1 is the same and an example built on a decision reversal would be false. The damage is in the number. The programme's fixed-family Bonferroni bar for six cells is 0.05/6 = 0.008333, corresponding to z = 2.394. Reporting 0.008 says the hypothesis clears that bar. Its sequential p-value is 0.020, which does not. The same data therefore support opposite statements about a bar the programme actually uses.

A p-value of 0.012 at this look would not have crossed at all, because 0.012 > 0.010. The predecessor document's illustration used 0.012 and was arithmetically impossible; the attached document found this and replaced it with 0.008, and the audit confirms both the impossibility and the replacement.

**Permitted.** Stop at the crossing look, record p_1^seq = 0.020, enter it against 0.025.
**Permitted.** Take only the looks that occur. The number of looks need not be fixed, because the spending function is.
**Prohibited.** Adding a fourth look because the statistic is close at look 3.
**Prohibited.** Recording 0.008 as the hypothesis's p-value. p_value_object makes it impossible to do so silently.
**Prohibited.** Treating the 0.015 not consumed as available for H_2.

### Example 3. Withdrawal in three categories

Ledger state: H_1 to H_4 allocated, so W = 0.9375, C = 0.046875, B = 0.003125. H_5 is allocated slot 5: gamma_5 = 0.03125, alpha_5 = 0.0015625, so W = 0.96875, C = 0.0484375, B = 0.0015625. It is then withdrawn.

| Case | Category | Release | W after | C after | B after |
|---|---|---|---|---|---|
| withdrawn before preregistration, reason in Lambda, release_rule = "R*" | W1 | yes | 0.9375 | 0.046875 | 0.003125 |
| withdrawn after preregistration, before any data access, reason in Lambda, release_rule = "R*" | W2 | yes | 0.9375 | 0.046875 | 0.003125 |
| as W1 but release_rule = "none", or the reason is not in Lambda | W1 | no | 0.96875 | 0.0484375 | 0.0015625 |
| withdrawn after the first look | W3 | never | 0.96875 | 0.0484375 | 0.0015625 |

The predecessor document reported "remaining budget after" as 0.0625 and 0.03125 in this table. Those are remaining weights, labelled as budgets. The correct alpha figures are 0.003125 and 0.0015625, and the weights are 0.0625 and 0.03125; both are shown above in their own columns.

**Why W2 is release-eligible and W3 is not.** The material fact is whether evaluation data have been seen, not whether a specification was frozen. A hypothesis withdrawn between preregistration and first data access has produced no result and carries no information about its own window. Once a look has been taken, the hypothesis has produced information about itself, and a withdrawal at that point is a decision made in the light of it.

**Prohibited.** Withdrawing after a disappointing first look and re-registering the same hypothesis with a fresh slot. The withdrawal category and the parent chain expose it, and the schema's duplicate-hash test blocks the silent version.

### Example 4. A new hypothesis after a result, and a changed specification

H_1 rejects. H_4 is conceived from that result and takes slot 4: gamma_4 = 0.0625, alpha_4 = 0.003125. Ledger: W = 0.9375, C = 0.046875, B = 0.003125.

**Permitted.** Register H_4 with parent_hypothesis_id = H_1, development_window = the data H_1 used, evaluation_window = data nothing has read, and test it at 0.003125.
**Prohibited.** Testing H_4 on H_1's window. H_1's result is in A_4 and the data are not fresh.
**Prohibited.** Testing H_4 at a higher level because H_1 rejected. The level is a function of the slot, not of belief.

Now H_2 is tested at 0.0125 and does not reject, and its specification is then changed. Ledger: H_1 to H_5 allocated, W = 0.96875, C = 0.0484375, B = 0.0015625. The successor H_2b is a new row at slot 6: gamma_6 = 0.015625, alpha_6 = 0.00078125. After allocation: W = 0.984375, C = 0.04921875, B = 0.00078125.

The price is visible: the original had 0.0125 and the successor has 0.00078125, which is one sixteenth of it. The predecessor document wrote the successor's figures without stating which allocation it was, so a reader could not check them. It is slot 6, and both figures follow from 2^-6 and alpha = 0.05.

**Prohibited.** Re-testing H_2b on the window H_2 used. It has been read, and the changed specification was chosen with its result in view.
**Prohibited.** Reusing H_2's charge. The 0.0125 is gone whether or not it produced a rejection.
**Prohibited.** Calling H_2b "H_2, corrected". The lineage is the record; the identity is the row.

### Example 5. Release, re-charge, and the lifetime total

Take case 1 of Example 3: H_5 withdrawn as W1 with a reason in Lambda, released, so W = 0.9375, C = 0.046875, B = 0.003125 and slot 5 is free. A later hypothesis H_9 takes slot 5: gamma_5 = 0.03125, alpha = 0.0015625. After: W = 0.96875, C = 0.0484375, B = 0.0015625.

I1 holds: slot 5 was charged to H_5 and to H_9, but not at the same time, because H_5's charge was reversed. I2 holds: the live sum is 0.96875.

**The lifetime total, corrected.** The attached document states that the lifetime total allocated across slots 1 to 5 is 0.96875. It is not. Slot 5 was charged twice at 0.03125, and slots 1 to 4 were charged once for 0.9375, so the lifetime total is 0.9375 + 0.03125 + 0.03125 = 1.0 exactly. The conclusion the document draws from its figure, that nothing exceeds 1, happens to be true here; the figure is not, and the reason it gives does not generalise.

**The general counterexample, which is the one that matters.** Release slot 1 and recharge it, then test both holders of the later slots:

- H_1 slot 1 (0.5), withdrawn pre-data, released;
- H_2 slot 1 (0.5), tested;
- H_3 slot 2 (0.25), tested.

Lifetime total = 0.5 + 0.5 + 0.25 = 1.25, which exceeds 1. Tested total = 0.5 + 0.25 = 0.75, which does not. The guarantee is intact because the union bound runs over tested hypotheses, and the condition it needs is the sum over tested hypotheses, not the sum over all allocations. That is Theorem 2(ii) and it is the correction of section 4.6.

**What release buys, and what it cannot.** It stops a withdrawn hypothesis from wasting a slot, so the slot can go to a hypothesis that will be tested. It cannot recover budget from a hypothesis whose data have been accessed, and it cannot let a slot be tested twice. `release_rule = "none"` removes even that latitude and leaves the specification otherwise unchanged.

## 6.7 Assumptions and failure conditions

**Assumptions.** Two are mathematically necessary and the rest are governance policy.

| # | Assumption | Status | What it excludes |
|---|---|---|---|
| A1 | Predictable allocation: gamma_i is A_i-measurable, gamma_i >= 0, and the sum over tested hypotheses of gamma_i is at most 1 | necessary | choosing or revising a level after seeing the hypothesis's data or result |
| A2 | Conditional validity: P(p_i <= x | H_i true, A_i) <= x for every x | necessary | a p-value computed on data that chose the hypothesis, or under a null law that ignores the dependence on the past |
| A3 | The reported object is the hypothesis-level sequential p-value | necessary | reporting a look-level p-value, which breaks A2 at the stopping time |
| A4 | The joint null law used for a multi-look boundary is the true conditional law | necessary for multi-look designs | a boundary computed under an assumed law that the design violates |
| A5 | The evaluation window is disjoint from the development window | policy | selecting the hypothesis on its own evaluation data |
| A6 | The evaluation window has not been read by anyone, in any form | policy | the same, through the programme rather than through the analyst |
| A7 | The number of instruments examined is recorded | policy | an unpriced screen |

Nothing else is assumed. In particular the theorem assumes no independence between hypotheses, no known number of hypotheses, no known proportion of non-nulls, no bound on the number of looks, and no local dependence structure.

**Failure conditions.** Each of the following makes the guarantee false or unestablished, and each is detectable in the register except where noted.

| # | Failure | Effect | Detection |
|---|---|---|---|
| F1 | A look is added because the statistic is close | the information fraction is not in A_i, so A2 fails | the look schedule is compared with the declared one; a look not in the schedule is visible |
| F2 | The level is revised after a look | A1 fails | alpha_i is immutable after allocation |
| F3 | A look-level p-value is reported as the hypothesis's | A2 fails at the stopping time, and the error is bounded by the number of looks, not by alpha | p_value_object |
| F4 | A multi-look boundary is computed under the canonical law while the data overlap | the test is not at its nominal level | null_joint_distribution and its establishment record |
| F5 | A screen is priced at 1 when 20 instruments were examined | the minimum is anti-conservative by roughly the size of the search | instrument_screen_size, which is a declaration and cannot be checked against the search itself |
| F6 | The hypothesis was generated on its own evaluation window | A2 fails, and no adjustment repairs it after the fact | development_window and evaluation_window, plus prior_data_exposure |
| F7 | A withdrawn hypothesis is re-registered under a new name to obtain a fresh slot | the same hypothesis is charged twice | the parent chain and the duplicate specification_hash test |
| F8 | The null model used for the boundary is not the true conditional law | the boundary is not a level-alpha_i test; the guarantee is approximate at best | not detectable from the register, which is why A5 and A6 are policy |

F8 is the one the register cannot catch, and it is the reason the policy assumptions exist. A specification that claimed to enforce conditional validity from the record would be claiming something no record can establish.

## 6.8 The guarantee and its proof

### 6.8.1 The source, checked rather than cited

The procedure is Alpha-Spending. The audit read the source rather than accepting the citation:

- Tian, J. and Ramdas, A., "Online control of the familywise error rate", arXiv:1910.04900 (v2, dated 3 October 2020 in the paper's own header); published in Statistical Methods in Medical Research 30(4):976-993, 2021, doi 10.1177/0962280220983381.
- Equation (2) of that paper is exactly alpha_i := alpha * gamma_i for an infinite nonnegative sequence (gamma_i) summing to one, which is the allocation rule used here. Verified in the text.
- Equation (6) is the chain PFER := E[V] = E[sum over true nulls of 1{P_i <= alpha_i}] <= (A) sum over true nulls of alpha_i <= (B) sum over all i of alpha_i = alpha, with FWER <= PFER by Markov's inequality. Verified in the text, including the (A) and (B) labels.
- The paper presents FWER control for Alpha-Spending as that chain, not as a numbered theorem. The attached document says the same, and it is right.
- Proposition 2 of the paper states that Online Fallback controls FWER for arbitrarily dependent p-values and is at least as powerful as Alpha-Spending. Verified in the text.
- The paper defines "predictable" as measurable with respect to the preceding filtration. Verified in the text.

No paper titled "A general class of online, anytime-valid hypothesis testing procedures" exists; the attached document says the title was an error in an earlier brief, and the audit found nothing to contradict that.

### 6.8.2 Theorem 1 (composition)

Let alpha be in (0,1) and let hypotheses be indexed in testing order. Let A_i = F_{i-1} be the filtration of section 3.1, and let R_i be the rejection indicator, with p_i the reported hypothesis-level p-value.

Assume:

- **C1a (predictability).** gamma_i >= 0 is A_i-measurable and alpha_i = alpha * gamma_i.
- **C1b (weight condition on tested hypotheses).** The sum of gamma_i over the hypotheses that are ever tested is at most 1, almost surely.
- **C2 (conditional validity).** For every x in [0,1] and every hypothesis i with H_i true, P(p_i <= x | H_i true, A_i) <= x almost surely.

Then FWER := P(there exists i with H_i true and R_i = 1) <= alpha.

**Proof.**

  P(there exists i with H_i true and R_i = 1)
  <= sum over i with H_i true of P(R_i = 1)                     union bound over an at most countable index set
  = sum over i with H_i true of E[P(R_i = 1 | A_i)]             tower property
  <= sum over i with H_i true of E[alpha_i]                     C2 at the realised level alpha_i, which is A_i-measurable by C1a
  = alpha * sum over i with H_i true of E[gamma_i]              C1a
  <= alpha * E[sum over tested i of gamma_i] <= alpha.          C1b

The third line is the only substantive step, and it is C2. The last line uses C1b, which under rule R\* is Theorem 2(ii).

**Relation to the paper.** This is equation (6) with one substitution: the paper bounds E[1{P_i <= alpha_i}] by E[alpha_i], which is correct when alpha_i is deterministic and needs the conditional form when alpha_i is random and predictable. The theorem is therefore a conditional restatement of the paper's chain, not a new result, and it should be checked as a four-line argument rather than accepted on the strength of this document.

### 6.8.3 What the guarantee is not

- It is not a statement about any individual hypothesis. It bounds the probability of one or more false rejections across the whole programme.
- It is not tight. The bound is slack by the expected number of false rejections, and by the amount by which the null p-values are conservative. That slack is the power cost, and it is not quantified here.
- It is not empirical. No window exists on disk that has not been read, so the guarantee cannot be demonstrated on this programme's data today.
- It is not a repair. It says nothing about whether any existing cell is valid, and nothing about any historical multiplicity claim.

---

# 7. Independent verdict

## 7.1 Component classification

| Component | Classification | Basis |
|---|---|---|
| Six budget quantities and their identities (section 1) | **Mathematically established** | each is a definition; the identities were recomputed and hold exactly at every t |
| Arithmetic of the allocation table (section 1.3) | **Mathematically established** | recomputed from alpha = 0.05 and 2^-s in a script; agrees with the attached document |
| Composition theorem (section 6.8.2) | **Mathematically established** | proof checked line by line; it is the paper's equation (6) chain with a conditional substitution; standard union bound |
| Conditional validity condition C2 (section 3.2) | **Mathematically established** as the condition the composition consumes | the proof uses exactly this line and nothing more; sufficiency is proved, and minimality in general is not claimed |
| Satisfaction of C2 in any real design | **Unresolved** | not verifiable from the register; requires a correct conditional null law per design, which is an assumption about the world |
| p-value and selection rules (section 2) | **Mathematically established** | each rule checked against the definition of a p-value; the maximum, the minimum and the two adjustments were also checked numerically |
| Lifecycle, states and transitions (sections 4.1 to 4.4) | **Operationally specified, not implemented** | the states and rules are complete; no code exists |
| Release rule R\* and Theorem 2 (section 4.5) | **Mathematically established** after the correction of C1 into C1a and C1b | proof checked; the attached document's version of the proof was not valid as written |
| Register schema (section 6.5) | **Operationally specified, not implemented** | field list complete; no implementation, and some constraints (derived fields cannot drift) are only enforceable in code |
| Repeated-look conditions (section 5) | **Mathematically established** as a criterion; **unresolved** per design | the criterion is exact; whether any given design meets it must be established case by case |
| Choice of the slot sequence gamma | **Unresolved** | deliberately not made here; it is a power decision that must be fixed before any p-value is seen |
| Release setting (`"R*"` or `"none"`) | **Unresolved** | a governance choice, not a mathematical one |
| Power cost of the procedure | **Unresolved** | not quantified, and cannot be quantified without either assumptions about signal density or historical data |
| Historical verdicts, counts, the nineteen blockers | **Unresolved and untouched** | outside this audit's scope; nothing closed, nothing changed |
| Any claim that existing candidates are validated | **Invalid** | the procedure cannot validate a hypothesis generated on the data it would test |

No component was found **invalid** except that last claim, which no version of the document makes and which is restated here so that it cannot be read into the verdict.

## 7.2 The five answers

**1. Is the procedure mathematically valid under the stated assumptions?**

Yes. FWER <= alpha follows from C1a, C1b and C2 by the proof in section 6.8.2, and the argument is a four-line union bound with no dependence assumption between hypotheses. The qualification is substantive rather than formal: C2 is an assumption about the world, not a property the record can establish, and the validity of any particular application rests on it being true for that application's inner test.

**2. Is the specification complete enough to implement without interpretation?**

Yes for the statistical rules, the lifecycle and the schema. Every quantity has one definition, every state has one entry condition and one set of exits, and every rule that constrains an action is stated with the field that records it. Three choices must be made before an implementation can run, and they are decisions rather than ambiguities: the slot sequence gamma, the release setting, and the inner design permitted for each class of hypothesis (single look, anytime-valid, or a calibrated group-sequential boundary). One residual interpretive gap remains and is stated rather than hidden: "the joint null law is established" is a standard that section 5.5 defines by what must be recorded, not by a test that can be automated.

**3. Is it ready for formal adoption?**

Not on this document alone, and not yet. It is ready to be adopted as the governing specification once the three decisions above are recorded, because after the two corrections in section 8 there is no internal inconsistency left to resolve. It is not ready for operational use, because nothing is implemented and the schema's constraints are declarations until they are enforced in code. The distinction matters: adopting the specification is a documentary act, and it would not make any existing result valid.

**4. Does adopting it repair any historical result or multiplicity claim?**

No, and it cannot. The procedure applies to hypotheses that do not yet exist and requires evaluation data that nothing has read. It has no retroactive effect: a screen already run on a window that has since been read cannot be turned into a development split after the fact, and a p-value computed at a look that made the analyst stop cannot be repaired by recording a different object now. Nothing in this document validates an existing cell, changes a historical verdict or count, or closes any of the nineteen blockers.

**5. Does it authorize any new research execution?**

No. Execution status is NOT AUTHORIZED. The reserved 2016-2025 window remains reserved. No backtest, cell, optimization, price-data calculation, historical sweep or trade is authorized by anything here, and the positive verdict in 7.3 is a statement about internal consistency only.

## 7.3 Verdict on the specification

**SPECIFICATION INTERNALLY CONSISTENT - AWAITING USER APPROVAL.**

This verdict applies to the specification as corrected in this document. It does not endorse the attached document's identical verdict: that document carried two defects, A1 and A2 of section 0.2, one of which invalidated a step in its release proof and one of which contradicted its own arithmetic. Both are corrected here, neither changes a level, an allocation or a decision rule, and after the corrections every definition, table, example and proof in this document agrees with every other.

A positive verdict is not authorization to adopt, implement, backtest or trade. It says the document does not contradict itself. It says nothing about whether the procedure should be adopted, nothing about whether any existing cell is valid, and nothing about the nineteen blockers, none of which is closed.

## 7.4 What still prevents adoption

Three things, in order of weight, and none of them is a drafting defect:

1. **The three unresolved decisions.** The slot sequence gamma, the release setting, and the inner design per hypothesis class. Each must be recorded before the first registration, and each is a choice with consequences the specification does not make for the owner.
2. **No implementation.** The schema is a specification. Its central protections, that a changed specification is a new row and that derived budget fields cannot drift, are enforceable only in code.
3. **C2 is unverifiable from the record.** The guarantee is conditional on a null law being correct, and no register can establish that. Fresh, untouched evaluation data are the operational substitute, and there is currently no unread window on disk, so the procedure cannot be demonstrated on this programme's data today.

---

# 8. What was adopted, what was changed, what was added

## 8.1 Adopted unchanged, after independent verification

| Item in the attached document | Verified how | Result |
|---|---|---|
| The four budget quantities Q1 to Q4 and their identities | recomputed from alpha and 2^-s | correct |
| The trace of 0.95625 to 1 - 0.04375 | arithmetic | correct |
| The reversal of the maximum and minimum statements | derived from the definition of a p-value | correct |
| The five selection operations and their adjustments | derived and checked numerically at K = 2 | correct |
| Conditional super-uniformity as the requirement, with independence sufficient and not necessary | derived from the proof | correct |
| The table of conditional null models that accommodate dependence | reviewed against each construction | correct |
| The marginal-validity counterexample (0.0975 conditional, 0.05 marginal) | recomputed and checked that both conditional laws are proper distribution functions | correct |
| The lifecycle stages, the withdrawal categories W1 to W3, and the closed reason list Lambda | reviewed | correct |
| Rule R\*, invariants I1 and I2 | reviewed; the invariants hold | correct |
| The register schema, including the derived-field rule | reviewed field by field | correct |
| The correction of the impossible crossing example (0.012 replaced by 0.008) | recomputed: 0.012 > 0.010 does not cross, 0.008 does | correct |
| The six-cell Bonferroni bar of 0.008333 and z = 2.394 | recomputed | correct |
| The repeated-look case table and the establishment criterion | reviewed | correct |
| The paper citation and its equation numbers | checked against the paper's text | correct |

## 8.2 Changed

| # | Where | What the attached document said | What this document says | Why |
|---|---|---|---|---|
| B1 | C1, and the proof of Theorem 2 | sum over all allocations of gamma_i <= 1 | C1a (predictability) and C1b (sum over tested hypotheses <= 1), with C1b proved from R\* and I1 | the attached condition is false under its own release rule; section 4.6 gives a counterexample with lifetime total 1.25 |
| B2 | Theorem 2, proof steps (ii) and (iii) | C1 holds for every allocation, therefore Theorem 1 applies | a hypothesis that has accessed data can never be released, so tested hypotheses hold distinct slots permanently | the guarantee needs the tested set, not the allocation set |
| B3 | Section 10.6, the lifetime total | 0.96875 across slots 1 to 5 | 1.0, being 0.9375 + 0.03125 + 0.03125 | the same example charges slot 5 twice |
| B4 | Lifecycle | seven stages, with rejection, non-rejection and withdrawal listed as terminal values | nine states as the brief names them, plus void as a tenth, in one transition table | the brief asks for a state-transition table covering all nine; the earlier form buried three of them in a decision column |
| B5 | Budget quantities | four, with the accessed charge appearing only inside the release proof | six as the brief lists them, plus the tested charge T_t, with the nesting T <= A <= C <= alpha | the guarantee uses the tested charge; the accessed charge is the bound release cannot reduce |
| B6 | Verdict | a verdict on the whole document | a verdict on this document, explicitly not endorsing the attached document's identical verdict | the attached verdict was not supported on two points |

## 8.3 Added

| # | Addition | Why it is needed |
|---|---|---|
| B7 | The nesting T_t <= A_t <= C_t <= alpha, and the statement of which quantity the guarantee uses (section 1.4) | the brief asks precisely this, and the attached document never states it as a chain |
| B8 | A third honest route for selection: the selection-aware null (section 2.3) | the attached document offers two routes; the third is the only one that supports an instrument-level claim from a screen at the cost of one slot, and omitting it overstates the cost of a screen |
| B9 | The list of what must be recorded for a boundary to count as established (section 5.5) | the criterion is stated in the attached document; the record that makes it checkable is not |
| B10 | A failure-condition table F1 to F8 with detection status (section 6.7) | the brief asks for failure conditions, and F8 is the one the register cannot detect, which is worth stating once |
| B11 | The verification log (section 9) | the audit has to show its work, not assert agreement |
| B12 | The counterexample of section 4.6 | a false condition in a proof needs a counterexample, not a correction in silence |

## 8.4 Nothing else changed

No level, no allocation, no threshold, no decision rule and no historical figure was altered. The two defects corrected in 8.2 are defects of statement; the numbers they touch are 1.0 instead of 0.96875 in one illustrative lifetime total, and the weight condition in one proof step. No historical verdict, count or blocker classification was read, changed or closed.

---

# 9. Verification log

Every figure below was produced by the audit script from alpha = 0.05 and gamma_s = 2^-s, independently of the attached document's arithmetic.

| Claim | Computation | Result |
|---|---|---|
| gamma_1 to gamma_7 | 2^-1 to 2^-7 | 0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625, 0.0078125 |
| W after 3, 4, 5, 6 allocations | cumulative sums | 0.875, 0.9375, 0.96875, 0.984375 |
| R after 3, 4, 5, 6 | 1 - W | 0.125, 0.0625, 0.03125, 0.015625 |
| C after 3, 4, 5, 6 | 0.05 * W | 0.04375, 0.046875, 0.0484375, 0.04921875 |
| B after 3, 4, 5, 6 | 0.05 - C | 0.00625, 0.003125, 0.0015625, 0.00078125 |
| alpha_1 to alpha_6 | 0.05 * gamma_s | 0.025, 0.0125, 0.00625, 0.003125, 0.0015625, 0.00078125 |
| 1 - 0.04375 | arithmetic | 0.95625, the wrong quantity |
| L_3 in Example 1 | 0.04375 - 0.025 | 0.01875 |
| 0.025 / 0.00625 | arithmetic | 4, the factor by which reading L as spare overstates the budget |
| P(min <= 0.05), K = 2, independent | 1 - 0.95^2 | 0.0975 |
| P(2 min <= 0.05) | 1 - 0.975^2 | 0.049375 |
| P(max <= 0.05), K = 2 | 0.05^2 | 0.0025 |
| Conditional rejection at x = 0.05, state + | 2x - x^2 | 0.0975 |
| Conditional rejection at x = 0.05, state - | x^2 | 0.0025 |
| Marginal rejection at x = 0.05 | average of the two | 0.05, exactly, for every x |
| Monotonicity of both conditional laws | derivative non-negative on [0,1] | holds, so both are proper distribution functions |
| z_{0.99} | inverse normal | 2.3263 |
| z_{1 - 0.05/6} | inverse normal | 2.394 |
| 0.05 / 6 | arithmetic | 0.0083333 |
| Crossing at look 1 | 0.025 * 0.4 | 0.010, so 0.008 crosses and 0.012 does not |
| p^seq at look 1 | 0.008 / 0.4 | 0.020 |
| Lapsed in Example 2 | 0.025 - 0.010 | 0.015 |
| Nominal inflation at K = 3 looks | 3 * 0.05 | 0.15 |
| Lifetime total, Example 5 | 0.9375 + 0.03125 + 0.03125 | 1.0 |
| Lifetime total, counterexample 4.6 | 0.5 + 0.5 + 0.25 | 1.25, with tested total 0.75 |
| Release arithmetic, Examples 3 and 5 | reversal restores the pre-allocation C | 0.046875 |

No other computation was performed. No price series, ledger row or reserved-window datum was read, counted or computed on.

---

## Restrictions, restated

**No backtests. No new cells or experiments. No optimization. No price-data calculations. No inspection or reuse of the reserved 2016-2025 window. No trading. No changes to historical verdicts. No changes to the historical trial ledger. No automatic adoption or execution. No blocker closed without evidence or explicit authorization.**

**No execution and no historical-data inspection occurred in producing this document.** Every figure in it is derived from the symbolic parameters stated with it, and section 9 records each derivation. The only external source consulted was the published paper cited in section 6.8.1, which is public methodology and contains no programme data.

The 2016-2025 window remains RESERVED. No execution is authorized.

**SPECIFICATION INTERNALLY CONSISTENT - AWAITING USER APPROVAL.** This verdict is not authorization to adopt, implement, backtest or trade.
