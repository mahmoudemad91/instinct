# Public trading rules worth testing, stated as rules

Friday, December 11, 2026. Prepared for the Nasdaq index programme.

Eleven rules are below. Each one is written out as entry, exit, clock anchor and instrument, taken from a source that states the rule rather than only a result. No performance number from any source appears in this document. The only numbers are the programme's own cost figures and arithmetic done on them.

The short version: public material that states a rule completely is rare, and on his wrapper the candidates split into two piles that fail for opposite reasons. Calendar and event rules are cheap to run, because his carry is charged per day held, but his panels hold only about 7 to 10 observations per year of them. Intraday rules have the sample but pay his spread hundreds of times a year, and the one published systematic falsification on Nasdaq futures found no intraday OHLCV family clearing a two-point round trip. That paper's friction assumption is cheaper than his.

## Where fully specified rules actually live

- Papers, first. SSRN, NBER working papers, arXiv q-fin, and the journals (Journal of Finance, Journal of Financial Economics, Review of Financial Studies, Journal of Banking and Finance, Financial Analysts Journal). A published paper states the signal, the formation and holding period, and the sample. This is where the eleven below came from.
- Aggregators that restate the rule. Quantpedia has a "strategy profile" block per entry with the rule in plain sentences and a link to the paper. It is a blog-grade restatement, useful for cross-checking a rule, not a source of truth on its own.
- Code repositories. QuantConnect's Strategy Library and its research posts, and the `paperswithbacktest/awesome-systematic-trading` GitHub repository, which carries one implementation file per paper. The MQL5 code base carries implementations for MetaTrader, some of them faithful to a named paper and parameterised with that paper's defaults. Code is the most precise statement of a rule that exists, and the easiest to check for what the paper left out.
- Practitioner libraries. Sites that state universe, bars, position size and rebalance for a named paper. Useful for spotting where the papers disagree with each other about the same rule; not evidence of anything.
- What is mostly not there: anything that gives a rule and a sample honestly. Most pages encountered gave a result and a chart, and are noted in one line at the end rather than listed.

## How to read the cost column

From the overnight test's own itemisation, his round trip is about 0.015% of notional on the spread (both fills), long carry is 0.0201% per calendar day, and short carry is 0.0036% per calendar day. One index point at 20,000 is 0.5 basis points.

So a rule's annual cost hurdle is set by how many round trips it makes and how many calendar days it is held, not by how long the year is:

| Rule | Round trips a year | Days held a year | Spread cost | Carry cost | Hurdle, % of notional a year |
| --- | --- | --- | --- | --- | --- |
| Pre-FOMC drift | 8 | 8 | 0.12% | 0.16% | **0.28%** |
| Pre-holiday | 8 | 8 | 0.12% | 0.16% | **0.28%** |
| Santa Claus rally | 1 | 10 | 0.02% | 0.20% | **0.22%** |
| Turn of the month | 12 | 48 | 0.18% | 0.96% | **1.1%** |
| Option-expiration week | 12 | 84 | 0.18% | 1.69% | **1.9%** |
| Halloween, long leg | 1 | 180 | 0.02% | 3.62% | **3.6%** |
| Halloween, short leg | 1 | 180 | 0.02% | 0.65% | **0.66%** |
| Intraday momentum | 252 | 0 | 3.78% | 0 | **3.8%** |
| Noise-area momentum | ~240 | 0 | 3.6% | 0 | **3.6%** |
| Volatility-managed | 12 | 365 | ~0.1% | 7.33% | **7.4%** (same as buy-and-hold) |

That table is the whole argument about his wrapper. A rule held overnight pays for the night; a rule that is flat by the close pays his spread instead, and at one round trip a day the spread is more expensive than a year of nights would be for a rule that trades eight times.

## The eleven

### 1. Pre-FOMC announcement drift

- **Rule.** Long the index from 14:00 ET on the day before a scheduled FOMC announcement to 14:00 ET on the announcement day. Flat otherwise. No stop, no target; the exit is the clock. Scheduled meetings only, eight a year; the paper's pre-1994 variant is close-to-close on the meeting day because announcements were not published then.
- **Clock anchor.** 14:00 ET (pre-1994: 16:00 ET close).
- **Instrument as specified.** S&P 500 index and SPX futures; also checked on DAX, FTSE, CAC, IBEX, SMI, TSX, Nikkei.
- **Source type.** Paper. Lucca & Moench, *The Pre-FOMC Announcement Drift*, Journal of Finance 2015.
- **URLs.** https://www.emanuelmoench.com/files/papers/Lucca_Moench(JF2015).pdf and https://doi.org/10.1111/jofi.12196
- **Testable on his data.** Yes, directly. It needs the Fed's published meeting calendar and the 14:00 ET bar, which is the 21:00 server bar on his feed. Two fills, one night of carry, eight times a year.
- **Caveat that matters more than the rule.** The drift is documented as having faded after 2015, and as having been concentrated in meetings with a press conference before that. His CFD file starts in 2019, which is entirely inside the faded period. The honest expectation is a null, and the value of running it is that it is the cheapest possible null: eight trades a year, 0.28% of notional a year in cost. Sources for the decay: https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence/ and https://pmc.ncbi.nlm.nih.gov/articles/PMC7525326/
- **Adjacency flag.** It is a conditioned version of holding through the night on eight specific dates. If you treat it as a variant of the overnight family you rejected, drop it.

### 2. Market intraday momentum (first half hour to last half hour)

- **Rule.** At 10:00 ET compute the first-half-hour return. If positive, be long; if negative, be short; if exactly zero, no trade. Enter at 15:30 ET, exit at the 16:00 ET close. One trade a day at most, no stop. The paper's definition of the first half hour runs from the previous close to 10:00; the session-only variant runs from the 09:30 open to 10:00, and both should be run because they are different signals.
- **Clock anchor.** 10:00 ET signal, 15:30 ET entry, 16:00 ET exit.
- **Instrument as specified.** SPY, 1993-2013.
- **Source type.** Paper, plus a frozen third-party specification. Gao, Han, Li & Zhou, *Market intraday momentum*, Journal of Financial Economics 2018.
- **URLs.** https://doi.org/10.1016/j.jfineco.2018.05.009 ; rule statement in code-ready form at https://ripbacktest.com/posts/intraday-momentum-nq/ih_spec.md ; abstract at https://www.semanticscholar.org/paper/Market-intraday-momentum-Gao-Han/eb5931b46eb39831d053babe7bfed0f4687f0cea
- **Testable on his data.** Yes, on both feeds. It has the sample: about 250 trades a year, so roughly 1,600 on the CFD and 2,500 on the ETF.
- **Cost is the whole test.** One round trip a day is 3.8% of notional a year in spread. A 30-minute hold has to beat that.
- **Prior to read first.** The closest published test to this on Nasdaq futures is a systematic falsification of fourteen intraday OHLCV signal families on MNQ, which reports that none clears a two-point round-trip friction, and that the gross edge available to next-bar execution is smaller than that friction. Two points is cheaper than his three. https://arxiv.org/pdf/2605.04004v1

### 3. Noise-area intraday momentum

- **Rule.** For each minute of the session, take the average of |close at that minute / session open - 1| over the previous 14 sessions. Upper band = max(today's open, previous close) x (1 + that average); lower band = min(today's open, previous close) x (1 - that average). The max/min against the previous close is what widens the band after a gap. Every 30 minutes from 10:00 to 15:30 ET, on the close of the last one-minute bar: buy if price is above the upper band, sell if below the lower band. Exit at 16:00 ET, or on a cross back through the opposite band. The paper has no stop loss; the reference implementation checks stops only on the semi-hourly bars.
- **Clock anchor.** 09:30 ET open, checks at 10:00 through 15:30, flat at 16:00.
- **Instrument as specified.** SPY. The reference MetaTrader implementation is parameterised for Nasdaq 100.
- **Source type.** Paper, plus a code repository.
- **URLs.** https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf and https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4824172 ; code at https://www.mql5.com/en/code/79868
- **Testable on his data.** Yes. It needs 14 prior sessions of one-minute bars, which his file has.
- **Cost is again the test.** About 240 round trips a year is 3.6% of notional a year in his spread before anything else.
- **Two replications exist and I did not get to their conclusions.** Both are 2026 and both are titled as independent replications of this paper; the abstracts I could reach stop before the result. They should be read before this gets a trial budget. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7290621 and https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7323419
- **Adjacency flag.** This is the closest of the eleven to the opening-range breakout you rejected. It differs in mechanism: the bands come from the average 14-day move at the same minute rather than from today's own first-30-minute range, entries are only on semi-hourly closes rather than on a stop order, the exit is a band or VWAP cross rather than a fixed R multiple, and there is no stop. If you read that as a variant, drop it.

### 4. Turn of the month

- **Rule.** Enter long at the close of the last trading day of the month (Day -1). Exit at the close of the third trading day of the following month (Day +3). Flat otherwise. No stop.
- **Clock anchor.** Daily close.
- **Instrument as specified.** CRSP value-weighted and equal-weighted US market indices 1926-2005; 35 countries.
- **Source type.** Paper, plus an aggregator restatement and a code repository.
- **URLs.** https://business.purdue.edu/faculty/mcconnell/publications/Equity-Returns-at-the-Turn-of-the-Month.pdf and https://doi.org/10.2469/faj.v64.n2.11 ; restatement at https://quantpedia.com/strategies/turn-of-the-month-in-equity-indexes ; implementation at https://github.com/paperswithbacktest/awesome-systematic-trading/blob/main/static/strategies/turn-of-the-month-in-equity-indexes.py
- **Testable on his data.** Yes. Twelve round trips a year, 1.1% of notional a year in cost, and about 84 trades on the CFD file.
- **Where the sources disagree, and it is not a detail.** The window is defined three ways in the literature: last trading day plus the first three (Lakonishok-Smidt, McConnell-Xu); the first four trading days (Hensel-Ziemba); and three days before month-end through three days after (Etula et al.). A practitioner library documents all three side by side at https://orbitalaip.com/strategies/r06 . Pick one before running and record it, because choosing the best of the three afterwards is a fitted parameter.
- **Caveat.** An earlier test on S&P 500 futures concluded the effect disappeared there after 1990, which McConnell and Xu report and address. His file starts in 2019.

### 5. Halloween indicator (sell in May)

- **Rule.** Long the index from the close of the last trading day of October to the close of the last trading day of April. Flat, or short, from the last trading day of April to the last trading day of October. One round trip a year, no stop.
- **Clock anchor.** Daily close, month ends.
- **Instrument as specified.** Equity index returns for 108 markets; originally 37 country indices.
- **Source type.** Paper.
- **URLs.** https://doi.org/10.1257/000282802762024683 and https://www.bnains.org/backtest/periode/The_Halloween_Indicator_everywhere_and_all_the_time_-_Ben_Jacobsen_%26_Cherry_Y._Zhang.pdf
- **Testable on his data, but it cannot produce an answer.** Seven years is seven trades. On his wrapper the long leg costs 3.6% of notional a year in carry, which is the highest hurdle of the eleven; the short leg costs 0.66%, because his short swap is a fifth of his long swap. If it is run, run it as the short leg and label it an anecdote.

### 6. Pre-holiday effect

- **Rule.** Long the index over the single session immediately before a market holiday: enter at the prior close, exit at the pre-holiday close. The eight holidays in the paper are New Year's Day, Presidents' Day, Good Friday, Memorial Day, July 4, Labor Day, Thanksgiving and Christmas. No stop.
- **Clock anchor.** Daily close, US exchange holiday calendar.
- **Instrument as specified.** CRSP value-weighted and equal-weighted US indices, 1963-1982, with hourly DJIA returns inside the pre-holiday day.
- **Source type.** Paper, plus a 2024 out-of-sample re-examination.
- **URLs.** https://doi.org/10.1111/j.1540-6261.1990.tb03731.x and https://repec.udesa.edu.ar/pub/Finanzas/Journals/Journal%20of%20Finance/45/5/2328753.pdf ; out-of-sample at https://www.emerald.com/cfr/article-abstract/13/3-4/531/1326451/The-Pre-Holiday-Premium-of-Ariel-1990-Has-Largely
- **Testable on his data.** Mechanically yes, and cheaply (0.28% a year, eight trades). But the 2024 extension finds the premium now exists only among small firms, with the difference gone for large firms. An index rule is a large-firm rule. Expect a null, and know before running that the null is the likely outcome.
- **Trap for his feed.** His CFD session runs through the US holiday. The trade must be anchored to the NYSE calendar, not to his broker's session calendar, or it will hold on the wrong day.

### 7. Option-expiration week

- **Rule.** Long the index from the close of the Friday before the week containing the third Friday of the month, to the close of that third Friday. Flat otherwise. No stop.
- **Clock anchor.** Daily close, third-Friday calendar.
- **Instrument as specified.** S&P 100 stocks, weekly returns.
- **Source type.** Paper, plus an aggregator restatement.
- **URLs.** https://doi.org/10.1016/j.jbankfin.2013.07.030 and https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1571786 ; restatement at https://quantpedia.com/strategies/option-expiration-week-effect
- **Testable on his data.** Yes. Twelve round trips a year, 1.9% of notional a year in cost if entered at the prior Friday's close, or 1.1% if entered at Monday's open. About 84 trades on the CFD file.
- **Where the specification is loose.** The paper measures Friday-close to Friday-close weekly returns, so the tradable version and the measured version differ by the Friday-to-Monday weekend. Fix that choice in the register before running. The paper also reports the fourth-Friday week as the weak one, which is a second leg you could test but should not add after seeing the first.
- **Data note.** The stated mechanism is option-market-maker delta hedging, which the paper measures with option activity per stock. On a single index you can test the return pattern, not the mechanism.

### 8. Santa Claus rally

- **Rule.** Long the index from the close of the fifth-to-last trading day of December to the close of the second trading day of January. Flat otherwise.
- **Clock anchor.** Daily close, exchange calendar.
- **Instrument as specified.** S&P 500.
- **Source type.** Reference/practitioner. The window was named by Yale Hirsch of the Stock Trader's Almanac in 1972; the clearest public statement of the window is https://www.investopedia.com/terms/s/santaclauseffect.asp
- **Testable on his data.** Mechanically yes, at 0.22% a year in cost, but seven years is seven trades. Anecdote, not an answer. Listed because it is the cheapest rule in the set to code and it closes out the calendar family with the others rather than on its own.

### 9. Volatility-managed exposure

- **Rule.** Size the position to the inverse of the previous month's realized variance: exposure_t = c / RV_t, where RV_t is the sum of squared daily returns over the previous 22 trading days, rebalanced monthly. This is a sizing rule, not a signal: it is always in the market, just less of it after a volatile month.
- **Clock anchor.** Month end, daily returns inside the month.
- **Instrument as specified.** US market factor and other equity factors, 1926-2015.
- **Source type.** Paper, with the published PDF available.
- **URLs.** https://amoreira2.github.io/alan-moreira.github.io/VolPortfolios_published.pdf and https://doi.org/10.1111/jofi.12513 ; https://www.nber.org/papers/w22208
- **Testable on his data.** Yes, and it is the only candidate here that is not a timing rule.
- **Two reasons it may not be worth a trial on his wrapper.** It pays his full long carry because it is always long, so it competes with buy-and-hold rather than with cash, and its stated benefit is a better risk-adjusted profile rather than a lower cost. And the constant `c` is chosen so that average exposure matches the unscaled portfolio over the sample, which is a look-ahead element. On a single index with his carry, the honest version of this test is "does inverse-vol sizing beat buy-and-hold after the same 7.33%".

### 10. FX carry

- **Rule.** Universe of 10 to 20 currencies. Long the three with the highest central bank policy rates, short the three with the lowest, equal weight, dollar-neutral, rebalanced monthly. Idle cash earns the overnight rate.
- **Clock anchor.** Month end.
- **Instrument as specified.** G10 and emerging currency spot and forward rates against USD.
- **Source type.** Aggregator restatement of the academic literature, plus the paper behind the portfolio-formation method.
- **URLs.** https://quantpedia.com/strategies/fx-carry-trade ; https://doi.org/10.1093/rfs/hhr068 ; https://www.nber.org/papers/w14082
- **Testable on his data.** No. This needs a monthly panel of spot rates and policy rates for a dozen currencies. His files here are NDX and QQQ. If his broker carries FX CFDs, the rule is codable, but the spread and swap are his broker's FX terms, not the index terms this programme has measured, and would have to be measured the same way first.

### 11. Currency momentum

- **Rule.** At the end of each month, rank the available currencies by their lagged return over the formation period f, where f is 1, 3, 6, 9 or 12 months. Form six portfolios by that ranking, equal counts. The tradable leg is long the top sixth ("High") and short the bottom sixth ("Low"), dollar-neutral, held for h months with h = 1, 3, 6, 9 or 12. Each (f, h) pair is a separate strategy.
- **Clock anchor.** Month end.
- **Instrument as specified.** Up to 48 currencies against USD, 1976-2010.
- **Source type.** Paper, with a working-paper version that states the construction in full.
- **URLs.** https://www.bis.org/publications/working-paper-366-currency-momentum-strategies.pdf and https://doi.org/10.1016/j.jfineco.2012.06.009
- **Testable on his data.** No, for the same reason as 10.
- **Note for the register.** The (f, h) grid is 25 strategies. Running all of them is 25 trials, not one, and the paper itself reports that the result is sensitive to transaction costs. Any FX trial has to declare its (f, h) before it runs.

A third FX family (currency value, ranking currencies by how far the real exchange rate has drifted from its long-run mean) exists and is published, but I did not verify its specification, so it is not listed as a candidate.

## Results-only material, listed in one line each

- MQL5 Market listings such as "Unbreakable Nasdaq" and "NasdaqRsiPullbackWithSp500" are sales pages for compiled expert advisors: a price, an equity curve, no rule. Advertisements.
- "Overnight Dip Buying and Gap-Up Morning Breakouts in Nasdaq-100 Futures" (duediligence.fyi) is results-forward and, in any case, sits inside the families already rejected.
- Blog posts of the "this Nasdaq strategy made X% a year" shape, and the strategy-library sites that publish an equity curve without universe, bars and rebalance, were skipped. Two of them appeared repeatedly in searches and neither states a rule.

## What I did not include, and why

The four rejected families: cash-open opening range breakouts, intraday reclaim of a prior session extreme, the close-block short, and overnight drift. Also excluded as already spent: RSI2 and the frozen Strategy A variants, and the IBS turn-of-week mean reversion, which the programme has already declined on sample grounds. Nothing above is a variant of any of them, with the two adjacency flags in items 1 and 3 for you to rule on.

## What the sample can support

The programme's bar is t >= 3.3. That sets a minimum edge per trade that depends only on how many trades there are:

| Trades | Mean edge needed per trade, in standard deviations |
| --- | --- |
| 56 | 0.44 |
| 84 | 0.36 |
| 120 | 0.30 |
| 250 | 0.21 |
| 1,600 | 0.08 |

Which is the shape of the whole problem. The eight-a-year rules have 56 trades on his CFD file and need an edge of nearly half a standard deviation per trade. The daily rules have 1,600 trades and need almost nothing per trade, but each of those trades pays about 1.5 basis points of round-trip spread, and no public intraday rule on this instrument has been shown to clear that.

## Sources

Every URL above was fetched during this work except the two SSRN replication abstracts for item 3 (fetched, but truncated before their conclusions), the SSRN Stivers-Sun page (fetched, abstract complete), and the Critical Finance Review pre-holiday page (fetched, abstract complete). No source's performance figures were used anywhere in this document.
