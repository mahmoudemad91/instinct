# Pre-registration: Ranaldo FX time-of-day segmentation (clock family), cell 57

Version 1, frozen before the first run. Author: testing agent. Requested by main agent 11:20 EET 11 December 2026.
Source specification: Ranaldo, Journal of Banking and Finance 33(12), 2009; SNB Working Paper 2007-3.
Nothing in this cell had been executed at the time of writing. The only computation performed
before this document was the dispersion and sample-count calculation in section 9, which uses
unsigned absolute moves and counts and never the directional means.

## 1. What is being tested

The paper's claim: a currency depreciates during its own country's working hours and appreciates
during the counterpart country's working hours, because dealers absorb a one-sided clientele flow
and are paid for carrying the inventory until it reverses. The test is a break test, not a
replication: the paper's sample ends August 2005 and no post-2005 replication is known.

## 2. Universe

Six pairs, chosen because each has one unambiguous home window per leg:
EURUSD, GBPUSD, USDCHF, USDJPY, AUDUSD, NZDUSD.

Excluded before the run, with reasons:
- USDCAD: both legs sit in the same American session, so the mechanism gives no directional
  prediction for the pair.
- All crosses including EURJPY, which the paper does test as JPY/EUR: each leg has its own home
  window and the two effects partly cancel, so a cross is a different question and would be a
  second cell. It is left unspent deliberately.
- Indices and metals: no domestic-session interpretation.

## 3. Windows and directions (GMT)

Windows: Asia 00:00-04:00, Europe 08:00-12:00, US 16:00-20:00. Direction follows the paper's rule
that a currency depreciates during its own window:

| pair | Europe 08-12 | US 16-20 |
| --- | --- | --- |
| EURUSD | short | long |
| GBPUSD | short | long |
| USDCHF | long | short |
| USDJPY | flat (Asia instead) | short |
| AUDUSD | flat (Asia instead) | long |
| NZDUSD | flat (Asia instead) | long |

Asia window 00:00-04:00: USDJPY long, AUDUSD short, NZDUSD short.

Two trades per pair per day. Entry at the first minute's open of the window, exit at the last
minute's close. No stop, as the paper specifies. Flat between windows.

## 4. Risk unit (fixed before the run)

R = window P&L divided by the mean range of the SAME window over the previous 20 sessions
(requiring at least 14 valid sessions). The current window's own range is rejected as a
denominator because it is only known once the window has finished, which would put the outcome
inside the normaliser.

## 5. Cost

Primary: the register's standard spread table, one round turn per trade. EURUSD 0.8 pips,
GBPUSD 1.0, USDCHF 1.2, USDJPY 0.8, AUDUSD 1.0, NZDUSD 1.5. This is the same table every other
cell used, so the cell is comparable to them.
Sensitivity, reported and not decisive: 0.44 pip per round turn as specified in the source brief,
and the paper's own 4-pip break-even on EURUSD is reported as a further sensitivity.

## 6. Samples

- In-sample: 2002-01-01 to 2005-08-31, the paper's own end date.
- Out-of-sample: 2019-01-01 to 2025-12-31 on HistData, and 2019-01-01 to 2023-12-31 on Dukascopy
  where that second feed exists.
- 2006-2018 is neither and will not be used to support any claim.
- Declared data limitation: NZDUSD minute history on the primary feed begins 2005-08-12, so NZDUSD
  contributes nothing to the in-sample test. It is kept in the out-of-sample test and in the pooled
  full-sample figures.

## 7. Decision rule (all three required)

(a) In-sample pooled mean R positive and in the direction the mechanism predicts.
(b) Out-of-sample pooled mean R positive, on both feeds where both exist.
(c) The holiday control flips the sign on non-overlapping national holidays, on both sides of the
    split.
If (b) fails: one line in the report and the family is done.
If the out-of-sample point estimate is positive but smaller than the minimum detectable mean R in
section 9, the recorded answer is "cannot tell", not "works".

## 8. Secondary read, with its caveat

Direction stated before the run: the effect should be weaker in EURUSD than in the
narrow-investor-base pairs, so mean R should order NZDUSD, AUDUSD and USDJPY above EURUSD.
Caveat recorded in this document at the main agent's instruction: the paper tested CHF/USD,
JPY/USD and EUR/USD. For AUD and NZD the 00:00-04:00 GMT window is mid-session rather than their
home session, which in GMT runs roughly 22:00-06:00, so those two pairs are our extension of the
construction and not the paper's. A failure of the ordering in AUD or NZD is therefore weak
evidence against the mechanism. A failure of the holiday sign flip is decisive. The sign flip is
the test; the ordering is a secondary read and cannot rescue or condemn the family on its own.

## 9. Power, computed before the run from dispersion and counts only

Per-trade standard deviation of the outcome variable (window move over the 20-session range),
computed unsigned so no directional mean enters: 0.907.
Mean pairwise within-day correlation across the twelve daily pair-window slots: 0.065.
Design effect at twelve trades per day: 1.72, so the effective sample is trades divided by 1.72.
Minimum detectable pooled mean R at the register threshold |t| > 3.32:

| sample | trades | effective n | minimum detectable mean R |
| --- | --- | --- | --- |
| in-sample 2002-2005.08 | 7,090 | 4,124 | 0.047 |
| out-of-sample 2019-2025 | 21,127 | 12,287 | 0.027 |
| full 2002-2025 | 66,923 | 38,922 | 0.015 |

The out-of-sample test can detect 0.027R per trade at 80 percent power against the register
threshold. For scale, the paper's documented effect is of order 7.2 percent annualised, which over
a four-hour window is a small fraction of a percent of price, and the opening-range baseline in
this register earns 0.14 to 0.20R per trade. A real but modest clock effect will therefore land
inside the minimum detectable band and must be reported as "cannot tell".

## 10. Reporting requirements

Per-pair mean R and day-clustered t on both sides of the split, in addition to the pooled figure,
and a statement of which pairs carry the pooled number. The pooled mean alone is not acceptable
because with six pairs in one cell it can be carried by one of them.

## 11. Holiday calendar

Built from rule-based exchange calendars, not memory: NYSE for the US, LSE for the UK, TSE for
Japan, SIX for Switzerland, ASX for Australia, NZX for New Zealand, with their substitute-day
rules, restricted to the days tested. A day counts as non-overlapping when one exchange is closed
and the other is open. Every date the control uses is listed in the report so a wrong date is
visible. If a country's calendar cannot be sourced to that standard, its pairs drop out of the
control and the report says which.

## 12. Deviations

Any difference between what is executed and what this document says will be reported as a declared
deviation. The document will not be aligned to the result after the fact.
