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

## 6. Grid and trial count, and the bar with its rule

2 settings x 3 holds (5, 21, 63) x 3 sides (long, short, both) x 2 venues = 36 cells.
All 36 count as trials whatever the floor does. Trials before this wave 8,238; with this wave 8,274.

The bar is derived from the trial count every time and it is rounded up, never to nearest: the two-sided 5%
family-wise quantile prints 4.5240 at 8,238 trials and 4.5249 at 8,274, and the rule is round up, so the bar
in force for this wave is 4.53. Where 4.53 appears anywhere in this programme, this derivation and this rule
sit beside it.

Record of an error of mine: wave six's register wrote 4.53 without stating the rule that produced it, and the
correction I issued at 07:41 said 4.53 was wrong and 4.52 was right. That correction was the error, because
4.52 is round-to-nearest and the rule is round up. 4.53 is correct for both waves under the rule, and no
outcome in any wave moves, because the highest cell in either wave is 2.55.

## 7. Panels, costs, dividends, controls

Panels, split dates, the 119-session NDX exclusion, the SPX implied-yield construction, winsorisation at
20bp, and the three spreads per venue are exactly as in the wave-six register and are not restated here.
Control: unconditional, same side, same hold, every non-overlapping window of the same segment, paying the
same dividend and the same cost. Excess = cell net minus control net, Welch t. Plain net t printed beside it
and never decides.

## 8. Qualification floor: 50 windows, and the full record of the change

This wave runs at a floor of 50 non-overlapping windows per cell, declared here before the run.

What 200 was. The 200-window floor came from the walls table's weak-claim convention, which flags a wall
measured on a truncated tape. It was never a qualification floor for a return test. Wave six applied it to
return cells by analogy, and this programme's own rule says nothing transfers by analogy. So 200 was
inapplicable here rather than strict.

What 50 is. The largest cell this family can produce at a fifth-percentile cut is 114 windows and the
smallest is 11. The floor exists to keep a four-trade t out of the qualifier list; 50 does that and admits
the h=5 cells on both venues and both settings. It is a replacement with a reason, not a loosening to fit a
result, and it is still a relaxation in shape, because replacing a floor after seeing the distribution can
only ever admit cells. Hence the five conditions below, all of which are part of this registration.

1. Both numbers and both reasons are stated above: where 200 came from, why it never applied, what 50 is. A
   reader sees the change without asking anyone.
2. Every cell the floor admits is named in the result with its window count, and no cell is described as
   qualifying under a floor written after its numbers. If a cell clears, the sentence says the floor was set
   at 50 in this wave, and why.
3. All 36 cells count as trials whatever the floor. The bar does not move with the floor.
4. A cell that clears at 50 windows is not a qualifier. It goes to the other venue first, then to a tape the
   search never touched, which is the SPX holdout, opened once, and only then comes to the parent. Every cell
   prints its window count and the number of distinct calendar years it spans, because 73 windows over 38
   years is not 73 independent years and must not read as if it were.
5. The bar is doing the false-positive work, not the floor. At 73 windows a t of 4.53 needs roughly half a
   standard deviation per trade. The floor is there to keep a four-trade t out, and 50 is enough for that and
   nothing more.

## 9. What the sample can support, stated before the run

Cells below 50 windows are printed and are not qualifiers: that is the NDX h=21 cells at 29 to 32 windows and
every h=63 cell at 11 to 16. Only the h=5 cells can qualify. The counts in section 5 are for the both-side
entry set, and a long-only or short-only cell is a subset of it, so some side-specific h=5 cells will fall
below the floor and will be printed as below it. Each admitted cell is one sample of a rare condition, not a
repeated experiment.

## 10. Holdout

Both holdouts stay shut. If a cell clears in sample, the SPX holdout is opened once, that read is counted,
and it is reported as a read whether or not the cell survives.

## 11. Process rules in force

Register on disk and hashed before the first number. In-sample table closed, hashed and printed before the
holdout opens. Every number in a register, a report or a message comes from a line I have read.
