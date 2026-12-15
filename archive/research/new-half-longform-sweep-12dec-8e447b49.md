# New half, deep pass: long-form 2025-2026 practitioner content

Scope set by the brief: go deeper rather than wider, long-form only, 2025-2026 publication, extract the rule rather than review the title, and screen in both directions (the fee test rejects short targets; for long targets the question is codability and frequency).

## Coverage record

Search terms (9, all with a duration filter above 800 seconds so shorts and clips were excluded): full trading strategy rules 2026 backtest entry exit stop loss; my complete strategy rules stop loss take profit 2026; mean reversion strategy backtest rules 2026; liquidity sweep stop hunt strategy rules backtest; news straddle strategy rules backtest 2026; pairs trading correlation strategy rules backtest 2026; volatility breakout strategy rules backtest 10 years; strategy rules survived out of sample test 2026; algorithmic trading strategy rules python backtest results 2026.

Titles returned: 85. Videos reviewed in depth (description read, and transcript read where the fetch returned one): 15.

| ID | Channel | Published | Length | What it is | Complete rule extracted |
|---|---|---|---|---|---|
| om9_ic3-kio | The Seoul Trader | 2026-11-21 | 13m | TJR's 2026 strategy coded and tested | Yes (the rule under test) |
| 8PYgFVB0GHE | TJR | 2026-06-05 | 59m | The source strategy itself | Rule as restated by the tester above |
| nFIJ0z8_01w | Revelio Trading | 2026-06-26 | 16m | fxalexg "Set and Forget" rebuilt rule for rule | Yes |
| 4DIVCEopKaU | The Quant Lab | 2026-08-01 | 20m | Gatev-Goetzmann-Rouwenhorst pairs trading rebuilt on 2015-2024 | Yes |
| krsmxXeSY8k | 0xUnstuck | 2026 | 28m | 20-hour Z-score mean reversion on 11 coins | Yes |
| _urG139AM48 | MemLabs | 2026 | 41m | Mean reversion construction by an ex-HFT quant | No (method, not a rule) |
| fHvdIibSZ8w | hander quant | 2026 | 31m | Cointegration vs correlation z-score backtest | No (method) |
| _yrv7kb_CRY | SharpeEdge | 2026 | 33m | Cointegration and dynamic hedge ratio | No (method) |
| jFGnaPDekMY | Ndemazeah Godlove | 2026-03-10 | 86m | Straddle news strategy updated for 2026 | No (no transcript returned; description only) |
| -Iu--jy2_j0 | The FX Method | 2015 | 77m | Pablo Ortiz channel volatility breakout | Partial, and outside the 2025-2026 window |
| YkxiCwaSMTo | Ali Casey / StatOasis | 2021 | 19m | Larry Williams volatility breakout | Partial, outside the window |
| XLMG6-SATRk | Lil Fish | 2026-09-24 | 30m | 10,000 strategies screened, 5m trades | No (results, no single rule) |
| NLBXgSmRBgU | neurotrader | 2025-03-03 | 22m | Permutation testing method | No (method) |
| 9AL41xON3hA | TTrades | 2026-01-03 | 15m | "Only strategy you need for 2026" | No (discretionary, sales links in description) |
| bpqOquO4hno | Master SMC Trading | 2026 | 27m | Downtrend EMA pullback short, backtest + automation | No (description only, no numbers) |

Videos reviewed 15, complete codable rules extracted 4, distinct rules 4 (two videos carry the same TJR rule).

## The four extracted rules and their screens

### 1. TJR 2026 seven-step model (NQ futures, NY open to close, long and short)

Rule as coded by the tester: draw liquidity at Asia and London session highs and lows plus the last 1H and 4H highs and lows; after the open, price runs through one of those levels by at least a tick (manipulation); a 5-minute break of structure or an inverse fair value gap (reversal); pullback into a 5-minute fair value gap or to 50% of the move; entry when the 1-minute breaks structure against the trade and then back in its direction; stop under the second low (above the second high for shorts); target 1 the next liquidity level with a partial and stop to break-even, the rest to the next level, and no trade if there is no liquidity level to aim at.

Screen: codable yes. Target in bp: measured average winner 1.45R, average loser 1.05R, so about 1.4R per trade against a stop that is a small fraction of the day's range; far above the fee. Frequency: 5,640 trades over 16 years is about 58 per 60 days on one instrument, below 80 but reachable across instruments. Cost: passes.

Evidence: negative and unusually strong. 36% win rate against the claimed 64%, minus 0.16R per trade, minus 883R over 16 years after costs (about minus $88,000 at $100 a trade), minus 250R even at zero cost, losing in every calendar year from 2010 to 2025, and the decisive one: ten synthetic markets with NQ's minute-by-minute volatility but no pattern were beaten by real NQ zero times out of ten, with the noise markets losing less (about minus 0.10R) than real NQ (minus 0.16R). Rule-by-rule dismantling: dropping the manipulation step, adding the SMT filter, one trade a day, all out at target 1, first 90 minutes only, all still negative; the only change that helped was a wider stop beyond the manipulation extreme, which halved the loss to minus 0.08R and still lost.

Screened OUT on replication.

### 2. fxalexg "Set and Forget" (FX, weekly/daily/4H)

Rule as coded: trend engine from swing structure (higher low plus higher high defines an uptrend, break of either flips it), trend confirmed only when two consecutive timeframes agree among weekly, daily and 4H; area of interest is a level touched at least three times, between 5 and 60 pips wide, marked on weekly and daily charts with weekly levels valid five years and daily two; entry on a candlestick pattern from his published list; stop 5 to 7 pips beyond the area; take profit at the nearest structure level, minimum 1:2 and ideally 1:4; no partials, no break-even, no management.

Screen: codable yes, with the one soft edge being the named candlestick list, which the tester fixed rather than interpreted. Target: 1:2 to 1:4 against a stop of a zone width plus 5 to 7 pips, so roughly 40 to 100 bp. Frequency: swing entries across 16 pairs, comfortably above 80 per 60 days across the set. Cost: passes.

Evidence: negative. Rebuilt rule for rule over 16 pairs and about 10 years: average return minus 4% per configuration, not one timeframe positive, $10,000 became $21, average win rate 21% against the claimed 60-65% and against the 42% needed to break even at 1:3.5 realised reward-to-risk, best pair USDCHF about 28%. Cherry-picking the six pairs that had been positive in hindsight still gave only 1.5% a year with a 66% maximum drawdown and a 25% win rate. A Monte Carlo on the claimed parameters returned absurd outcomes ($10,000 to $88 trillion), which is the arithmetic signature of a claim that cannot be true.

Screened OUT on replication.

### 3. Gatev-Goetzmann-Rouwenhorst pairs trading, rebuilt on 2015-2024

Rule: for every candidate pair compute the sum of squared differences of normalised daily price paths over a 12-month formation window; rank and take the closest pairs; when the spread diverges by two standard deviations of its formation-period spread, short the outperformer and buy the underperformer; exit when the spread returns to its mean; 6-month trading windows; roll the formation window and repeat (17 non-overlapping cycles over 10 years).

Screen: codable yes, the most precisely specified of the four. Target: a 2-sigma divergence is hundreds of basis points. Frequency: high, many pairs and daily signals. Cost: two legs per bet, so a 3.4 bp round turn rather than 1.7, still trivial against a target of that size. Family: relative value, not in the closed list.

Evidence: mixed in a way I could not resolve from the source. The original paper covers 1962-2002, which predates our window, and reports about 11% annualised excess return surviving conservative transaction costs. The rebuild uses 2015-2024, which does overlap our window, but the video describes its rolling dashboard, bootstrap and factor regression without stating the modern verdict number in any text the fetch returned, and the numbers appear to be on-screen charts. So the overlapping-window evidence is present in form and unread in substance.

Screened OUT for now, on one ground only: the overlapping-window result was not readable, so the replication test could not be completed. This is the nearest miss in the entire sweep. It is the only extracted rule that is codable, cheap relative to its target, high frequency, in a family not already closed, and backed by a positive published record. Two things stand between it and a screen-in: a readable 2015-2024 result, and the fact that its instrument is US equities rather than our FX and metals universe, which would need an FX-adapted version (a synthetic cross such as EURGBP against its two legs, priced as a two-leg bet).

### 4. Twenty-hour Z-score mean reversion (11 crypto pairs, hourly)

Rule: compute the Z-score of the last 20 hourly closes; at Z below minus 2 buy, at Z above plus 2 sell short at the next open; exit when Z returns to zero; no stop.

Screen: codable yes. Target: small, tens of bp, and the universe is crypto. Evidence: the tester first tested the premise itself and found it inverted, price stretched down did worse than an ordinary hour rather than better, so the rule is shorting momentum in a market where the effect runs the other way. 18,000 trades, two of three coins positive, which is the kind of split that says nothing.

Screened OUT on evidence, on universe, and on a construction with no stop.

## Handling of the two cases the brief named

Sales context: TJR's video carries course, indicator, prop-firm and broker referral links; TTrades' description is almost entirely referral links. Both had their rules extracted and screened on the merits, and the sales context is recorded here as provenance rather than used as the reason for rejection. TJR's rule was rejected because an independent 16-year test of it lost money, not because it is sold.

Broker-verified claims: TJR's own video states a 64% win rate and 1.33 reward-to-risk; the tester reproduced the reward-to-risk almost exactly (1.38 measured against 1.375 claimed) and could not reproduce the win rate (36%). fxalexg's 60-65% claim likewise came from the presenter, and the rebuilt test produced 21%. In both cases the claim was recorded and the rule was screened; in neither case was the claim treated as evidence.

## Result

15 videos reviewed, 4 complete codable rules extracted, 0 screened in. Two of the four fail on independent negative replication in a window that overlaps ours, one fails on an inverted premise and a universe we do not trade, and one cannot be completed because its overlapping-window result was not readable in text.

Nearest miss: the pairs trading rule, on the single ground that its 2015-2024 result was unreadable rather than negative.

Nothing handed to the search loop, because nothing screened in. No test harness was built.
