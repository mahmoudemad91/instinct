# Practitioner sweep, 12 December 2026

Two gates, applied before anything else: at least 80 effective bets per 60 days after correlation, and a round turn at or under 0.05R at the stop the rule implies. No performance number from any source appears here. Where a source published results, that is recorded as a claim and nothing more.

## The gates as arithmetic

**Cost.** Round turn in pips = average spread + the commission expressed in pips. At $5.00 a lot round turn, one pip is worth $10 on a $100k lot for EURUSD and cable, so $5 is 0.50 pips; on USDJPY near 150 a pip is worth about $6.67, so $5 is 0.75 pips.

| Pair | Spread | Commission | Round turn | Stop for exactly 0.05R |
| --- | --- | --- | --- | --- |
| EURUSD | 0.78 | 0.50 | 1.28 pips | 25.6 pips |
| GBPUSD | 1.04 | 0.50 | 1.54 pips | 30.8 pips |
| USDJPY | 0.90 | 0.75 | 1.65 pips | 33.0 pips |

So the cost gate is a statement about the stop, not about the source: **any rule whose natural stop is under 26 pips on EURUSD, 31 on cable or 33 on yen fails before its evidence is looked at.** That single line eliminates most of the practitioner field, because practitioner systems are mostly scalps.

**Count.** 60 calendar days is about 43 weekdays. A daily rule on one pair yields 43 bets, which fails. The same rule on eight pairs yields 344 gross bets, and after correlation between pairs in the same session, roughly 140 to 200 effective, which passes. So in the practitioner space the count gate is cleared by breadth of instrument, not by the cleverness of the rule. A rule that is worth listing has to be one you can put on a basket.

## The two that survive both gates

Both are conditional on one thing: the source leaves the stop to the trader, so we would be fixing it. That is a real caveat, not a formality, because on his cost structure the stop is the part that decides.

### 1. Intraday time-of-day FX (fixed clock in, fixed hours out)

- **Rule.** Enter at a fixed clock time, exit a fixed number of hours later, every weekday. The published pair: short EURUSD at 09:00 GMT, close after 5 hours; and short USDJPY at 00:15 GMT, close after 5 hours. No indicator, no filter, no stop, no target. Everything is the clock.
- **Source.** Blog. QuantsJourney, September 2017, "Two Strategies you can start trading tomorrow", http://quantsjourney.blogspot.com/2017/09/two-strategies-you-can-start-trading.html . Ancestry: the idea is anchored in the FX time-of-day literature that Ernie Chan pointed at in 2011 (http://epchan.blogspot.com/2011/05/time-of-day-effects-in-fx-trading.html, which states no rule itself).
- **Age.** Circulating since 2017, and the underlying effect since at least 2011.
- **Independent reproduction.** No clean one. A commenter in the thread (JJD) coded a variant and posted results, which is a reproduction of a variant by one person, and the author then said his own live version uses undisclosed filters ("traders secret") and different entry times. The published version is therefore not the version the author trades. That is a red flag on the source, not on the family.
- **Count.** 43 weekdays per 60 days. One pair 43 (fail). Four pairs about 172 gross, roughly 70 to 90 effective (marginal). Eight pairs about 344 gross, roughly 140 to 200 effective (pass). Verdict: passes on a basket of six or more pairs, fails on one or two.
- **Natural stop.** None in the rule. The risk of a trade is whatever the five hours do against you. For EURUSD a five-hour session range is typically 25 to 35 pips, so the implied stop sits right on the 25.6-pip break-even. This is the closest thing in the sweep to a rule whose cost is exactly at the gate.
- **Cost in R.** EURUSD at a 25-pip implied stop: 1.28/25 = 0.051R, a marginal fail. At 30 pips: 0.043R, a pass. USDJPY at a 30-pip implied stop: 1.65/30 = 0.055R, a fail; at 40 pips: 0.041R, a pass.
- **The one number that kills it.** The median adverse excursion of the five-hour hold. If it is under 26 pips on EURUSD, the round turn is over 0.05R and the rule is dead on cost with no test needed.
- **Register check.** Not a row. Round 1 tested day-of-week, not time-of-day. This family is new to the register, which is the strongest reason to look at it.

### 2. Cowabunga (15-minute trend continuation with a four-filter entry)

- **Rule.** 4-hour chart sets direction only: 5 EMA, 10 EMA, Stochastic (10,3,3), RSI(9). On the 15-minute chart, long when the 5 EMA crosses above the 10 EMA, RSI(9) is above 50, Stochastic is headed up and not overbought, and the MACD(12,26,9) histogram is negative and rising or has just turned positive. Short is the mirror. Stop at the most recent swing low (long) or swing high (short). Exit at a round 50 or 00 level, or at 1R.
- **Source.** Blog, on the largest retail education site. Babypips, "Cowabunga System", first posted 3 January 2007, https://www.babypips.com/trading/cowabunga-system . A TradingView port exists (https://www.tradingview.com/script/FydaIIQ7-Cowabunga-System-from-babypips-com/).
- **Age.** Nineteen years, one of the longest continuously documented retail systems.
- **Independent reproduction.** No. The TradingView script is a port of the entry, with no published result, and the Babypips record is the author's own daily log, which is a track record, not a reproduction.
- **Where the specification is loose, and it matters.** The 4-hour "trend" is stated in prose, the swing for the stop is not defined (which swing, what lookback), and the exit is discretionary between a round number and 1R. So the entry is implementable and the exit is not. To test it we would have to fix the swing lookback and the exit, which makes those two our parameters.
- **Count.** 15-minute EMA cross with four filters, roughly 1 to 2 signals per pair per day: eight pairs is 344 to 688 gross, roughly 150 to 300 effective. Passes.
- **Natural stop.** The swing. In the published examples 15 to 40 pips, which straddles the break-even.
- **Cost in R.** EURUSD at 20 pips: 0.064R (fail). At 30 pips: 0.043R (pass). Cable at 30 pips: 0.051R (marginal fail). At 40 pips: 0.039R (pass).
- **The one number that kills it.** The median entry-to-swing distance. Under 26 pips on EURUSD, 31 on cable or 33 on yen, it dies on cost.
- **Register check.** Its components map to Round 1 (MA cross, RSI, short-term momentum) but the combination is not a row. Treat it as a new row only if the fixed stop and exit are written down first.

## Dropped, with the gate and the arithmetic

| Source | What it is | Gate | Why |
| --- | --- | --- | --- |
| MQL5 "80-20" (Taylor Trading Technique) | Article plus full source code, daily two-candle pattern: yesterday opened in the top 20% and closed in the bottom 20% of its range, buy stop at yesterday's low, stop at today's low, trailing exit | Count | The pattern needs an open in one 20% band and a close in the other, which is a few percent of days. Roughly 1 to 2 signals a month per pair, so eight pairs is 12 to 16 bets per 60 days against 80 needed. Fails by a factor of five |
| MQL5 "Daily Range Breakout" | Article plus code, breakout of yesterday's high or low on H1 or H4 | Duplicate | Donchian and range-breakout, Round 1 and R02/R16. Count and cost would both pass, which is why it is worth saying plainly that the family is spent |
| Oscar K "OK System" | Live-tracked systematic trader, published rules: liquidity sweep of the Asia range or swing point, market-structure shift, entry in the gap, flat at 22:45, three tickers | Duplicate | R20 is "sweep and reclaim of a prior-session extreme, FX", and R05/R06 are the reclaim book. Same family. Separately, its stop is 10 to 25 pips, which is 0.05 to 0.13R, and its own forward page shows 0 trades logged in 131 days live |
| Forex Factory "28 pairs currency strength" (Double-GAP) | Long-running thread, 2016, a basket system that would clear the count gate easily | Implementability | The entry is defined against a currency-strength indicator that is not distributed and is obtained by emailing the author. No rule without the indicator, and the thread is also a product funnel |
| OpenNNFX / No Nonsense Forex | Open-source community repo, 25 stars, since 2015, templates in MT4, MT5, cTrader, Pine, Python | Implementability | NNFX is five slots (baseline, confirmation, volume, exit, volatility), not a rule. Filling the slots is us choosing five parameters, which is the fitted-parameter trap in the method document |
| QuantifiedStrategies (EURUSD and pair pages) | SEO site, backtest and equity curve per pair | Implementability | The trading rules are members-only. An equity curve with the rules behind a paywall is an advertisement, not a candidate |
| EA31337 and the MT4/MT5 EA collections on GitHub | Open-source EAs, code-level rules, 28 pairs | Duplicate | Every strategy module is an MA, RSI, Stochastic or MACD template. Round 1 tested those families, 54 variants, inside the best-of-54 luck distribution |
| TradingView Pine scalpers (2xEMA+SRSI+MACD; 1-minute Bollinger+RSI+ADX) | Public Pine code, so implementable | Cost (inferred from the template, not read line by line) | A 1-minute scalping template implies a stop of a few pips. At 1.28 pips round turn, a 5-pip stop is 0.26R and a 10-pip stop is 0.13R, both far over the gate |
| Forex Factory discretionary threads (Trading Made Simple, Sonic R, PASR, Choros, Genesis Matrix, DIBS) | Long-running threads, some with PDFs of the author's posts | Implementability | No deterministic stop or exit in any of them; the systems are taught through screenshots. DIBS additionally duplicates Round 1 inside-day |
| FTMO and FTMO-OANDA blogs | Prop-firm education | Implementability | Guides to building and backtesting a strategy, not strategies. No rule in any of them |
| Signal vendors (forexr.com, g10grid, signalsoracle, breakoutalerts) | Paid signal services with published track records | Implementability | Records without rules. A track record cannot be tested and cannot be reproduced |

Tally: 13 sources or source groups examined, 2 survived both gates (both conditional on a stop we fix), 11 dropped: 1 on count, 2 on cost, 5 on implementability, 3 on duplication.

## What the sweep says about this half of the field

Practitioner systems almost never specify the stop. The entry is the part the author is proud of and writes down; the stop is "the recent swing" or "below the low", and the exit is "a round number or 1R". On his cost structure that is the wrong half to leave open, because at 1.28 to 1.65 pips of round turn the stop is what decides whether a rule can pay. So any practitioner rule that reaches a test arrives with a stop we chose, which makes the row ours and the source only an idea.

The count gate behaves the opposite way to how it looks. It is nearly free once a rule can be applied to a basket: eight pairs and a daily signal is 344 gross bets per 60 days. What it actually excludes is not slow rules but single-instrument rules, and that is a different thing from what "slow" usually means.

The one family the sweep found that is both new to the register and clears both gates on a basket is intraday time-of-day: a fixed clock entry with a fixed-hours exit. It is also the only one here whose entire specification is three numbers, which means it can be registered and run without us inventing anything.
