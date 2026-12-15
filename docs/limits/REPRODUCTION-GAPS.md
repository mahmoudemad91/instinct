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

## 10. Two vendor data defects are known

Both were found by checks of the minute panel rather than by anything in the analysis code, and both
are stated here with what they do and do not invalidate.

### 10.1 The GRXEUR scale break

The GRXEUR file moves from 3065 to 16429 between consecutive H4 bars on 15 June 2020, a single-bar log
return of 1.37, and produced a 1.05R artefact before it was caught by eye. GRXEUR is excluded from
every pooled figure in this repository. What remains open is that the same defect could exist
undetected in another instrument: the check that would catch it is the maximum single-bar log return
per instrument, and it has been run on GRXEUR only, and only after the artefact appeared.

### 10.2 The 2023 session thinning

Found by a check of the minute panel, run by the agent that holds the panel on freshly fetched vendor
files, so the figures here are that check's work rather than the programme document's own.

The hole runs from February to July 2023, deepest in April and July at about a third of each month's
bars missing, and it is gone by August. It is not a contiguous gap: the longest 2023 gaps are ordinary
holidays, so this is thinning inside those six months rather than a clean block. It is
session-specific. Bars by London hour for February to July 2023 run at 0.98 to 0.99 of the 2022 and
2024 average for hours 00 to 10, and at 0.51 to 0.63 for hours 11 to 23: Asian and European morning
are intact, and the US session and the evening are gutted.

What it invalidates: it removes trades rather than degrading them, because every cell in the book
enters in the US session. That is why 2023 trade counts are 113 and 115 against roughly 195 to 200 in
neighbouring years. The surviving days are not worse: daily R over the clean months of 2023 is +0.0561
over 155 days, between 2022's -0.0693 and 2024's +0.0823. What it does not invalidate: any conclusion
drawn from 2015 to 2022 or from 2024 to 2025, and any H4 family result that does not depend on session
timing. What it weakens: the 2023 contribution to every session-based shape, 91 to 101, and to the
opening-range family F6.

## 11. The two independent implementations are not in this repository

Every rule in the programme was written twice, by different code paths, and had to agree trade by
trade before any number counted. **Those two implementations are not here.** The engine, the loader
and the scripts in [code/engine/](../../code/engine/) are present; the family modules and the shape
modules that carry the two versions of each rule are not, and neither is the independent AUDJPY
reproduction.

What this means for a reader: the gate's own evidence is absent from this repository. You can read
that the gate was applied and what it required, and you cannot re-run it. Until those files are added,
treat the gate as documented rather than reproducible.
