# Statistical governance: condensed record

Prepared 10 December 2026. A compressed version of the audit chain, sized to paste into another agent's context.

## The programme

A discretionary FX research programme built over roughly 764 recorded trials (ledger `trial_ledger.csv`, 763 data rows, last id T764). The documented historical count is 6,654 cells. It cannot be reconstructed beyond 2,773.

The partition of the 6,654, which is checkable arithmetic: 1,047 rows with a file and no stated count, 1,080 with both, 646 with a stated count and no file, 3,881 with neither. The union of file and prose evidence is 2,773. The distance with no file behind it is 4,527 (= 646 + 3,881). The distance with neither file nor stated count is 3,881.

The count cannot close for four independent reasons: no cell-level file carries a trial id; no file carries a usable run date (2,125 of 2,127 were written on 9 December); the largest block has no files and no family names; and 736 of 764 rows never stated a count.

## What was withdrawn

Each of these was a claim that failed on the record.

- **The 4.3 evidence bar is invalid calibration.** 4.30 is correct only to a family of 5,854 cells. At 6,654 it should be 4.3283. The count was never a register and jumped about 4,500 cells on 8 December under an unverifiable label. Nothing was promoted inside the band, so past verdicts stand.
- **The 2016-2025 window was never untouched.** It has been the programme's validation set throughout. The promotion gate is defined on it: `backlog_prereg.md` line 7, "Held-out mean above +0.0678R after cost on 2016-2025".
- **The 2013-2015 fallback is also not clean.** 85 rows name a fit or selection window running to 2013 or later, 61 of them stating their own fit window (52 on 2005-2014, 32 on 2005-2015, 4 on 2005-2013, 1 on 2010-2015). By family, 15 of 23 ORB regime-conditioning rows and 8 of 24 ORB exit-logic rows.
- **No unread window exists on disk.** This is the single operative constraint.
- **The "116 prior reads" figure was a keyword tally, not a count.** It was a case-insensitive substring scan of five ledger fields of one file, with no stated pattern. Four defensible rules give 84, 101, 116 and 299. The two that look like counts share only 85 rows, union 132. 451 rows state no window at all. The 299 is a nine-column span parse; all ten columns give 316.
- **T409's ORB V1 result does not reproduce.** +0.117R, t 5.37 on 1,866 trades. Neither stated reading reproduces it: -0.0063R at t -0.88, and -0.0092R at t -1.09. No engine should be built until it is restated or withdrawn.
- **VWAP was never tested.** The builder hard-coded the threshold at 3.0, so four k cells were one cell, and a 1-pip risk floor broke the R series. Implementing its registered specification is a first test, not a rebuild.

## The hypotheses

13 proposed, 11 that could in principle clear, 7 removed as underpowered, 6 retained (N101-N105 and N501), 5 mechanisms, 2 economically distinct blocks. At most 2 findings if everything passes. The removals fail on both a three-year and a ten-year window, by a factor of four to seven rather than by a rounding margin.

N101 to N105 are four mechanisms but substantially one bet: short dollar risk-on. A sweep of them is one finding with four instruments. N501 is the only cell outside that block, needs 0.167 on Design A and 0.097 on Design B against a plausible 0.09 to 0.14, and cannot independently establish a finding.

Three of the five unclosed families cannot reach power: Turtle needs 0.456 and 0.668, month-end 0.273, carry 0.239, against measured edge ratios of 0.08 to 0.14. Session blocks needs 0.062 and volatility scaling 0.061, so those two can.

## Governance verdicts

- **M = 122: NOT ESTABLISHED.** The arithmetic is correct, the count is not, and the p-values are not valid conditional on the past, so no correction gives a guarantee on any window on disk.
- **GOVERNANCE NOT CLEARED**, on three issues each sufficient alone: the count is not established, the p-values are invalid conditional on the past, and the 4,540 inherited block is unresolved.
- **The Design A bar moves with the enumeration**: 3.176 at M=67, 3.264 at 91, 3.541 at 251. A bar that moves with the count cannot settle a verdict.

## The future procedure

Alpha-Spending. Tian and Ramdas, "Online control of the familywise error rate", arXiv:1910.04900, Statistical Methods in Medical Research 30(4):976-993, doi 10.1177/0962280220983381. A title like "A general class of online, anytime-valid hypothesis testing procedures" does not correspond to this paper.

It controls FWER in the strong sense, uniformly over time, under arbitrary dependence. It needs conditional super-uniformity of the p-value given the filtration, and predictability of the levels. Alpha-Spending itself is Foster and Stine's, stated as equation 2 in that paper, with the guarantee in the per-family error-rate chain at equation 6.

Excluded for stated reasons: LORD and SAFFRON (FDR), alpha-investing and generalised alpha-investing (mFDR), online Sidak and ADDIS-Spending (need independence).

**The composition.** Online Alpha-Spending across hypotheses plus a group-sequential boundary within a hypothesis is valid, bounded by alpha through a four-line union bound, provided the inner test is a level-alpha_i test conditional on the past and the online layer consumes the **sequential p-value**. Consuming the nominal p-value at the crossing look breaks it: the bound becomes alpha times the sum of K_i gamma_i, which is three times alpha at three looks.

**Corrected specification, verdict SPECIFICATION INTERNALLY CONSISTENT.** Four quantities are defined separately: remaining allocation weight, remaining actual alpha budget, cumulative alpha allocated, and cumulative alpha actually spent at rejection boundaries. With gamma = 2^-i and alpha = 0.05, after three allocations the remaining weight is 0.125, the remaining alpha is 0.00625, and 0.04375 has been allocated. The guarantee charges the full C, not the part consumed.

On p-values: the maximum of several valid p-values is conservative but valid, and is a p-value for the intersection null, so it cannot support an instrument-level claim. The minimum fails without adjustment, and the minimum is what best-of-several selection produces.

Lifecycle: draft, registered, allocated, preregistered, first data access, testing, then rejection, non-rejection or withdrawal. The index is assigned at registration and the allocation at allocation. Release is permitted under a rule declared in advance, proven not to raise available budget above alpha minus the total charged to hypotheses whose data have already been accessed. Setting the release rule to none is the stricter option.

## Established, uncertain, unclaimable

Established: the arithmetic partition; that the promotion gate is defined on the reserved window; that no unread window exists; that T409 does not reproduce; that VWAP was never tested; that 17 of 19 blockers survive adopting any procedure.

Uncertain: the count of the testing family, in either direction; whether any retained cell has a true effect.

Not claimable: that any retained cell is runnable to a decisive verdict; that any correction restores a historical guarantee; that 6,654 is a census.

## Open decisions, all his

1. The bar: 4.3283 on the documented 6,654, or 4.0700 on the recoverable 2,127.
2. Whether to adopt Alpha-Spending, and whether the release rule is permissive or none.
3. The eight modifications to the specification.
4. The N102 restatement into a risk-appetite cell on AUDUSD.
5. DEM in the session-block set; carry closing by record against the off-mission instruction; Turtle registered on eight instruments against the five that ran.
6. The 4,540 inherited block arithmetic.

No backtests, no new cells, no optimization, no reserved-window inspection, no trading, and no historical verdict changes were performed.
