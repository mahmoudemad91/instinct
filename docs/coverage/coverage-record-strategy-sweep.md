# Strategy sweep, coverage record

Owner: strategy literature and practitioner sweep task agent. Purpose: make the zero auditable, with sources named, terms used, counts and reasons, rather than asserted.

## 1. Coverage gap, stated plainly

- The cadence was cut from four-hourly to daily on 13 Dec 10:52. No wake was ever armed for it. No slice ran between 13 Dec 18:16 and 15 Dec 08:13.
- The tally that stood during that window, 11 screened and 0 survivors, therefore covers a search that had stopped. It is not evidence of low yield over three days of searching. The line was dormant, not slow.
- Restored 15 Dec 08:13 with a daily wake armed (schedule wakeschedule-01M9W5G7142RQ10S21S49QFKDF, 1440-minute cadence, next fire 15 Dec 17:16 EET).
- The on-disk copies of the family record (03-TESTED), 02-COSTS and 06-COST-VALIDATION were lost when the execution sandbox was reset on 15 Dec. The 34-family list in section 2 of that record was recovered from this agent's own transcript of 13 Dec 18:15 and is held at /tmp/fam_tested.txt. Section numbers below refer to that recovered copy. The originals should be re-attached before anyone quotes a figure from them.

## 2. Screen in force since 13 Dec 18:14

1. A documented per-trade edge in basis points that is several times the round turn. This is the only criterion that could change the programme's arithmetic, since the target needs an information ratio near 1.2 and the best book delivers 0.17 to 0.44.
2. Full six-field specification: instrument, timeframe, session, entry, exit, stop, simultaneous-event handling. A missing field makes it an idea, not a candidate, and the field is never invented.
3. In-universe only: the eight FX pairs, Nasdaq and S&P index CFDs, gold, crude, on M1 price inputs. No futures, options, order flow, volume, fundamentals or data we do not hold. A source needing a missing input is flagged, and no acquisition is proposed.
4. Payoff shape suitable for the 60-day clock: frequent and distributed, not tail-dependent.
5. A stated win rate with no R and no average winner and loser is scored unrankable in one line.
6. The author's claim is kept separate from the specification. A published return is never adopted as our evidence, and a published in-sample result is never out-of-sample for us.

## 3. Closed families, 34

Per section 2 of the recovered record: 7 fat-tailed (FX and gold range cells, all now dead), 2 too few trades (month-end and quarter-end; the older FX relative value, superseded by the minute-fill correction), 1 edge too small per trade (options expiry week, +0.0104R outside the top one percent), 10 edge smaller than cost, 13 no edge, 1 nothing surfaced.

Names that bear directly on this slice's candidates: FX session continuation (A4, net negative in all three periods), Asian close momentum (S3), overnight hold to the Tokyo open (S4, negative), overnight gap unconditional (ratio +0.015), intraday mean reversion (M2, net -0.6 to -1.6R), fade of every range break (ratio -1.562), cross-sectional momentum on six index instruments (ratio -0.115), daily mean reversion at 20, 60 and 200 days.

## 4. Slice of 13 Dec, 11 source screens, 0 survivors

Search themes: independent price-only mechanisms economically distinct from the closed list, on M1 prices, in the eight FX pairs, index CFDs, gold and crude.

| # | source | mechanism | verdict |
|---|---|---|---|
| 1 | kruegeralgorithms.com/en/research/lead-lag-between-index-markets | asynchronous index-CFD price discovery | documented moves 0.1 to 6 bp against 2 to 11 bp costs; the only holdout cell, HK50, is outside scope at +4.13 bp net against +8.75 bp always-long the same days |
| 2 | papers.ssrn.com/sol3/papers.cfm?abstract_id=7217599 | Nasdaq futures lead QQQ | MNQ and QQQ, neither in universe; 0.1888% incremental out-of-sample R squared at one minute, no measured trade bp, no stop |
| 3 | arxiv.org/html/1906.10388v3 | directional FX information network | 36 months of lag and correlation rankings, no executable net bp and no risk distance |
| 4 | sciencedirect.com/science/article/abs/pii/S0261560615000479 | oil leads CAD | robust one-day result uses realized same-day oil; lagged effect unstable; nothing to compare against the 0.662 bp recent USDCAD cost floor |
| 5 | nber.org/system/files/chapters/c11859/revisions/c11859.rev1.pdf | export prices transmit into FX | Tables 6 and 7 show no reliable daily forecasting improvement; contemporaneous correlation is not trade profit |
| 6 | bankofcanada.ca/wp-content/uploads/2016/03/san2016-2.pdf | commodity prices predict CAD | one-day fit uses realized predictor values; no executable gross bp, no risk distance |
| 7 | people.maths.ox.ac.uk/howison/papers/fenn_fx_arbitrage.pdf | three-leg FX parity | 95% of opportunities last at most five seconds, against 60-second bars; no simultaneous executable quotes, no leg-failure risk distance |
| 8 | nber.org/system/files/working_papers/w26706/w26706.pdf | triangular arbitrage under execution risk | one-second slices, disparities vanish in seconds, opportunities nearly gone by the mid-2000s |
| 9 | newyorkfed.org/research/staff_reports/sr150.html | round-number stop cascades | response lasts hours not days; trading the break or the fade reopens dead breakout and sweep families; no round-turn bp, no stop distance |
| 10 | efmaefm.org/0EFMAMEETINGS/EFMA ANNUAL MEETINGS/2017-Athens/papers/EFMA2017_0524_fullpaper.pdf | foreign holidays change liquidity | cross-listed stocks from 36 countries, not our contracts; sparse trigger, no costed directional return |
| 11 | centaur.reading.ac.uk/90772/1/Manuscript.pdf | oil and gold transmit volatility and higher moments | daily moments from intraday data, no gross or net trade bp, no stop, no payoff shape |

## 5. Slice of 15 Dec, 11 source groups, 0 survivors

Search terms used: "intraday momentum S&P 500 last half hour return predicts out-of-sample basis points per trade"; "FX time-of-day pattern average return basis points per trade EURUSD hour-of-day study"; "turn of the month effect S&P 500 average return basis points four day window out-of-sample decay"; "gold intraday session pattern average return basis points London New York overlap study"; "round number clustering exchange rate barrier pinning FX basis points per trade measured study"; "time series momentum currency daily out-of-sample decayed Sharpe per trade basis points"; "intraday overreaction reversal after large intraday move index measured net basis points out-of-sample".

### 5.1 Intraday momentum (first half hour predicts last half hour)

- Krueger Algorithms replication on our own data type, NQ, SPX, Dow, DAX, FTSE on M1 CFD cash-session bars, 05 Jan 2015 to 05 Jun 2026, 2,832 to 2,916 sessions per market, in sample 2015-2020 and out of sample 2021-2026. Observed 17 Sep 2026. https://kruegeralgorithms.com/en/research/intraday-momentum-paper-replication
  Verdict, "No edge": on the paper's own specification the slopes are -0.003 on NQ (t -0.4) and -0.013 on SPX (t -1.7) with sign agreement at 50.4% and 49.0%, and the apparent predictability disappears once the overnight gap is removed from the predictor. Stated cost basis for the timing strategy is a median 1.4 to 2.4 bp of spread plus slippage.
- Independent out-of-sample evaluation on SPY, 2026. https://doi.org/10.2139/ssrn.7290621
  Verdict: the out-of-sample daily mean falls to 0.023%, 2.3 bp, with the Sharpe dropping from 1.34 to 0.39 and total return 9.4% against 29.5% for buy and hold. Against a 1.4 to 2.4 bp cost the edge is at or below the round turn, and the payoff is a daily coin flip rather than a distributed per-trade edge.
- Gao, Han, Li and Zhou, JFE 2018, and the 2014 working paper. https://www.smallake.kr/wp-content/uploads/2015/01/SSRN-id2440866.pdf
  In-sample 1993 to 2013 on SPY, slope 6.94, R squared 1.6%, no costs. Recorded as the claim only. The instrument is an ETF, not one of ours, and the in-sample window ends before every cost era we model.

### 5.2 FX business-day clock pattern (Breedon and Ranaldo)

- Source paper, Intraday Patterns in FX Returns and Order Flow, SSRN 2099321 and SNB working paper 2011-04. Currencies depreciate during local business hours. https://www.snb.ch/public/asset/en/www-snbc/publications/research/working-papers/2011/working_paper_2011_04/publications0_en/working_paper_2011_04.n.pdf
- Practitioner implementation on EURUSD, sell 03:00 to 11:00 New York and buy 11:00 to 16:00 New York, hourly bars from 2005, cost model 0.2 bp commission, 0.1 bp slippage and half of a measured 0.15 bp spread. Observed 17 Feb 2019. https://www.quantrocket.com/blog/business-day-fx-patterns
  Claim: 6.2% compound annual growth, Sharpe 0.70, costs modelled, pattern not visibly diminished by year. No stop anywhere in the specification, so there is no risk distance and no R.
- Independent replication over 2006 to 2026, 10,782 trades, published 25 Oct 2026. https://note.com/icekingkling/n/nc67a68c50a23
  Claim: win rate 50.8%, profit factor 1.07, average +2.07 pips at mid before cost and +1.04 pips after spread, cost and swap, profit factor 1.02 in the most recent 30%, and +0.05 pips for a randomized-entry control. Read as: about 1.8 bp gross and 0.9 bp net per trade, roughly 3x our 0.5 to 0.6 bp FX round turn gross and about 1.5x net, with the recent third indistinguishable from zero.
  Screen result: does not clear. No stop and no risk distance, so the cost cannot be expressed against the mechanism's own risk; a fixed eight-hour hold carries roughly 35 to 50 bp of EURUSD range, which puts the net edge near 0.02R per trade, and the independent replication's recent profit factor of 1.02 is noise. The clock mechanism also sits closest to the closed FX session continuation family (A4, net -0.029, -0.057, -0.036 across periods) and to the inventory explanation already tested there.

### 5.3 Turn of the month

- https://www.luiguiherrera.com/en/research/the-ghost-of-an-anomaly (observed 18 Aug 2026): pre-1987 turn-of-month premium 12.74 bp per day, with decay documented.
- https://guptagaurav.info/articles/is-the-turn-of-the-month-effect-still-there: the share of the S&P 500's return earned in the four turn-of-month days falls from 36% over 1996-2008 to 1% over 2009-2026.
- Screen result: closed family (month-end and quarter-end, section 2.2 of the record, edge real but 27 trades per 60 days), and the recent share of 1% means the decayed edge cannot cover a round turn. No reopening.

### 5.4 Gold session and time-of-day material

- Liquidity Hunters, 1,644,069 one-minute XAU/USD bars, Jan 2022 to Oct 2026 with 2015-2021 as control: three published session hypotheses fail on gold. https://liquidityhunters.cl/estudios/sesiones-del-oro/ (27 Oct 2026)
- Perfect Indicators, 142,177 hourly bars, 51.0% of hours close above their open. https://perfectindicators.com/blog/xauusd (11 Aug 2026). Unrankable in one line: a win rate with no R and no average winner and loser.
- Until Next Session, gold by half hour, variance by session only, and its own verdicts page marks it a test record rather than a signal. https://untilnextsession.com/research/gold-hours/dukascopy-results.md
- PLoS ONE stylized facts of intraday precious metals, 5-minute volatility and return interactions, 2000 to 2015. https://doi.org/10.1371/journal.pone.0174232. Volatility structure, not a directional payoff.
- Screen result: descriptive base rates and variance profiles. No per-trade bp, no stop, nothing rankable.

### 5.5 Round-number and psychological-barrier clustering

- CEPR DP621, psychological barriers in dollar-mark and dollar-yen, and the 2025 update across exchange-rate regimes, https://cepr.org/publications/dp621 and https://doi.org/10.1016/j.jbef.2025.101020; Osler, currency orders and exchange-rate dynamics, https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf; price clustering in the EBS order book, https://doi.org/10.1016/j.physa.2014.09.016.
- Screen result: clustering and barrier effects are documented as statistical regularities in quote placement and in the odds of a level holding, with no measured executable per-trade payoff after a round turn. The tradable form is a fade or a break at a level, which is the closed liquidity-sweep and fade-of-every-range-break family (gross -0.1058R and ratio -1.562).

### 5.6 FX time-series momentum

- Are carry, momentum and value still there in currencies, https://doi.org/10.1016/j.irfa.2022.102245: the average out-of-sample Sharpe ratio falls from +0.39 to -0.32.
- Dual-horizon confirmed time-series momentum across seven major FX pairs, https://open-familyoffice.com/strategies/fx-majors-tsmom-confirmed.html: raw 12-month binary trend earns -0.13 net Sharpe across 4,406 daily periods after the 2009 sample end.
- Technical trading rule profitability in currencies, https://doi.org/10.1016/j.ribaf.2022.101779: effectiveness falls significantly over time.
- Screen result: negative out of sample net of cost, and the payoff is a monthly-horizon low-win-rate tail, which fails the 60-day shape test independently of the return. Cross-sectional momentum on our index instruments is already closed at ratio -0.115.

### 5.7 Intraday overreaction and reversal after large moves

- Large price changes on small scales, https://arxiv.org/pdf/cond-mat/0401055; On the measurement of intraday overreaction, https://www.uni-heidelberg.de/md/awi/forschung/paper_friedmann.pdf; Intraday price reversals for index futures in the US and Hong Kong, https://scholars.hkbu.edu.hk/en/publications/intraday-price-reversals-for-index-futures-in-the-us-and-hong-kon/.
- Screen result: the US and Hong Kong evidence is index futures, outside the mandate, and the price-only version on our instruments is the closed intraday mean reversion family (M2, net -0.6 to -1.6R at 6 to 7 bp median risk, and the longer-R variant at gross +0.0188 against cost +0.0509).

## 6. Slice of 15 Dec, 17:16, the first daily-wake slice

Search terms: `"4pm London fix" WM Reuters FX pre-fix drift basis points decay after 2013 reform study`; `"Tokyo fix" 09:55 USDJPY order flow price impact pips measured study`; `EIA crude inventory announcement average price move first minutes measured percent study`; `gold "London PM fix" intraday price pattern basis points measured study`.

### 6.1 Tokyo 09:55 fix in USDJPY, the first mechanism in this sweep to meet the cost test

Krueger Algorithms, "The Tokyo Fix in USDJPY: a Real Trace, Too Small for Proof, Now in a Pre-Registered Forward Test", observed 27 Sep 2026. https://kruegeralgorithms.com/en/research/tokyo-fix-usdjpy-forward-test

Specification as published: USDJPY, minute data in JST for the search period 2015-2022, holdout 2023 to 5 June 2026, real bid/ask ticks from a broker demo feed April 2023 to September 2026. Costs 1.6 pips round trip in the search period, real spread plus a flat 0.7 bp commission in the forward test. Calendar is the Japanese business day under the national holiday law, including substitute and bridge days and 31 December and 1 to 3 January. Rules are fixed in direction and time, with no discretionary input.

Mechanism, stated as the author's claim and traced to Ito and Yamada (2017): Japanese banks set at 09:55 the rate at which they settle foreign exchange with corporate clients, and on gotobi days (the 5th, 10th, 15th, 20th, 25th and the last business day) invoice demand is largest. The counterparty must trade at a fixed moment.

Numbers per trade after real spread: month-end rule +4.35 bp in the search period (n 96, t 4.9, positive in 8 of 8 years) and +5.1 bp on ticks (n 38, t 1.8); gotobi rule +3.35 bp (n 573, t 3.0) and +4.5 bp on ticks (n 225, t 2.7); Japanese holiday rule +1.7 bp (n 126, t 1.3) and +5.6 bp on ticks (n 56, t 3.3). Median spread at 09:55 was 0.3 pips, so the round turn is about 0.9 to 1.0 bp with the stated commission, and the gross edge is roughly four to five times it. Entry delay of 5, 30 or 60 seconds leaves the month-end rule at +4.1 to +4.5 bp.

Why it does not clear the screen:

1. No stop, so the sixth field is missing and no risk distance is stated. The rules hold a fixed window instead of a defined risk, and the field is not invented on the author's behalf.
2. Globally corrected over the 19 candidates of the same scan it sits at q = 0.15 for the month-end rule and q = 0.13 for the gotobi rule, so it fails the author's own global test.
3. The month-end rule loses its holdout significance without its five best months (t falls to 0.6), and the effect sits mostly at quarter ends. That is tail dependence, and a 60-day window can miss a quarter end entirely.
4. The gotobi rule needs the switch at the exact minute. One minute late takes +4.5 bp to +1.9 bp, which is close to twice the round turn rather than several times.
5. Frequency is about 12 month-ends and 70 gotobi days a year, roughly 12 to 14 trades per 60 days, below the 27 per 60 days at which the closed month-end and quarter-end family already died of too few trades.
6. The forward test is pre-registered to 30 September 2027 and has not been evaluated. The author's own verdict is that the trace is too small for proof.

Recorded as the closest miss in the sweep, not as a candidate. Independent academic support for the mechanism and for the cost problem: Bank of Canada staff working paper 2021-48, Foreign Exchange Fixings and Returns Around the Clock, which puts post-fix reversals at 2.5 to 3.5 bp per day and reports that most of the trading profit disappears once transaction costs are charged. https://www.bankofcanada.ca/wp-content/uploads/2021/10/swp2021-48.pdf

### 6.2 London 4pm fix and the gold fixes, gross smaller than the round turn

Krueger Algorithms, "Six Fixings and Settlement Events Tested", observed 29 Sep 2026. https://kruegeralgorithms.com/en/research/fx-gold-crypto-fixings-tested

EURUSD 2015-2022, n 2,075: short 15:45 to 16:00 gives +0.56 bp gross (t 2.55) and -0.59 bp net; long 16:00 to 16:30 gives +0.69 bp gross (t 3.51) and -0.47 bp net, against about 1.15 bp of round-trip cost. At month-end the EURUSD, GBPUSD and USDJPY basket is -2.5 bp gross (t -2.6) in the half hour after the fix, on the wrong side. Across 31 gold windows, both LBMA fixes, the COMEX open and close and the Shanghai benchmarks, every window is 1.4 bp gross or less against about 3 bp of cost; the example LBMA AM window is +0.57 bp gross (t 2.12) and -2.25 bp net, positive in 0 of 8 years. The CNY 09:15 fix needs the surprise against the previous onshore close, an input we do not hold, and the CME gap is bitcoin, outside the universe. No acquisition proposed.

untilnextsession, "Is gold sold into the London PM fix?", observed 12 Sep 2026. https://untilnextsession.com/experiments/is-gold-sold-into-the-london-pm-fix/

A rule sealed before the data, on 169 days of one broker's XAUUSD quotes in 2026: 88 down days, F 0.5207 against a placebo centre of 0.4978, one-sided p 0.3014, killed. Mean run-in -0.29 bp against a per-day standard deviation of 31.2 bp. The AM fix window printed as description only (-4.1 bp, 107 of 169 days, p 0.0002) is explicitly unregistered, one feed and one year, and the author has sealed it as the next test. Recorded as a description, not as a result.

Literature context, mechanism only, no figure entering the screen: Marsh, Panagiotou and Payne on the WMR fix, and the reform study https://doi.org/10.1016/j.jimonfin.2017.10.004.

### 6.3 Crude around the EIA release

"The EIA Crude Surprise Is Worth 20 Basis Points, but you Have 100 Milliseconds", observed 5 Oct 2026, https://antoniomarrazzo.substack.com/p/the-eia-crude-surprise-is-worth-20; SSRN 3205211 on intraday response to inventory shocks; Hong and Luo on five-minute futures data.

Screen result: the response is measured against the size of the inventory surprise, an input we do not hold, and it is digested in seconds, which M1 bars cannot trade. Crude's measured spread of 5.8 to 6.3 bp is itself a large share of a 20 bp response. No acquisition proposed.

### 6.4 Independent scan of about 150 pattern families

Krueger Algorithms, "897,000 Tests, About 150 Pattern Families, One Confirmed Finding", observed with addenda of 6, 8, 20 and 21 October 2026. https://kruegeralgorithms.com/en/research/fresh-scan-150-pattern-families

15 markets including Nasdaq, S&P 500, gold, EURUSD, GBPUSD and USDJPY on Dukascopy minute data; search 5 Jan 2015 to 30 Dec 2022; physically separate holdout 1 Jan 2023 to 5 Jun 2026 with one holdout run per candidate; every calculation chain also run on a random market built by mirroring each candle around its open with probability one half; Benjamini-Hochberg correction over all holdout tests.

After 82 holdout tests exactly two rules pass. FTSE 100 index event days at q 0.001, +11.5 bp per event day and +11.9 bp on real ticks, about eight dates a year: an instrument outside the mandate and a frequency that fails the 60-day clock. RSI(2) dip buying on US index CFDs at q 0.003, which the authors qualify as selected among related rules and small in risk units.

Read against our record, RSI(2) dip buying on index CFDs is the closed daily mean reversion family (gross -0.009 to -0.072 on FX and index CFDs at 20 and 60 days, -0.032 on index at 200 days), at the same horizon and in the same instruments, with its own authors putting the edge small in risk units. Not economically distinct, and not reopened.

Structural number worth keeping: the same scan rebuilt seven published anomalies pre-registered and measured gross results at 40 to 80% of the paper size and net zero. That is an independent measurement of the gap our slices keep hitting. Also recorded: 3,780 Hougaard management policies, 3,308 smart-money rules, 682,000 brute-force rules and 98 machine-learning features all failed, and the best brute-force finding was worse than the typical random-market finding.

## 7. Running tally

- Three documented slices: 11 source screens on 13 Dec, 11 source groups on 15 Dec, 5 source groups on 15 Dec at 17:16. 27 source screens in total, 0 survivors. Counted as source screens, not as new programme candidates.
- No test was run, no harness built, no data acquired, and no published return adopted as our evidence.
- Programme candidate register unchanged. The frozen file was lost in the 15 Dec reset; its recorded sha256 was 90ed25af8b2a78731d8185b395e3bd78dd06676914f04be834e331158c20ca98 and its last state was C1 to C10 plus C11, Evans and Lyons post-announcement drift, closed at +2.71 bp gross at one day against a 3.4 bp hurdle.

## 8. What would change the answer

A source that carries all six fields on one of our instruments, a per-trade gross edge of at least three times our measured round turn on that same instrument, a stated risk distance so the cost can be compared against the mechanism's own risk, a payoff distributed enough for a 60-day clock, and holdout or live evidence rather than an in-sample fit. Nothing in this slice met more than three of those conditions, and nothing met the first two together.
