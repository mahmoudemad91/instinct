# YouTube comment mining, pass 1 (browser route)

Session: 12 Dec 2026, 06:48-06:56 EET. Cloud browser, config-a, single tab, human-paced (5-20 s pauses between videos). No challenge, captcha or sign-in prompt appeared. No likes, replies, subscriptions or saves; read only.

## Coverage

13 videos opened, 10 with comment threads readable, 3 with no comments rendered (2 small channels, 1 prop-firm journal).

| Video ID | Channel / topic | Comments read |
|---|---|---|
| npb3Rzbz_NM | Algo Trading Space, Dark Moon MT5 EA review | 69 |
| -yQO5kB6wQw | SafireFX, Moondog EA (gold, broker-dependent) | 22 |
| 6eTalZM-OQI | Cheap Forex EA, NewsTrader EA review | 0 (none rendered) |
| BbVtUmNPJMk | Prosperity Algo, Lizard EA gold review | 2 |
| vnK0TYp-XGA | ResponsibleForexTrading, martingale grid, 20 yr AUDCAD | 30 |
| tQfmwGtphc4 | Day Trading & Jesus, 50K prop challenge, 3 days | 100 |
| 3wjE5JDl-jE | givemesomepips, 10K prop challenge weeks 11-12 | 0 (none rendered) |
| ZF8uKPqAu8M | Trading Steady, ORB breakout + pullback, 5 yr backtest | 87 |
| UFjajYgJBHg | Ironclad, ORB backtested | 100 |
| Tz9E4xD77gA | C B Infinity, gold grid scalper journal day 4 | 0 (none rendered) |
| rRWrZCWZ7cs | Smart Risk, supply and demand 2026 | 82 |
| 9yk9S2q8jAg | JeaFx, how to pass prop challenges | 100 |
| XzSwtO6sX3k | Words of Rizdom, prop trader vs 15 unprofitable traders | 80 |

Total comments read: 672.

## What the threads yielded

No complete rule. Not one thread contained a specification meeting the six-field test (instrument, timeframe, session, entry, exit, stop, tie-break). The content sorted into five buckets:

1. Support and access questions (set files, MT4 vs MT5 port, mobile, VAT number, why no trades opened). Largest single bucket on every EA review video.
2. Performance claims with no rule attached ("1070% a year on 6 pairs", "48 months, 10k profit, 1k dd", "$96,000 last month"). Unusable by construction.
3. Prop-firm process talk: consistency rules, trailing drawdown, revenge trading, "don't move your stop". Psychology, no parameters.
4. Broker-dependence reports: same EA, same day, one broker stop-out and one trailing take-profit (VT vs Vantage, Moondog thread); slippage dominating above $100k on a $2 stop. Real execution facts, no rule.
5. Rule fragments, always partial. The only four with numbers:
   - ORB pullback variant: breakout candle close only, 15-min chart, stop covering 75% of the opening range rather than the full range, fixed 2:1 (commenter @AB-de5gr, ZF8uKPqAu8M).
   - Two-strategy ORB split: low R:R with pullback entry, high R:R without pullback, stop at OR midpoint or OR high (commenter @marcorisolino, ZF8uKPqAu8M).
   - Tight-stop/high-target: stop 5% of ATR, target 10R, QQQ/TQQQ, attributed to Azziz and Zarattini (commenter @ScootsTrades, ZF8uKPqAu8M).
   - 5-min ORB, entry on 1-min after retest, 0.5R (commenter @bryan_trades0, UFjajYgJBHg).

## Why the fragments do not become candidates

- Three of the four are the session opening-range family, which is closed. A variant proposed inside a closed family is not a new family.
- The fourth (5% ATR stop, 10R target) is index futures and ETF, not FX. Our cost model is built on FX round turns ($5/lot plus 1.04 / 0.78 / 0.90 pip spreads); there is no equivalent per-contract number in the brief, so the cost gate cannot be evaluated for it without a new cost model.
- Bet arithmetic on the tight-stop variant, even if the cost model existed: one entry per instrument per day is a single directional bet. At 60 decision points per 60 days on one instrument it is 60 effective bets, under the 80 minimum. It only clears if run across enough independent instruments, which turns it back into a basket and needs the correlation haircut.
- A tighter stop makes the round turn a larger fraction of R, so the 0.05R cost gate bites harder, not softer. A 5% ATR stop on QQQ is a few cents; a 1.04-pip spread on a 10-pip stop is 10% of R before commission.

## Access notes

Comments do not render until the comments section is scrolled into view and left for several seconds; a plain top-to-bottom page scroll skips them and returns an empty section. Once in view, roughly 20-100 threads render on incremental scroll without pressing any load-more control. Three videos rendered none at all.

## Verdict

Null for this pass. 672 comments, zero complete specifications, four fragments all either inside a closed family or outside the instrument set our cost gate is defined on.
