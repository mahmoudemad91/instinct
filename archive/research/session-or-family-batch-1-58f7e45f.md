# Session and opening-range family, batch 1

Prepared 11 December 2026. All sources read on 11 December 2026. Every rule below is transcribed from the source it names; the source's own performance claims are kept in a separate line and are never treated as evidence. No rule was tested, no cell was spent, no number was adopted.

Test applied to each item: instrument, timeframe, session, entry, exit, stop, and what happens when the entry and exit conditions are both true.

---

## A. Passes all six fields

### A1. Noise-area intraday momentum on SPY

- Source: Carlo Zarattini, Andrea Barbon, Andrew Aziz, "A Profitable Day Trading Strategy For The U.S. Equity Market" (Swiss Finance Institute Research Paper 24-97; SSRN 4729284). PDF at https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf . SSRN record dated 16 February 2024.
- Provenance: the authors' own backtest. One author sells trading education. This is a published rule set, not a trader describing live practice.

Specification, verbatim from section 3:

> "For each day t - i and time-of-day HH:MM, calculate the absolute move from Open as move = |Close(t-i,HH:MM) / Open(t-i,9:30) - 1|, where i = [1, 14]"

> "For each time-of-day HH:MM, calculate the average move over the last 14 days as sigma = (1/14) * sum(move)"

> "UpperBound(t,HH:MM) = max(Open(t,9:30), Close(t-1,16:00)) * (1 + sigma)"

> "LowerBound(t,HH:MM) = min(Open(t,9:30), Close(t-1,16:00)) * (1 - sigma)"

> "if the market breaches the boundaries of the Noise Area, our strategy initiates positions in accordance with the prevailing intraday move, going long if the price is above the Noise Area and short if it is below. To mitigate the risk of overtrading caused by short-term market fluctuations, trading is restricted to semi-hourly intervals, specifically at HH:00 and HH:30."

> "Positions are unwound either at market Close or if there is a crossover to the opposite boundary of the Noise Area. In the event of such a crossover, the existing position is closed, and a new one is initiated in the opposite direction to align with the latest evidence of demand/supply imbalance. Stop losses can also be triggered only on semi-hourly intervals."

> "The strategy allocates exposure equal to 100% of the equity available at the beginning of each trading day."

| Field | Value |
| --- | --- |
| Instrument | SPY |
| Timeframe | intraday price sampled at HH:00 and HH:30 only; per-time-of-day sigma over the previous 14 sessions |
| Session | US regular session, 09:30 open to 16:00 close ET; all positions flat at the close |
| Entry | at a semi-hourly mark: long if price is above the upper boundary, short if below the lower boundary |
| Exit | market close, or crossover to the opposite boundary |
| Stop | the opposite boundary, evaluated only at semi-hourly marks |
| Both conditions true | stated: a crossover closes the existing position and opens the reverse position at the same mark |

Author's claim, recorded and not adopted: the paper reports a positive result on SPY 2008 to 2024 net of a commission of $0.0035 per share, and a variant using the opposite band as a trailing stop.

Economic reason to persist: the paper's own explanation is that intraday trends come from a persistent imbalance between buyers and sellers that is visible only once price leaves the range that ordinary two-way flow produces. The deeper reason sits in the literature it builds on (Gao, Han, Li and Zhou; Admati and Pfleiderer): day-traders who provide liquidity at the open unwind before the close, and informed traders concentrate their trading in the high-volume open and close. That mechanism predicts the effect should be concentrated in high-volume, high-volatility sessions, which is testable as a conditional rather than as a raw hit rate. The mechanism does not depend on this sample.

Caveat: needs 09:30 to 16:00 ET intraday data on a US equity ETF. If the "noise area breakout" already in a forward test in the programme is this rule, it is a duplicate and should be recorded as such.

---

## B. One field short (not queue entrants as written)

### B1. Zarattini and Aziz 5-minute ORB on QQQ

- Source: "Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy vs. Benchmark in the US Stock Market", Carlo Zarattini and Andrew Aziz. First version 24 April 2023, this version 22 September 2025. PDF: https://concretumgroup.com/wp-content/uploads/2026/02/Can-Day-Trading-Really-Be-Profitable.pdf . SSRN 4416622: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4416622
- Secondary transcription of the same rules, read as a cross-check: https://orderblock.net/rulebook/zarattini-aziz-qqq-orb

Verbatim from section 2:

> "if during the first 5 minutes the market moved up, we took a bullish position starting from the second candle's opening price. Conversely, if the first 5-minute candle was negative, we took a bearish position at the open of the second 5-minute candle. No positions were opened when the first 5-minute candle was a doji (open = close). The stop loss was placed at the low of the day (which was the low of the first 5-minute candle) for a long trade, and at the high of the day (which was the high of the first 5-minute candle) for a short trade."

> "We set the profit target at 10x the $R. Should the target not have been reached by the end of the day (EoD), we liquidated the position at market closure."

| Field | Value |
| --- | --- |
| Instrument | QQQ; TQQQ variant for the leveraged version |
| Timeframe | 5-minute candles |
| Session | US regular session, 09:30 to 16:00 ET |
| Entry | market at the open of the second 5-minute candle, direction = sign(close - open) of the first candle; doji = no trade |
| Exit | 10R target, or the close of the session |
| Stop | first candle low for a long, first candle high for a short |
| Both conditions true | NOT STATED. The paper never says what happens when the stop and the 10R target are both touched inside one 5-minute bar, nor when the second candle opens already at or beyond the stop |

What it needs to become codeable: one tie-break convention (stop taken before target) and one gap rule. Neither is the authors'. A later third-party NQ specification does state a convention of this kind (https://ripbacktest.com/posts/opening-range-breakout-nq-futures/orbq_spec.md , frozen 17 October 2026, "if the stop and the target are both touched, the stop is taken"), but that is a separate author's choice, not the paper's.

Author's claim, recorded and not adopted: about 24% winners and +0.13R per trade on QQQ, with 675% total return net of commissions and no slippage model; 1,484% on TQQQ.

Economic reason to persist: the opening auction concentrates the overnight information flow into one price, and the first five minutes are where the largest participants express it. That is a real reason, but the rule as written puts the entire result in the right tail (24% winners with a 10R target), so it is highly sensitive to fill quality and to the few large days.

### B2. London-open two-sided straddle

- Source: Forex Factory thread "Another Simple London Breakout System (with a twist)", first post by user Shemski, 16 March 2016. https://www.forexfactory.com/thread/583224-another-simple-london-breakout-system-with-a-twist

Verbatim:

> "During the first few seconds of the London's opening set two orders, one Long and one Short with the same size, using a SL of 30 pips (I only risk max 2% of portfolio per trade). -Set both TP's to 70 pips -Leave your computer and do something else!"

> "This system works best on non-major pairs. EU, EG, GU, UC tend to be a bit to volatile for this system."

> "You will lose at least one trade every single day! get used to it, it is part of the system!"

| Field | Value |
| --- | --- |
| Instrument | NOT NAMED. The author says non-major pairs and later mentions GA and AN as examples |
| Timeframe | execution at the London open; pips, no bar size needed |
| Session | London open, both orders placed in the first seconds |
| Entry | two simultaneous market orders, one long and one short, equal size |
| Exit | 70 pips on each side |
| Stop | 30 pips on each side |
| Both conditions true | by design both positions are opened at the same moment; each is closed independently |

Author's claim, recorded and not adopted: 28 trades over 14 days, 13 winners at 70 pips and 15 losers at 30 pips, which the author sums to 460 pips.

Economic reason to persist: the London open is the largest liquidity handoff of the day, and the pair that trades almost not at all in Asia and heavily in London has a genuine session discontinuity. A symmetric straddle is a pure bet on range expansion at that handoff, and it pays the spread twice and loses one leg almost every day, so the bar it has to clear is high.

### B3. London breakout of the Asian range

- Source: "London Breakout Strategy: Rules for the Asian Range", The Right Trader, updated 13 October 2026. https://therighttrader.com/learn/trading-strategies/london-breakout-strategy
- Provenance: a content site, and it says so. The page states that the ATR filter, the UTC clock, the 1R target and the noon exit "are this page's rules, not a recovered original formula". So this is a constructed specification, not a practitioner's account.

Verbatim rules:

> "Asian high and low come from bars that open from 00:00 UTC inclusive to 07:00 UTC exclusive. H is high minus low. D is daily ATR(14). Skip the day if H is under 0.25 times D or over 0.80 times D."

> "From 07:00 UTC inclusive to 10:00 UTC exclusive, take the first 15-minute close above the high as a long, or below the low as a short. If both print, take the earlier one. If neither prints, do nothing."

> "A long stops at the Asian low. A short stops at the Asian high. A gap through the stop fills at the open."

> "The target is 1R from the entry close. If the trade is still open on the first 15-minute close at or after 12:00 UTC, exit there. Stop, target, or time: the first one wins."

| Field | Value |
| --- | --- |
| Instrument | NOT NAMED: "a major spot pair" |
| Timeframe | 15-minute bars |
| Session | range 00:00 to 07:00 UTC, entries 07:00 to 10:00 UTC, flat by 12:00 UTC |
| Entry | first 15-minute close outside the range, one trade per pair per day, earlier side wins if both print |
| Exit | 1R target, or the first 15-minute close at or after 12:00 UTC |
| Stop | far side of the range, gap fills at the open |
| Both conditions true | stated for the entry side (earlier close wins) and for stop, target and time (first one wins) |

Missing: one named instrument. It is otherwise the most completely written session rule set found in this sweep.

Economic reason to persist: same session-handoff reason as B2, with an explicit volatility gate. The gate is the part that carries any mechanism, because it restricts the trade to days where the Asian range was neither compressed nor already expanded.

---

## C. Fails the specification test

These are ideas, not candidates, with the field that fails named.

- **Crabel ORB with stretch** (Stocks and Commodities reprint V.6:9, "Playing the opening range breakout Part 1", by Toby Crabel, https://store.traders.com/-v06-c09-playing-pdf.html). Verbatim: "a buy stop is placed that amount above the high of the opening range and a sell stop is placed the same amount below the low of the opening range. The first stop that is traded is the position and the other stop is a protective stop. The stretch is determined by looking at the previous 10 days and averaging the differences between the open for each day and the closest extreme to the open on each day." Fails: the length of the opening range is never given, the instrument is never given, and the exit is never given. A secondary card states the same gaps openly (https://ideas.finetiqsystems.com/en/ideas/crabel-nr4-orb/ : "the length of the range is not named").
- **Crabel 2026 baseline** (Toby Crabel, "The Evolution of the Opening Range Breakout", Substack, 20 April 2026, https://tobycrabel.substack.com/p/the-evolution-of-the-opening-range). Verbatim: "The system enters at 0.80 times the 10-day average range, with no stops or profit targets, and exits on the next day's open." Fails: no rule for the case where both the buy and the sell level are reached in the same session; "average range" is not defined as high-minus-low or true range; the instrument is a growing basket across a century. The no-stop field is at least stated rather than omitted, which is why this is the closest of the book-derived items.
- **ACD, Mark Fisher** (framework summary at https://nexusfi.com/a/strategies/acd-trading-method , version 3 dated 1 June 2026; glossary at http://www.clever-trading-strategies.com/primer_on_acd_method.html). The A and C offsets are deliberately not standardized, and acceptance beyond the level is a discretionary judgement by the author's own description. One precise element worth keeping: a failed A is defined as price reaching the A level but not holding it for at least half the opening range time before trading back inside the range. Fails: entry and stop both depend on a judgement call.
- **Initial balance breakout** (https://level2lab.com/en/strategies/initial-balance-breakout/ , undated). Fails: two alternative entries ("a 5- or 30-minute candle closes outside the IB"), an undefined trailing stop for the runner, and discretionary filters (IB "rather narrow", no major release).
- **Raschke first-hour material** (Linda Bradford Raschke, 2008 workshop manual, https://mavidano.wordpress.com/wp-content/uploads/2021/03/raschkehandout.pdf). Contains claims that can be turned into hypotheses but no tradeable rule: "If the first 15-minute bar of the day is greater than the previous first 15-minute bar of the past 7 days, there are high odds for continuation in the direction of the initial move", and "Half the time a push outside the first hour's range will lead to a close in the upper or lower extreme of the day's range, and about half the time, price will fail to follow-through". Fails: no stop, no exit, no threshold.
- **Gao, Han, Li and Zhou, intraday momentum** (SSRN 2440866, current version October 2014, https://www.smallake.kr/wp-content/uploads/2015/01/SSRN-id2440866.pdf). This is a predictive regression (first half-hour return on the last half-hour return), not a trade rule. Fails: no entry threshold, no stop, no exit. Its value is the mechanism, not the rule.

Also surfaced and not read in depth: a 2026 cluster of third-party negative ORB studies (for example https://mulhamfetna.com/projects/trading-strategy-finder/orb-null-study/ , https://doi.org/10.2139/ssrn.7428398 , https://thinridge.io/orb ). No numbers taken from any of them.

---

## D. Contradiction and post-mortem evidence

The most valuable item in this sweep is the strategy's own author conceding the decay and naming the mechanism.

**Toby Crabel, Substack, 20 April 2026** (URL above): the primary session open no longer concentrates liquidity and information the way it did, so the concept "must be modified"; his own long-run test shows "a gradual decline in both dollars per contract and Sharpe ratio over time".

**Toby Crabel, Top Traders Unplugged, 15 April 2026** (https://www.toptradersunplugged.com/podcast/where-is-the-open-ft-toby-crabel/). Verbatim:

> "Other than 1960-1962, which was one of the worst periods for what we would have done, what we do, the last two or three years have been equally as bad."

> "I think the reason why that's deteriorating like it is, is because where is the open? For God's sake. I mean, there's so much volume in the 24-hour sessions it's impossible to determine what the open is."

> "there are markets that do trade primary sessions like the old '80s... So, when that is happening, those markets have much better results for the opening range breakout concept."

That last line is a testable cross-sectional prediction from the author himself: the effect should be stronger in instruments that still have a genuine single-session open and weaker in instruments with a liquid 24-hour session. It also gives the family a reason to be dead in the instruments the programme trades, which is a statement about mechanism, not about a sample.

**Elite Trader, 15 November 2007**, thread "Index Vol Breakout Systems" (https://www.elitetrader.com/et/threads/index-vol-breakout-systems.109634/). The opening post reports backtests of time-based (30, 60 minute) and volatility-based breakouts with several exit types, and concludes that on their own these strategies "no-longer" work and are "little more than an entry trigger". A reply quotes Crabel's book, page 251: "Evidence clearly suggests that Opening Range Breakout trades are not something that should be taken every day. Other information must be integrated when considering a trade of this type". Note the date: the same complaint is being made in 2007, which argues against treating the recent weakness as a new regime break.

**Reddit, 2025 to 2026**, four threads read in full:
- r/Daytrading, "Opening Range Breakout not working anymore?", 25 May 2026, https://www.reddit.com/r/Daytrading/comments/1tne4s9/opening_range_breakout_not_working_anymore/ . Poster reports five months of 5-minute ORB at roughly 85% winners, then two weeks at 40%. The most useful reply argues that ORB pays during expansion and dies during compression, so the win rate is a regime reading rather than an edge.
- r/algorithmictrading, "ORB strategies doesnt work?", 27 February 2026, https://www.reddit.com/r/algorithmictrading/comments/1rfyyak/orb_strategies_doesnt_work/ . Several posters report negative expectancy across ranges and timeframes. The sharpest objection is mechanistic: every new high is a breakout of some prior range, and drawing the line at the open adds no predictive power; the filters people add are the edge, not the rule.
- r/TopStepX, "Is the 15 min ORB dead", 21 March 2026, https://www.reddit.com/r/TopStepX/comments/1s01nie/is_the_15_min_orb_dead/ . Prop traders reporting funded accounts built on ORB then a month of losses. The recurring explanation is that the move now happens overnight, so the New York session delivers a corrective or exhausted tape.
- r/FuturesTrading, "Does Open Range Really work for anyone here?", 16 July 2025, https://www.reddit.com/r/FuturesTrading/comments/1m13qw4/does_open_range_really_work_for_anyone_here/ . One reply reports that the better trade is fading the opening range edge rather than breaking it. Another points at distance from VWAP at the open as the discriminating condition.
- r/Daytrading, "I tested the Opening Range Breakout on MNQ futures (2019-2026) with proper rollover and OOS testing", 12 March 2026, https://www.reddit.com/r/Daytrading/comments/1rrn609/i_tested_the_opening_range_breakout_on_mnq/ . A careful amateur test with rollover handling and an out-of-sample window, reporting that the edge is thinner than advertised and does not beat buy and hold in absolute return. His own rules are incomplete (a "fixed risk-reward multiple" and an unspecified max loss), so this is not a candidate; it is evidence about how the family behaves when tested honestly.

Read together, the post-mortems converge on one mechanism: the opening range is a volatility-state detector, not a direction detector. That is consistent with the programme's own finding that a wide stop destroyed the gross edge, and with the observation that a rule whose only justification is that it worked in the sample is a fit.

---

## E. Ranking by economic reason to persist

1. **Noise area on SPY (A1).** Mechanism named and structural: end-of-day unwinding of day-trader inventory plus informed trading clustered at the open and close. The mechanism also generates a conditional prediction (stronger on high-volume, high-volatility days) that can be tested separately from the rule.
2. **London open and Asian range (B2, B3).** Mechanism is the session liquidity handoff, which is a real discontinuity in who is trading, not a chart pattern. Weakness: both versions are retail constructions, and the straddle pays the spread twice.
3. **QQQ 5-minute ORB (B1).** Mechanism is the opening auction concentrating overnight information. Weaker than 1 and 2 because the authors offer no mechanism beyond momentum, and because a 24% win rate with a 10R target means the whole result sits in a handful of days.
4. **Crabel stretch ORB (C).** Same mechanism as 3, and its own author now reports the decay and says why. Not a candidate as written in any case.

---

## F. Housekeeping

- Nothing was tested, no cell spent, no parameter searched.
- No performance number from any source was adopted, including the two published papers.
- Nothing was sent to the user.
- Duplicate risk: A1 may already be the programme's "noise area breakout" forward test. B1 may overlap any earlier QQQ or NQ opening-range work.
- Sources that were only skimmed and contributed nothing: a Larry Williams volatility-breakout archive page (https://www.purebytes.com/archives/metastock/2001/msg03614.html , 7 September 2001), which returned only a title; and the Quantinsti ORB article (18 November 2026), which restates the Zarattini and Aziz rules.
