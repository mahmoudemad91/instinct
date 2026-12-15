# Published-systems program: source list

Written 8 Dec 2026, before any test was run. Nothing in this program has executed yet: this
agent's filesystem holds no market data and no harness (see 01_preregistration.md section 0).

The point of the program is a prior my own grids do not have. Every source below was read at
the primary text where a primary text is free, and each was kept only if the entry, the exit
and the risk point can all be written down without inventing anything. Where the source leaves
a parameter open, the registration says what I fixed and why, and counts it as a trial.

## A. FX-specific, mechanical, with reported statistics

1. **Ranaldo (2009), "Segmentation and time-of-day patterns in foreign exchange markets",
   Journal of Business and Finance 33(12).** Free working paper: Swiss National Bank WP 2007-03,
   https://www.snb.ch/public/asset/en/www-snb-ch/publications/research/working-papers/2007/working_paper_2007_03/publications0_en/working_paper_2007_03.n.pdf
   Gives five clock rules in GMT four-hour blocks, per-pair, with reported annual returns,
   Sharpe ratios and the author's own break-even transaction cost per rule (4 pips on EURUSD for
   the two-leg version, 10-19 pips for the weekday version). Sample 1993-2005, six pairs.
   Why kept: the rules are clock times, not judgements; the author reports the cost the edge can
   bear, which is exactly the number this project needs. Weakness: in-sample to 2005.
   Yields S5 and S6.

2. **Melvin & Prins (2015), "Equity hedging and exchange rates at the London 4 p.m. fix",
   Journal of Financial Markets 22, 50-72.** https://doi.org/10.1016/j.finmar.2014.11.001
   The month's equity return predicts the direction of currency flow into the 16:00 London fix.
   Mechanism is institutional (hedging demand), not statistical pattern mining, and the paper
   reports an out-of-sample period after the mechanism was identified.
   Why kept: structural flow, monthly, small number of trades. Yields S9. Needs an equity index
   history, which the project holds for only one year, so S9 registers the calendar variant.

3. **Menkhoff, Sarno, Schmeling & Schrimpf (2012), "Carry trades and global foreign exchange
   volatility", Journal of Finance 67(2).** Cross-sectional carry and momentum sorts, monthly.
   Blocked, not rejected: needs forward discounts or interest rates, which the project does not
   hold. Queued behind a data decision.

## B. Calendar and structural effects with a stated window

4. **Lucca & Moench (2015), "The Pre-FOMC Announcement Drift", Journal of Finance 70(1).**
   Author PDF: https://www.emanuelmoench.com/files/papers/Lucca_Moench(JF2015).pdf
   Large excess return in the 24 hours before scheduled announcements, ~49bp, with the same
   pattern reported for other developed markets. Meeting dates come from the Board's public
   calendar, https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
   Why kept: the window is a published timestamp, the event list is public and auditable, and the
   paper's own out-of-sample extension is part of the record. Yields S8.

5. **McConnell & Xu (2008), "Equity returns at the turn of the month", Financial Analysts
   Journal 64(2), 49-64.** Window from the last trading day of the month through the third
   trading day of the next, 1926-2005. Fully mechanical, but index-only, and the project holds
   one year of index data. Registered in the queue as data-blocked, not in tranche 1.

6. **Gao, Han, Li & Zhou (2018), "Market intraday momentum", Journal of Financial Economics
   129(2), 394-414.** First half-hour return predicts the last half-hour. SPY 1993-2013.
   Same data problem as 5. Queue.

7. **Moreira & Muir (2017), "Volatility-Managed Portfolios", Journal of Finance 72(4).**
   Scale exposure by the inverse of the previous month's realized variance, constant rescaled so
   unconditional volatility is unchanged. Not a standalone signal, an overlay on a book that
   already exists. Yields S10, tested on the two books this project actually has.

## C. Books with rules written out in full

8. **Faith, "The Original Turtle Trading Rules" (2003, originalturtles.org; expanded as "Way of
   the Turtle", 2007).** Free PDF:
   https://tradingwithrayner.com/wp-content/uploads/2014/11/OriginalTurtleRules.pdf
   Read at source: System 1 is a 20-day breakout entered one tick beyond the extreme, with the
   signal skipped when the last breakout in that market was a winner (defined as price moving 2N
   against it before a profitable 10-day exit), and a failsafe 55-day breakout when the 20-day
   was skipped; System 2 is a 55-day breakout with no filter. Exits are a 10-day (System 1) and a
   20-day (System 2) opposite extreme. N is the 20-day exponential average of true range, the
   stop is 2N. Nothing is left open. Yields S1 and S2.

9. **Connors & Raschke, "Street Smarts" (1995), ch.4 Turtle Soup and ch.5 Turtle Soup Plus One.**
   Free PDF: https://dl.fxf1.com/files/books/english/Street%20Smarts%20(Laurence%20Connors).pdf
   Read at source. Turtle Soup: today makes a new 20-day low, the previous 20-day low is at least
   four sessions earlier, entry is a buy stop 5-10 ticks above that previous low, protective stop
   one tick under today's low. The book then says the trade is not mechanical and must be trailed
   at the trader's discretion. That single gap is the only reason this source is admissible at
   all, and the registration closes it with two stated exit proxies, counted as two trials.
   Plus One: the same shape one day later, with partial profits somewhere in bars two to six.
   Yields S3 and S4, both marked semi-mechanical.

10. **Williams, "Trade Stocks and Commodities with the Insiders" (2005), ch.4 "The COT Index".**
    Commercial index = (this week's net position minus the three-year low) divided by the
    three-year high minus the three-year low, times 100, on a 156-week lookback; long below 20,
    exit or short above 80. Weekly, positioning-driven, holds for months. The project already
    holds CFTC TFF data, so this is testable without new data. Yields S7.

11. **Connors & Alvarez, "Short Term Trading Strategies That Work" (2008).** RSI(2) at or below 5
    with price above its 200-day average, exit on the first close above the 5-day average.
    Queue: it is a short-hold, high-frequency rule, and the cost model is the least favourable
    place for it, so it goes behind the rare-trade candidates.

12. **Pagonidis (2013), "The IBS Effect: Mean Reversion in Equity ETFs".**
    https://qusma.com/wp-content/uploads/2013/09/The-IBS-Effect-Mean-Reversion-in-Equity-ETFs.pdf
    Internal bar strength = (close - low) / (high - low); long at 0.2 or below, short at 0.8 or
    above. Queue, same reason as 11, plus it is equity-ETF evidence applied to FX.

13. **Brock, Lakonishok & LeBaron (1992), Journal of Business 65(4).** Moving-average and
    trading-range-break rules on the Dow. Its trading-range rule is the Donchian breakout, so it
    folds into S1 and S2 rather than adding a rule. Its real use here is as the caution: the
    paper's apparent significance was overturned by Sullivan, Timmermann & White (1999),
    "Data-Snooping, Technical Trading Rule Performance, and the Bootstrap", Journal of Finance
    54(5), which is the method the project's correction already follows.

## D. Rejected, and why

- Anything whose entry is "buy support", "wait for confirmation", "trade the reaction", or a
  pattern drawn by eye. Not codable without guessing.
- Ichimoku, Elliott, Gann, Wyckoff, and most of the pattern-recognition literature: the
  definitions are not deterministic enough to preregister.
- Rules that need data the project does not hold: order flow, dealer inventory, real yields,
  swap rates, forward points, single-stock or index-constituent histories. Recorded as blocked,
  not as tested.
- Vendor and forum systems published only as an equity curve with no rule text.
- Anything published after the fact to explain one market episode.

## E. What this program will not do

It will not tune a published rule until it passes. Each source is registered once, at the
parameters the source states, and the parameter sets I fix are in the ledger before the first
run. If a rule needs a parameter sweep to look alive, that is the answer: it is dead.
