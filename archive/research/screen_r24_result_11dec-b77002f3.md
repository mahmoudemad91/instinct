# Low-turnover, non-beta screen, R24-R27: result

Register `REGISTER_screen_r24.md`, SHA-256 `5d84ce993aac4eba0633bf5f7894f19f521ae68cdfe40764cce56b473809d9cc`,
frozen 06:38 EET before any return in this screen was computed. Four candidates, one run, nothing
varied. Trial count 6,674 to 6,678.

## Headline

**The screen produced nothing. All four candidates fail, and three of them fail by a wide margin.**
The best is R24 at Welch t 1.27 against a bar of 4.5.

| R## | rule | tape | n | gross | cost | net | t | control | excess | Welch t | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24 | turn of the month, last session to third session of next month | NDX daily 1994-2025 | 383 | +41.92 | 20.62 | +21.31 | 1.31 | +19.45 gross / -0.46 net | +21.77 | **1.27** | rejected: excess is a quarter of what the bar needs, and the entry mix is 43% Friday against a 20% control |
| R25 | the session before a market closure | NDX daily 1994-2025 | 287 | +12.60 | 12.99 | -0.38 | -0.04 | +6.65 gross / -7.43 net | +7.05 | **0.78** | rejected: net is zero before any control is applied; cost eats the whole effect |
| R26 | 12-month time-series momentum, monthly | NDX daily 1994-2025 | 304 | +164.95 | 70.49 | +94.46 | 2.74 | +131.24 gross / +58.98 net | +35.48 | **0.72** | rejected: the excess over unconditional months is 35bp at t 0.72, and 70bp of the 165 is cost |
| R27 | new 52-week high at month end, hold the next month | NDX daily 1994-2025 | 34 | +99.19 | 71.75 | +27.44 | 0.34 | +131.24 gross / +58.98 net | -31.54 | **-0.36** | rejected: 34 trades in 32 years, and the sign is negative; too few to say anything |

All four are in basis points per trade, net of his spread and his swap. Bar 4.5 on the Welch t of the
net excess. Nothing came within 3.2 of it.

## What the controls say, which is more interesting than the candidates

The control lines are the finding here.

- A random **three-session** hold over 32 years returns **+19.45bp gross and -0.46bp net** after his
  spread and swap. The unconditional drift on a three-day hold in the NASDAQ-100 is exactly consumed
  by his cost. That is the same wall every high-turnover book hit tonight, measured from the other
  side.
- A random **single-session** hold returns **+6.65bp gross and -7.43bp net at t -3.85**. One day in
  the index, at his cost, is a guaranteed loss of about 7bp.
- A random **month** returns **+131.24bp gross and +58.98bp net**. Only holds of a month or more
  clear the spread and the 7.33% swap, and then only because the index rose 25-fold over the sample.

So the constraint that killed tonight's candidates is now stated in a form that generalises: at this
broker's spread and swap, the minimum viable holding period on a NASDAQ-100 long is measured in
weeks, and the drift available at that horizon is ordinary beta.

## Method 9.1, implemented and checked against the document

The parent sent the method document after the register was frozen. Section 9.1 requires the
unconditional control to use the same window and the same entry and exit, to be non-overlapping, and
to report the pair count as part of the result. The controls as built already do all three: every
window is the same length as its candidate, windows do not overlap (three-session holds stepping three
sessions; single sessions; month-end to month-end), and the pair count is in the table. **No rebuild
was needed.** The weekday mix printed below is the parent's addition to 9.1, not a requirement of the
document itself.

Entry-weekday mix, candidate against control:

| | Mon | Tue | Wed | Thu | Fri |
|---|---|---|---|---|---|
| R24 candidate | 13% | 14% | 14% | 15% | **43%** |
| R24 control | 19% | 20% | 21% | 20% | 20% |
| R25 candidate | 5% | 6% | 17% | 18% | **54%** |
| R25 control | 19% | 21% | 20% | 20% | 20% |
| R26 candidate | 12% | 14% | 14% | 15% | 44% |
| R27 candidate | 12% | 21% | 9% | 18% | 41% |
| R26/R27 control | 13% | 14% | 14% | 15% | 43% |

Both calendar candidates fire mostly on Fridays, which is what a month-end and a pre-holiday rule
must do. Neither excess survives that observation: R24's +21.77bp is a Friday-heavy subsample of
three-day holds, and the Friday share of the control is a fifth. If anything the mix makes the
result weaker, not stronger, because it means the candidate is a thinly disguised weekday bet and
the weekday bet was ruled out of scope earlier tonight.

## What the sample cannot support

**Can support:** nothing. The four candidates were run once on a fixed tape at a bar derived from the
programme's own trial count, and none of them produced an excess that a fourth of the bar would have
accepted.

**Cannot:** any of them is disproven either. R24 at +21.77bp of excess on 383 trades has a standard
error of 17bp, so its interval runs from -12 to +55bp. R27 at 34 trades is not evidence of anything.
These are uninformative, not negative.

**Holdout:** none. Every number is in sample on this tape against the whole of tonight's other work
and out of sample against nothing.

## Data defects, stated rather than footnoted

- The tape is a **price index**, so the long side understates total return by roughly the dividend
  yield, about 1.8% a year. Not corrected. It applies to candidate and control alike, so the excess
  is barely affected, but every net level here is conservative for a long position.
- The 292 weekday non-sessions include **9/11 (four days) and Hurricane Sandy (two)**. R25 treats
  them as closures, which is right for its mechanism and is the only treatment it has.
- **Daily closes only.** There are no opens in this series, so every entry and exit is a close and
  the execution assumption is a single print at the bell.
- FRED republishes the official index close. The 1994-1999 portion was not independently reconciled
  tonight; the only feed check available is the 2019-2025 overlap against his own tape, which agreed
  at 0.9911 on daily returns.

## Where this leaves the programme

Six cells tonight, six failures, and the failures now have a shape: cost kills anything that trades
often, and the drift that survives cost is beta. The screen was built to find the region between
those two and did not find it. That is the honest answer to "find our edge" on this tape, and it is
worth more than a candidate that passed a bar of 3.3.

---
Files: `screen_r24_summary.csv`, `screen_r24.py`, `REGISTER_screen_r24.md` + `.sha256`.
