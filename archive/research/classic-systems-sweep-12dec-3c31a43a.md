# Classic and current systems sweep, 12 Dec 2026

Screen applied, in order: (F1) rule stated precisely enough to code without invention; (F2) not a duplicate of a closed family; (F3) at least 80 effective bets per 60 days after the correlation haircut; (F4) expected gross at least twice the round turn of 1.7 bp, and cost at the rule's own stop no worse than 0.05R; (F5) independent replication in a window overlapping roughly 2002 onward that is not negative.

A candidate screens in only if it clears all five. Nothing did. Reject reasons in aggregate are at the end.

## Coverage record

Text sources fetched and read (14 URLs, 2 failed):

- turtletrader.com/rules: Turtle System 1 and 2, 20/55-day breakouts, 10/20-day exits, 2N stops, 1% units, 4-unit limit, 10% drawdown rule.
- en.wikipedia.org: Donchian channel; Parabolic SAR (0.02 start, 0.02 step, 0.20 cap); Dow theory; Darvas box; Point and figure chart (box size, 3-box reversal, A.H. Cohen high/low method); William Delbert Gann; Candlestick pattern (doji, hammer, engulfing definitions); Jesse Livermore; Moving average crossover (50/200 golden cross); Average true range (Wilder 14-period SMMA); Relative strength index (Wilder 14).
- Failed: Wyckoff method (page not found at that URL), Stage analysis (no such article).

YouTube search terms (7 queries, 42 titles reviewed, 12 descriptions read in full): turtle trading rules backtest forex results; donchian channel breakout strategy rules backtest; parabolic SAR strategy backtest rules results; point and figure chart forex strategy rules; darvas box strategy backtest rules; weinstein stage analysis rules backtest; new trading strategy 2026 backtest results rules.

Videos whose descriptions were read in full (12): IzvmTqvpg30, TGy3oEuANrE, PO_4rIQtF1I, dsstP0d4HVo, UKUTDpjFq1k, qJLSU4fIE9M, b8Usenu2QIY, 560xL8KJA2s, KVS64-VLhwU, jmBaFo4bVm4, E3McKlAp3qk, vuEevqmQHOc.

Cumulative across today: 38 videos, 14 text sources, roughly 1,150 comments.

## Arithmetic conventions

Round turn 1.7 bp of notional (0.5 bp commission at $5 per lot on 100k, plus 0.78-1.04 bp spread, plus a slippage allowance). Where a stop or target is given in basis points below it is derived from the rule's own geometry, with one stated assumption: EURUSD daily ATR(20) taken as about 60 bp (60 pips), so 2N is about 120 bp. That assumption is labelled and would be replaced by measured ATR in any test; no other number in the table is assumed.

## Candidate table

| # | System | Stated rule | Instrument / timeframe | Stop (bp, derived) | Target (bp, derived) | Half-life and evidence | Expected gross vs 1.7 bp round turn | Result |
|---|---|---|---|---|---|---|---|---|
| 1 | Turtle System 1 | Buy 20-day high, sell 20-day low; exit on opposite 10-day extreme; 2N stop; 1% unit; add every 0.5N to 4 units; skip a breakout that followed a prior winner; 10% annual drawdown rule halves size | Futures, daily; tested on 26 markets incl. FX, gold, S&P, BTC | 120 | Open-ended, exit at opposite 10-day extreme; realised average trade far above fee | Slow, multi-week trend; evidence is the 1980s record plus two recent replications (below) | Gross per trade many times the fee; cost 0.014R at a 120 bp stop | OUT on F5 |
| 2 | Turtle System 2 | 55-day breakout, 20-day exit, otherwise as System 1 | Futures, daily | 120 | Open-ended | As above | As above | OUT on F5 |
| 3 | Plain Donchian 20/10 | Buy 20-day high, exit 10-day low, no sizing overlay | Stocks, FX, daily | ~120 | Open-ended | Trend, weeks; tested by two channels on stocks and FX | Passes cost by orders of magnitude | OUT on F5 |
| 4 | Parabolic SAR | SAR flips below price: buy; above: sell; 0.02/0.02/0.20; tested with a 3 ATR stop, 200-EMA filter, 0.25% risk | 17 markets, daily bars, Sep 2016-Oct 2026 | ~180 (3 ATR) | Open-ended trailing; measured average win 0.96R, average loss 0.56R | Trend-following, days; 2,500 trades in the test | Gross 0.033R per trade (about 6 bp at a 180 bp stop) against 1.7 bp, so 3.5x the fee; cost 0.009R | OUT on F3 and F5 |
| 5 | 50/200 MA crossover | Buy when 50-day SMA crosses above 200-day, sell on the reverse | Any, daily | None in the rule; risk from exit | Open-ended | Trend, months | Gross large per trade | OUT on F3: 2-4 signals a year per instrument is about 15 per 60 days across 30 instruments |
| 6 | Darvas box | Box from a new N-day high confirmed by no new high for M days; buy on a break above the prior day's high; exit at the next open after a reversal; average hold about 3 trading days | SPY 1993-2026; also BTC 4h | Box low, roughly 100-200 | Box height, roughly 100-300 | Days; channel's own test, gross of commissions and slippage by its own disclaimer | Gross 3.08 profit factor over 279 trades, 74.2% winners, era splits 2.70 / 2.78 / 3.94 | OUT on F3: 279 trades in 33 years is about 1.4 per 60 days on one instrument, 42 across 30 |
| 7 | Weinstein Stage 2 | 30-week MA turning up, price breaking out of a Stage 1 base, volume at least 2x recent average, relative strength positive; half position on breakout, half on pullback | Stocks, weekly | Base low | Open-ended | Weeks to months | Large per trade | OUT on F1: the source itself says the method is largely discretionary and Weinstein doubted a computer could treat every breakout equally |
| 8 | Point and figure | Box size and reversal count (traditionally 3 boxes), trade the column break; 45-degree trend lines optional | Any, P&F chart | Column of Xs, roughly 3 boxes | Open-ended | Days to weeks | Large per trade | OUT on F3 (few signals per instrument per year) and F2 (a quantised channel breakout, same family as 1-3) |
| 9 | Dow theory | Primary trend confirmed when industrials and transports confirm each other; trade the primary trend | Indices, daily | Not specified | Not specified | Months to years | Large per trade | OUT on F1: trend classification is discretionary, no codable entry |
| 10 | Livermore pivotal points | Trade the line of least resistance; enter at pivotal points on a break of the previous pivot; pyramid into strength | Any, daily | Pivot low | Open-ended | Days to weeks | Large per trade | OUT on F1: pivotal point identification is discretionary |
| 11 | Wyckoff | Accumulation and distribution schematics; enter on the spring or the sign of strength | Any | Schematic low | Open-ended | Weeks | Large per trade | OUT on F1: the schematics are pattern judgements, no fixed thresholds |
| 12 | Gann | Time cycles, angles, square of nine | Any | Not specified | Not specified | Not defined | Not defined | OUT on F1: no falsifiable rule |
| 13 | Candlestick reversal patterns | Doji, hammer, engulfing, and the rest, at a reversal location | Any, daily | Pattern low, roughly 30-60 | Roughly 30-100 | Days; no independent per-trade gross established anywhere I read | Target 20-60x the fee, so cost passes | OUT on F5: no independent evidence of gross, and pattern definitions vary between sources |
| 14 | Wilder ATR channel breakout | Buy a close above the prior close plus 1 ATR, sell the reverse | Any, daily | 1 ATR, roughly 60 | Open-ended | Days | Large per trade | OUT on F2: a Donchian variant with a volatility-scaled threshold |

## Replication evidence found this pass, in the windows that matter

These are the independent re-tests that decided F5 for the trend families. All are third-party tests of published rules, none is ours, and none of the numbers below is adopted as evidence of an edge.

- Turtle original rules, 26 markets, Exness tick data, 2020-2026: $100,000 to $42,299, minus 57.7%, 75.6% maximum drawdown. The 11-market subset (FX, gold, S&P, bitcoin) minus 37.9% with a 58% drawdown. Long trades made about $28,000, short trades lost about $86,000. Turning off the System 1 filter, the unit limits or the drawdown rule made it worse; no variant made money (PO_4rIQtF1I, published 21 Oct 2026).
- Turtle System 1 and 2 on 24 ETFs, March 2007 to November 2026, 5 bp per trade charged: both lost almost everything at the stated 1% unit size. At a tenth of that size, the 55-day system made 3.0% a year after costs with a 37% worst drawdown, and System 1 about 2% a year. The tester's conclusion is that size, not entry or exit, decided survival (dsstP0d4HVo).
- Donchian/Turtle on single stocks: Apple +2,387% in 146 trades, Amazon minus 68% with a 98.7% drawdown, Tesla minus 92% with a 95% drawdown on System 2, with drawdowns of 70-75% even on the winners. On FX the same tester's conclusion is that 20-day and 10-day breakouts on pairs are not worth trading (IzvmTqvpg30, and TGy3oEuANrE independently reaching the same conclusion for FX pairs).
- Parabolic SAR, 1,352 backtests, 17 markets, Sep 2016 to Oct 2026, with 10 random-entry control runs and an out-of-sample year check: the best version made 29% over 2,500 trades, profit factor 1.14, 39% winners, and the tester's verdict is "no edge found as tested" after the best-setting-each-year run made 41% and the luck controls reproduced much of it (qJLSU4fIE9M).
- Darvas box mechanised on SPY 1993-2026: 279 trades, profit factor 3.08, 74.2% winners, average hold three days, era splits 2.70 / 2.78 / 3.94. Stated gross of commissions and slippage. A second channel testing the simplified version on BTC 4-hour got 42 winners and 58 losers over 100 trades, plus 5%, with an 11-trade losing streak (b8Usenu2QIY, 560xL8KJA2s).
- Weinstein Stage 2 on Nifty 500, October 2013 to September 2026: run as a rules-based approximation by a team that opens by saying the method is discretionary and that Weinstein himself doubted the computer version (KVS64-VLhwU).

## The finding worth keeping

The cost screen rejects none of these. Every classic system's target is between 20 and 200 times the 1.7 bp round turn, because these systems hold for days to months and take large swings. Applied to the old half, the gross-versus-fee screen is inert. What actually rejects the old half is codability (5 of 14), bet count (4 of 14), and negative independent replication in windows that overlap ours (3 of 14).

So the screen is the right instrument for current practitioner content, where the targets are small and the fee is the binding constraint. It is the wrong instrument for classic systems, where the binding constraints are frequency and decay. Applying it to the old half and reporting "all clear on cost" would have been true and useless.

## Reject reasons in aggregate

14 old-half families examined. 5 not codable (Dow, Livermore, Wyckoff, Gann, Weinstein). 4 fail the bet-count gate (50/200 MA, Darvas, point and figure, Parabolic SAR). 3 fail on negative independent replication in an overlapping window (Turtle System 1, Turtle System 2, plain Donchian). 1 fails on unestablished gross (candlestick patterns). 1 is a duplicate of a family already in the trend group (ATR channel breakout).

Screened in: zero. Nothing therefore goes to a test, and no test was run. Worth stating plainly: the price data for any test lives with the setup search loop, not with me, so a screened-in candidate would have been handed over with its specification rather than run here.
