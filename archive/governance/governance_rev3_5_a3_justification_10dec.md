# Revision 3.5. The justification of A3

10 December 2026. Documentary audit only. Authorises nothing.

One correction to Section 1.2 of Revision 3.4. The proof, the allocation rules, the release rules, B6 and every adopted governance setting stand unchanged.

---

# 1. Replacement for the justification of A3 in Section 1.2

This text replaces the two bullet points and the sentence introducing them in Section 1.2 of Revision 3.4.

**Justification of A3.**

Occupancy determined before access, and the prohibition on release decisions informed by data inside the incoming evaluation window, are necessary procedural safeguards. They prevent direct use of the incoming evaluation data to determine its slot assignment.

They do not by themselves establish conditional super-uniformity. Information outside the evaluation window may remain statistically dependent on the evaluation statistic through serial dependence, common factors, persistent volatility, regime dependence, or other mechanisms. Proximity in a file system is not distance in a probability space.

Consequently A3 must be established separately for every possible occupant and every slot. The justification must show that

  P( P_h <= u | O_i = h, H_h ) <= u    for all u in [0,1],

and it may do so through independence under a justified sampling model, through a valid conditional null distribution, or through another defensible selection-aware construction. Showing that the assignment preceded access, and that it did not directly inspect the evaluation data, is insufficient on its own.

The absence of an access log means the programme cannot currently demonstrate compliance with the procedural safeguards. Even if those safeguards were fully documented, A3 would still require its own statistical justification, and that justification does not exist for any hypothesis.

---

# 2. Note on the structure this reveals

The same distinction now appears twice in the record, at two levels, and it is the same distinction.

At the gate level, Gate A is procedural: was the window used before? Gate B is statistical: is the p-value super-uniform? Neither substitutes for the other.

At the slot level, the procedural safeguards are the analogue of Gate A: was the assignment settled before access, and did it avoid the evaluation data? A3 is the analogue of Gate B: is the p-value valid conditional on the assignment? Neither substitutes for the other.

Revision 3.4 had the procedural safeguards standing in for the statistical argument at the slot level, which is the same category error Revision 3 made at the gate level. It is worth recording that it recurred, because it will recur again in any place where a procedural control is asked to do statistical work.

---

# 3. Verdict

**Revision 3.4 is accepted with Section 1.2 replaced as above.** Revision 3.5 supersedes it on that passage only.

The proof stands. B6 stands. Gate A and Gate B stand. The allocation rules, the release rules, the single-look default, the group-sequential and anytime-valid conditions and the prospective scope all stand.

Nothing changes in the substantive position. No window passes Gate A. No hypothesis has a Gate B argument. A3 is unjustified for every possible occupant of every slot. There is no access log, so the procedural safeguards cannot be evidenced either. Both the procedural and the statistical requirement fail, and they fail independently.

The allocation cap remains pending. The six proposed hypotheses stand at four in final specification form. The nineteen governance blockers remain open. The 2016-2025 window remains RESERVED. Execution remains unauthorised.

No backtests, no new cells, no experiments, no parameter optimization, no price-data calculations, no reserved-window inspection, no trading, no historical verdict changes, no allocations, no preregistration, no testing and no blocker closures were performed.
