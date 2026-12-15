# Pre-registration: NDX100 RSI(2) mean reversion, one test

Written before any holdout number was computed. Frozen at 2026-12-09T17:59Z, 19:59 Cairo.
Nothing in this file changes after the first result is seen.

Authorised by Mahmoud at Telegram 86095089. His wording is the spec; this file only operationalises it.

## 1. The specification, frozen
- Instrument: NDX100 only. No other instrument, no alternatives.
- Signal: RSI(2) below 10 at the cash close. RSI(2) = 100 - 100/(1+RS), RS = two-period simple
  average of gains over losses, on the daily cash close. This is the definition the lead used and it
  is frozen here.
- One position at a time. A new signal while a position is open is ignored, not stacked.
- Exit: the first close above the 5-day simple moving average, or after ten trading days, whichever
  comes first. The average hold in the lead's work was 2.99 days; that is an outcome, not a target.
- Entry: at the close of the signal day.
- No parameter search. No alternative instruments. No exit modifications. No secondary candidates.
- Acceptance: the programme's pre-stated threshold, |t| >= 4.3, on the primary metric.
- If it fails the threshold the test is declared unsuccessful. It does not become a candidate for the
  FundingPips simulation and it is not a deployable strategy under any outcome.

## 2. The holdout, and why it is untouched
Holdout period: 1985-10-01 to 2005-12-31, NDX100 daily cash closes.

Why this is genuinely untouched:
- The lead's own panel is m1_NSXUSD_utc.npz and begins 2010-11 (ledger T538 states this). Nothing
  before 2010-11 was ever in the lead's development.
- My own reproduction work tonight used 2006-12 onward only. I have not computed any NDX RSI(2)
  statistic before 2006-12 at any point, so 1985-2005 is unseen by me as well.
- The 2017+ period and the M1 panels are excluded from the holdout because both have been seen.

Prior knowledge that must be declared before the run, because it bears on the prior probability:
- Ledger T539 tested this family on the Nasdaq Composite (not the NDX100) back to 1971 and found
  1971-1999 at -49.5bp per trade, t -7.86, against +69.0bp in 2000-2002 and positive in every era
  after. The published record therefore already says the pre-2000 era is negative for dip buying on
  Nasdaq.
- A pass on 1985-2005 is therefore unlikely. That is a feature of this test, not a defect: if the rule
  only works after 2003, the honest label is a post-2003 regime effect, not an edge.

If the result is negative, the correct reading is that the rule does not survive an untouched earlier
era, and a prospective forward record is then the only remaining route to a clean test. That decision
is Mahmoud's, not mine.

## 3. The benchmark, matched on everything except the signal
- Same instrument, same daily closes.
- Same one-position-at-a-time constraint.
- Same exit rule: first close above the 5-day MA, or ten days.
- Same entry convention: at the close.
- Same cost, charged per trade on both.
- Difference: the benchmark enters at every close where it is flat, so it is always in the market when
  it can be. The strategy enters only when RSI(2) < 10. That is the only difference.

Primary metric: the mean daily net return of the strategy minus the mean daily net return of the
benchmark, paired by calendar day, in basis points of notional. Both series sit on the same calendar
and both are zero when flat, so the pairing is exact.

The difference series carries its own standard error. Reported three ways:
1. Paired by day, plain SE.
2. Newey-West HAC SE, lag 5 trading days, for serial dependence.
3. Block bootstrap by calendar month, 2,000 replications, for dependence within months.
The verdict uses the most conservative of the three.

## 4. Cost: what is measured and what is not
There is no measured FundingPips index CFD spread sample in the project record. The spread samples on
file are FX only (EURUSD 0.1 pip, USDJPY 0.1 pip, GBPJPY 1.1 pip at 16:00 London, two to three samples
each). The index cost model used elsewhere in the programme, 1 index point round turn, is modelled and
is about 0.5bp at an index level of 20,000. That is the optimistic end.

Because a fixed point cost is not scale-invariant (1 point was 0.9% of the index level in 1985 and
0.005% today), cost is charged as a constant number of basis points, not points:
- Low end: 0.5bp round turn, the programme's existing model.
- High end: 2.0bp round turn, which is 4 index points at 20,000, a conservative retail CFD round turn.
Both ends are reported. If the answer differs between them, the cost assumption decided it and that
will be said in those words.

## 5. What will be reported
Full result including negative findings: trade count, independent-observation count, cost charged,
gross and net means, drawdown, the benchmark comparison with all three standard errors, and the
per-era split. No result is dropped and no era is trimmed.

## 6. What would make this test invalid
- Any change to the spec after seeing a number.
- Any search over instruments, thresholds, exit rules or hold lengths.
- Reporting the overlapping-trade t as if it were the inference. The lead's t 8.31 was a naive
  trade-level figure on overlapping trades; the overlap correction is part of the result, not an
  appendix.
