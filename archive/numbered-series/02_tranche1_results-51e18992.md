# Tranche 1 results, 8 Dec 2026

Bar for a single cell after the whole project's trials: M about 5,700 before this tranche,
|t| 4.29 at 5%; M 5,771 after the 71 cells computed here, |t| 4.30. Every number below is
net of FX 2.5bp round trip or the gold 0.208 measured spread, with gap-aware fills, and the
2x-spread column is in the ledger.

| spec | cells | trades | net R/trade | t | verdict |
|---|---|---|---|---|---|
| S1 Turtle 20/10 + skip filter | 5 | 449 | -0.228 | -3.88 | dead, negative and significant the wrong way |
| S2 Turtle 55/20, 2N stop | 5 | 211 | +0.032 | 0.29 | dead: zero. best cell USDJPY +0.886R, t 2.11 |
| S3 Turtle Soup | 40 | 176 | +0.223 | 1.64 | dead once tiny-stop trades are rejected |
| S4 Turtle Soup Plus One | 5 | 195 | -0.015 | -0.13 | dead |
| S5 Ranaldo GMT blocks | 9 | 11,194 | -2.13bp/leg | -9.87 | dead at cost; gross +0.37bp is real but a sixth of the spread |
| S6 Ranaldo Mon+Thu | 5 | 4,469 | -2.77bp/leg | -7.89 | dead, worse than unfiltered |
| S7 COT commercial index | 0 | - | - | - | blocked, no CFTC data in the bundle |
| S8 pre-FOMC, gold | 0 | - | - | - | blocked, no FOMC date file in the bundle |
| S9 month-end / 16:00 fix | 0 | - | - | - | not run: the project already killed both legs |
| S10 vol-managed overlay | 2 | - | - | - | not a candidate: Sharpe up on a zero-mean book |

71 cells computed in total, 40 of them the S3 metric variants (see below).

## What the harness told me before I wrote code, and what it changed

`HANDOFF.md` has 60 rounds in it. Four of my ten specifications were already inside the
project's own history:

- **Pre-FOMC drift was already tested on NDX cash** (62 events, 2016-2024): +51.8bp t 3.00 on
  the Lucca-Moench window against +11.8bp t 3.56 on control days, excess +39.9bp t ~2.3, and
  +21.0bp t 1.53 net of costs, carried by 2022. Only the gold leg is new, and it is blocked.
- **Month-end and turn-of-month dollar flows are dead** (36 windows, best |t| 1.45) and **the
  16:00 London fix is dead** (17,330 pair-days, pre-fix fade -2.15bp net, mean per-pair t -8.35).
  That is S9, so I did not spend four cells re-killing it.
- **Cross-sectional currency momentum is dead** (152 cells, all 22 configs net negative), so it
  leaves my queue rather than being tested twice.
- **Turtle variants were tested** (ROUND 26) but with 4-6 ATR or no stop and an 8-12 ATR trail,
  never with the document's own 2N stop. That is the one genuinely new cell in S1/S2, and it
  does not change the answer.

## The S3 near-miss, and why it is not a hit

Turtle Soup has no exit in the source, so I registered two proxies. The first pass gave a
mean of +1.61R per trade, and with the R denominator floored at 0.25N it printed **+0.73R,
t 5.42, monthly t 4.79** pooled across five instruments, positive in every one, +0.62R at
twice the spread. That clears the bar.

It is an artifact of the metric, not an edge. The stop is one tick under the day's low, so on
a day that barely undercuts the 20-day low the risk is a few ticks and R explodes: the largest
single trade was +190R and the five best trades were 106% of the total. Flooring the
denominator then does the damage in the other direction: it divides the winners by a real
risk unit while leaving the losses of those same tiny-stop trades below 1R, which manufactures
the payoff asymmetry. Rejecting those trades instead, which is the project's own precedent
from ROUND 29, gives **+0.223R, t 1.64**, with 44-56% of the signals rejected. The chandelier
proxy gives -0.015R. S3 is dead, and the honest number is the reject version.

## The one structural reading worth keeping

Ranaldo's clock effect is still there in gross terms and has shrunk to about a quarter of its
published size. Gross per leg: EURUSD 08-12 +1.04bp, 12-16 +0.26bp, 16-20 +0.55bp, pooled
+0.37bp; every year negative after 2.5bp, worst year -5,521bp. The paper reports a break-even
cost of 4 pips on EURUSD; on 2020-2026 data the gross edge is about 1 pip. That is a decayed
effect, not a missing one, and it says the project's cost model is roughly four times the
remaining edge in intraday FX seasonality.

## Two things I need

1. **CFTC TFF history for S7** (gold plus six currency futures). Nothing matching `cot` or
   `tff` is inside the harness zip. Without it S7 stays blocked rather than run on a proxy.
2. **`data/fomc_dates.json`** from the range-break agent's harness (77 dates, 2015-2024). I
   tried rebuilding it from federalreserve.gov: the 2020 page parses to 7 meetings, the
   calendar page mixes years in one undifferentiated list, and a wrong meeting date would
   silently bias S8. I will not guess dates.

## Next

S7 and S8 the moment the two files arrive. Then tranche 2 on what is left of the queue:
Connors RSI(2) with the 200-day filter, IBS at 0.2/0.8, and Moskowitz-Ooi-Pedersen 12-month
time-series momentum with monthly rebalancing. Menkhoff's cross-sectional momentum is dropped
as already dead in this project. Nothing here goes anywhere near Mahmoud.
