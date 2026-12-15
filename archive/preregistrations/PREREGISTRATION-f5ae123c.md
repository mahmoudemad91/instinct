# Preregistration: the thirteen forward lines

Written 11 December 2026, before any line has a real row. `forwardA_arms_log.csv` does not exist
yet, so nothing below can have been fitted to forward data. This file is the commitment: what each
line is, what it is allowed to answer, what would count against it, and what would count as nothing
at all.

## Shared rules, applying to every line

1. ONE TAPE, ONE PASS. Every line is scored from the same tick session in the same run
   (`arms.py run --date D`). A line is never recorded on a different day or a different feed from
   its siblings, because the only comparison this record can support is a paired one.
2. TICK TAPE OR NO ROW. A Yahoo day writes nothing for any line. A pair whose tape is incomplete
   produces no rows and says why. A half-fetched day is unmeasured, never partial.
3. THE CONSTRUCTION IS FROZEN. Range window [08:00, 09:00) London, entry on the first breaking bar,
   stop at the opposite side of the range, clock exit 16:00, cost 0.47bp round trip. The only
   things any line moves are the three named in its row: range minutes, exit hour, gate.
4. NO RETIREMENT. A line is not dropped for looking bad. A row is replaced only when it was
   recorded off worse data (data_ok 0 -> 1) or a different feed.
5. AMBIGUITY IS FLAGGED, NOT HIDDEN. Where stop and exit sit inside one bar, the row carries
   ambiguity=1 and the resolution is a convention (stop first), stated as convention.
6. NO VERDICT BEFORE n=30 ON THAT LINE, and no verdict at all on a line whose t is under 2. Under
   n=30 the only thing reported is the count and the mean, labelled provisional.
7. THE UNIT OF OBSERVATION IS THE TRADE, and the t is day-clustered: two instruments breaking on
   the same morning are one bet, not two.

## The lines

| id | pair | range | exit | gate | the one thing it moves |
|---|---|---|---|---|---|
| bench | GBPUSD | 60 | 16 | on | nothing: the frozen book itself |
| gbpjpy_gate | GBPJPY | 60 | 16 | on | instrument, gate held on |
| usdjpy_gate | USDJPY | 60 | 16 | on | instrument, gate held on |
| gbpusd_nogate | GBPUSD | 60 | 16 | off | the gate, same instrument, same days |
| gbpjpy_nogate | GBPJPY | 60 | 16 | off | the gate on yen |
| usdjpy_nogate | USDJPY | 60 | 16 | off | the gate on yen |
| gbpusd_r30 | GBPUSD | 30 | 16 | on | range length |
| gbpjpy_r30 | GBPJPY | 30 | 16 | on | range length |
| usdjpy_r30 | USDJPY | 30 | 16 | on | range length |
| gbpusd_r15 | GBPUSD | 15 | 16 | on | range length, one step further |
| gbpusd_x15 | GBPUSD | 60 | 15 | on | exit hour, earlier |
| gbpusd_x17 | GBPUSD | 60 | 17 | on | exit hour, later |
| usdjpy_r90 | USDJPY | 90 | 16 | off | fill quality only (see below) |

## What each line may answer, and what would count against it

THE GATE PAIRS (gbpusd_nogate vs bench; gbpjpy_nogate vs gbpjpy_gate; usdjpy_nogate vs
usdjpy_gate). Question: does the prior_R gate add anything once the sample is forward rather than
in-sample? Expectation recorded now: the gate's in-sample contribution is small and it costs trade
count, so the honest prior is that the forward difference is within noise. Counts against the gate:
a negative paired difference with a day-clustered t beyond 2 at n>=30. Counts for it: the same with
a positive sign. Anything else is "no measurable effect in this window" and stays that way.

THE RANGE-LENGTH SET (r15, r30, r60 on cable; r30 vs r60 on the yen). Question: is the 60-minute
range a peak or just the middle of a gradient? The r15 line exists only to separate a peak from a
gradient: if 15 and 30 both beat 60 the shape is monotone and 60 is not a peak, if 30 beats 60 and
15 does not, the peak is near 30. Counts against 60: a paired improvement at both 15 and 30. This
set is the one most likely to be underpowered in a 60-day window; the report will say so rather than
declare a winner.

THE EXIT-HOUR PAIRS (x15, x17 vs bench). Question: is 16:00 the right time exit? Counts against
16:00: a paired difference at either side with t beyond 2. Note that x17 lengthens the tape window
by an hour, so it is also the line most exposed to a partial fetch.

usdjpy_r90. NOT A PROFITABILITY LINE. It exists to measure fill quality: how far live entries sit
from the level the model books, and how the +0.1024R the backtest gives this cell compares with the
+0.1457R gross the corrected panel gives it at n=2,549. Its tail is one trade every five months, so
a 60-day forward window will most likely contain none of the trades that carry the mean, and the
report will say that every time rather than reading a flat line as a failure of the edge.

## What the record will not do

It will not pool the lines into one number. It will not report a line's mean without its n and t.
It will not fill a cell that was not computed. It will not call a quiet week evidence for or
against anything, and it will not call an unmeasured week quiet.
