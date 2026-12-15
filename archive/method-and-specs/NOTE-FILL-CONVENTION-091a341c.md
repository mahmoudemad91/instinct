# Note for the audit agent: the stop-fill convention and which published numbers it voids

13 December 2026. Ledger rows T1204, T1205, T1206.

## The defect in one paragraph

Every relative value result in this programme was computed on daily bars that tested the stop against the bar close only. A stop that is touched inside a session and recovered by the close therefore never registered at all, and when it did register it was booked at exactly minus one R, which assumes no slippage. Measured against minute data the same trades lose two tenths of an R per trade. Families that tested the high and the low of every bar do not have the defect, because the touch was always visible; only the fill level was optimistic, and that is a small error at a one-minute granularity.

## Table A. Every family, before and after, with the convention named

| family | construction | before (as published) | after (honest) | convention used for "after" | status |
|---|---|---|---|---|---|
| FX relative value, 28 pairs | daily closes, stop tested on the close, capped at -1R | net +0.1697R, ratio 0.506 decade / 0.291 recent | net -0.0036R on 4 pairs, ratio 0.073 decade / -0.015 recent | minute data, every minute close tested, open-gap fill, entry day included | VOID |
| Index relative value NSXUSD/SPXUSD | daily closes, capped at -1R | net +0.2140R, ratio 0.444 / 0.628 | net -0.0768R, ratio -0.092 / +0.016 | minute data, same treatment | VOID |
| Index relative value ES/NQ, ES/RTY, NQ/RTY | daily closes on continuous futures, capped at -1R | net +0.2404 / +0.2543 / +0.3205 by period for ES/NQ | ES/NQ +0.1238R, ES/RTY +0.0028R, NQ/RTY -0.0947R, ratio 0.114 / -0.002 / -0.055 decade | daily bars, stop at the worse of the level and the bar open | VOID (no minute archive for these futures; the measured index pair sets the direction) |
| Metals and energy relative value, 9 pairs | daily closes, capped at -1R | test-period ratio +0.715 for the nine-pair book | not re-measured | none | SUSPECT, not re-measured |
| Options expiry week | daily bars, high and low tested each bar, filled at the level | net +0.0213R, ratio 0.219 decade | net +0.0215R, ratio 0.221 decade / 0.371 recent, win 52.3 pct, sd 0.942, skew -0.10, excess kurtosis -1.86 | stop at the worse of the level and the bar open | STANDS |
| Month-end, 5-session hold | daily bars, high and low tested each bar, filled at the level | net +0.0158R, kurtosis -1.91 | net +0.0150R after excluding one bad print, median +0.2620, 5 pct trimmed mean +0.0720 | stop at the worse of the level and the bar open | STANDS, one data error excluded |
| Six book cells | minute-data engine, high and low tested each bar, filled at the level | as published in the audit pack | not re-run | none | STANDS subject to Table B |

## Table B. The six book cells classified by how they were built

All seven files in the audit pack come from engine5.py, which loads the minute archives and tests the high and the low of every bar. None of them has the daily-bar defect. What remains is the fill level on the one-minute overshoot.

| cell | source engine | stop tested against | share of trades booked at exactly -1.0R | risk distance | median absolute 1-minute move | one-minute error as a share of 1R | status |
|---|---|---|---|---|---|---|---|
| A1 FX London range | engine5, minute archives | high and low each bar | 40.0 pct | 24bp | 0.53bp EURUSD | 2.2 pct | stands, error is 15 to 20 pct of its net |
| A2 FX Asian range | engine5, minute archives | high and low each bar | 30.2 pct | 33bp | 0.53bp EURUSD | 1.6 pct | stands, error is 10 to 15 pct of its net |
| NSXUSD A3 trailed | engine5, minute archives | high and low each bar | 54.9 pct | 37bp | 1.06bp | 2.9 pct | stands, error is under 5 pct of its net |
| XAUUSD A2 trailed | engine5, minute archives | high and low each bar | 36.7 pct | 48bp | 0.91bp | 1.9 pct | stands |
| XAUUSD A3 trailed | engine5, minute archives | high and low each bar | 38.0 pct | 49bp | 0.91bp | 1.9 pct | stands |
| XAUUSD B1 trailed | engine5, minute archives | high and low each bar | 3.4 pct | 114bp | 0.91bp | 0.8 pct | stands |
| JPXJPY A2, removed | engine5, minute archives | high and low each bar | 8.5 pct | not carried | not measured | not measured | removed by the user |

The two FX cells are the only published numbers whose net is the same order as the unquantified one-minute fill error. They should not be quoted again without a re-run of engine5 with the open-gap fill.

## Table C. Options expiry week, per instrument, under the honest convention

| instrument | trades | net R | positive |
|---|---|---|---|
| NSXUSD | 713 | +0.1163 | yes |
| JPXJPY | 702 | +0.0655 | yes |
| XAUUSD | 757 | +0.0592 | yes |
| GBPJPY | 762 | +0.0505 | yes |
| USDCAD | 763 | +0.0354 | yes |
| USDJPY | 763 | +0.0353 | yes |
| GRXEUR | 570 | +0.0281 | yes |
| EURJPY | 763 | +0.0085 | yes |
| UKXGBP | 614 | -0.0026 | no |
| GBPUSD | 763 | -0.0070 | no |
| AUDUSD | 763 | -0.0076 | no |
| EURUSD | 762 | -0.0132 | no |
| SPXUSD | 714 | -0.0137 | no |
| USDCHF | 762 | -0.0497 | no |

Eight of fourteen instruments show a positive expiry-week net, not fifteen of fifteen and not three of fifteen. The positive mean is concentrated in the Nasdaq and the Nikkei, which together carry more than half of it. The family is a partial replication, not a universal effect.

## Table D. Month-end, the excluded print

One trade carries 90 percent of the month-end total under the honest convention: GRXEUR on 2023-11-30, risk distance 82.6bp, booked at +331.09R, which implies a 273 percent move in ten sessions. That is a bad print in the GRXEUR series, the same 2023 hole noted in ledger row T601 for the FX archives and never patched for this instrument. Under the capped convention the same trade was booked at +1R and the error was invisible. Excluding it the family nets +0.0150R, against +0.0158R before.

## What this note establishes

| question | answer |
|---|---|
| Does the relative value family survive honest execution? | No. FX -0.0036R, index -0.0768R, both measured on minute data |
| Do the calendar families survive? | Yes. Expiry week +0.0215R unchanged, month-end +0.0150R after one bad print |
| Which published book cells can be quoted without a re-run? | The Nasdaq and the three gold cells. The two FX cells cannot |
| Is the expiry week effect universal across instruments? | No. Eight of fourteen |
| What remains unexplained? | The one-minute fill error on the two FX book cells, and the metals and energy blocks, which have not been re-measured |
