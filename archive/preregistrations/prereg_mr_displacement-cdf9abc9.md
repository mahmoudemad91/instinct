# Pre-registration: displacement reversal (a mean-reversion family with no session extreme)

Written 9 Dec 2026 08:17 EET, BEFORE the single cell was run. Mandate: main, 9 Dec 2026 08:15,
direction one. Screen: ledger T645, with the null corrected to a sign flip (T647).

## What it is and why it is a different family
The reference is a ROLLING DISPLACEMENT, not a session level. No prior-session high, no opening
range, no round number, no VWAP, no 16:00 fix. The bet is that an unusually large short-horizon
move partially retraces.
IT IS SYMMETRIC BY CONSTRUCTION: a large up move is sold and a large down move is bought, with the
same threshold and the same rules in both directions. There is no short-only asymmetry, so the
EURUSD result that killed the reclaim cannot be reproduced here by construction.

## The plainest expression, run first on its best instrument
Instrument: EURUSD, on the argument that the most liquid pair has the tightest cost per unit of
risk and the strongest microstructure reversion. This is the cell that decides whether the family
is worth a grid.
Definition, all on one-minute London bars, entries only inside 08:00-16:00 and exits before 16:00:
- displacement d = close - close 15 minutes earlier;
- scale s = mean of |d| over the previous 20 sessions (9,600 bars), computed with a shift so the
  current bar is excluded, and no value taken from the future;
- signal when |d| >= 3 x s: sell at the close if d > 0, buy at the close if d < 0;
- risk unit = |d| itself, so a full retracement of the move is +1R and a further move of the same
  size is -1R. Target +1R, stop -1R, and a time exit after 60 minutes, whichever comes first;
- non-overlapping: no new entry while a trade is open;
- cost: measured spread at the entry hour plus measured spread at the exit hour plus 0.6 pips
  round-turn commission, all divided by the risk unit. EURUSD is the one instrument where the
  hourly table is a measurement rather than a proxy.

## What decides whether the family continues
The single cell must show a POSITIVE MEDIAN net R on held out 2016-2025, and it must be positive
after the best 1 percent of trades is deleted. If it does not, the family stops here and the cell
is a ledger row. Mean alone does not carry it: a positive mean with a negative median is the
trend-day pattern this mandate exists to replace.

## If the single cell passes
Then, and only then, a pre-registered grid: k in {2, 3, 4}, horizon in {30, 60, 120} minutes, the
same rules, decision cell named in advance, instruments fixed in advance, one cell per instrument,
no pooling, sign-flip null percentile reported for the decision cell, frequency reported per cell
with the book gate at 15 or more trades per 60 calendar days. If the plainest expression fails on
EURUSD there is no grid.
