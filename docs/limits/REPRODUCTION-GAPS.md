# What cannot be reproduced, and what a reader must know first

This file exists so that nobody tries to redo a single trade from this repository and only then
discovers they cannot. It is a list of gaps, not excuses: each line says what is missing, what it
would take to close, and what it means for the results above it.

## 1. The per-trade file cannot reproduce a single trade

**The gap.** `results/book/book4_rebuilt_full.csv` records the trade-level inputs and outcomes the
simulation consumed, but it does not record **entry price, stop price, exit timestamp or exit price**.
Those values exist inside the engine, which computes them and does not write them out.

**What this means.** The file can be used to re-run the account simulation, because that needs the R
outcome, the date and the cost. It cannot be used to check whether any individual trade was entered,
stopped or exited correctly. A reader who wants to verify one trade against the price data cannot do
it from this repository, and must not assume the file is a complete trade record.

**What would close it.** A small engine change that writes the four fields per trade, followed by a
re-run that reconciles the new file against this one on every row the two share. That change was
deliberately not staged while independent reviewers were reading an audit that describes the engine as
it stands, because editing the engine mid-review would break the audit's own claim. It is the first
thing to run when the research freeze lifts, ahead of any new hypothesis.

**Status: open, and named as a reproduction requirement rather than a limitation.**

## 2. Exit type is a constant, so a port cannot be reconciled by exit

The `exit_kind` column reads "trailed" on every row of every cell. It carries no information. A
reimplementation cannot be checked against this file by exit type, only by count and by R.

## 3. No time of day anywhere

No trade stream carries a time of day, so the platform's daily reset hour (21:00 UTC in summer, 22:00
in winter) cannot move a breach count, and a close that happened after the boundary is filed one day
early. Every daily-loss figure in this repository rests on date-only data.

## 4. The intraday path is an approximation

Before 2026 there is no intraday path for gold, so three of the four book cells are simulated on a
trade-level approximation: one adverse excursion per trade, not a tick path. Every gold result is
approximate and is labelled as such where it appears.

## 5. The entry bar is unresolved

A quarter to a half of the book's trades enter and stop out on the same recorded day (23.4 percent for
gold A3, 50.4 percent for Nasdaq A3, full history). Whether that is legitimate depends on where the
entry sits inside the bar, which the trade files cannot show, because they record dates and no prices.

## 6. The frozen baseline was developed with knowledge of the full history

A paired comparison still measures an increment correctly, but the absolute level of the control is
optimistic and is labelled so wherever it appears.

## 7. Statistical inference is plain, not dependence-aware

Every t is a one-sample t on trades that overlap and cluster. No block bootstrap, no cluster-robust
standard error. The programme says so in its own audit and ranks it the biggest weakness. Any reader
who recomputes a t with a dependence-aware method should expect a wider interval, never a narrower
one.

## 8. The cost model is a vendor figure

1.06 basis points round turn, never measured against the account's real fills. Halving it raises t by
at most 0.20 and changes no verdict; doubling it does not either.

## 9. The minute data is not here

683 MB of public vendor files. [data/README.md](../../data/README.md) names the instrument-years and
the rebuild path. Without the data, the code runs and produces nothing.

## 10. One vendor file is known to be broken

GRXEUR contains a scale break on 15 June 2020 and is excluded from every pooled figure. The integrity
check that would catch the same defect elsewhere was run on none of the other twelve instruments, so
the possibility is unquantified rather than ruled out.

## 11. The two independent implementations are not in this repository

Every rule in the programme was written twice, by different code paths, and had to agree trade by
trade before any number counted. **Those two implementations are not here.** The engine, the loader
and the scripts in [code/engine/](../../code/engine/) are present; the family modules and the shape
modules that carry the two versions of each rule are not, and neither is the independent AUDJPY
reproduction.

What this means for a reader: the gate's own evidence is absent from this repository. You can read
that the gate was applied and what it required, and you cannot re-run it. Until those files are added,
treat the gate as documented rather than reproducible.
