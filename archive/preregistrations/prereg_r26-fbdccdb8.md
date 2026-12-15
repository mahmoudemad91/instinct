# Pre-registration R26: BoE decision-day drift

Written before any statistic was computed.

## Mechanism
Same question as R25, asked of a second central bank: does positioning ahead of a
scheduled policy decision produce a directional drift in the domestic currency
before the announcement? If the pre-FOMC premium is a property of scheduled
central-bank events, GBPUSD should drift before BoE decisions too.

## Events
80 BoE Monetary Policy Committee decision dates, 2017-02-02 to 2026-12-17, read
from the BoE's own Monetary Policy Summary pages
(bankofengland.co.uk/monetary-policy-summary-and-minutes/YYYY/month-YYYY), taking
the page publication date. 2015-2016 pages use a different URL pattern and are not
included. Spot-checked against the published BoE schedule: 2019 and 2024 dates
match exactly (8 meetings per year in both).

## Anchor
12:00 Europe/London on the decision date, converted to UTC per date so DST is
handled. That is the BoE announcement time.

## Instruments
Primary GBPUSD. Secondary EURGBP, GBPJPY, GBPCHF.

## Fixed spec
- Primary: long GBPUSD over the 48 hours ending at the anchor, net of median
  spread plus 1 bp. Mirrors the FOMC and BoJ specs.
- Also reported: 24h and 12h, both signs.
- Discovery: before 2022-01-01. Holdout: 2022-01-01 onward.
- Pass requires positive net in both halves AND max |Sharpe| above the 95th
  percentile of a weekday-matched null over the {12,24,48}h x both-signs grid,
  400 draws.
