# Open work, in the order it should be done

1. F3, F4, F5 and F7 re-run with net R stored unrounded, then re-gated and re-checked. Today those books quantise
   net R at 1e-6, which makes their strict-equality counts coarser than F1's and F2's, not better.
2. F6 runner upgrade: per-trade digest, derived version label, exec_theta/exec_k/exec_a/exec_b columns, then re-run
   its 270 cells. F6 is excluded from the ranking until then because it fails the factor test.
3. Per-hour cost sensitivity using the measured FundingPips table, only for cells with exposure to London hours 19
   or 22. Today's measurement says the five 4h families have none on their best and at-bar cells and F7 has 3.4 to
   4.8 per cent in hour 19, so the sensitivity is narrow rather than programme-wide. Limits to state wherever it
   appears: five days of ticks in December, so quiet hours are stable and wide hours are a snapshot; gold and the
   index have only a single-instant screenshot, a lower bound rather than a mean.
4. Full 540-cell deep pass on any family with a cell at or above 3.052: F1 qualifies (2 cells). The selection rule
   was fixed before the statistics existed.
5. Holdout and walk-forward work for the one cell above the bar, which is the owner's call, not this task's.
