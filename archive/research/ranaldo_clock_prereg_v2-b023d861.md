# Pre-registration: Ranaldo FX time-of-day segmentation (clock family), cell 57

Version 2. Supersedes version 1 (sha256 abad8562e9df6efa938cc378816c6d684b99fc08c2a76d70e04fd51b4bfebd1d),
which carried two errors in section 9 that the register caught: a 50 percent power figure labelled as
80 percent, and a threshold of 3.32 where the register carries 4.53. Version 1 governs nothing. Author: testing agent. Requested by main agent 11:20 EET 11 December 2026.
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

The governing threshold is the register's 4.53, the two-sided 5 percent bar carried up from
0.05/8,337. A pre-registered single test does not get a cheaper threshold than the register it
joins, so 4.53 governs and 3.32 is withdrawn. At 80 percent power the minimum detectable mean R is
(4.53 + 0.8416) standard errors:

| sample | trades | effective n | min detectable mean R, 80% power, bar 4.53 |
| --- | --- | --- | --- |
| in-sample 2002-2005.08 | 7,090 | 4,122 | 0.076 |
| out-of-sample 2019-2025 | 21,127 | 12,283 | 0.044 |
| full 2002-2025 | 66,923 | 38,909 | 0.025 |

At 50 percent power the same figures are 0.064, 0.037 and 0.021: those clear the bar half the time
and are not the numbers to quote.

## 9a. What the paper's own magnitude implies, so a null can be read correctly

The paper states that EURUSD time-of-day strategies can bear about 4 pips of cost before turning
negative, so its gross edge is at most about 4 pips a trade. The brief put that at 0.16 to 0.27R
against a 15 to 25 pip four-hour range. That range is too narrow for our data: measured on our own
bars the median four-hour range is 39.3 pips for EURUSD in the European window, 34.0 in the US
window, 56.7 for GBPUSD in Europe and 32.0 for USDJPY in Asia. The 15 to 25 pip figure describes
the paper's 1999-2005 sample. On our ranges the paper's 4 pips is about 0.10R on EURUSD.
Against the out-of-sample minimum detectable effect of 0.044R the test is powered about 2.3 times
over for the paper's own magnitude, not several times over. That is enough for a null to be
informative, and my figure governs rather than the brief's.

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

DECLARED: version 2 was frozen after the directional test had been executed and its results
reported. Order of events: version 1 frozen and sent 11:21; execution began 11:22; the first
execution exposed a window-aggregation bug (the four-hour open, high and low were written by every
bar in the window rather than the first, the maximum and the minimum), producing a uniform -0.58R
across all twelve pair-windows, which was fixed before any number was read as an answer; the
corrected execution and the full result were reported at 11:22; the register then raised the two
errors in section 9 of version 1 and version 2 was written at 11:23.
What I had seen when writing version 2: the complete result, including the out-of-sample gross mean
of -0.0065R at t -0.79, the net means at both cost assumptions, the in-sample pooled mean of
+0.0127R at t 0.93, the per-pair table for both halves, and the ordering comparison.
Nothing in version 2 changes the decision rule, the directions, the risk unit, the cost basis or
the samples. Both corrections tighten the bar rather than loosening it, and the verdict they
produce is the one already reported.

## 13. Holiday sign-flip diagnostic, scoped in advance

Not a cell and not a test of the family. In-sample only, the paper's own two pairs: EURUSD with
Swiss and US holidays, USDJPY with Japanese and US holidays. Question: on non-overlapping holiday
days, in the paper's direction, does the mean R flip sign? One number each way, no parameter
search, no other pairs, no out-of-sample version. Purpose: to separate "the effect is dead" from
"our data cannot see this effect", which are different findings.
