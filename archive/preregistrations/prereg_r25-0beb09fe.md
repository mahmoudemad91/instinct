# Pre-registration R25: BoJ decision-day drift

Written before any statistic was computed.

## Mechanism
If the pre-FOMC drift is a general property of scheduled central-bank decisions
(investors positioning ahead of a known information event), it should also appear
before Bank of Japan decisions. If it is specific to the Fed, it should not.
Round 22 found the premium did not generalise to a scheduled macro data release
(EIA petroleum), so the prior here is negative.

## Events
67 BoJ Monetary Policy Meeting decision dates, 2018-01-23 to 2026-03-19, taken from
the BoJ's own monetary policy release index pages
(boj.or.jp/en/mopo/mpmdeci/mpr_YYYY/index.htm, dates read from the release URLs).
2015-2017 pages carry no machine-readable dates, so the sample starts in 2018.

## Anchor
03:00 UTC on the decision date = 12:00 JST, when the statement is published.

## Instruments
Primary: USDJPY. Secondary, reported but not used for the verdict: EURJPY, GBPJPY,
AUDJPY from the hourly FX panel, and the Nikkei 225 CFD.

## Fixed spec
- Primary: long the instrument over the 48 hours ending at the anchor, equal
  weight, net of median spread plus 1 bp. This mirrors the FOMC spec exactly.
- Also reported: 24h and 12h windows, both signs.
- Discovery: events before 2023-01-01. Holdout: 2023-01-01 onward.
- A pass requires positive net in both halves and a max |Sharpe| above the 95th
  percentile of a weekday-matched null over the {12,24,48}h x both-signs grid,
  500 draws.

## Notes
Funding-firm news rule: BoJ decisions are on the restricted news list. A trade
opened 48h before the statement is exempt under the 5-hour swing rule, so the
rule does not block this shape.
