# Close book applied to US30, USTECH and WTI

## The answer

The rule does not transfer. Pooled over 276 trades the book nets -0.0192R a trade after the full exit spread, t -0.88. Nothing was re-tuned: same block, same entry, same exit, same stop, same charge as close_book_spec.md. Only the instruments changed.

The part that matters is the gross, because it does not depend on any spread assumption: -0.0011R pooled, with the three instruments disagreeing in sign (-0.0150, +0.0110, +0.0007). The four FX majors drift +0.0150R into their 17:00 New York roll. These three do not drift at all.

## Results

| instrument | trades | cost R | cost as % of 1R | gross R | net R | hit % | t (NW5) | stops |
|---|---|---|---|---|---|---|---|---|
| US30Cash | 92 | 0.0060 | 0.60% | -0.0150 | -0.0210 | 47.8 | -0.50 | 2 |
| USTECHCash | 92 | 0.0046 | 0.46% | +0.0110 | +0.0064 | 48.9 | +0.19 | 0 |
| WTI | 92 | 0.0437 | 4.37% | +0.0007 | -0.0430 | 39.1 | -1.18 | 2 |
| pooled | 276 | 0.0181 | 1.81% | -0.0011 | -0.0192 | 45.3 | -0.88 | 4 |

Every t in the table is Newey-West with five lags, the same convention as the FX book. On an iid standard error the pooled figure would read -1.07; the serial correlation in these daily series is positive, so the Newey-West variance is about 1.5 times the iid variance and the honest t is the smaller one. Neither is close to significant.

WTI is the cost story by itself: its spread is 4.37% of a trade's R, twelve times the FX majors' 0.0038 to 0.0132, against a gross of +0.0007R. US30 and USTECH cost 0.5-0.6% of R, comparable to FX, and still show nothing.

Tail, both marks, same definitions as the FX book: worst day -1.971R marked at the close and -2.369R marked on the intraday path, both on 2026-01-30. Ceilings 1.52%/R and 1.27%/R. Four stops in 276 trades, 1.4%, against 0.06% in the FX book: indices gap through a one-ATR stop about twenty times as often. The worst day in 92 index sessions is nearly as deep as the worst day in 2,137 FX sessions.

Resolution check, same rule on raw one-minute bars against the fifteen-minute resample: pooled -0.0191R against -0.0192R, hit 45.7% against 45.3%, worst day -1.972R against -1.971R. Nothing here is a bar-size artefact.

## What 92 sessions can and cannot establish

The file spans 2025-11-03 to 2026-11-06 but holds only about 104 distinct trading days, evenly spread at 8-9 per month: roughly a third of a year's sessions, not a year of them. After the twenty-day ATR warm-up that leaves 92 sessions per instrument, 2025-12-12 to 2026-11-06. Even coverage is good for regime spread; it does not turn 92 observations into 250.

It cannot rule the FX-sized edge in or out. The pooled standard error is 0.0179R, so the 95% interval on the mean is -0.0543R to +0.0159R, and the FX book's +0.0074R sits inside it. At 276 trades, the smallest edge that would clear a 3.02 bar is 0.0541R.

What it does establish: that the gross session drift is absent at the size it exists in FX. That is a statement about a 0.0150R effect measured on 92 sessions per instrument with a standard error on the gross of the same order as the net, and it is supported by three instruments that agree only in having no drift. What it also establishes, and needs fewer observations: the cost side, which is a property of each instrument rather than of the sample.

## Two caveats about the test itself

For these CFDs the daily break sits at 22:00-23:00 New York, not 17:00, so 17:00 is not their roll. The block covers the last hour of the US cash session and the first hour after the 16:00 cash close. WTI is weaker still: the CME close is 14:30 New York, so its window is not a close block at all. The FX book's mechanism is selling into a daily fixing; only US30 and USTECH here have a daily close near the window, and neither shows it.

The 15:00 New York entry bar is clean in this file: never the first bar after a gap (0 of 102 US30, 0 of 102 USTECH, 0 of 103 WTI), and its open sits at its own low 2.9 / 2.0 / 3.9% against an unconditional 3.6 / 2.0 / 6.3%.

## What this says about the FX book

It separates a currency effect from a session-boundary effect, and it comes down on currency. Two index CFDs with a real cash-session close and the oil settlement hour show no drift into their close at all. The FX majors do. Whatever is producing +0.0150R into the 17:00 New York roll in the four majors is not simply "the session ends here".
