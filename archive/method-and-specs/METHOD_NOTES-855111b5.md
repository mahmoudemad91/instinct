# Method notes

## Standing guard, adopted 9 December 2026 on the parent's instruction

Any candidate that shows a **large improvement** must be re-derived independently before it reaches the
parent, and the diff is handed over rather than the result. This applies to the pass harness as well as
to the strategy logic.

Reason: on 9 December a partial-exit variant was reported as a +0.0587R improvement at t 5.08 and as
doubling the 60-day pass probability. Both were artefacts of a two-line defect in the exit walk that
scored a pre-partial stop at -0.5R instead of -1.0R. The candidate was in fact negative at t -7.61.
The guard is that a headline improvement is treated as a bug report until it has been reproduced from a
second, independently written path.

## Checks that must run before any exit variant is reported

1. **The no-fill branch.** Print the share of trades that never reach the target, and the R booked on
   them. A partial must score the full loss (-1R) when the target is missed and the stop is hit.
2. **The identity test.** For a partial at kR with the stop and the clock unmoved,
   `half = (clock + full_at_target) / 2` **exactly, per trade**. If the residual is not zero the walk
   is wrong. Residual here: 1.8e-15 over 10,578 trades.
3. **Baseline stated as a rule, not a name.** Say which exit the baseline uses and prove it: the
   maximum R a book reaches, and the share of trades above the cap. A 2R-capped book cannot contain a
   +12.6R trade.
4. **Cost charged once per round turn, and the notional stated.** Two units in and two units out is one
   round turn whether the exit is one fill or two.

## Known defects found and fixed

- `prep_data.py` / `prep_wide.py`: flat `+5h` on New York-local stamps lands on London local, not UTC.
  Corrected clock in use since 23:03 on 8 December.
- `task2_strict.py`: `exec`s `task2_sizing.py` up to `def calibrate`, but `boot` is defined after
  `calibrate`, so the module cannot execute from source. Fixed.
- The partial-exit walk of 9 December, described above.
