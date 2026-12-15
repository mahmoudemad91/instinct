# FORWARD RECORD HEADER: USDJPY opening-range cell, the volatility-scaled-stop arm, and the EURUSD reclaim arm

Opened 12 December 2026, before the first row. This header goes at the front of the record and is read
before any figure in it. Nothing here changes the frozen specification; it states what the record will be
compared against and on what basis.

## The figure this record is measured against, and the range it sits in

The record runs on the basis of **section 7 of the frozen specification**: commission `0.0106 x P` pips per
round turn plus 0.3 pips of slippage on stop exits. That is not the basis the historical headline was
computed on.

| basis, 2016-2025, n 2,433 | gross | cost | net | t |
|---|---|---|---|---|
| flat 1.164 pips, no slippage (the historical headline) | +0.1510R | 0.0634R | +0.0876R | 2.93 |
| **section 7 as written, the basis of this record** | +0.1510R | 0.0760R | **+0.0749R** | **2.49** |
| section 7, 2023 excluded (n 2,294) | +0.1470R | 0.0763R | **+0.0707R** | 2.28 |

**The comparison figure is +0.0749R per trade at t 2.49, and the honest 2016-2025 range is +0.0707R to
+0.0749R**, the lower end being what the window gives when 2023, which is only 45 percent present in the
source archive, is excluded.

**The record runs on every session that exists, as registered. No window was trimmed to raise the number,
and no year was excluded to raise it either.** The excluded-2023 figure is recorded so a reader can see the
sensitivity; it is not the number the record is judged against.

## What the record contains

Two arms, one row per London session, both written from the same pull on the same sessions:

- **The cell arm**, frozen specification sections 1 to 8 unchanged, stop at the opposite extreme of the
  90-minute range.
- **The mechanism arm**, identical in every respect except the stop distance, which is `1.5 x ATR60`
  (Wilder ATR14 of 60-minute bars, read from the last bar that closed before the entry minute). Registered
  as a mechanism test, not an edge candidate: its count is 40 bets per 60 days against a floor of 80, so it
  cannot reach the Sharpe bar in useful time whatever its cost ratio does. What it is for is the cost
  measurement, which is falsifiable in months rather than years.

**A third arm was added on 12 December 2026, before the first row existed**, under
`prereg_forward_two_arm_12dec.md` (sha256 ea48dd0cbc83ebe5c55fd9fc29c0f81a56b1f052d6c3bb0c96a647e192fb6982):

- **The reclaim arm**, EURUSD, rule verbatim from `SPEC_eurusd_arm.md` section 3, one position at a time,
  charged the measured hourly spread plus 0.6 pips commission plus 0.3 pips of slippage on stop exits.
  Comparison figures +0.0863R at t 2.73 over 2005-2025 and +0.0741R at t 1.59 over 2016-2025.

The record reports **three series**, each as its own registered object: the cell alone, the reclaim leg alone,
and the **combination**, defined as the sum of the two arms' realised R on each London calendar day at the same
risk per R, with its own drawdown, size and months computed from that summed series and not from the two
curves separately. Historical combination on the corrected basis, 2016-2025: worst drawdown -34.5R,
drawdown-bound size 0.232% per R, 19 to 20 months to +8% and 31 to 33 to both phases, against the cell alone
at -39.4R, 0.203% per R, 26.1 and 42.4 months.

## The weak half, written into the header rather than noted beside it

**The reclaim leg's recent decade is +0.0741R per trade at t 1.59, below the single-hypothesis bar of 1.96.
Its earlier decade is +0.0953R at t 2.22. The halves agree in magnitude and disagree in significance, which
reads as power rather than decay, but the combination inherits the weaker half and a reader of this record must
know that one of its two arms arrives with a recent half that would not stand on its own.**

If the forward record confirms the combination, that weak half is a power statement and the record resolves it.
If the forward record contradicts the combination, the weak half is the explanation, and we will have had it in
writing beforehand. Either way the sentence stays at the front of the record.

The power of the formal test, stated before the first row: the reclaim arm alone has about 86 trades in three
years and detects 0.208R per trade at 80 percent power against an expected 0.074R, so **its own test cannot
confirm it and a null on that series refutes nothing**. The combination detects 2.69R a month against an
expected 1.80R, which is roughly a coin flip even if the future is exactly as good as the past.

**Erratum, 12 December 2026, carried here because the pre-registration is hashed and is not edited.** The
sentence above states the reclaim arm's trade rate as about 86 trades in three years, which implies 28.7 a
year. The record's own count is 678 legs over 20.9 years, which is **32.4 a year and 97 trades in three
years**. The detection threshold printed above, 0.208R, is the value that follows from 97 trades at a per-trade
sd of 0.822R and the 2.487 multiplier the document uses elsewhere; the rate input of 28.7 a year would have
given 0.220R. So the arithmetic is right and the stated input was wrong. **The conclusion is unchanged either
way: 0.208R and 0.220R are both about three times the 0.074R edge being looked for, and this arm's own test
cannot confirm it in three years.** `prereg_forward_two_arm_12dec.md` is untouched at ea48dd0c. The
combination's line, 2.69R against an expected 1.80R, reproduces exactly and needs no erratum. Ledger T1015.

Files: `paper_orb_volstop_usdjpy.csv` (both cell arms, row per session), `paper_reclaim_eurusd.csv` (reclaim
arm, row per trade), `paper_series_three.csv` (the three reported series, row per day), `paper_data_log.csv`
(one line per pull with the sha256), engines `orb_volstop_paper.py` and `reclaim_A.py`.

## Data protocol, unchanged

One pull per completed calendar month from the same archive family as the panel, pulled once, sha256 logged
with the pull timestamp. **No re-pull, no repair, no backfill, no substitution of a better price.** A month
whose first pull fails stays missing and its sessions are recorded MISSING, never filled in later. The
record starts with December 2026, the first month completing after the freeze. Months published before the
freeze are a separate retrospective check and are never pooled with it.

## Review points and stopping rules

Descriptive looks on the first business day of each month from 1 February 2027: n, mean net R, cumulative R,
peak-to-trough drawdown, worst trailing 30-trade sum, running t. **The one formal test is 1 January 2030**, a
one-sided t-test of mean net R above zero at alpha 0.05. At the measured sd of 1.473R that detects 0.109R per
trade at 80 percent power; a null result then does not refute a 0.0749R edge, it fails to confirm it.

Stopping rules, any one ends the run: S1 drawdown above 43.3R; S2 any trailing 30-trade sum below -21.6R;
S3 running t of -2.0 or lower at n of at least 200; S4 more than five consecutive sessions missing inside a
pulled month, which suspends rather than stops. If S1 to S3 fires the rule is failed and no re-parameterisation
is permitted.

## Three defects a reader of this record must know about

1. **2023 is half missing in the source archive for every instrument**, hours absent inside days rather than
   whole days absent, differing by instrument, identical in the original and the repaired panel. It costs
   this cell 139 traded sessions against 254 in a normal year. Open as a supplier question, not a strategy
   finding: ledger T991 and T993.
2. **The historical headline and this record are on different cost bases**, as the table above shows. Every
   statement of what the cell is worth from 12 December 2026 uses +0.0749R at t 2.49.
3. **The reclaim arm's edge is carried by its depth filter, and that filter is a replication failure, not a
   caveat.** Added 12 December 2026, before the first row. The same rule at the same threshold was tested on two
   more instruments and did not work: that is the claim, and it is stronger than thin evidence. Upside sweeps on
   EURUSD split at 10bp of depth:
   below it the mean is -0.22R and -0.09R in the two buckets under 10, above it every bucket is positive except
   one, so the cut is a step rather than a knife edge and the correlation of depth with net R is +0.11. But at
   the same rule and the same threshold, EURUSD is +0.114R while **GBPUSD is -0.032R at t -0.96 and USDJPY is
   -0.016R at t -0.50**. Three instruments tried, one positive, which puts the applicable bar at about 2.39
   rather than 1.96; the full-span t of 2.73 clears that marginally and the 2016-2025 t of 1.59 clears nothing.
   The arm is registered and unchanged, and this record is the instrument that settles the question. A reader
   should hold the arm's prior as lower than its headline t suggests. Ledger T1013.
