# Resolutions: trend window, S3, S11, and the re-solved combination

8 Dec 2026. Answers the three items in the 09:09:59 message. No recommendation.

## Basis used throughout

Return per unit of notional = annual P&L / time-weighted average gross notional,
after spread and commission, before financing (financing enters only in the
combination). Vol and Sharpe from the book's own daily series with each trade's
P&L booked on the day it closes. The earlier programme spread each trade's P&L
evenly over its hold; that conserves total P&L but understates daily variance for
a stop-based book, so it leaves the return column intact and inflates the Sharpe
column. Every Sharpe below is exit-booked.

## ONE: why trend reads 1.23% and 3.94%

Same series, same construction (1x, 6-month time-series momentum, 10 ccy). The
two numbers come from two different windows.

| window | days | ann | vol | Sharpe |
| --- | --- | --- | --- | --- |
| 2002-07 to 2026-12 (whole file) | 6315 | 3.46 | 8.20 | 0.42 |
| 2018-01 to 2026-04 (own sample, task one) | 2310 | 1.13 | 6.40 | 0.18 |
| 2018-01 to 2020-09 | 690 | -5.49 | 6.35 | -0.86 |
| 2020-09 to 2026-04 (task three's common window) | 1381 | 4.27 | 6.43 | 0.66 |

`task1_notional.py` measured every book on its own 2018-2026 window. `task3_opt.py`
restricted every stream to the intersection of all six, which S11 pulls back to
2020-09-03. The whole difference is the 690 days before that, when trend lost
5.49%/yr. On the programme's decision window trend is 1.13% per unit of notional
and fails the 1.5% screen. The 3.94% was a late-sample figure and I should have
said which window carried the weight.

## TWO: S3 turtle soup

Construction: EURUSD, GBPUSD, USDJPY, AUDUSD, XAUUSD; 20-day breakout failure,
chandelier exit, risk floored at 0.25 ATR, one position per symbol, 2018-2026.

| book | trades | notional | ann | vol | Sharpe | H1 | H2 | null se | z |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S3, all trades | 341 | 128.1% | 9.73 | 10.82 | 0.90 | 9.23 | 10.23 | 3.59 | 2.69 |
| S3, stop >= 20bp | 212 | 53.8% | 6.93 | 17.16 | 0.40 | 0.15 | 13.71 | - | 1.24 |

Which is right: the all-trades book is the strategy as specified. The 20bp cut is
a post-hoc exclusion I introduced to see whether the edge sits in tiny stops. It
does: excluding them cuts the return per notional by 29%, raises vol, and destroys
the half-sample stability (0.15 then 13.71). So the R-based edge is real and
concentrated in low-vol periods, where the ATR floor makes one R small in cash.

The matched demeaned null (block-21 bootstrap of the book's own daily series,
4000 draws) puts the standard error of the annual mean at 3.59 points of notional.
The edge is +9.48%/yr against it, z 2.69. To clear the project's |t| 4.2 bar at
that se the edge would have to be 15.08%/yr.

Correction to what I sent at 09:09: S3's Sharpe of 1.62 (>=20bp) and 3.08 (ledger)
were evenly-spread artifacts. Correct values are 0.90 and 0.40. Same correction
applies to every stop-based book: S11 0.11, S13 0.20. The per-notional returns
stand; only the Sharpe column moves.

## THREE: S11

| book | trades | per notional | vol | Sharpe | H1 | H2 | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S11 RSI2 | 110 | 2.91 | 25.41 | 0.11 | -2.74 | 8.56 | 0.25 |

The negative half is not persistent, so the -32% weight was fitting noise. Dropped
from the optimisation, as instructed.

## Re-solved combination

Financing at 1.5% inside the objective, gross normalised to 1, each subset on its
own maximal window.

| subset | window | days | net Sharpe | ret/notional | vol | weights |
| --- | --- | --- | --- | --- | --- | --- |
| carry + IBS | 2018-01 to 2026-04 | 2077 | 0.453 | 1.99 | 4.40 | carry 85.6, IBS 14.4 |
| carry + IBS + S13 | 2019-02 to 2026-04 | 1791 | 0.448 | 2.09 | 4.66 | carry 82.7, IBS 16.9, S13 0.4 |
| carry + IBS + S3 | 2018-02 to 2026-03 | 2016 | 0.872 | 4.71 | 5.41 | carry 48.7, IBS 8.2, S3 43.1 |
| carry + IBS + S3 + S13 | 2019-02 to 2026-03 | 1769 | 0.901 | 5.13 | 5.70 | carry 45.9, IBS 8.6, S3 45.1, S13 0.4 |

For comparison, on the 2020-09 window: carry + IBS 0.798, carry + IBS + S3 1.234.

The honest figure is 0.453, which is 0.028 above the 0.425 the lifecycle book
already produced. The screen and the stability tests do not improve the
combination. Everything above 0.45 is S3, which fails the |t| 4.2 bar at z 2.69,
and the 0.714-0.835 range I quoted earlier was the 2020-09 window that S11 forced
on every stream.

S13 takes a 0.4% weight, which is zero in practice. S15 crypto is excluded per
instruction and appears nowhere in these tables.

## Streams that survive every test

| stream | per notional | screen 1.5% | halves | z |
| --- | --- | --- | --- | --- |
| carry | 3.17 | pass | 2.40 / 3.95 | 2.15 |
| IBS | 4.14 | pass | 1.82 / 6.46 | 1.05 |
| S3 | 9.73 | pass | 9.23 / 10.23 | 2.69 |
| S13 | 57.80 | pass | 84.35 / 31.24 | 0.55 |
| trend | 1.13 | fail | 0.71 / 1.54 | 0.51 |
| S11 | 2.91 | pass | -2.74 / 8.56 | 0.25 |

Two streams clear the screen and hold their sign in both halves with a z above 1:
carry and S3. Only carry clears 2.0. Nothing clears the project's bar.
