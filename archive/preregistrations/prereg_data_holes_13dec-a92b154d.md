# PRE-REGISTRATION: missing one-minute bars in the M1 panel, and the fallback rule

Written 13 December 2026, before any cell statistic was recomputed under any fallback. The audit that
raised the question recomputed three treatments; those numbers are the auditor's, not mine, and this
document fixes the rule before mine are computed so that the rule cannot be chosen after seeing them.

## What was found before this document was written

Diagnosis only, no cell statistics: the HistData M1 archives contain sessions with whole hours of
one-minute bars absent. The defect is in the raw archives, not in the loader: on 2023-03-15 the raw
GBPUSD file jumps from the 09:59 New York bar to the 11:00 New York bar, so the 15:00-15:59 London hour
is simply not there. Bars are absent, not duplicated and not timestamp-shifted. The 2023 archive is
short by about 50,000 bars in every instrument (322k against 372k in each neighbouring year), and the
same defect exists in earlier years, worst in 2005-2011, where entire opening-range windows are missing.
Across the four instruments, 7,459 instrument-dates have a session hole on 3,429 dates.

## The fallback rule, fixed here

A trade is **UNRESOLVED** if any of the three conditions below holds. The conditions are properties of
the data, not of the trade's outcome, so the exclusion cannot select on profit or loss.

1. **UNRESOLVED_OR**: the opening-range window 08:00-09:29 London contains fewer than 90 one-minute
   bars. The range high, range low, entry and stop are then all computed from an incomplete window and
   the trade is not the trade the rule specifies.
2. **UNRESOLVED_HOLD**: any one-minute bar between the breakout bar and the exit bar inclusive is absent
   from the session. A stop could have been touched inside the gap and the recorded exit would be wrong.
3. **UNRESOLVED_CLOSE**: the exit reason is session_close and the exit bar is earlier than 15:59. The
   bars the rule exits on are not in the source, so the outcome is unknown. No calendar exception is
   taken: a date is not treated as a market early close on the basis of the data alone, because a
   feed-wide hole and a market-wide early close look identical from inside one feed.

**PRIMARY TREATMENT (F1): every UNRESOLVED trade is excluded from cell statistics, flagged in the
record, and counted by instrument and year so the change in sample composition is visible.** This is the
primary because it is the only treatment that neither invents an exit price nor pretends an incomplete
opening range is the specified one.

**SENSITIVITY TREATMENTS, all reported, none selected afterwards:**

- **F0 published**: everything kept exactly as it stands, the current record.
- **F2 drop truncated only**: the auditor's treatment, session_close exits earlier than 15:59 dropped,
  everything else kept.
- **F3 drop the window only**: all trades dated 2023-02-21 to 2023-09-18 inclusive dropped, everything
  else kept.
- **F4 drop OR-unresolved only**: condition 1 alone applied.

## Statistics to be reported for every treatment

Per cell: n, mean net_R_model_A, its t, mean net_R_model_C, its t. Pooled across the four cells: the
same two means and t on the pooled trade set. Costs unchanged, instruments unchanged, rule unchanged,
no filter added, no exit changed, no re-optimisation. Nothing is selected after the numbers are seen;
F1 is the answer and the rest exist so a reader can see how much the answer depends on the rule.

## What would make this rule wrong

If the unresolved set's mean differs sharply from the resolved set's mean, the exclusion is informative
and the F1 estimate describes clean data rather than the strategy. That comparison is therefore reported
for each treatment rather than left implicit, and the direction of the bias is stated in words.
