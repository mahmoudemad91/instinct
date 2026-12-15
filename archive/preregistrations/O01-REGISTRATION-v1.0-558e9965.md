# O01 — Registration: volatility-scaled sizing overlay on the book

**Registration ID:** O01 (overlay series, first registration)
**Version:** 1.0, frozen at first hash
**Written:** 15 December 2026, 04:20 EET
**Authority:** the owner's "run it" at 04:16 EET on 15 December 2026, relayed by main.
**Status:** written and hashed before any evaluation statistic was computed on the book. No decile table, no expectancy by bucket, no simulator run on this overlay existed at the time of hashing.

**Slot note.** Main referred to this as S09. S09 is the new-mechanism slot and this is a sizing overlay on the existing book, not a new mechanism, so it is registered here as O01 in an overlay series. The experiment plan file (`06-EXPERIMENT-PLAN-v1.0`) was not present on this agent's filesystem at registration time, so this designation follows the convention main described rather than the plan's own table. If the plan assigns a different identifier, this registration is re-issued under that identifier with a new hash; the text below is not edited.

---

## 1. The question, stated so that it can fail

Is the book's per-trade R monotone in a volatility measure that is known at the moment of entry, and if so does scaling risk with that measure beat constant risk on the FundingPips 2-Step Standard pass rate at equal or lower breach probability?

This is a sizing question, not a filter question. The module that produced the finding (FP2Step yen crosses) was closed because its P&L was a readout of how far the market travelled, not a property of its entry. That finding is only actionable if the travel can be anticipated before the trade is opened. This study tests exactly that, on the book rather than on the module.

## 2. Data

Six per-trade files, all dated, none timed.

| file | trades | span | groups |
|---|---|---|---|
| `rv_cross_audit-c85ad876.csv` (primary book stream) | 5,395 | 2010-04-07 to 2025-12-30 | 28 pairs |
| `rv_idx_pairs-ab8d9b64.csv` | 1,684 | 2011-02-22 to 2025-12-17 | 10 pairs |
| `XAUUSD_A2_trailed-5bc657c8.csv` | 3,153 | 2010-01-27 to 2025-12-30 | 1 |
| `XAUUSD_A3_trailed-2723fee0.csv` | 2,951 | 2010-01-27 to 2025-12-31 | 1 |
| `XAUUSD_B1_trailed-3871140f.csv` | 3,012 | 2010-01-27 to 2025-12-31 | 1 |
| `NSXUSD_A3_trailed-ea5d1e2a.csv` | 2,374 | 2010-12-15 to 2025-12-31 | 1 |

`rv_cross_audit` is used, not `rv_cross`: the audit build is the one the programme treats as primary and the two agree to 2.4e-04R.

**Group** = (file, pair). All trailing statistics are computed within a group, never across.

## 3. The volatility proxy, fixed here

For each trade *i* in a group:

    move_bp_i  = |gross_R_i| × risk_bp_i          (the realised move of that trade, in basis points)
    hold_i     = exit_date_i − date_i             (calendar days; `nights + 1` on the gold files; 1 on the index file)
    travel_i   = move_bp_i / sqrt(max(hold_i, 1))  (realised move in bp per square-root day)

    V_t = median(travel_j) over the 20 most recent trades j in the same group
          whose exit date is strictly before trade i's entry date.

    If fewer than 10 such trades exist, trade i is not sized by the overlay. It is carried
    at the control risk and flagged, so that the overlay's coverage is visible rather than
    silently backfilled.

This is a trailing realised-volatility estimate in basis points per square-root day, measured only from trades that had already closed when the trade in question was opened.

**Two properties the study depends on, both by construction:**

- *Not the trade's own window.* Every input is a trade that closed before this trade was opened. Nothing in `V_t` uses trade *i*'s own outcome, its own holding period, or anything after its entry date.
- *Not the stop distance.* `gross_R × risk_bp` multiplies the stop distance out of the numerator: `gross_R` is the move divided by the stop, so the product is the move itself in bp. The proxy therefore cannot be a restatement of `risk_bp`. The stop-distance correlation is reported as a diagnostic in §7, not used as a decision input.

One declared weakness, stated in advance: `travel` is measured from the book's own realised exits, so it embeds the book's exit rule as well as market volatility. If the overlay fails, this is one of the candidate explanations and it does not license a second proxy in this registration.

## 4. The sizing function, fixed here

    risk_t = r0 × clip( V_ref_t / V_t , 0.5 , 1.5 )

    V_ref_t = the expanding median of V over all trades in the group that closed before
              trade i's entry date (minimum 10; below that, V_ref_t = V_t and the
              multiplier is 1).

Risk is reduced when the group has recently been travelling more than its own history, and raised when it has been travelling less, with the multiplier confined to [0.5, 1.5] so that no single trade can be sized more than 50 percent above or below the control. The clip is what keeps average risk approximately equal to the control, which is the condition that makes a breach comparison meaningful.

## 5. Control

Constant risk at the same `r0` on the same trades, same blocks, same engine, same rule configuration. The control is the book as it stands: no overlay, no clipping, no exclusions.

## 6. Simulator configuration and endpoints

- Account: $5,000 FundingPips 2-Step Standard, phase 1 +8 percent, phase 2 +5 percent, 10 percent static maximum loss.
- Rules: **5 percent daily loss, 3 minimum trading days per phase** (the canonical configuration), scenario S1 (fresh $5,000 in phase 2, the documented reading). The 3 percent daily variant with zero minimum days is reported for consistency and does not enter the adoption decision.
- Clock: 60 calendar days across both phases, truncating at the boundary, trades still open at day 60 counted as open.
- Blocks: the existing non-overlapping 60-calendar-day block construction. FX cross: 97 blocks. Index: its own block set.
- Risk levels: `r0` ∈ {0.50%, 0.75%, 1.00%}. **Primary comparison at 0.75 percent**, where the control has room to move in both directions (control: 29.9 percent pass, 41.2 percent breach). The other two are consistency checks.
- Endpoints: pass rate (both phases) and breach rate. Open at day 60 and min-days failures are reported alongside but are not decision inputs.
- Intervals: block bootstrap, 4,000 resamples, the existing pipeline.
- **The overlay is run on the two streams the engine can load: the FX cross (primary, canonical) and the index pairs (secondary).** The three gold files are measured in §7 but cannot enter the simulator: the runner's column picker matches the exact name `exit` before `date`, and on those files `exit` is the exit price, so the loader parses nothing. Wiring the gold files in is a separate change and is not made inside this registration.

## 7. Measurement, in this order

1. `V_t` coverage: how many trades per group clear the 10-prior-trade minimum, and the distribution of `V_t`.
2. Decile table of `V_t` against mean `net_R`, with trade counts, for the book as a whole and per file.
3. The same table for the control (constant risk), which shows the same per-trade expectancy by construction; what differs is each decile's contribution to portfolio R, which is the point of the comparison.
4. Spearman rank correlation between `V_t` and `net_R`, per file, with a block-bootstrap interval.
5. Diagnostic, not a decision input: Spearman correlation between `V_t` and `risk_bp`, to show the proxy is not a restatement of the stop.

## 8. Adoption rule, all three required

**C1 — Monotonicity.** Mean `net_R` by `V_t` decile is non-decreasing across the ten deciles with at most one inversion, and the top-decile-minus-bottom-decile difference is positive with a 95 percent block-bootstrap interval excluding zero, measured on the in-sample period.

**C2 — Simulator.** At the primary level of 0.75 percent, the overlay's pass rate is at least the control's and its breach rate is at most the control's, on the same blocks. At 0.50 and 1.00 percent the overlay may not lose more than one point of pass rate or add more than one point of breach. Scaling risk with volatility raises breach by construction; an overlay that buys pass rate with breach fails here and is reported as failed.

**C3 — Held-out.** On trades entered on or after 2022-01-01, the top-decile-minus-bottom-decile difference is still positive, and at 0.75 percent the overlay still does not lose pass rate or add breach relative to the control.

**Held-out boundary, declared before the run:** in-sample = entry date before 2022-01-01. Held-out = entry date 2022-01-01 or later. The held-out trades are not used to choose the proxy, the lookback, the clip, the levels or the thresholds. They are read once, at the end.

Failing any one of C1, C2 or C3 rejects the overlay. A rejection is reported in one line.

## 9. What is not permitted under this registration

- No second proxy, no second lookback, no second clip width, no re-run with a different group definition. If the first choice was wrong, that is a new registration with a new ID and a new hash.
- No reporting of the best of several levels as the result. All three levels are reported.
- No selection of the in-sample window after seeing results. The boundary is 2022-01-01 as written above.
- No adoption on return. The decision is pass rate and breach only.

## 10. Hash

The SHA-256 of this file, as written, is recorded in the message that transmits it and in `O01-REGISTRATION-v1.0.sha256`. Any later edit to this file invalidates the registration.
