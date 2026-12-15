# REGISTER — F3 range compression, as its own wave

Frozen 2026-12-11 07:41, before any return in this wave was computed. Nothing here is a re-run of wave six.

## 1. Authorisation

Parent, 07:38:25: "F3 is authorised as its own wave, and the reasoning is that the threshold was a
specification error rather than a search. A cut placed below the first percentile of the distribution it
selects from is a broken definition, not a strict one, and fixing a broken definition before the run is
not the same as moving a threshold after seeing a result. The signal distribution carries no information
about returns, so deriving the cut from it leaks nothing. So: register F3 alone, with the cut fixed from
the measured distribution at the fifth percentile, stated as a number before the run, and with the
mechanism line unchanged. Keep n at 21 and 63, keep the conditional form, keep the 0.5 out of it
entirely. Add the window count requirement and the 200-window floor. Count it as a new wave with its own
cell count in the trial total."

## 2. What was wrong with 0.5

Measured on the SPX search segment before this register was written, on the ratio of n-session mean true
range to 252-session mean true range: the first percentile is 0.53 at n=21 and 0.63 at n=63, and the
ratio sits below 0.5 on 0.44% of sessions at n=21 and 0.00% at n=63. A cut below the first percentile of
its own distribution is a broken definition, not a strict one. 0.5 does not appear anywhere in this wave.

## 3. The cuts, stated as numbers before the run

Fifth percentile of the ratio, measured on the SPX search segment only (1988-01-04 to 2013-12-09):

- n = 21: cut = 0.6654
- n = 63: cut = 0.7500

Both numbers are computed from the signal distribution alone. They are applied unchanged to the Nasdaq
panel, so Nasdaq is a replication with the same numbers rather than a second tuning. The Nasdaq search
segment's own fifth percentiles are 0.6449 and 0.6906; they are not used, and the difference is what
makes the Nasdaq fire rate (6.19% and 8.17%) higher than the SPX rate (4.82% at both settings).

## 4. Signal, unchanged except for the cut

True range on day t = high minus low. Ratio = mean true range over n sessions / mean true range over 252
sessions. Long when the ratio is at or below the cut and the close is above its n-session mean; short when
the ratio is at or below the cut and the close is below its n-session mean; flat otherwise. Decision on
the close of the decision session, using data through that close only.

Mechanism line, unchanged from the wave-six register: a market absorbing information without moving is
coiling; realised range that contracts relative to its own year precedes expansion, and expansion more
often continues the side the price already sits on than reverses it. It is conditional trend, not
breakout, because the trigger is contraction plus position rather than a new extreme.

## 5. Sampling rule, and why it is part of this registration

Entry at the first session where the condition holds at or after the previous exit, exit h sessions later.
Non-overlap is preserved, and the condition is used at the rate it actually occurs.

Reason: on the fixed non-overlapping grid used in wave six, a 4.8% condition yields 65 windows at h=5, 15
at h=21 and 5 at h=63, so the family is untestable at every hold. Queued entry is the sampling rule that
makes a rare condition testable without overlapping windows. Measured window counts in the search
segments, before any return:

| venue | n | h=5 | h=21 | h=63 |
|---|---|---|---|---|
| SPX | 21 | 73 | 23 | 15 |
| SPX | 63 | 69 | 21 | 11 |
| NDX | 21 | 97 | 32 | 16 |
| NDX | 63 | 114 | 29 | 11 |

## 6. Grid and trial count

2 settings x 3 holds (5, 21, 63) x 3 sides (long, short, both) x 2 venues = 36 cells.
Trials before this wave 8,238; with this wave 8,274. Bar = two-sided 5% family-wise z at 8,274 trials =
4.5249, so 4.525. (Recorded for the record: the bar at 8,238 is 4.5240, which rounds to 4.52; wave six's
register wrote 4.53. Every wave-six cell was below 2.55 so no outcome changes, but the number was mine
and it was wrong by a rounding step.)

## 7. Panels, costs, dividends, controls

Panels, split dates, the 119-session NDX exclusion, the SPX implied-yield construction, winsorisation at
20bp, and the three spreads per venue are exactly as in the wave-six register and are not restated here.
Control: unconditional, same side, same hold, every non-overlapping window of the same segment, paying the
same dividend and the same cost. Excess = cell net minus control net, Welch t. Plain net t printed beside
it and never decides.

## 8. Qualification

Net excess Welch t at or above 4.525 in sample; own holdout same sign, at or above the bar, carrying at
least half the excess; the cell's window count printed with every row; long-side share of trades printed
for any qualifier. SPX and NDX agreeing is weak confirmation and is labelled as such.

## 9. Open decision, to be answered before the run: the 200-window floor cannot be met by this family

The parent instructed a 200-window floor. With the cuts above, the largest cell in this wave has 114
windows (NDX n=63 h=5) and the smallest has 11. Under a 200-window floor all 36 cells are excluded and the
wave has no testable cell at all, so running it would add 36 trials to the count and raise the bar for
every later wave in exchange for nothing.

The floor's purpose is to stop a t of 2.8 on four trades from qualifying. 73 windows is not four. The 200
number came from the walls table's weak-claim convention, not from a statistical requirement.

Recommendation: a floor of 50 windows for this wave, declared before the run, which keeps the four-window
case out and admits the h=5 cells at both settings on both venues (69 to 114 windows) and the NDX h=21
cells (29 to 32 windows fall below it and would be excluded). Everything below 50 is flagged and is not a
qualifier. The alternative, daily entry with overlapping windows and an overlap-adjusted t, reaches 300+
entries but breaks the independence that every t in this programme has relied on, and I do not recommend
it.

The run does not start until this is answered. If the answer is 200, the honest output of this wave is
that the family is untestable on daily index data and no cell is run.

## 10. Holdout

Both holdouts stay shut. If a cell clears in sample, the SPX holdout is opened once, that read is counted,
and it is reported as a read whether or not the cell survives.

## 11. Process rules in force

Register on disk and hashed before the first number. In-sample table closed, hashed and printed before the
holdout opens. Every number in a register, a report or a message comes from a line I have read.
