# Retail sentiment, the fix family's status, and intervention: three answers

## 1. Retail broker sentiment: the gap was real and the answer is still no, for a different reason

The pushback was right that positioning is not only COT, and that retail broker sentiment is published daily or near real time with no publication lag. It was worth a pass, so here is the pass.

What the data is: IG publishes client sentiment (SSI) as the percentage of its own clients long and short per market, updated through the day; Myfxbook and Dukascopy publish equivalent aggregate long/short splits; some are free and scrapeable. History exists back to at least 2014 for IG.

What the evidence says, from two directions.

The large direct test: fxeresearch RP-004, published 17 April 2026, examines 75,864 SSI extreme onset events across 27 currency pairs, March 2014 to December 2023, with January 2024 to March 2026 reserved out of sample. It measures the forward M1 price path for 24 hours after each event and asks whether a contrarian entry shows a dip-then-rip signature. It does not. MAE-first percentage is 50.3% against a 49.9% random baseline. Recovery rates after drawdowns are indistinguishable from random: 20.7% against a 21.6% baseline, at every threshold tested from 10 to 50 pips. With 75,864 events, a true effect of 2 percentage points would be detectable, so this is not a power problem. The same series' earlier report found retail positioning does not Granger-cause price in any of seven major pairs, and that information flows from price to sentiment at three to four times the reverse rate.

One asymmetry survives: 54% against a 50% baseline, which the author states is small enough to be difficult to capture after transaction costs, was not pre-registered, and should be treated as exploratory. The paper's own conclusion is the useful one: positioning extremes mark when and where volatility concentrates, so sentiment is a volatility detector rather than a directional signal.

The peer-reviewed version: Heiden, "Beyond Fundamentals: Investor Sentiment and Exchange Rate Forecasting", European Financial Management 2013, using private and institutional investor sentiment, finds that institutional sentiment identifies the medium-run direction, while private investor sentiment "emerges as a contrarian indicator at first sight, however, its predictive power fluctuates heavily and is sample dependent".

So the contrarian retail-sentiment effect dies on direction rather than on lag, and it dies at the extreme where the contrarian story is strongest. The gap in my previous conclusion was real: I had only examined COT, and the daily-sentiment version needed testing rather than assuming. It has now been tested and it fails.

One methodological finding from that series worth carrying into our own work: an earlier version of the study reported an 81% hit rate that collapsed to 50.3% once it was found that the entry detection used a forward-looking SSI z-score, so the event population had been selected partly by information unavailable at the time. That is the same class of error as a look-ahead in a backtest, and it is the reason any sentiment-based candidate would need its event detection audited before its results are believed.

## 2. Month-end, quarter-end and the London fix: closed, and here is where

The fix family was closed earlier today, and the grounds are in london-fix-spec.md rather than being a matter of recollection.

- Attenuation: the one study spanning the February 2015 widening of the WM/Reuters window reports that short-term price reversals around the fix "disappear from 2015 onwards", with dealer participation falling and the fined banks' volume down a fifth.
- Mechanism: the tradable version rests on manipulation, and a manipulation-based effect has no reason to survive enforcement. The banks were fined more than $5.6 billion. That is the opposite of a premium-bearing mechanism.
- Cost: the unconditional version failed the cost gate on the authors' own statement that profits disappear once transaction costs are included.
- Circularity: the one conditional variant that survived the cost arithmetic was rejected because its legs had been selected using the same paper's per-leg results over our own window.

Month-end and quarter-end rebalancing flow sits inside the same closed family, since the Melvin and Prins mechanism is equity-hedging flow into the 4 p.m. fix, and the flow is the fix. So both are closed, not untested, and the closure is on attenuation plus mechanism plus cost rather than on a single disappointing backtest.

## 3. Intervention is not the pre-FOMC family, and it is not closed

They are different mechanisms sharing a calendar. Pre-FOMC drift is announcement drift: a scheduled decision, a known time, a drift into it. Intervention is central bank order flow, unscheduled in most cases, and the literature on it is about effectiveness rather than about a tradable rule.

The evidence that intervention moves exchange rates is real: IMF Working Paper 15/130 finds robust evidence that intervention affects the level of the exchange rate in a panel with an instrumental-variables design; the Review of Economics and Statistics paper on the dynamic impact of FX interventions addresses the short-horizon and identification problems directly; and a 2025 Journal of International Money and Finance paper on the trend effect finds the 2022 and 2010-2011 Bank of Japan interventions were infrequent and unusually large-scale.

The reason it is not a candidate is observability, not effectiveness. To trade it you must know the intervention is happening while it is happening. Official confirmation arrives with a lag, most interventions are unannounced, and inferring one from price action is precisely the discretionary judgement this programme does not allow. So the correct status is: mechanism documented, effect real, signal not observable in real time at a retail venue, therefore not codeable as a live rule. That is a codability failure, and it should be recorded as such rather than folded into the pre-FOMC closure.

## 4. The structural sentence, narrowed to what the sources support

Previous version: what remains available to a price-only, retail-venue search is the intraday and one-to-three-day band.

That claimed too much. The defensible version: no mechanism with information lasting longer than a session appears in the sources read so far that does not require either data we do not have (customer order flow, options surfaces, real-time intervention) or a venue we do not have (tight single-stock spreads at scale). That is a statement about this literature pass, not about the space, and it stays falsifiable: one documented mechanism with a multi-day horizon, codable from retail price data, would overturn it.
