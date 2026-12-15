# PRE-REGISTRATION: the forward record gains a second arm and a combination series

Written 12 December 2026, **before the first forward row exists**. The record has zero rows; this is the only
moment at which an arm can be added at no cost. Adding it later would mean either restarting the clock or
comparing a one-year arm against a two-year one, and both are worse than acting today.

Nothing here changes the frozen specification (`68c638af`, section 14 `ac9d8c82`) or the existing header
(`paper_record_header_12dec.md`, `6ef1eb6d`). It adds to them.

## 1. What is added

The record keeps the two arms it had: the **cell arm** (the frozen USDJPY opening-range cell) and the
**mechanism arm** (the same cell with a 1.5 x ATR60 stop, a cost measurement and not an edge candidate).

It gains a third arm: the **reclaim arm**, EURUSD, rule verbatim from `SPEC_eurusd_arm.md` section 3.

And it reports **three series**, each as its own registered object:

1. **The cell alone.** The frozen cell at the section 7 basis. Comparison figure +0.0749R per trade at t 2.49,
   n 2,433, 2016-2025, with the honest range +0.0707R to +0.0749R.
2. **The reclaim leg alone.** Section 3 rule, single position, at the basis in section 3 below. Comparison
   figures +0.0863R at t 2.73 over 2005-2025 (n 678) and +0.0741R at t 1.59 over 2016-2025 (n 287).
3. **The combination.** Defined here once and not assembled afterwards: on each London calendar day, the sum
   of the cell's realised R for that day and the reclaim leg's realised R for that day, both taken at the same
   risk per R, with the drawdown, the drawdown-bound size and the months computed from that summed series and
   from nothing else. It is reported as its own series with its own drawdown and its own size, because a
   combination assembled retrospectively from two separately fitted curves is a new object that was never
   registered.

The combination's historical figures, on the corrected basis over 2016-2025: worst drawdown **-34.5R**,
drawdown-bound size **0.232% per R**, **19 to 20 months** to +8% and **31 to 33 months** to both phases,
against the cell alone at -39.4R, 0.203% per R, 26.1 and 42.4 months.

## 2. The reclaim arm's rule, verbatim from `SPEC_eurusd_arm.md` section 3

One-minute bars, London time. Session 08:00 to 15:59 Europe/London; a session with fewer than 400 one-minute
bars is skipped and also resets the previous-session reference. Prior level: the high H1 and low L1 of the
previous qualifying session inside the same 08:00-16:00 window. Sweep: the first bar of today's session whose
high is above H1 or whose low is below L1. `above` is true when `high - H1 >= L1 - low` at the sweep bar.
Reclaim: the first bar at or after the sweep bar whose close is strictly inside the prior range. At least one
bar must remain after the reclaim bar. Entry at that close. Risk is the distance from the entry to the sweep
extreme over the sweep-to-reclaim window; stop one risk distance away on the sweep side; target 1R; stop and
target tested only from the bar after the entry bar; exit at the close of the last bar before 16:00. Never
held overnight. Depth filter `(extreme - H1)/entry*1e4 > 10`, which as signed keeps upside sweeps only, so the
leg is short only.

One position at a time, verified on the historical list: no leg enters before the previous one exits.

## 3. Cost basis for the reclaim arm, frozen here

Charged once per trade, in R by dividing by that trade's risk: the programme's measured hourly spread table at
entry hour plus exit hour, **0.6 pips of commission**, and **0.3 pips of slippage on stop exits only**, the
last being the convention the frozen specification uses for the cell and which the historical reclaim figures
did not charge until today. That is the basis of +0.0863R, and it is the basis this record runs on. Slippage
costs 0.0033R per trade historically and 25 percent of legs exit on the stop.

## 4. What a reader must know before the first row: the F4 firing

**The reclaim leg's recent decade is +0.0741R per trade at t 1.59, below the single-hypothesis bar of 1.96.
Its earlier decade is +0.0953R at t 2.22. The two halves agree in magnitude and disagree in significance, so
this reads as power rather than decay, but the combination inherits the weaker half and a reader of this record
must know that one of its two arms arrives with a recent half that would not stand on its own.**

If the forward record confirms the combination, that weak half is a power statement and this record resolves
it. If the forward record contradicts the combination, the weak half is the explanation and we will have had it
in writing beforehand. Either way the sentence stays at the front of the record.

## 5. Evaluation, and the power to say anything

Descriptive looks on the first business day of each month from 1 February 2027, for all three series: n, mean
net R, cumulative R, peak-to-trough drawdown, worst trailing 30-trade sum, running t.

**The one formal test is 1 January 2030**, one-sided at alpha 0.05, on each of the three series separately.

The power is stated now so that a null result then cannot be read as a refutation:

- **Reclaim leg alone**: about 28.7 trades a year, so about 86 trades in three years. At a per-trade sd of
  0.822R that detects **0.208R** per trade at 80 percent power. Its expected edge is **0.074R**. So this arm's
  own formal test cannot confirm it in three years, and a null on this series alone refutes nothing. It is
  registered because the record needs the arm's rows, not because the arm can pass on its own.
- **The combination**: mean +1.797R a month with a monthly sd of 6.49R over 2016-2025. Over 36 months that
  detects **2.69R** a month at 80 percent power against an expected **1.80R**, which is roughly a coin flip
  even if the future is exactly as good as the past. That is the honest state of a three-year record and it is
  written here rather than discovered in 2030.

## 6. Stopping rules for the new arm

Any one ends the reclaim arm and leaves the cell arm running:

- **R1**: peak-to-trough drawdown above **14.5R**, which is 1.1 times its historical worst of -13.2R.
- **R2**: any trailing 30-trade sum below **-8.0R**, 1.1 times its historical worst.
- **R3**: running t of -2.0 or lower at n of at least 200.
- **R4**: more than five consecutive sessions missing inside a pulled month, which suspends rather than stops.

If R1 to R3 fires the arm is failed and no re-parameterisation is permitted. The cell arm's own stopping rules
S1 to S4 are unchanged.

## 7. Data protocol, unchanged and extended

One pull per completed calendar month from the same archive family as the panel, pulled once, sha256 logged
with the pull timestamp. No re-pull, no repair, no backfill, no substitution of a better price. A month whose
first pull fails stays missing and its sessions are recorded MISSING. The reclaim arm reads EURUSD one-minute
bars from the same family, with the 2023 splice from the FXCM export that section 6 of its specification
already registers as part of the construction rather than as a repair. The record starts with December 2026.

## 8. What would falsify the portfolio claim

The claim being registered is narrow: that two families with a measured correlation of +0.117 on 265 overlap
days, standard error 0.061, produce a combined drawdown shallower than either arm's binding constraint and a
route shorter than the cell's. It is falsified if the combination's realised drawdown exceeds -39.4R, the
cell's own, because then the second arm is adding risk rather than diversification; or if the combination's
realised correlation on the record's own rows exceeds 0.3, the registered kill line.

## 9. Scope

2016-2025 is development data at programme level. Nothing in this record is out-of-sample, no confirmation is
claimed by the historical figures quoted here, and the record's purpose is to produce the evidence that would
be. A pass at 1 January 2030 would be a first confirmation, not a proof.
