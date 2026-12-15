# Independent mathematical audit: online Alpha-Spending and repeated-look control

Audit of the brief received 10 Dec 2026 at Telegram 88073233 and 88073234. Statistical methodology and register design only.

**No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.**

**VERDICT: PROCEDURE VALID ONLY AFTER SPECIFIED MODIFICATIONS.**

## What this audit read

| Source | What it is | How it was used |
|---|---|---|
| arXiv:1910.04900v2, dated 9 March 2020 | Tian, J. and Ramdas, A., "Online control of the familywise error rate", 36 pages, full text retrieved and read | The primary source. Every theorem, equation and proposition number below is quoted from this file |
| PubMed 33413033 and the publisher record for doi 10.1177/0962280220983381 | Journal of record: *Statistical Methods in Medical Research* 30(4):976-993, April 2021, Epub 7 Jan 2021 | Used to bind the arXiv preprint to the cited journal article |
| Lan, K.K.G. and DeMets, D.L. (1983), *Biometrika* 70(3):659-663, doi 10.1093/biomet/70.3.659 | The group-sequential spending function paper | Abstract and Section 2 read for the exact property being relied on |
| `/downloads/09_governance_audit_10dec-806435dc.md` | The governance audit under challenge | Audited against the primary source. Its section and subsection numbers are cited as "09 §x" |

Nothing in this audit was computed on price data, and no ledger row was re-counted. The prohibition on further historical sweeps was observed: where a figure from document 09 is repeated below it is repeated as document 09's figure, not re-derived.

## Findings in brief

1. The procedure document 09 adopts is real, is correctly stated in its core equation, and does carry the guarantee claimed for it. It is not a theorem in the paper and it is not the paper's own contribution: it is equation (2), attributed by the paper to Foster and Stine (2008) as "Alpha-Spending", and its FWER control is a corollary of the per-family error rate bound in equation (6).
2. Document 09 misstates the paper on three points, and the brief misstates the paper's title. The corrections are in §1.7.
3. The composition question the brief puts at the centre has a definite answer: the two layers do compose, the sum of rejection probabilities over true nulls is bounded by alpha, and the proof needs no new theorem. It holds only under one condition that document 09 never states, and it fails under the implementation document 09's own bullet list describes. The object the online layer may consume is the hypothesis-level sequential p-value; the nominal look-level p-value is the object that breaks the bound. §2.
4. Document 09's "report the maximum statistic across looks, not the best one" is not that object, and its "declare the number of looks k before the first look" is not the requirement Lan-DeMets imposes. Both are corrected in §2.6.
5. Adaptive generation is permitted by the procedure only in a narrow sense: the *sequence* may depend on the past, the *p-value* may not. Four of the brief's five cases fail conditional super-uniformity outright and cannot be documented into validity. §3.
6. Of the nineteen blockers, none closes. Four are statistical, three are documentary, nine require his decision and three require genuinely new data. Seventeen of the nineteen would survive the adoption of Alpha-Spending unchanged, so a positive verdict on the procedure clears nothing except the question of whether to adopt it. §6.

---

# 1. Verification against the original paper

## 1.1 Identity of the source, and one correction to the brief

The brief and the delegation call the paper "A general class of online, anytime-valid hypothesis testing procedures". That is not the title of the paper at the DOI or the arXiv identifier given. Both resolve to:

> Tian, J. and Ramdas, A., **"Online control of the familywise error rate"**, arXiv:1910.04900v2 (9 March 2020); *Statistical Methods in Medical Research* 30(4):976-993, April 2021, doi 10.1177/0962280220983381, Epub 7 January 2021.

No paper with the brief's title was found in a search of the literature. The phrase "anytime-valid" belongs to a different body of work (sequential tests, e-values, confidence sequences); the paper under audit does not use the term. Its guarantee is over the whole infinite sequence, which is the same property under another name, but quoting a title that does not exist would have made the verification unverifiable. Document 09 has the title right in §4.1; the error is in the brief.

One further attribution point. Alpha-Spending is not this paper's invention. The paper says of it, in Section 1:

> "in their seminal online FDR paper, Foster and Stine [5] only mention in passing that for online FWER control, one can simply use an online Bonferroni method (that they term Alpha-Spending)."

The paper states the procedure as equation (2) and analyses its power in Section 4.1, but the procedure is Foster and Stine's (2008). Document 09 §4.1 presents Tian and Ramdas as its formal reference, which is defensible for the statement and the analysis, and should carry the origin.

Quotations below are from arXiv v2, with set notation transliterated to plain text and wording otherwise unchanged. The journal typesetting may renumber equations; the equation numbers here are the preprint's, and every one was read in the retrieved file, not recalled.

## 1.2 The exact procedure

Section 2, opening, with equation (2):

> "for FWER level α, given an infinite nonnegative sequence {γ_i} from i=1 to infinity that sums to one, the Alpha-Spending tests individual hypothesis H_i at level
> α_i := α γ_i. (2)"

Three features of that definition matter for the register and are easy to lose:

- **γ is a fixed sequence.** In equation (2) it is a deterministic nonnegative sequence summing to one. Nothing in the definition makes γ depend on the data. Data-dependent allocation is permitted, but only through predictability: the paper defines, in the notation paragraph after equation (7), that "we say α_t, λ_t and τ_t are 'predictable' to mean that they are measurable with respect to some filtration F^{t−1}, meaning that they are mappings from F^{t−1} to (0, 1)."
- **The budget is allocated, not spent by a function of information.** γ_i is a share of the total α assigned to hypothesis i. It is not a Lan-DeMets spending function, which is a function of the information fraction *inside* one hypothesis. The two objects share the word "spending" and share nothing else. §2.1 shows why that matters.
- **The sequence is infinite and its length is unknown.** γ must sum to one over an unbounded index, so a procedure that intends to test indefinitely cannot put all its mass on a finite prefix.

## 1.3 The formal guarantee, and where it actually lives

The paper defines, in equation (1),

> "FDR(T) ≡ E[V(T)/(|R(T)| ∨ 1)], FWER(T) ≡ Pr{V(T) ≥ 1}, power(T) ≡ E[|H_0^c ∩ R(T)| / |H_0^c|]. (1)"

and states immediately after: "Notice that FWER(T) is monotonically nondecreasing in T, therefore controlling FWER(T) at each T ∈ N is equivalent to controlling lim_{T→∞} FWER(T). Therefore we drop the index T."

The guarantee for Alpha-Spending is not a numbered theorem. It is the chain in equation (6):

> "PFER := E[V] = E[Σ_{i∈H_0} 1_{P_i ≤ α_i}] = Σ_{i∈H_0} E[1_{P_i ≤ α_i}] ≤ (A) Σ_{i∈H_0} α_i ≤ (B) Σ_{i∈N} α_i = α. (6)"

with "(One can verify that FWER ≤ PFER by Markov's inequality.)" So the paper proves a bound on the expected number of false rejections, and FWER control is the corollary. This is worth stating precisely, because it has two consequences the audit needs later: the FWER guarantee is real, and it is slack by the expected number of false rejections, which is where part of the power cost comes from.

**A gap in the paper's own presentation, and the reason it matters.** Step (A) writes E[1_{P_i ≤ α_i}] ≤ α_i. Because α_i is F^{i−1}-measurable and P_i need not be independent of F^{i−1}, that step is valid under *conditional* super-uniformity, P(P_i ≤ x | F^{i−1}) ≤ x for all x, and it can fail under marginal super-uniformity alone. The paper does not spell this out for Alpha-Spending. It states a conditional condition only for the discarding algorithms, as Definition 1, equation (8): "A null p-value P is said to be uniformly conservative if for all x, τ ∈ [0,1], Pr{P ≤ xτ | P ≤ τ} ≤ x. (8)" That is a different and stronger condition, needed only for Discard-Spending and ADDIS.

So the honest reading of the paper's premise is: each P_i is a valid p-value for H_i given the past, and α_i is fixed before P_i is seen. The paper is terse about the first and explicit about the second. It never uses the phrase "conditional super-uniformity", and it never mentions hypothesis generation as an assumption at all. §1.7 corrects document 09 on exactly this.

## 1.4 The assumptions the guarantee actually needs

Two, and only two:

| # | Assumption | Where it is in the paper | What it excludes |
|---|---|---|---|
| P1 | The level is predictable: α_i (hence γ_i, when data-dependent) is measurable with respect to the filtration generated by everything observed before hypothesis i is tested | Definition after eq (7); the algorithm definitions in §3.1-§3.3 restate it as condition (1) | Choosing or adjusting α_i after seeing P_i, or after seeing the data that produce it |
| P2 | The p-value is valid conditional on the past: P(P_i ≤ x \| H_i true, F^{i−1}) ≤ x | Used in eq (6), step (A); not stated as a numbered assumption | Hypotheses, specifications, instruments or windows chosen using the data that produce P_i |

Nothing else is assumed. In particular the procedure requires no independence, no local dependence, no uniform conservativeness, no known number of hypotheses, no known fraction of non-nulls, and no minimum or maximum number of looks. Document 09 §4.4 lists four assumptions; the third is the premise that makes P2 hold, and the fourth ("a correct test statistic") is the same condition stated for this programme's specific failure modes. They are not independent requirements, and presenting four where there are two makes the procedure look harder to adopt than it is, and makes the two that matter easier to miss.

## 1.5 Arbitrary dependence

The guarantee holds under arbitrary dependence, and the proof is visible in equation (6): no term involving the joint distribution of the p-values appears anywhere in the chain. Step (A) bounds each marginal contribution, step (B) sums over a superset. The same property is stated as a result for the recycling variant: Proposition 2, "Online Fallback controls FWER for arbitrarily dependent p-values, and is at least as powerful as the corresponding Alpha-Spending procedure."

Dependence is therefore free at the hypothesis level. It is not free elsewhere, and the paper is explicit about the price:

| Procedure | Result | Assumption |
|---|---|---|
| Alpha-Spending, eq (2) | PFER ≤ α, hence FWER ≤ α | none beyond P1, P2 |
| Online Fallback, eq (4)-(5) | Proposition 2, FWER control | arbitrarily dependent p-values |
| Online Sidak, eq (3) | Proposition 1, strong FWER control | independent null p-values |
| Discard-Spending, eq (10)-(11) | Proposition 4, PFER and FWER control | uniformly conservative (eq 8) and independent |
| Adaptive-Spending, eq (16)-(17) | Proposition 5, PFER and FWER control | independent of each other and of the non-nulls |
| ADDIS-Spending, eq (19)-(20) | Theorem 1, PFER and FWER control | uniformly conservative and independent |
| Altered ADDIS-Spending, eq (23) | Theorem 2, PFER and FWER control | uniformly conservative and local dependence (eq 21) |

Document 09 §4.5 is right that the more powerful variants are unavailable to a programme whose tests are cross-sectionally dependent, and right that the base procedure is the one that survives. Its error is in the sentence that follows: "the budget spent is α γ_i whether the test rejects or not, which is why the guarantee holds under arbitrary dependence." The absence of recycling is not the reason. The union bound is the reason, and Online Fallback both recycles and holds under arbitrary dependence. The distinction matters because it decides whether the programme may recycle: it may, under Proposition 2, provided the transfer weights are predictable.

## 1.6 Adaptive generation: what the paper permits

The paper's setting is stated twice, in the abstract and in Section 1:

> "testing an apriori unbounded sequence of hypotheses (p-values) one by one over time without knowing the future, such that with high probability there are no false discoveries in the entire sequence."

> "one in which the nature or number of hypotheses (or p-values) are not known in advance but become known one at a time."

That is a permission about the *sequence*: hypothesis i may be conceived after the results of hypotheses 1 to i−1 are known. The paper does not formalise a condition on how a hypothesis is generated, and it does not discuss the case in which the hypothesis is chosen using the same observations that produce its p-value. It does not need to: P2 excludes that case automatically, because a p-value computed on data used to choose the hypothesis is not super-uniform given the past.

So the correct statement, and the one the register has to enforce, is: **the procedure permits generation from the past; the premise forbids generation from the data being tested.** Predictability of generation is not an assumption of the theorem. It is the operational condition that makes P2 true, and it belongs in the register, not in a citation.

The paper also draws a line that bears directly on §2, in Section 1:

> "It is important to distinguish the aforementioned setup from sequential hypothesis testing, where a single hypothesis is repeatedly tested as new data to test that hypothesis are collected. Our setup zooms out one level, and it is the hypotheses that appear one at a time, each one summarized by a p-value."

Two things follow. The online layer consumes **one p-value per hypothesis** ("each one summarized by a p-value"). And the paper provides no result for the case document 09 proposes, where a hypothesis is tested at several looks and something is passed up to the online layer. Whatever validity that construction has must be proved, not cited. §2 proves it.

## 1.7 Does document 09 match the paper? Eleven claims, checked

| # | Claim | Where | Verdict |
|---|---|---|---|
| 1 | Reference is "section 2, equation (2)" of the paper | 09 §4.1 | **Correct.** Equation (2) is α_i = α γ_i |
| 2 | The level is α times a spending sequence | 09 §4.3, and the brief | **Correct in substance, wrong in vocabulary.** γ is a fixed allocation across hypotheses, not a Lan-DeMets spending function of an information fraction. The shared word is the likely origin of the composition confusion in §2 |
| 3 | FWER in the strong sense, uniformly over time; P(V(T) ≥ 1) ≤ α for every T | 09 §4.2 | **Correct.** Equation (1) and the monotonicity remark. The paper does not use "uniformly over time" or "anytime-valid", but the property is the same |
| 4 | It holds under arbitrary dependence | 09 §4.5 | **Correct.** Equation (6) |
| 5 | The guarantee is the union bound over true nulls | 09 §4.5 | **Correct** |
| 6 | "which is why the guarantee holds under arbitrary dependence", referring to no recycling | 09 §4.3 | **Wrong cause.** The union bound is the reason; Proposition 2 recycles and still holds under arbitrary dependence |
| 7 | "It does not control FDR" | 09 §4.2 | **Wrong as written.** FWER ≤ α implies FDR ≤ α for the same procedure. The true statement is that it is not an FDR procedure and is needlessly conservative for that purpose |
| 8 | "It degenerates to the closed-family Bonferroni at the maximum family size" | 09 §4.11, and the brief | **Partly right, wrongly named, and over-claimed.** See below |
| 9 | The assumptions are conditional super-uniformity and predictable hypothesis generation, "both stated rather than assumed" | brief; 09 §4.7 | **Wrong.** Neither phrase appears in the paper. Predictability is stated for levels (α, λ, τ), validity of p-values is used implicitly in eq (6), and generation is not discussed. The requirements are right; the attribution is not |
| 10 | "Fixed Bonferroni at a declared M_max ... Valid and exact, but only for a closed family" | 09 §4.10 | **Wrong twice.** Bonferroni is valid but conservative, not exact; and what it needs is a predeclared, fully enumerated family, not a closure |
| 11 | The closed family of six has threshold 2.394 | 09 §4.11 | **Arithmetic correct** (z at 0.05/6 = 2.394), **label wrong** for the same reason as 8 |

**On claim 8, precisely.** Take γ_i = 1/M for i ≤ M and γ_i = 0 for i > M. Then α_i = α/M for the first M hypotheses, and equation (6) gives FWER ≤ α. That is Bonferroni at M, exactly, and the equivalence is real. Two things are wrong with how it is described:

- It is not a closure. Bonferroni is a single-step procedure. The closure principle applied with Bonferroni local tests gives Holm, which dominates Bonferroni everywhere. The paper's own closure principle is a different construction, in Appendix H: "Given any online global null test ... Let T_α be a valid online global null test ... The closed online testing method rejects H_i if and only if T_α rejects every (potentially infinite) subsequence that contains H_i." The paper then says in Section 6 that it does not know whether this closure is itself an online method: "Is our proposed principle essentially unimprovable? Also, is the closure of an online method still be an online method? If not always, then what are the cases in which it is? We leave these as open questions for future work." Calling Alpha-Spending a closure, or calling Bonferroni one, is not supported.
- The equivalence requires a hard cap. Setting γ_i = 0 beyond M is a commitment never to test a hypothesis after the Mth. That is a fixed-family procedure, and it is the opposite of what the online construction is for. If the programme ever wants a hypothesis M+1, its budget at that point is zero and the only honest options are to have declared a larger M in advance or to accept that the guarantee covers a family smaller than the set of tests run.

The useful part of claim 8 survives: a uniform γ over a declared family of size M reproduces Bonferroni at M exactly, so one rule with two γ sequences covers both the closed historical family of six (2.394) and the online future. That is a real argument for adopting the procedure, and it is stronger stated correctly than as a closure.

## 1.8 The fallback, and what it costs

The brief asks separately what the plain online Bonferroni construction with a fixed sequence summing to α requires, as the fallback if the stronger procedure's assumptions fail.

The answer is that the fallback *is* Alpha-Spending. Equation (2) with a fixed, deterministic γ is the weakest-assumption FWER construction in the paper: P1 and P2 and nothing else. There is nothing below it to fall back to, and document 09 is therefore recommending the fallback already. What the stronger procedures add is power, at the price of assumptions this programme cannot meet: independence (Online Sidak, Adaptive-Spending, ADDIS-Spending) or local dependence (Theorem 2), plus uniform conservativeness (Discard-Spending, ADDIS-Spending).

Its cost in power, item by item, all from the paper:

- **The budget is divided, not recycled.** Each hypothesis is tested at α γ_i whether or not it rejects. Online Fallback (equation 4) instead passes a rejected hypothesis's level forward: "α_i := γ_i α + Σ_{k=1}^{i-1} w_{k,i} R_k α_k (4)". Figure 3's finding is that this is worth little when non-nulls are spread evenly and noticeable when they cluster early. For a programme that expects its good hypotheses to arrive late, the base procedure loses little.
- **The guarantee is slack.** PFER ≤ α is stronger than FWER ≤ α, so the procedure is conservative by the expected number of false rejections. Part of the nominal 5 percent is never spendable.
- **All the power is in γ, and the paper derives which γ.** Theorem 3, for the Gaussian mean testing problem of Definition 3 with a q-series γ_i ∝ i^{−q}, q > 1 (Definition 2): "(a) E_N[D] is a function increasing with q first and then decreasing with q for N ≥ 2 ... q*(N, µ_A) is monotonically decreasing with N ... lim_{N→∞} q*(N, µ_A) = 1. (b) E[D] is finite for any fixed q, and is a function monotonically decreasing with q." In words: the slower γ decays, the more power, and the paper's advice is to use a log-q-series. The register's choice of γ is therefore the single most consequential power decision in the whole scheme, and it must be fixed before any p-value is seen.
- **The repeated-look layer costs power too, and that cost is inside α_i.** Spending α_i across k looks is strictly less powerful than one look at α_i, and an O'Brien-Fleming-like shape concentrates the loss in the early looks. That is the right trade for a programme that wants to stop early on strong evidence, and it is a real cost the register should record rather than a free adjustment.

---

# 2. Does online Alpha-Spending compose with Lan-DeMets spending?

**Verdict: yes, the composition controls FWER at α, the sum of rejection probabilities over true nulls is bounded by α, and no new theorem is needed. It holds under one condition document 09 never states, and it fails under the implementation document 09 describes. Document 09 conflated two objects that its own bullet list does not distinguish.**

## 2.1 Two layers, two objects, one shared word

There are three distinct quantities in play and document 09 uses one word for two of them.

| Object | Symbol | What it is | Where it lives |
|---|---|---|---|
| Allocation across hypotheses | γ_i, α_i = α γ_i | A share of the total budget assigned to hypothesis i | Online layer, fixed in the filtration before H_i is tested |
| Spending function within a hypothesis | f_i(t), t ∈ [0,1] | The rate at which α_i is spent as information accrues inside H_i | Group-sequential layer, fixed before the first look |
| Boundary | b_{i,j} | The critical value at look j, computed from α_i, f_i and the joint null distribution | Group-sequential layer, recomputed at each look |

Both the paper's γ and Lan-DeMets's f are called "spending". They are not the same kind of object: γ allocates a budget across a sequence of hypotheses and sums to one over an unbounded index; f allocates one hypothesis's budget across looks and is a function of the information fraction, with f(0) = 0 and f(1) = 1. Nothing in either paper says what happens when the two are stacked. The brief is right that this must be proved rather than assumed, and document 09 does not prove it: §4.8 asserts four rules and §4.11 asserts an equivalence, and neither states the condition that makes the stack work.

## 2.2 Formal setup

Let α ∈ (0,1) be the overall budget. Let i = 1, 2, ... index hypotheses in the order they are tested. Let θ_i = 1 if H_i is true, θ_i = 0 otherwise; θ is unknown and fixed.

**Looks.** For hypothesis i, let j = 1, ..., K_i index looks, at information fractions 0 < t_{i,1} < ... < t_{i,K_i} ≤ 1, with standardised statistics Z_{i,j}. K_i may be random but must be determined by information, not by the observed statistic (§2.7).

**Filtration.** Let A_i be the sigma-field of everything observed before hypothesis i's data are used: all data and results of hypotheses 1 to i−1, the full specification of H_i, its instrument, window and statistic, the declared spending function f_i, and the level α_i. Formally A_i = F_{i−1}, the global filtration at the moment H_i is registered. Write G_{i,j} = σ(A_i, Z_{i,1}, ..., Z_{i,j}) for the information after look j.

**Online layer.** γ_i ≥ 0 is A_i-measurable, and Σ_{i≥1} γ_i ≤ 1 almost surely. α_i = α γ_i. This is equation (2) with the predictability that the paper's notation paragraph after equation (7) attaches to levels.

**Within-hypothesis layer.** f_i: [0,1] → [0,1] is nondecreasing, f_i(0) = 0, f_i(1) = 1, fixed in A_i. Cumulative spend by look j is α_i f_i(t_{i,j}); the increment at look j is α_i (f_i(t_{i,j}) − f_i(t_{i,j−1})). The boundary b_{i,j} is defined recursively by

  P(∪_{j'≤j} {Z_{i,j'} ≥ b_{i,j'}} | H_i true, A_i) = α_i f_i(t_{i,j})   for each j = 1..K_i,

which is exactly the Lan-DeMets construction: "the boundary at a decision time is determined by α*(t), and by past and current decision times, but does not depend on the future decision times or the total number of decision times" (Lan and DeMets 1983, abstract), computed successively so that the boundary-crossing probability accumulated by look j equals α*(t_j) (their §2).

**Decision.** Reject H_i at the first look j with Z_{i,j} ≥ b_{i,j}; set R_i = 1. If no look crosses, R_i = 0.

**The hypothesis-level p-value.** Define

  p_i^seq := inf{ α' ∈ (0,1] : max_{j'≤j} Z_{i,j'} ≥ b(α', f_i, t_{i,1..j'}) },

the smallest total level at which a group-sequential test with the same f_i and the same information fractions would have rejected by look j. This is the sequential p-value, and it is the only object from the inner layer that may be passed upward.

## 2.3 The composition theorem

**Theorem (composition).** Assume:

- **C1 (predictable allocation).** α_i = α γ_i with γ_i ∈ A_i, γ_i ≥ 0, and Σ_i γ_i ≤ 1 almost surely.
- **C2 (conditional validity of the inner test).** For every α' ∈ (0,1), P(reject H_i at total level α' | H_i true, A_i) ≤ α'.

Then FWER := P(∃ i : θ_i = 1, R_i = 1) ≤ α.

**Proof.**

  P(∃ i : θ_i = 1, R_i = 1) ≤ Σ_{i: θ_i = 1} P(R_i = 1)            (union bound over an at most countable index set)
  = Σ_{i: θ_i = 1} E[ P(R_i = 1 | A_i) ]                            (law of iterated expectation)
  ≤ Σ_{i: θ_i = 1} E[ α_i ]                                          (C2 applied at α' = α_i, which is A_i-measurable)
  = α Σ_{i: θ_i = 1} E[ γ_i ]                                        (C1)
  ≤ α E[ Σ_{i ≥ 1} γ_i ] ≤ α.                                        (C1)

∎

Four remarks, each of which decides something in the register.

1. **No dependence assumption appears anywhere.** The union bound is over hypotheses, not over time or looks, and it does not require independence between hypotheses, between looks, or between a hypothesis and the rest. Overlapping data across hypotheses is not what breaks this theorem. §3 is about what does.
2. **C2 is the whole content.** It says the inner procedure must be a level-α_i test of H_i conditional on the past. A Lan-DeMets group-sequential test at total level α_i satisfies C2 if and only if (a) f_i is fixed in A_i, (b) the information fractions t_{i,j} are in A_i, meaning the decision to take a look does not depend on the statistic observed at that look, and (c) the joint null distribution of (Z_{i,1}, ..., Z_{i,K_i}) given A_i is the one used to compute the boundaries. Condition (a) is Lan and DeMets's own: "Clearly, choice of α*(t) should be made before the data are monitored" (1983, §3).
3. **The theorem is equation (6) with one substitution.** The paper's step (A) bounds E[1_{P_i ≤ α_i}] by E[α_i]. The composition theorem bounds P(R_i = 1 | A_i) by α_i. It is the same inequality with a different test in the role of "the test of H_i", and it is why the paper's per-family error rate argument carries over unchanged. Nothing in the paper forbids it; nothing in the paper supplies it either, and document 09 should not have implied otherwise.
4. **It holds for any inner procedure, not only group-sequential.** If the inner test is a single look at α_i, C2 is trivial. If it is an anytime-valid test (a test martingale), C2 holds at arbitrary stopping times by construction. Lan-DeMets is a middle case: flexible on the number and timing of looks, but only under conditions (a)-(c).

## 2.4 The crux: what the online layer consumes

The brief puts this at the centre and it is the right place to press. Three candidate objects can be passed from the inner layer to the outer one, and exactly one of them satisfies C2.

**Object A: the nominal p-value at the look that crossed, p_{i,j} = 1 − Φ(Z_{i,j}).** For each fixed j this is a valid p-value. Over the looks it is not: under H_i,

  P(∃ j ≤ K_i : p_{i,j} ≤ α_i) ≤ Σ_{j=1}^{K_i} P(p_{i,j} ≤ α_i) = K_i α_i,

and the inequality is close to equality for a boundary that spends evenly. Substituting this object into the composition proof replaces the bound with

  FWER ≤ Σ_{i: θ_i = 1} E[ K_i α_i ] = α Σ_{i: θ_i = 1} E[ K_i γ_i ],

which exceeds α whenever any true null is looked at more than once with positive allocation. With γ_i = 2^{−i}, α = 0.05 and K_i = 3, the bound becomes 0.15, three times the intended level. This is the failure the brief anticipates, and it is not hypothetical: it is what happens if the analyst reports the p-value from the look that made him stop.

**Object B: the p-value that would have been obtained at the final look, computed at an interim look.** This is the same number as Object A when the statistic has not changed, and when it has changed it is not computable at all: the final-look statistic requires data that have not arrived. Any procedure that reports "the p-value as if this were the end of the test" is reporting Object A with a story attached.

**Object C: the sequential p-value p_i^seq.** This is the object that works. By construction, {p_i^seq ≤ α'} = {the level-α' group-sequential test rejects H_i by the last look executed}, so under H_i and conditional on A_i, P(p_i^seq ≤ α' | A_i) ≤ α' — which is C2, and which is precisely the super-uniformity the paper's step (A) needs. Passing p_i^seq upward, or equivalently passing R_i = 1{p_i^seq ≤ α_i}, satisfies the composition theorem.

**So the answer to the brief's question is: the hypothesis-level sequential p-value, not the look-level p-value.** A group-sequential boundary produces a valid p-value for its own hypothesis and an invalid p-value for each of its looks. Document 09 conflated the two. §4.8 tells the analyst to "report the maximum statistic across looks, not the best one", which is the right instinct and the wrong object: a maximum statistic is not a p-value, and converting it to one requires exactly the joint-distribution calculation that defines the boundary. Reporting max_j Z_{i,j} and comparing it to a standard normal quantile is Object A again, one step removed.

## 2.5 Document 09's §4.8, line by line

| 09 §4.8 item | Verdict |
|---|---|
| 1. "Declare the number of looks k and the spending function before the first look" | **Half right, and the wrong half is the one it insists on.** The spending function must be declared before the data are monitored — Lan and DeMets say so themselves. The number of looks need not be, and requiring it reinstates the restriction the spending function exists to remove: "These methods require that the total number of decision times be specified in advance. In the present paper, we propose a more flexible way to construct discrete sequential boundaries ... does not depend on the future decision times or the total number of decision times" (1983, abstract). Citing Lan-DeMets while imposing the Pocock and O'Brien-Fleming requirement is an internal inconsistency |
| 2. "Spend α_i across the k looks with a group-sequential boundary" | **Right, incomplete.** Missing: f_i fixed in A_i; information fractions in A_i; the joint null distribution assumed by the boundary must be the true one. Without those three clauses this item is an instruction to compute a boundary that may not control anything |
| 3. "Report the maximum statistic across looks, not the best one" | **Wrong object.** The object is p_i^seq. A maximum statistic is not a p-value, and the conversion is the whole point |
| 4. "Enter the second look in the register as a look on the same cell, never as a new cell" | **Right, and the most important line in the section.** A look entered as a new hypothesis receives fresh γ and inflates the error on H_i by exactly the factor in §2.4 |

Document 09 also never states C2. It asserts in §4.8 that the two layers work together and in §4.11 that they are "one procedure", and it gives no inequality, no filtration and no condition. On the brief's explicit instruction — "Do not assume these two layers can simply be combined" — the section does exactly what it was told not to do. That is the document's principal defect, and it is a defect of specification rather than of mathematics: the construction it gestures at is valid, and the version it describes in item 3 is not.

## 2.6 The valid construction, as an implementable specification

S1. Fix α. Fix a γ sequence with γ_i ≥ 0 and Σ γ_i ≤ 1, and record the rule that produces it. If γ is data-dependent, record the function, not only its values: γ_i must be computable from A_i alone.
S2. On registering hypothesis i, write α_i = α γ_i as a number, and record the remaining budget Σ_{j>i} γ_j.
S3. Declare f_i, the spending function, with f_i(0) = 0, f_i(1) = 1, before any data for H_i are used. Record the information fraction that defines t = 1.
S4. At each look j, record t_{i,j}, the information fraction actually observed, and note that t_{i,j} is a function of accrued information, not of Z_{i,j}.
S5. Compute b_{i,j} from α_i, f_i and the joint null distribution of (Z_{i,1}, ..., Z_{i,j}) given A_i. Record the distributional assumption and the correlation structure used.
S6. If a look crosses, stop and record p_i^seq, the smallest total level at which the test would have rejected by that look. Never record the nominal p-value at the crossing look as the hypothesis's p-value.
S7. Enter p_i^seq (or the rejection indicator) in the wealth ledger against α_i. Do not return unspent budget from an unrejected hypothesis unless a recycling rule was declared in advance under Proposition 2 of the paper.

## 2.7 What breaks the composition

Five failure modes, in descending order of likelihood in this programme.

1. **Look times chosen after seeing the statistic.** "I will look again because it is close" makes t_{i,j} depend on Z_{i,j}, so t_{i,j} ∉ A_i and C2 fails. The Lan-DeMets guarantee is stated for looks whose timing does not depend on the observed effect. The register must fix look times in advance by calendar or by information, not by result.
2. **The wrong joint distribution.** The boundary is computed under a canonical joint distribution — independent increments, information fractions proportional to variance. A strategy with overlapping windows, path-dependent exits, or a stop that depends on the path has neither, and a boundary computed under the wrong joint distribution is not a level-α_i test. Where the joint distribution is unknown, the honest options are a single look, or an anytime-valid test, not a group-sequential boundary computed under an assumption known to be false.
3. **Recycling before the final look.** A rejected hypothesis's budget may be transferred under Proposition 2, but only once R_i is known. Transferring on the strength of an interim crossing that later reverses is an error.
4. **A look entered as a new hypothesis.** Covered in §2.5, item 4.
5. **The level changed after a look.** If α_i is revised after the first look, C1 fails and the whole chain fails. α_i is fixed at registration or not at all.

## 2.8 Alternatives, and why they do not rescue the current cycle

If C2 cannot be established, three alternatives exist, in increasing order of cost:

- **One look per hypothesis.** C2 is then trivial and Alpha-Spending applies with no inner layer. The cost is that a hypothesis must be evaluated once, at a declared information level, and the programme loses the ability to stop early.
- **An anytime-valid test inside the hypothesis.** A test martingale yields a p-value that is valid at arbitrary stopping times, so C2 holds by construction with no information-fraction bookkeeping. This is a different literature from the paper under audit, and adopting it would be a second decision, not a footnote to this one.
- **The paper's own closure principle, Appendix H.** It composes a valid online global null test with an arbitrary outer structure and gives FWER control: "The closed online testing method rejects H_i if and only if T_α rejects every (potentially infinite) subsequence that contains H_i." It is not usable here: it requires rejecting every subsequence containing H_i, which for an unbounded sequence is not implementable, and the paper explicitly leaves open whether the closure of an online method is itself online (Section 6).

None of these changes the answer for the current cycle. Every one of them needs a p-value computed on data not used to generate the hypothesis, and no such data exist on disk.

---

# 3. The adaptive-generation problem

## 3.1 The distinction, stated exactly

Let D_i be the data used to compute p_i, and let A_i be the filtration of everything observed before H_i was registered. Hypothesis i is *predictably generated* if the pair (H_i, its specification, its evaluation window) is a function of A_i alone. It is *selected on the evaluation data* if that pair depends on D_i, or on any data that overlap D_i.

C2 requires, for H_i true, P(p_i ≤ x | A_i) ≤ x. Two conditions deliver it:

- **G1: generation is predictable.** The hypothesis and its specification are measurable with respect to A_i.
- **G2: the test data are fresh.** D_i is conditionally independent of A_i given H_i true, in the sense that the null distribution used to compute p_i is the conditional distribution of D_i given A_i.

If G1 fails, p_i is computed on data that chose it, and it is stochastically smaller than uniform: the conditional probability of a small p-value is inflated by the search that produced the hypothesis. If G2 fails, the p-value is computed on data already in A_i, and it is not a p-value at all — it is a summary of the past dressed as evidence about the future.

Neither condition is checkable from the record after the fact. Both are enforceable only by what is written down before the data are touched. That is the whole case for the register in §4.

## 3.2 The brief's five cases

| Case | G1 predictable generation | G2 fresh data | C2 satisfiable | What documentation can do |
|---|---|---|---|---|
| 1. Generated from a previously tested result | Yes, if the generating result is in A_i | Yes, if evaluated on untouched data | **Yes** | Records the parent result, the data cut, and the evidence that the evaluation window is unread |
| 2. Generated from descriptive statistics of the same evaluation window | Yes formally, but the descriptive statistic is in D_i | **No** | **No** | Records the failure. Cannot repair it |
| 3. Specification changed after inspecting evaluation results | No for the original hypothesis | **No** | **No** for that hypothesis on that window | Records both versions as separate rows. The change is a new hypothesis |
| 4. Instrument selected after reviewing its performance on the evaluation window | Yes formally | **No** | **No** | Records the screening set and its multiplicity. Only a fresh window repairs it |
| 5. Generated on a separate development set, tested on untouched data | Yes | **Yes** | **Yes** | Records the split, the declaration time, and the prior-exposure audit |

**Case 1.** A hypothesis conceived because an earlier test failed is legitimately generated from the past: the failure is in A_i. It remains valid provided its own evaluation data are untouched. The trap is the variant where the new hypothesis is the old one with a parameter nudged until it would have passed — that is Case 3 in disguise, because the nudging used the evaluation data. The register distinguishes them by one field: which data the parameter choice was based on.

**Case 2.** This is the case the programme is actually in. A descriptive statistic computed on the evaluation window — a drawdown table, a coverage table, a spread sample, a frequency count — is a function of D_i. A hypothesis generated from it is selected on the data that will judge it. The p-value is not super-uniform conditional on the past, and the failure is not marginal: it is the mechanism by which a research record full of window statistics generates hypotheses that appear to work. Document 09's own classification of the 116 rows contains the categories that correspond to this case (four "exploratory generative reads" and 32 "descriptive records"); the classification is document 09's, and this audit did not re-derive it. What matters here is that a descriptive read is not harmless because nothing was "tested". It is the read that makes the next test invalid.

**Case 3.** Changing a specification after seeing the evaluation results cannot be cured by documentation, by a larger γ, or by a bigger M. The original hypothesis is dead on that window: it has been read. What can be done is to register the changed specification as a **new** hypothesis with a **new** γ, evaluated on data that neither version has touched. The old row stays in the ledger with its budget spent. This is the only path that keeps the guarantee, and it is expensive, which is the point.

**Case 4.** Selecting an instrument after reviewing its performance on the evaluation window is a selection over a set. The maximum of several valid p-values is not a valid p-value; if the programme reviews 20 instruments and keeps the best, the nominal p-value is off by roughly the size of the search. There are exactly two honest routes: predeclare the instrument set and price the whole set (which is a multiplicity correction over the screen, not over the six retained cells), or select on one window and evaluate on another. The register must record the size of the screening set even when the screen is informal, because the informality is what makes it invisible.

**Case 5.** This is the only case that supports a guarantee, and it is available only if all four of the following hold: the development set is disjoint from the evaluation set; no evaluation data informed the generation, including descriptive reads; the evaluation data have not been read by anyone, in any form, before the test; and the split was declared before the development analysis. Note the third condition: "untouched" is a property of the whole record, not of the current analyst. A window that appears in 84 ledger rows is not untouched even if this particular hypothesis never looked at it, because the hypothesis was generated inside a programme that had.

## 3.3 The grey zone the schema does not catch

A hypothesis can be generated entirely from the past and still fail, if the **decision to test it now** is triggered by a glance at the evaluation data. "The window looks promising; let me formalise this" is selection on D_i, and it is the most likely failure mode in a programme run by one person who reads his own results. No field in document 09's §4.9 catches it, because the schema records the hypothesis's provenance and not the trigger for testing it.

Two register fields close it: `test_trigger`, recording what prompted the decision to run the test now, and `trigger_predictable`, a boolean with the evidence. A test whose trigger is "the window looked good" is not admissible under the procedure, whatever its provenance.

## 3.4 What documentation can and cannot do

Documentation makes selection **auditable**; it does not make a selected p-value valid. The distinction matters for how the register is used. A row that records "generated from the descriptive statistics of the evaluation window" is not a defective record. It is a correct record of an inadmissible test, and its value is that the inadmissibility is visible before the budget is spent rather than after the result is known. The register's purpose is to prevent the expenditure, not to certify the arithmetic afterwards.

This is also why the procedure cannot be applied retrospectively to the six retained cells. Their generation is documented, and the documentation says the generation used the window. No γ, no α_i and no correction changes that. The procedure is for hypotheses that do not yet exist.

---

# 4. Register schema

## 4.1 Fields

All of the brief's fields are required. Fields marked **+** are added because the procedure in §2 cannot be enforced without them, and each is annotated with the assumption it serves.

**Identity and lineage**

| Field | Type | Note |
|---|---|---|
| `hypothesis_id` | monotone, immutable | Assigned at registration. Never reused, never renumbered |
| `parent_hypothesis_id` | nullable, immutable | The hypothesis whose result prompted this one (Case 1) or whose specification this one replaces (Case 3) |
| `family_id` | immutable | The declared family the hypothesis belongs to. A family declaration fixes its membership and its maximum size `M_max` |
| `family_size_declared` **+** | integer, immutable | The M in "Bonferroni at M" if this family is ever treated as closed. Without it, the equivalence in §1.7 cannot be audited |
| `instrument` | immutable | The instrument or instrument set |
| `instrument_screen_size` **+** | integer, immutable | How many instruments were reviewed before this one was chosen (Case 4). 1 means no screen |

**Provenance and freshness**

| Field | Type | Note |
|---|---|---|
| `specification_version` | immutable | Increments on any change. A change is a new row, never an edit |
| `specification_text` **+** | immutable | The full rule, not a pointer to a document that can change |
| `specification_hash` | immutable | Hash of `specification_text` and every parameter, computed at preregistration |
| `data_source` | immutable | The file or feed, by identifier and version |
| `development_window` | immutable | The data used to conceive the hypothesis. May be empty, and an empty value must be an explicit declaration, not a blank |
| `evaluation_window` | immutable | The data the test will use |
| `prior_data_exposure` | immutable | Every prior read of `evaluation_window` known to the programme, with the record reference for each |
| `window_read_evidence` **+** | immutable | The hash of the prior-exposure register at preregistration time. This is what makes "untouched" auditable rather than asserted (Case 5, third condition) |
| `hypothesis_generation_timestamp` | immutable | When the hypothesis was conceived |
| `preregistration_timestamp` | immutable | When the specification and budget were frozen |
| `test_trigger` **+** | immutable | What prompted the decision to run the test now (§3.3) |
| `trigger_predictable` **+** | boolean, immutable | Whether the trigger is a function of the past alone |

**Budget (online layer)**

| Field | Type | Note |
|---|---|---|
| `gamma_i` | immutable once registered | The share of α assigned. If the allocation rule is data-dependent, `gamma_rule` records the function |
| `gamma_rule` **+** | immutable | The rule that produced `gamma_i`, so a later auditor can check predictability (C1) |
| `alpha_i` | derived, immutable | α × `gamma_i`, written as a number. Derived so it cannot disagree with `gamma_i` |
| `cumulative_alpha_spent` | derived, append-only | Sum of `alpha_i` over all rows before this one, including withdrawn and failed rows |
| `remaining_alpha_budget` | derived, append-only | 1 − `cumulative_alpha_spent`. Derived from the ledger, never entered by hand |

**Inner layer (repeated looks)**

| Field | Type | Note |
|---|---|---|
| `repeated_look_count` | immutable | The declared number of looks. May be "unbounded", which is a declaration |
| `repeated_look_spending_function` | immutable | f_i, with its parameters and the definition of t = 1 |
| `information_fraction_definition` **+** | immutable | How t is computed. Needed for C2(b): the fraction must not depend on the statistic |
| `looks_taken` | append-only | One row per look: `look_index`, `information_fraction`, `test_statistic`, `rejection_boundary`, `crossed` |
| `rejection_boundary` | append-only | b_{i,j}, with the joint distribution and correlation assumption recorded |
| `null_joint_distribution` **+** | immutable | The distributional assumption the boundary is computed under (§2.7, failure 2). "Unknown" is an admissible value and it forbids more than one look |
| `p_value` | append-only, once | The hypothesis-level p-value. The schema accepts `p_i^seq` and rejects a look-level p-value: see §4.2 |
| `p_value_object` **+** | enum, immutable at write | `sequential` or `single_look`. Any other value is rejected by the schema |

**Lifecycle and audit**

| Field | Type | Note |
|---|---|---|
| `test_timestamp` | append-only, once | Must be later than `preregistration_timestamp` and later than every look's timestamp |
| `decision` | append-only, once | `rejected`, `not_rejected`, `withdrawn`, `void` |
| `withdrawal_reason` | append-only, once | Required when `decision = withdrawn`. Free text plus a category: `before_preregistration`, `before_first_look`, `after_first_look` |
| `budget_release` **+** | derived | Whether this row's γ returns to the pool. Permitted only for `before_preregistration` withdrawals under a release rule declared in advance; otherwise `lapsed` |
| `superseded_by` **+** | nullable, append-only | Set when a specification change creates a successor row (Case 3) |
| `analysis_code_hash` **+** | immutable | Hash of the code that computed the statistic. A p-value whose code cannot be reproduced is not a p-value |
| `ledger_hash` **+** | append-only | Hash of the previous row's hash and this row. Makes any edit detectable without a trusted operator |

## 4.2 What is immutable, and what "immutable" has to mean

Three classes, and the distinction is the mechanism:

- **Immutable on write.** Identity, provenance, specification, budget and inner-layer declarations: `hypothesis_id`, `parent_hypothesis_id`, `family_id`, `instrument`, `specification_version`, `specification_hash`, `data_source`, `development_window`, `evaluation_window`, `prior_data_exposure`, `window_read_evidence`, both timestamps, `gamma_i`, `gamma_rule`, `alpha_i`, `repeated_look_count`, `repeated_look_spending_function`, `information_fraction_definition`, `null_joint_distribution`, `test_trigger`. Written once, at registration or preregistration, and never updated.
- **Append-only.** Facts that happen once and cannot be revised: `looks_taken`, `rejection_boundary`, `p_value`, `test_timestamp`, `decision`, `withdrawal_reason`, `superseded_by`, `ledger_hash`. A correction is a new row that references the old one, not an edit.
- **Derived.** `alpha_i`, `cumulative_alpha_spent`, `remaining_alpha_budget`, `budget_release`. Computed from the immutable and append-only fields, never stored as an independent entry, so they cannot drift.

The load-bearing rule is that **a changed specification is a new row, not a new version of an old row.** `specification_version` exists so that the change is visible, and `parent_hypothesis_id` plus `superseded_by` exist so that the chain is traceable. The old row is closed with `decision` unchanged from whatever it was, and its γ stays spent.

## 4.3 How the register prevents fresh budget for a withdrawn, failed or modified hypothesis

**Withdrawn before testing.** The row stays. `decision = withdrawn`, `withdrawal_reason` records the category. `budget_release` returns the γ only if the withdrawal happened before preregistration *and* under a release rule declared before the first hypothesis was registered. Otherwise the budget lapses. The default is lapse, because a release rule that can be invoked after a result is a rule that returns budget precisely when the analyst has learned something, which is the definition of a data-dependent allocation.

**Withdrawn after the first look.** The budget lapses, always. The looks already taken have spent part of α_i and the remainder is not recoverable by withdrawing. This is the case the register must make impossible to disguise: a hypothesis that is quietly withdrawn after a disappointing first look and replaced by a near-identical one is two rows, two γ's, and the first one's budget is gone.

**A failed test.** `decision = not_rejected` closes the row permanently. The row cannot be re-tested. A re-test is a new `hypothesis_id` with `parent_hypothesis_id` pointing at the failed row, a new γ, and a fresh evaluation window. There is no state in which a row returns to `testing`.

**A modified specification.** A new row with an incremented `specification_version`, a new hash, a new γ, and its own `evaluation_window`. The schema rejects a `p_value` whose `specification_hash` does not match the row's, so a modified specification cannot borrow the old row's result. And because `evaluation_window` is immutable, it cannot borrow the old row's data either without saying so in the record.

**A p-value from the wrong object.** `p_value_object` is an enum with two admissible values. A look-level p-value has no value in the enum and cannot be written. This is the schema-level enforcement of §2.4, and it is the single most valuable field in the list: it makes the error document 09's §4.8 invites impossible to record silently.

**The audit trail.** `ledger_hash` chains each row to its predecessor. A retroactive edit changes every subsequent hash, so an edit is detectable by anyone holding a later hash, without trusting whoever kept the register.

None of this makes the register honest. It makes dishonesty visible, which is the only thing a register can do.

---

# 5. Symbolic worked examples

All examples use α = 0.05 and the geometric allocation γ_i = 2^{−i}, so γ = (0.5, 0.25, 0.125, 0.0625, 0.03125, ...), Σγ = 1, and α_i = (0.025, 0.0125, 0.00625, 0.003125, 0.0015625, ...). No p-value below is real, no number comes from historical data, and no reserved-window arithmetic is performed. The point of each example is which actions the budget permits and which it forbids.

## 5.1 Three hypotheses tested sequentially

| i | γ_i | α_i | Cumulative spend | Remaining |
|---|---|---|---|---|
| 1 | 0.5 | 0.025 | 0.025 | 0.975 |
| 2 | 0.25 | 0.0125 | 0.0375 | 0.9625 |
| 3 | 0.125 | 0.00625 | 0.04375 | 0.95625 |

The 0.95625 that remains is not spare budget for hypotheses 1 to 3. It is the allocation for hypotheses 4 onward, and it is already committed by γ. This is the single most common misreading of the procedure, and the register's `remaining_alpha_budget` field exists to make it visible.

**Permitted.** Test H_1 at 0.025, H_2 at 0.0125, H_3 at 0.00625, in that order, each on data not used to generate it. Reject or not; the levels do not change either way.

**Permitted, with a declaration.** Recycle: if H_1 is rejected and the programme has declared Online Fallback in advance (paper, equation 4), then α_2 = γ_2 α + w_{1,2} α_1 with w_{1,2} declared before H_1 was tested. This is Proposition 2 and it holds under arbitrary dependence. It must be declared, not improvised.

**Prohibited.** Raising α_2 to 0.025 because H_1 was rejected and "the money is there". The 0.025 was spent on H_1. Spending it twice is the error the whole construction exists to prevent.

**Prohibited.** Testing H_2 on the data that generated H_2 (Cases 2 to 4 in §3.2). The level is correct and the p-value is not a p-value.

## 5.2 One hypothesis with three predeclared looks

Take H_1, α_1 = 0.025, a one-sided Z test with independent increments, spending function f(t) = t (linear), and looks declared at t = 0.4, 0.7, 1.0. Cumulative spend is α_1 f(t) = 0.025 t, so the increments are 0.010, 0.0075 and 0.0075, and the boundaries are computed successively from the joint null distribution:

| j | t_j | Incremental spend | Cumulative spend | Boundary |
|---|---|---|---|---|
| 1 | 0.4 | 0.010 | 0.010 | b_1 = z_{1−0.010} = 2.326 (exact, single look) |
| 2 | 0.7 | 0.0075 | 0.0175 | b_2 solves P(Z_1 < b_1, Z_2 ≥ b_2) = 0.0075 under the joint null. Requires numerical integration; no closed form |
| 3 | 1.0 | 0.0075 | 0.025 | b_3 likewise, from the joint distribution of (Z_1, Z_2, Z_3) |

At the **first** look the sequential p-value has a closed form, because the boundary there is the marginal quantile b_1 = z_{1−α' f(t_1)}: crossing at look 1 at level α' happens exactly when p_1 ≤ α' f(t_1), so **p^seq = p_1 / f(t_1)**. At later looks the cumulative spend α' f(t_j) is a *cumulative crossing probability*, not a marginal tail probability, so p^seq cannot be obtained by division: it is the α' that solves Z_j = b_j(α') and requires inverting the boundary sequence numerically. What is true at every look is the inequality **p^seq ≥ p_j**, because b_j > z_{1−α'} for every t_j < 1: the cumulative spend by look j is below α', so the boundary is stricter than the marginal α' quantile.

**The error, made concrete.** Suppose the observed nominal p-value at the first look is p_1 = 0.012. Compared to α_1 = 0.025 it crosses, and an analyst who passes the nominal p-value upward declares a rejection. The correct object is p^seq = 0.012 / 0.4 = 0.030, which does not cross. The same data and the same boundary give opposite conclusions, and the difference is entirely which object is passed to the online layer. At later looks the arithmetic needs the joint distribution but the direction is the same: p^seq ≥ p_j, so the nominal p-value always overstates the evidence. This is §2.4 in one line.

**Permitted.** Stop at any look that crosses; record p^seq; enter it against α_1.

**Permitted.** Take only the looks that occur; the number of looks need not be fixed in advance, because the spending function is.

**Prohibited.** Adding a fourth look because the statistic is close at look 3. The look times must not depend on the statistic (C2(b)).

**Prohibited.** Reporting the nominal p_1 = 0.012 as the hypothesis's p-value, in the register or anywhere else. `p_value_object` exists to make this impossible to record silently.

## 5.3 A new hypothesis generated after an earlier result

H_1 is rejected at α_1 = 0.025. H_4 is conceived from that result. γ_4 = 0.0625, so α_4 = 0.003125.

**Permitted.** Register H_4 with `parent_hypothesis_id = H_1`, `development_window` = the data H_1 used, `evaluation_window` = data neither H_1 nor anything else has read, and test it at 0.003125.

**Prohibited.** Testing H_4 on H_1's window. The result of H_1 is in A_4; the data are not fresh; G2 fails.

**Prohibited.** Treating the rejection of H_1 as evidence that H_4 is likely true and therefore testing it at a higher level. The level is a function of the allocation rule, not of belief.

**Prohibited.** Generating H_4 from a descriptive statistic computed on its own evaluation window (Case 2). The register records this as `development_window` overlapping `evaluation_window`, which the schema can flag automatically.

## 5.4 A hypothesis withdrawn before testing

H_5 is registered with γ_5 = 0.03125 and withdrawn before preregistration, under a release rule declared before H_1 was registered.

| Timing of withdrawal | γ_5 | Remaining budget after | Permitted |
|---|---|---|---|
| Before preregistration, release rule declared in advance | Released | 1 − 0.9375 = 0.0625 | H_6 may draw from 0.0625 by the declared rule |
| Before preregistration, no release rule declared | Lapses | 1 − 0.96875 = 0.03125 | Nothing returns; H_6 draws from 0.03125 |
| After the first look | Lapses | 1 − 0.96875 = 0.03125 | Nothing returns. The spent part of α_5 is gone |

**Prohibited.** Withdrawing H_5 after a disappointing first look and re-registering the same hypothesis as H_6 with fresh budget. This is the failure mode the `withdrawal_reason` category and the `parent_hypothesis_id` chain are built to expose.

## 5.5 A specification changed after a result

H_2 is tested at α_2 = 0.0125 on window W and not rejected. The specification is then changed.

**Permitted.** Register H_2b, `specification_version = 2`, `parent_hypothesis_id = H_2`, `superseded_by` set on H_2, a new γ drawn from the remaining budget by the declared rule (say γ = 0.015625, α = 0.00078125), and a new `evaluation_window` W' that nothing has read.

**Prohibited.** Re-testing H_2b on W. W has been read; the changed specification was chosen with W's result in view; C2 fails on W permanently.

**Prohibited.** Reusing H_2's γ. The 0.0125 is spent, whether or not it produced a rejection.

**Prohibited.** Calling H_2b "H_2, corrected". The lineage is the record; the identity is the row.

## 5.6 What the five examples have in common

In every case the budget arithmetic is trivial and the admissibility question is not. α_i = α γ_i takes one multiplication. What decides whether the resulting guarantee is real is whether the hypothesis was fixed before its data were seen, whether its evaluation data were fresh, and which object was passed up from the inner layer. Those three questions are answered before the arithmetic, and no arithmetic repairs a wrong answer.

---

# 6. The nineteen blockers, reclassified

The brief asks for a classification into statistical, documentary, requiring his decision, requiring genuinely new data, and independent of the proposed procedure. The table gives one primary class per blocker, and a column for whether adopting Alpha-Spending changes anything. **None is closed. No historical record is modified. No count or verdict is altered.**

| # | Blocker (document 09 §7) | 09's type | This audit's class | Does Alpha-Spending change it? | What closes it |
|---|---|---|---|---|---|
| 1 | What RESERVED means | His decision | His decision (documentary) | No | One written sentence: closed, or a counted re-read permitted |
| 2 | The 4,540 block cannot be a subset of 3,881 | Documentary | Documentary (arithmetic) | No | The four running totals re-read against their rows |
| 3 | Whether the historical block may be an exception | His decision | His decision | No | Acceptance of the exception, or an instruction to attempt reconstruction |
| 4 | T409's V1 number has no specification | Documentary | **Statistical** (P2 fails: the statistic does not measure the stated hypothesis) | No | T409's run file and inputs, or withdrawal |
| 5 | DEM in the session-block pair set | His decision | His decision (statistical consequence) | No | Substitute, drop the leg, or drop the family |
| 6 | Carry is off mission | His decision | His decision (programme scope, not statistical) | No | Close by record, or lift the instruction |
| 7 | Turtle registered 8 instruments, ran 5 | His decision | His decision | No | Close on the five |
| 8 | N102's restatement and the ASX 200 option | His decision | His decision | No | Ratify, or authorise the data dependency |
| 9 | N501's mechanism and whether it enters M_max | His decision | His decision | Partly: `family_size_declared` would record the answer | Confirm M5, include or exclude N501 |
| 10 | N601 has no event calendar | Data dependency | **New data** | No | A dated calendar with consensus and actual |
| 11 | The bar to declare for the next cycle | His decision | **Statistical**, his decision | Yes: the procedure supplies the framework, not the number | A recorded choice with its basis, inside the new scheme |
| 12 | N104's WTI panel starts 2012 | Recorded limit | **Documentary** (a recorded limit, not a defect) | No | A longer history, or acceptance |
| 13 | N101's four surviving limits | Recorded limits | **New data** | No | A euro-area total-return index on a synchronised close |
| 14 | Whether R901 to R903 are authorised as corrections | His decision | His decision | No | Authorisation, labelled corrections |
| 15 | No defensible count of the 2016-2025 testing family | Documentary and his decision | **Statistical** | **No, and this is the point:** the procedure removes the need for a count going forward. It does not produce one for the past | Either the row-to-cell mapping the record cannot supply, or his acceptance that any past bar is a stated convention, not a guarantee |
| 16 | Adoption of Alpha-Spending with a declared γ | His decision | His decision, **about the procedure itself** | It is the procedure | Approval of the specification in §2.6, with the §4 fields |
| 17 | No unread window exists on disk | His decision and a data dependency | **New data** | No: any procedure needs data that has not been read | A new instrument, a longer history, or a window neither programme has computed on |
| 18 | The Design A bar is understated and must be restated | Documentary | **Statistical** | No | A decision on which prior-look count is authoritative, or dropping Design A |
| 19 | The promotion gate is defined on the reserved window | His decision | **Documentary** and his decision | No | A gate defined on data not yet read |

## 6.1 What the classification shows

**Counts.** Four are statistical (4, 11, 15, 18). Three are documentary (2, 12, 19), with 12 a recorded limit rather than a defect. Nine require his decision (1, 3, 5, 6, 7, 8, 9, 14, 16). Three require genuinely new data (10, 13, 17). Every one of the nineteen is open, and none of these counts closes anything.

**The finding that matters.** Seventeen of the nineteen would survive the adoption of Alpha-Spending unchanged. Only two are about the procedure itself: 11 (which bar to declare) and 16 (whether to adopt it). Adopting the procedure therefore clears nothing except 16, and it does not touch 15, which is the blocker that decides what any past claim is worth.

That is the right outcome and it should be said plainly to him: the procedure is a rule for future tests. It is not a repair, and a positive verdict on it is not progress on the nineteen.

**One classification this audit changes.** Document 09 classes 4 and 18 as documentary. They are statistical in substance: T409's irreproducible statistic is a failure of P2 for that cell, and the Design A bar is a multiplicity number that moves with the enumeration. Calling them documentary understates them; they will not be cleared by finding a file.

**One classification this audit endorses with a caveat.** Document 09 classes 17 as "his decision and a data dependency". It is a data dependency, full stop. There is no decision that manufactures an unread window, and describing it as partly a decision invites a choice that cannot exist.

---

# 7. The verdict

## 7.1 The eight required items, and where each is answered

| Brief item | Section |
|---|---|
| 1. Original-paper verification | §1.1 to §1.8, with equation and proposition identifiers quoted from arXiv:1910.04900v2 |
| 2. Formal FWER derivation | §2.2 to §2.3: filtration, allocation, boundary, and the composition theorem with its proof |
| 3. Repeated-look combination verdict | §2.4 to §2.8: the object question, the failure arithmetic, and the specification that works |
| 4. Adaptive-generation analysis | §3.1 to §3.4, all five cases |
| 5. Complete register schema | §4.1 to §4.3, all twenty-three of his fields plus fourteen the procedure needs |
| 6. Symbolic worked examples | §5.1 to §5.6, no real p-values and no historical data |
| 7. Updated blocker classification | §6, all nineteen, none closed |
| 8. Remaining assumptions and limitations | §8 |

## 7.2 Verdict

**PROCEDURE VALID ONLY AFTER SPECIFIED MODIFICATIONS.**

The mathematical content is sound. Alpha-Spending is correctly represented in its core equation, it does control FWER in the strong sense over the whole sequence under arbitrary dependence, and it composes with a group-sequential inner layer under the condition proved in §2.3. What is not sound is document 09's specification of that composition and three of its statements about the paper. The procedure can be adopted once the following eight modifications are made. None of them changes the mathematics; each closes a gap through which the guarantee would otherwise leak.

**M1. Replace §4.8 item 3 with the sequential p-value rule.** The inner layer passes up p_i^seq, the smallest total level at which the group-sequential test would have rejected by the last look taken, or equivalently the rejection indicator. The nominal p-value at the crossing look is never the hypothesis's p-value. Add `p_value_object` to the register as a two-valued enum so the wrong object cannot be recorded.

**M2. Drop the requirement to declare the number of looks.** Require instead a spending function f_i with f_i(0) = 0 and f_i(1) = 1, fixed before the first look, and an information-fraction definition that does not depend on the statistic. Record K_i as a number only when it is genuinely fixed; "unbounded" is a legitimate value and is the case Lan-DeMets exists to handle.

**M3. State C1 and C2 explicitly, with the filtration.** §4.7 currently lists requirements in prose. The composition needs the two conditions and the filtration A_i written down, because they are what a future auditor will check against the register.

**M4. Add the freshness fields.** `test_trigger`, `trigger_predictable`, `window_read_evidence`, `null_joint_distribution`, `family_size_declared`, `instrument_screen_size`, `information_fraction_definition`, `analysis_code_hash`, `ledger_hash`, `budget_release`, `superseded_by`, `p_value_object`. Without them the register records a hypothesis's provenance and not its admissibility.

**M5. Correct the paper citation and the three misstatements.** The title is "Online control of the familywise error rate", not "A general class of online, anytime-valid hypothesis testing procedures". Alpha-Spending is Foster and Stine's, stated as equation (2). The guarantee under arbitrary dependence comes from the union bound, not from the absence of recycling. FWER control implies FDR control, so "it does not control FDR" is false as written.

**M6. Fix the withdrawal rule and the field classes.** A withdrawn hypothesis's budget lapses by default; release only under a rule declared before the first registration. Mark the immutable, append-only and derived classes, and derive `remaining_alpha_budget` rather than entering it.

**M7. Prohibit group-sequential boundaries where the joint distribution is unknown.** A strategy with overlapping windows, path-dependent exits or a path-dependent stop does not have independent increments. Where the null joint distribution is not established, the admissible inner designs are a single look or an anytime-valid test, not a boundary computed under an assumption known to be false.

**M8. Correct §4.10's description of fixed Bonferroni.** It is valid and conservative, not "valid and exact", and what it needs is a predeclared, fully enumerated family, not a "closed family".

## 7.3 What the verdict does not mean

- It is not authorisation to backtest. Every restriction in the brief remains in force.
- It does not make any existing cell testable. The p-values for the six retained cells are not valid conditional on the past, and no correction, allocation or procedure changes that.
- It does not clear any of the nineteen blockers. Seventeen of them would survive adoption unchanged (§6.1).
- It does not claim that a future procedure repairs the existing research programme. The programme's historical verdicts stand exactly as they were.

---

# 8. Remaining assumptions and limitations

1. **Version.** All quotations are from arXiv:1910.04900v2 (9 March 2020). The journal version is *Statistical Methods in Medical Research* 30(4):976-993. The content is the same paper; the typeset numbering may differ, and a reader checking equation (2) or (6) against the journal should expect a possible renumbering. No journal-version text was read, because the full text is not openly available.
2. **The composition theorem is mine, not the paper's.** §2.3 is a standard union-bound argument, and the paper does not contain it. It should be checked by him or by a statistician before adoption, not accepted because it appears here. It is stated in a form that makes it checkable in four lines.
3. **C2 is an assumption about the world, not a fact about the register.** The register can enforce that a hypothesis was registered before its data were touched. It cannot prove that the null distribution used for the boundary is correct, that the p-value is honest, or that the analyst did not look. It makes these things auditable, which is the most a register can do.
4. **The power cost is not quantified.** §1.8 states the mechanisms by which the base procedure loses power and quotes the paper's Theorem 3 on the choice of γ. No power calculation was performed, because any such calculation would need either assumptions about this programme's signal density or historical data, and the brief forbids the latter.
5. **No ledger figure was re-derived.** Every count attributed to document 09 in this audit is document 09's, repeated as such. The prohibition on further historical sweeps was observed, so the arithmetic in §2.2, §2.3 and §2.4 of document 09 was not independently checked and is not endorsed here beyond noting that its Bonferroni arithmetic (3.3461 at 122, 4.3283 at 6,654, 2.394 at 6) is correct as arithmetic.
6. **The blocker classification is judgement at the margins.** Four blockers sit between statistical and documentary (2, 4, 18, 19), and a different reader could move one. The counts in §6.1 should be read as a classification, not a measurement.
7. **The register schema is a specification, not an implementation.** No code was written and nothing was implemented. R901 to R903 were not implemented, and this audit does not authorise them.
8. **The procedure cannot be validated empirically by this programme today.** It has no unread window, so there is no data on which to demonstrate that its guarantee holds. That is not a defect of the procedure and it is not a reason to adopt it faster; it is the reason the verdict is about mathematics and not about evidence.

---

**No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.**

**VERDICT: PROCEDURE VALID ONLY AFTER SPECIFIED MODIFICATIONS.** A positive verdict is not authorisation to backtest, and no procedure adopted now repairs any verdict already reached.
