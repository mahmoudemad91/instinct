# Funding a FundingPips 2-Step Standard account

## What we tried, what we found, and what we withdrew

A record of the research from 3 December to 7 December 2026. Written for Mahmoud.

---

## 1. The question and the short answer

The question was whether a strategy exists that can pass a FundingPips 2-Step Standard challenge and then hold the funded account, with 45 days as the target for getting through both phases. The constraints as they now stand are in section 2. Research and simulation only: no challenge was bought and no order was placed at any point.

**One objective, defined once.** The 45-day objective in this record means 45 calendar days in total, covering phase one and phase two together, counted from the first day of trading. It is your own goal, not the firm's rule: FundingPips imposes no time limit on either phase. Some figures in this record were computed on other windows, and each one is labelled with the window it used where it appears. The windows in use are: a single 45-day budget across both phases, which is the definition above and the one used from Round 33 onward; 45 days per phase, or 90 days in total, which is Round 24 only; 180 days and 365 days, in Round 33 and section 4; and "ever", meaning no clock at all, which is most of the marked tables. Two figures computed on different clocks are not comparable, and nothing in this document should be read as if they were.

The short answer is that nothing we tested funds a 45-day clock at a size the account survives. About 5,700 configurations were tested across every strategy family we could get data for, plus a dozen published bodies of work, the material you sent, and the documented academic anomalies. One thing has a real prior behind it (currency carry) and it delivers a year's odds, not six weeks': the best honest cell gave a 19.3% chance of clearing both phases within a year against a 20.0% chance of breaching the static 10% limit first. The best short-horizon candidate we ever had, an Asian range break on cable and euro, did not survive its own independent rebuild and was withdrawn the same night. What is left is one published result replicated (carry, but only in currencies the firm does not offer), one book that passes every validity test we applied within the sample, has not passed independent selection validation, and is far too slow to matter (a four-pair CHF/GBP reversion cluster: 0.6% of attempts inside 45 days at 1.5% risk once open positions are marked to market, and 0.0% at the 0.16% per R the 1% rule permits), and one decaying edge (crypto trend, 18% funded eventually at the size the 1% rule permits and 3.4% inside 45 days, a quarter of its former per-trade value).

Two facts decide more than any strategy. The firm imposes no time limit on either phase; the 45-day clock is your own goal, and it throws away roughly two thirds of the passes that would otherwise happen. And the 3% daily loss limit, not the 10% static limit, is what ends most attempts, because these books hold several positions at once and one ordinary bad day breaches it. Every daily-breach figure in this record is optimistic in the same direction, and the caveat travels with all of them: the simulation marks equity at the daily close, while the firm counts a brief intraday touch of the limit, so the true daily-death rate is worse than every number below.

No recommendation to pay for a challenge was earned by anything in this record.

---

## 2. The constraints, verified

All of the following was read from FundingPips' own help centre, terms, product pages and a live checkout on 7 December 2026. Where something is not published, it says so.

| Item | Verified position |
|---|---|
| Phase 1 target | 8%, and the target only counts with every trade closed |
| Phase 2 target | 5%, same condition |
| Maximum loss | 10% of starting size, **static**, never trails, includes floating loss; a brief touch is a breach |
| Daily loss limit | 3% or 5% **depending on the configuration purchased**, measured from the higher of that day's opening balance or opening equity, floating included, resets at 00:00 platform time (winter UTC+2), a brief touch counts |
| Time limit | None on either phase |
| Minimum trading days | 3 per phase; none at all if the 3% daily configuration is chosen |
| Inactivity | Breach after 30 consecutive calendar days with no fully closed trade |
| Fee, 100k | $652 on the 5% daily configuration, $544 on the 3% one (live checkout) |
| Fee, smaller tiers | 5k $32/$39, 10k $59/$72, 25k $160/$195, 50k $288/$349 (3%/5% config) |
| Refundability | Contract and product page say non-refundable; help centre says refunded at the fourth reward. Unresolved; treat the fee as spent |
| Instruments | 41: 7 FX majors, 21 FX crosses, 2 metals, 7 indices, 2 energies, 2 crypto |
| Emerging-market currencies | None. No MXN, ZAR, TRY, KRW, CNH, HUF, PLN, CZK, ILS, CLP, COP, IDR, PHP, INR, BRL |
| Leverage | Forex 1:100, metals 1:30, energies 1:10, indices 1:20, crypto 1:2 |
| Commission | $5 per lot forex; $10 per lot with the Swing add-on |
| Overnight and weekend holding, evaluation | Allowed, both phases, all instruments |
| Overnight and weekend holding, funded | **Not allowed** on the funded account unless the Swing add-on was bought at purchase; positions are auto-closed, which is not a breach |
| Swing add-on | 10% of the account price, checkout only, cannot be added later. Cuts forex leverage 1:100 to 1:30, metals 1:30 to 1:5, indices 1:20 to 1:5, crypto 1:2 to 1:1, and doubles the forex commission |
| Automation | Full automation only on an expert advisor you wrote yourself, with proof of ownership on request (source files, version control history, compile logs, an explanation of the logic on a live call). A compiled binary is explicitly not proof. Third-party advisors may only manage trades, never generate entries. Copying signals in is prohibited. VPS and VPN use is banned, which contradicts the automation clause on the same page |
| Per-trade risk line | "Not more than 1% per trade, trade idea, or position. Your largest losing trade should not exceed 1% of the account size." Sits in the Responsible Trading Policy, not the hard-breach list, so enforcement is unclear |
| Position-count clause | Terms forbid opening a substantially smaller or larger number of positions compared with your other trades. Discretionary, and a systematic book that varies position count is what it can be read onto |
| Hedging | Prohibited outright. A reversion book that is long and short correlated pairs at the same time needs a written answer |
| Consistency | 35% single-day consistency score, applied at the funded stage on the on-demand cycle. Striking system: the third flagged trade idea closes the account |
| Allocation cap | $400,000 total across the standard models |
| Spread, minimum lot, swap rates | Not published anywhere. Platform only |

Two consequences that shaped everything below.

The instrument list rules out the one thing with a documented premium. Carry earns its money in currencies the firm does not offer: the premium lives in MXN, ZAR, KRW, CNY, and the policy-rate version adds BRL and INR. The five dollar legs inside our eight-pair set earn 0.35% a year at t 0.30, which is not the same construction as the seven-currency G10 cross-section in section 4 (2.94% a year at t 1.66). So the only published result that replicated cleanly is not tradeable on this account, and the tradeable shadow of it is a third of the size with a t of 1.66.

Every book we built holds positions for days to weeks. That makes the Swing add-on a condition of the funded stage, not an option, and it costs leverage and doubles the forex commission. The evaluation is unaffected, so every simulation in this record stands; the add-on is a cost of the funded stage, not a reason the strategy fails.

---
## 3. Everything tested, in order

The project kept a running count of rounds. Rounds 1 to 18 ran between 3 and 6 December and are summarised tightly here; rounds 19 to 55 ran on 7 December and get the detail, because that is where the numbers that changed the answer were produced. Every figure below is net of costs unless it says gross, every t-statistic is on the sample stated, and every pass or breach figure carries the window it was computed on. Every daily-breach figure carries the daily-close caveat from section 1 as well.

### Rounds 1 to 11 (3 to 5 December): the first search

Round 1 tested a bounded multi-family search with an untouched holdout and delivered nothing. Rounds 2 and 3 added positioning and event-driven ideas: about 89 variants, nothing survived. Round 4 read public forex education and tested what it teaches; nothing survived and the one apparent winner (parabolic SAR) turned out to be a data artefact. Round 5 read the Arabic blog you shared, extracted its strategies, and tested them with a FundingPips 5k simulation: nothing beat a coin flip or buy-and-hold. Round 7 pre-specified 12 configurations against the 5k challenge and the best was 17.6% against a 39% coin-flip baseline; the arithmetic said a 70% pass needs a net Sharpe around 0.77, which nothing approached. Round 8 tested published-evidence factors (carry, cross-sectional momentum, value, multi-asset trend): best was diversified futures trend at Sharpe 0.51, and the challenge simulation gave 47-55% at 15% vol against 32% for a coin flip. Round 9 read forex forums; six strategies, nothing near the bar. Round 10 tested eight social-media and YouTube strategies; nothing. Round 11 pulled free intraday data and tested eight strategies; nothing, and the arithmetic said a 70% pass needs about Sharpe 1.0.

The pattern set in these rounds never changed: the further the rule is from a coin flip, the more of its gross edge is spent on the spread.

### Round 12 (6 December): the first honest grid, and a structural result

Round 12 ran 183 fixed specifications across five families on a 28-pair panel, net of real bid-ask and $10 per lot commission. The best net Sharpe was 0.34 against a best-of-183 bootstrap null whose median was 0.58 and whose 95th percentile was 0.84. Zero specifications beat their own null. Round 12b added 107 intraday and calendar specifications; the best was Monday-long at 0.62, which sits at the 43.5th percentile of a best-of-107 noise null.

Two findings from that night are still load-bearing. The first is the arithmetic of the 45-day goal. The two phase targets compound to 13.4% (1.08 x 1.05), so the return the account has to earn inside the window is 0.134, and the required Sharpe over a single 45-day window is that return divided by the volatility scaled to the window: 0.134 / (annualised vol x sqrt(45/365)). That gives 6.36 at 6% volatility, 2.54 at 15% and 1.27 at 30%. An earlier version of this record printed 45% divided by volatility, giving 7.5 at 6%, 3.0 at 15% and 1.5 at 30%; the numerator was unexplained and the arithmetic was wrong, and the figures above replace it. The conclusion is unchanged: the 45-day target is a volatility problem before it is a strategy problem. And the overnight family is structurally dead on this account, because the platform's daily reset is 17:00 New York, the widest-spread hour of the day.

### Rounds 13 to 15 (6 December): the FOMC drift, and what it is not

The first positive finding in the whole project was pre-FOMC drift: long an equal-risk basket of US500, US30, NAS100, DAX, gold, silver and WTI for the 48 hours ending at the 14:00 New York announcement, flat otherwise, 8 events a year. Net 39.8bp per event, sd 105.5, t 3.48, Sharpe 1.07, with discovery 41.6bp (t 2.85, 51 events) and holdout 37.1bp (t 1.99, 34 events). All seven instruments positive. A pre-specified test against 300 random date sets was not reached by any of them: with zero exceedances in 300 permutations the empirical p is 1/301, or 0.0033, not "below 0.003". It survived removing 2020 and 2022, winsorising, and dropping the five best returns.

It does not meet a 45-day target: the edge has capital at risk 16 days a year, so 45-day pass probability is 6% at 3x and 14% at 5x. The efficient range is 3x to 5x, which gives 63-69% at 365 days. It is a six-to-twelve month route, not a six-week one.

Two extensions failed and were withdrawn the same morning. CPI passed weakly (average excess t 1.49) and then failed once the null was matched for weekday, because 81 of 85 FOMC dates are Wednesdays and Wednesday carries its own drift. NFP was dead outright (t -0.08). An ECB test, pre-registered as a mechanism check, failed: average excess t 0.56 against a prediction of 1.5 or better, which says the FOMC drift is US-specific rather than general policy repricing. The FOMC measurement itself was untouched by any of that.

### Rounds 16 to 18 (6 December): the material you sent

Sixteen Reddit threads, three books, two YouTubers, four signal channels and four copy-trading accounts were read and, where mechanisable, tested. The short version: nothing survived. The longer version is in the retractions (section 5) and in the per-topic notes here.

Supply and demand zones, coded from a full written specification, gave 733 trades at 44.1% wins, gross -0.119R, cost 0.343R, net -0.462R (t -12). The unfiltered population was 83,646 entries at 49.3% wins and gross -0.014R: a coin flip before costs, and the entry was 0.12R worse than a random entry with the same stop distance. No filter moved it.

A target sweep answered the high-win-rate question: no cell reached 70% even gross. The best net win rate was 66.4% on USDJPY at a 0.25R target and it lost 0.032R per trade (t -4.0), because the spread is a fixed cost in R and at a 0.25R target on an index opening range it is 95% of the target.

Copy-trading accounts were verified trade by trade. All four were 0.01-lot accounts of $100-500, so the headline returns were a balance artefact; rescaled to $5k the same lots give 0.4-6% a month. Three of the four were no-stop grids.

Channels scored on their real posted history: -35R net, -8.6R with 59% of signals unpriceable, -5.5R on a four-trade sample, and one unscoreable. Nothing cleared, so per your instruction that only passes get reported, nothing was sent.

Two mechanical results from that night are worth keeping. The opening range breakout on NAS100 tested faithfully on 15-minute bars (2,938 trades) gave +0.216R gross, -0.021R at a 2.6bp round trip and -0.325R at 6bp, with a break-even cost of 4.9bp, and a random-box null said the opening range carries no information. And on the NAS100 overnight rule, the midweek effect was confirmed as an equity-index effect only: absent in gold, FX and oil.

### The range break (7 December, 02:30 to 02:57): the candidate that died

This deserves its own section because it was the most convincing thing we produced and it was wrong.

The rule: range is the high and low of 00:00 to 07:00 UTC, entry on the break at 07:00 UTC, stop at the opposite side of the range, exit at 16:00 London, one trade per session, skip the day if the risk unit is under 25% of the range. On 2019 to mid-2024 it gave GBPUSD +0.140R net on 1,367 trades (t 4.00), EURUSD +0.110R (t 3.26), USDJPY +0.109R (t 3.68), with gross +0.211R and cost 0.071R on cable. The mechanism was the clock exit letting winners run into the close, not the entry: a 90-minute delayed entry still gave +0.114R on cable.

An out-of-sample run on 2015-2018, identical specification and nothing tuned, held up: GBPUSD +0.156R (t 3.71), EURUSD +0.115R (t 2.95), USDJPY +0.072R (t 2.26), same payoff shape. The pass simulation, using only mean win and mean loss, said 93.9% pass with a median of 80 days at 1% risk.

Then an independent rebuild from the written specification, on a different data source, failed. GBPUSD: gross +0.081R, cost 0.084R, net -0.003R (t -0.11). EURUSD: gross +0.023R, cost 0.070R, net -0.047R (t -1.71). Eight variants and a plus or minus three hour sweep of the session clock could not get cable's gross above +0.092R, under half the original. The tell had been in the table all along: the specification says a loser costs about 1R, the rebuild lost 0.88-0.99R, and the original lost 0.644R and held 5.7 hours instead of 7.8. The original was cutting losers before the stop.

The pass rate was also wrong, for a separate reason. The simulation had assumed every loss was exactly -0.715R. The real sequence has a 29-trade losing streak and a worst day of -2.52R. Run properly, at 0.5% risk the pass rate is 23.3%, at 1.0% it is 24.7%, and at 1.5% it is 4.0% with 95.8% dying on the daily limit. A 94% claim became a 25% claim. Risk did not buy pass probability either: the pass rate was flat from 1% to 2% and only the median time to pass shortened.

That was the point at which the rule was closed and no further confidence numbers were given until a forward record existed.

---
### Round 19 (10:02): dislocation sizing and compression

Two levers with a mechanism behind them rather than grid cells. Sizing each trade by how far the z-score exceeded the entry threshold lifted return per unit drawdown from 6.62 to 6.86 at a 1.5x cap and 7.12 at 2x, but the rank correlation between the size of the dislocation and the trade's profit was -0.04, and the whole gain came from six trades. The middle bucket was the best and the widest bucket was worse than the tightest. Luck, not adopted. Trading only after a compressed range gave +17.5bp on 90 trades (t 0.56). Trading only after an expanded range was just the book minus its losers. Neither adopted. Every mechanism-driven lever moved the ratio 5-7% against a 13-fold gap to the target.

### Round 20 (10:11): learned models

Gradient-boosted trees and a two-layer neural net on the same data, walk-forward from 2013, retrained every six months, purged so no forward window crossed into its test block. Best out-of-sample return per unit drawdown was 1.27 (t 1.42) against the rule book's 6.62. The neural net was significantly negative at one horizon (t -2.28). Six to nine times the trades for one fourteenth of the edge per trade, and the edge was gone after costs. A shuffled-label control returned -0.47, so the pipeline was clean. Not claimed dead: intraday features, or order flow we do not have.

### Round 21 (10:25): ten years of intraday data, and positioning data

Two untested input classes. Ten years of one-minute data for all 14 pairs replaced the 730-day ceiling.

| Test | Result | Verdict |
|---|---|---|
| Range break, 14 pairs, 10 years | n 35,104, gross +0.09bp, net -2.55bp, t -14.9, negative in every year and every pair | Definitively dead |
| Reversion edge on independent price data | Return per drawdown 9.93 on rebuilt closes vs 11.09 on the original feed, same window | Replicates; not new out-of-sample |
| Learned model with intraday features | Return per drawdown 0.91 at 5 days, -0.08 at 10 days, shuffled control -0.53 | Nothing |
| CFTC positioning as a filter | Crowd-against the reversion trade: 6.78 vs 6.62 while dropping 42% of trades | Not material |

The reversion edge is not a data artefact of the price feed. That is the useful result of the round, and it is a replication, not a discovery.

### Round 22 (10:33): how people actually pass, and what it implies

Published firm and vendor statistics, none audited: 13.7% clear phase one, 34.9% of those clear phase two, 4.8% of starters reach funded (one vendor index). Across 300,000 accounts at ten firms, 14% pass and 7% of traders are ever paid, with an average spend of $800 over three challenges. Attempt one 15.3%, attempt two 13.9%, attempt three or more 19.2%: no improvement with retries. 54% of failures are the daily loss limit, 40% inactivity, 5% overall loss. Settings beat skill: relaxed rules clear 35%, tight rules 14%. And 14,562 profitable stock backtests replayed through three prop firms passed 10.8% at 2x exposure, against 9.2% for the unprofitable ones.

The arithmetic on the account itself: with +8% before -10% and no time limit, a 20x notional size passes 34.0% with 9.9% busts; 40x passes 40.6% with 4.8%. A zero-edge process with identical volatility passes 49.8% and 53.1%. Gambler's ruin with no clock is 55.6%. The edge adds four to six points to a coin flip. Phase one is mostly variance with cheap retries; phase two shows a small real repeating minority the published data cannot size.

### Round 23 (10:52): the rules verified, and the objective changed

This is the round that removed the clock from the problem. FundingPips imposes no time limit on either phase, which was verified from their own help centre. The 45-day target was yours. Also verified for the first time: the daily limit is 3% or 5% depending on what was purchased, measured from the higher of the day's opening balance or equity, and the 10% maximum loss is static.

The pass-probability search under a 5% daily limit, no clock: the slow book funds both phases 22.7-25.5% of the time at any size, and at a 3% limit it falls to about 1-11%. Size barely changes the odds because every rule is a percentage; it only changes how long it takes. Frequency does not help: hourly mean reversion over ten years found nothing out of sample, and faster daily rules fund worse because more trades means more floating drawdown against the daily floor.

One overlay moved it: flattening every open position whenever equity is 2.5% (or 1.5%) below that day's baseline. Funded rate went 25.5% to 38.8% to 48.2% at a 0.7x size, and phase-one busts fell from 63% to 25-35%. Caveats: the flatten sits at the daily close so it misses the intraday breach it is meant to prevent, and the two halves of the sample disagree on the level. Reported as 35-50%, possibly lower live.

The 30-day inactivity rule is a real trap for a slow book: it kills 79-100% of attempts unless a small filler trade is placed every few weeks.

### Round 24 (10:59): 3% daily limit and a 45-day clock per phase

The answer given was that the two constraints are close to incompatible for anything we had found. The best honest result was 7.3% funded through both phases inside 90 days, computed here as 45 days for phase one plus 45 days for phase two, at 4.3x notional per trade, with 19.4% clearing phase one and 46.7% busting in phase one. This is the only round in the record computed on a per-phase clock. Every figure in the table below is per phase, and none of them is comparable with the single 45-day budget used from Round 33 onward. At the 100k tier that is about $8,900 in fees per funding.

| Size (notional multiple) | Phase 1 inside 45d | Funded | Phase 1 bust |
|---|---|---|---|
| 0.7x | 1.2% | 0.0% | 16.5% |
| 1.4x | 4.4% | 1.1% | 33.2% |
| 2.1x | 10.6% | 2.6% | 39.0% |
| 2.9x | 14.1% | 4.6% | 41.2% |
| 4.3x | 19.4% | **7.3%** | 46.7% |
| 5.7x | 22.8% | 6.2% | 46.0% |

Why it is one trade: average winner +224bp, average loser -280bp, 69% win rate, median hold 28 days, worst trade -1,297bp. At 4.3x a typical winner is +9.6% of the account and a typical loser -12.0%, so the account passes or dies on its first trade or two. At a size where a loser fits under the 3% daily cap the average winner is +1.6%, and 8% then needs about five winners with no large loser, which 45 days does not hold.

The circuit breaker reverses on a clock: it helped without one (25% to about 40%) and hurts with one (7.3% to 6.6% or 5.2%), because it flattens the trade that has to run.

The fee lever is the only cheap thing here: the fee scales with account size and the odds do not, so a 10k account is $72 a ticket and the same 7% costs $400-1,000 per funding instead of $8,900. That is a cheaper lottery ticket, not a better strategy.

### Round 25 (11:05): the 55% win rate at 2:1 shape

Two jobs. First, what that shape is worth if it is real: at +0.65R per trade and a 3% daily limit, three trades a day at 0.75% risk funds 98.5% of the time, and at the real frequency of a 14-pair daily book (15 trades per 45 days) 0.75% risk gives 84% phase one and 79% funded. If the edge were real the challenge would be a formality and sizing was never the problem.

Second, does the shape exist in daily FX? No.

| Family | Trades | Win rate | Payoff | Expectancy | t |
|---|---|---|---|---|---|
| Donchian breakout, 2R target | 1,602 | 36.3% | 1.47 | -0.094R | -3.14 |
| MA cross, 2R target | 791 | 36.7% | 1.51 | -0.076R | -1.75 |
| Breakout, 200-day filter, 3 ATR stop | 1,601 | 39.7% | 1.28 | -0.080R | -2.98 |

All 45 pooled in-sample cells were negative; the search could not find a lucky cell at this shape. Two mechanical points: a 2:1 target does not deliver a 2.0 payoff (timeouts and stop gaps give 1.3-1.5, moving break-even from 33% to 40-44%), and the measured 36.3% sits under that. And at 55% wins with a 1.47 payoff, phase one is still only a 19% shot, not 90%.

Record length for the claim: break-even is 33.3% before costs; 85 trades is the minimum acceptable sample to establish 55% at four sigma, and separating 55% from a lucky 45% needs about 200 trades at two sigma. More important, you are describing people who passed, so the sample is selected on the outcome and no count from them is unbiased.

### Round 26 (11:08): classic trend following, and the family closed

The one trend shape never tested on these pairs: trailing stops and large targets, realised win rate 35-40% at a 2.5-3.5 payoff. Four families, two universes, 2,853 new cells, about 5,000 out-of-sample trades, not one positive expectancy.

| Family | Trades | Win rate | Payoff | Expectancy | t |
|---|---|---|---|---|---|
| Chandelier trail, 14 pairs | 1,036 | 30.0% | 1.61 | -0.171R | -4.30 |
| Wide trail and turtle | 1,315 | 32.0% | 1.37 | -0.148R | -5.03 |
| JPY crosses, fixed 2R | 582 | 34.9% | 1.54 | -0.108R | -2.10 |
| JPY crosses, chandelier | 290 | 27.6% | 2.15 | -0.117R | -1.15 |

The mechanical reason the payoff never reaches 2.5-3.5: R is denominated in the initial stop, and a trailing exit gives back a slice of the peak every time, so realised wins land at 1.3-1.6R. The cells showing payoffs of 10-17 had two or three trades per pair over twelve years and did not survive walk-forward.

The highest funded number produced anywhere in the project appeared here, 12.9% for chandelier at 2.5% risk, and it is variance capture on a book whose expectancy is -0.17R. A funded account at that rate bleeds.

### Round 27 (13:47): the universe widens, and crypto trend survives

This round ran after you said forex-only no longer holds. Metals, indices and energy all looked positive pooled and were fat tails: the five best trades were 87%, 289% and 337% of total profit, and removing them took indices and energy negative and metals to +0.02R.

Crypto as a fixed rule with no selection was different. Nine coins, spot daily, real initial stops, 10-20bp round trip. Twenty-day Donchian entry, chandelier exit at 3 ATR, 250-day maximum hold: 1,363 trades, 40.7% wins, payoff 2.87, +0.424R net per trade, monthly t 5.39 against a bar of about 4.2, positive on 9 of 9 coins, positive in 11 of 13 years. Six other fixed parameter sets were also positive, seven out of seven, so it is not one lucky cell.

Restricted to the two coins the firm actually offers (BTC and ETH), at 1.5% risk: 34.2% clear phase one, 37.6% breach the daily limit, 17.0% funded. Every funding figure in this round is on no clock at all, funded eventually. At 2.0%: 41.0%, 41.5%, 21.6%. The FX reversion book for comparison was 22.8% and 7.3%. About $3,000 per funding against $8,900.

Caveats stated at the time: nine coins are two or three independent bets, not nine; the record is dominated by one crypto supercycle; crypto gaps through stops and the drawdown marks are daily closes, so every bust figure is a floor; and the 10-20bp cost is assumed, not measured.

---
### Round 28 (14:48): every positive-expectancy candidate against the full criteria set

This round tested whether the survivors were fat tails. They were not, and two other things did damage.

| Candidate | Strip five best | Purge gap | Costs x3 | Bar (t 4.2) |
|---|---|---|---|---|
| 14-pair reversion | +69.97 to +56.88bp (81% kept) | Fails: +59.57bp, t 3.41 | Passes | Fails by 19% |
| EURGBP alone | +53.92 to +37.27bp (69%) | Not applicable | Passes | Fails by 30% |
| CHF/GBP four-pair cluster | +57.25 to +45.64bp (80%) | Not applicable | Passes | **Passes** |
| Crypto, nine coins | +0.282 to +0.263R (93%) | Substitute split: +0.483R then +0.101R | Passes | Passes full, fails recent |
| Crypto, BTC and ETH | +0.435 to +0.367R (84%) | +0.673R then +0.166R | Passes | Passes full, fails recent |

For contrast: metals kept 13% of its edge after the strip, indices and energy went negative. That is the measured difference between a fat tail and an edge, and both survivors are edges.

The purge gap found a real leak in the FX book. The walk-forward had been selecting parameters on trades whose entry fell in the trailing window, so a trade still open at a block boundary had its outcome counted in the choice that then traded the block. Rebuilt so selection only sees trades closed at least seven days before, nine of 27 blocks pick a different lookback and expectancy falls from +69.97bp to +59.57bp (t 4.07 to 3.41). The book moved from just above the multiple-testing bar to below it. The honest number is +59.6bp, not +70.

Funding odds at this point, all on no clock at all (funded eventually): CHF cluster 3.9% (4.9% from 2020), crypto nine coins 26.0% (17.4% recent), BTC and ETH 17.3% at 1.5% risk and 21.6% at 2.0%. The forward number for what you can actually trade was corrected here from 17-22% to 13-15%.

### Round 29 (14:52): the ORB plus Fibonacci strategy you shared

Your arithmetic is sound: 191 of 323 at 59.13% with a 1.43 payoff is +141R and about t 4.5. If the record is real it is not luck. The mechanical version does not reproduce it.

Twenty-four cells, opening range of 15 and 30 minutes from the 09:30 New York open, breakout on a 5-minute close outside the range, retracement entry at 0.5, 0.618 or 0.786, stop at the impulse origin, target 2R or a 1.27 extension, flat by the session close, two indices, 2015-2025. Walk-forward with a seven-day purge: pooled 2,189 trades, 36.6% wins, 1.04 payoff, -0.261R (t -10.05). Continuation -0.304R, reversal -0.034R. One year in ten net positive.

The decisive number: gross of costs, continuation is -0.011R (t -0.37) and reversal +0.034R (t 1.30). There is no directional edge at all; the entire loss is commission. With the stop at the impulse origin, risk is often 0.2-0.3% of price, so a 6bp round trip costs 0.192R median. You cannot reach +0.44R from zero expectancy while paying 0.29R. You need 41.2% at a 1.43 payoff to break even; the rules give 36.6% at 1.04.

The 0.70R gap over 323 trades, 226R in total, is the selection: which break you take and skip, partials, moving the stop to break-even, memory. The wider-stop variant padded 0.25 ATR beyond the origin cut cost drag from 0.293R to 0.220R and moved net from -0.261R to -0.238R. It buys 0.02R against a 0.70R gap.

One sub-book was kept on record: the failed-break reversal is the only piece of either run not clearly negative, at gross +0.069R (t 2.32) and net +0.006R (t 0.21), 328 trades over nine years. Exactly zero after costs and far too slow to matter.

### Round 30 (14:57 and 15:00): the double-bottom post

The whole rule set was one sentence: double bottom on NAS100 or NQ with multi-timeframe analysis. No entry trigger, no stop, no target, no filter, and no performance claims at all. The only number in the post was one live trade at 4.26R, 80.61 points of risk against 343.36 of reward.

The arithmetic that settles it: at 4.26R break-even is a 19.0% win rate. Six thousand random entries per direction with that exact geometry, on 5-minute NAS100 from 2015 to 2025, hit target first 20.0% of the time (long 21.5%, short 18.4%). Random entry is +0.05R, which is zero after any cost. The high reward-to-risk is the geometry restating itself.

A mechanical proxy, judged against that 20.0% baseline: pooled out-of-sample 525 trades, target first 18.1%, net -0.192R (t -2.11). The proxy sits below its own matched random entry (19.5% pooled at the same risk), which closes the obvious sizing objection.

### Round 31 (15:10): the context filter

You asked to apply the market-structure argument that a setup works only in the right context. Six measurable state filters, each compared against random entries in the same state with matched risk. Nineteen pooled buckets. Pattern hit rates 16.8% to 22.4%, random controls 16.6% to 21.2%, differences from -3.9 to +5.4 percentage points, and 14 of 19 negative.

The mechanism is the answer: where a context lifts the pattern it lifts random entries by the same amount. Low volatility 20.2% pattern against 21.2% random. The state, not the setup.

One structural point worth keeping: the trend-versus-range filter is untestable on this pattern, because 1,996 of 2,040 entries fall in the range third by construction. A double bottom is a low-efficiency event. The condition that supposedly tells you when to take a setup is often defined by the same thing that defines the setup.

### Round 32 (15:33): the 9/21 moving-average cross on three minutes

Ninety-six cells, three timeframes, with and without the 100-period linear regression filter, walk-forward with purge. Nothing cleared a bar of t 3.02. Out-of-sample gross +0.057R (t 1.73), net -0.342R (t -10.32), 0 of 10 years positive.

The finding is a ratio, not a spread. On a three-minute bar, one ATR is 0.063% of price, so a 4-6bp round trip costs 1.4-1.7R per trade. The three-minute timeframe had the best raw signal in the grid (+0.138R gross) and the worst economics (-1.589R net). At a theoretical 1bp floor it is -0.029R (t -0.88): zero, not an edge. That explains why every three-minute retail system dies, and it is reusable.

The claimant was partly right: the regression filter halves trade count and adds about 0.02R gross, so "bleeds in chop" is real, and it is worth a fifth of the toll. Right about the mechanism, wrong about the tradability.

### Round 33 (15:38): one 45-day budget across both phases

This is the round that quantified what your clock costs. With a single 45-day window covering both phases rather than 45 days each: BTC and ETH at 1.5% risk fund 11.3% (down from 17.3%), recent era 8.9%; at 2.0% risk 16.2% and 12.5%. Roughly one in nine, or one in six. The 11.3% is on the single 45-day budget and the 17.3% it is compared with was on no clock at all. Both sizes here, 1.5% and 2.0% per R, are sizes the 1% per-idea rule does not permit; at the 0.48% ceiling the same book gives 3.4% inside 45 days and 18.2% ever.

With no deadline and a 180-day window: 33.7% funded with a median of 57 days at 1.5%, and 33.1% with a median of 46 days at 2.0%. The 45-day clock keeps only the fastest third of the passes that would happen anyway. The firm imposes no deadline.

What kills accounts: the 3% daily limit, 46-81% of attempts, against 0-1.5% for the static 10%. At 2% risk a single -1.5R day is a breach. The 46-81% is optimistic for the reason given in section 1: the simulation marks the close and the firm counts a brief intraday touch.

### Round 34 (15:39): crypto by regime, and the honest description

Full available history, 776 trades from January 2015 to December 2026, +340.2R. By regime: trend-bear +0.379R (monthly t 2.35), chop +0.494R (3.13), bull +0.441R (3.43). By volatility: low +0.734R (3.96) carrying 58.2% of profit on 33% of the calendar, mid +0.372R, high +0.184R (1.81). Halving window slightly worse than the rest. By era: 2014-17 +0.812R (t 4.44), 2018-21 +0.633R (4.27), 2022-26 +0.161R (1.38).

The decay is inside every bucket, including low volatility (+1.224R, then +1.574R, then +0.363R). That is what decay looks like, not a bad-regime story. And every regime-filtered book funds worse than the unfiltered one, because 8% in 45 days needs throughput more than selectivity.

### Round 35 (15:42): does a level hold more often in London than New York

The only quantified claim in the thread you pasted was 64% holds in London against 42% in New York on gold. There is no intraday gold in the feed, so this ran on two indices and a European index as a session proxy, labelled at the time as not a test of the gold number. London was the better session, in the same direction as the claim, worth +0.3 to +2.1 percentage points. The best cell was t 2.36 against a bar of 2.57. Nothing cleared.

The interpretation given then holds: a gap that size is more likely his execution and selectivity than a market-wide session effect, which is also why his logging habit worked. He was measuring himself.

### Round 36 (15:49): what the crypto book's drawdowns would do to an account

Full sample, 782 trades: worst losing streak 17 trades for -13.9R, at the 99.3rd percentile of 5,000 shuffles. Maximum drawdown 27.0R against a shuffle median of 12.1R, the 99.9th percentile. Longest stretch without a new equity high: 99 trades, 560 days. From 2022 onward: the same 17-trade streak, 27.0R drawdown, and 862 days without a new high.

Against account terms: 17 losses in a row is -22.7% at 1.5% risk. A 27R drawdown is -33.5%. And a 10% maximum loss at 1.5% risk per trade is only about 7R, while the book's median shuffled drawdown is 12.1R. The account cannot survive an ordinary drawdown of this book, let alone the observed one.

Honest sizing: 0.56% risk to survive 18R, 0.37% to survive 27R. At 0.56% with the recent-era expectancy of +0.161R and 75 trades a year, that is 6.8% a year, so 8% takes about 14 months; at 0.37%, about 21. The crypto book is an 18-month project at honest size. The earlier 9% and 18% funding figures described a book sized to die.

### Round 37 (16:06): what people who say they found an edge actually describe

Forty comments from 35 authors in the thread you sent. Twenty-one had nothing operational, four had a specific rule, four a selection filter, four a risk or sizing change, two a frequency change. That flat 4/4/4/2 split did not confirm the hypothesis that operational content sits in selection and sizing, and the record says so.

What does hold: none of the 14 operational descriptions was specified tightly enough to mechanise, and none of the 35 had a number attached, no win rate, payoff or sample size. The top comment, at 75 points, was that edge is one thing and discipline is a much bigger challenge.

### Round 38 (16:14): anticipation versus confirmation

The prediction going in was that entering at the level would show adverse selection. It was wrong and was retracted. Anticipation enters 0.65 ATR better and keeps it: +0.11 to +0.19R per signal across 24 level, timeframe and stop combinations, positive in all 22 instrument-years, and a higher win rate than confirmation (41-43% against 35-37%).

Neither arm made money. The best cell in the grid was -0.041R (t -1.47), and at 15 minutes the cost toll was 0.28-0.63R, hopeless in both arms.

The real finding is why per-signal and per-book disagree: anticipation fills 1.4-1.5 times more often, and the extra fills are the marginal ones. The better price on every trade is spent buying more mediocre trades, so the two arms land within 0.05R of each other per book.

### Round 39 (16:21): sample size, applied to our own work

The thread you sent was method advice, so no test was run. Instead the one criticism in it that applies to this project was applied to it: sample size is the number of independent episodes, not the number of trades, and 776 crypto trades inside a handful of trends is not 776 independent observations. That weakens the strength of every crypto percentile, though not its direction, and it was said at the time.

### Round 40 (16:30): combining the books, and attacking the daily limit

Correlation first. There are exactly two independent blocks in everything built: the FX reversion family and the crypto trend family, at -0.01 daily correlation. Inside a family it is one bet (A to B 0.48 daily). So "run all of them" is degenerate.

Combinations, return per unit of drawdown: B plus C2 (reversion plus crypto) 23.6, against 12.6 and 12.5 for the parts, with a drawdown of 20.8R against 39.2R for the parts and 46% more return a year. That is the honest size of the combination gain, and it only appears at risk sizes that break the 10% rule.

At a 10% drawdown limit, funded odds are 0.0-0.8% for every book and every combination. A 10% limit allows 0.48% risk per R; 8% in 45 days needs 1.57%.

Daily-loss overlays: none reduced the breach rate without costing more funded odds than it saved. Position caps move breach and are ruinous (a two-position cap removes 9.6 points of breach and 11.6 points of funded odds). The reason is the finding: these books breach the daily limit by holding positions, not by entering them. On the combination, 88 days closed at -2R or worse and 17 of those were a single trade. No entry filter reaches a position opened three weeks earlier.

One overlay was worth keeping: a -1.0R daily stop left the breach rate and funded odds roughly unchanged but cut the maximum drawdown from 20.8R to 16.2R, 22%. That is a drawdown overlay, one sample path, unproven.

### Round 41 (16:29): the education sources, read rather than summarised

TradingView ideas were the same unfalsifiable content as the Reddit threads. Broker education pages are beginner explainers built to sell accounts; the only testable names on them are rollover and hedging. One broker's lesson list was the only page with named, checkable specifications. One structured syllabus has script-rendered lesson bodies, so the criteria text could not be read. One encyclopedia was the only source whose mechanics could be read in full.

This round also retracted a claim made earlier the same day: carry had been called untested, and it had been tested, as holding drift on cable (long Monday 22:00, out Wednesday 06:00) giving +3.08bp gross, +1.39bp net, t 1.89, 52 trades a year. What was untested was cross-sectional carry, which is a different test.

### Round 42 (16:33): adding a stop to the reversion book

The stop truncates the edge and does not improve the shape. From B's 306 trades, a 1.0R stop would have stopped 146 of them, 75 of which were winners, for a net -101.8R. The 55 trades that ran 3R against the book finished at +1.73R average unstopped.

| Stop | B expectancy | R14 expectancy | Combination funded (1.5%) |
|---|---|---|---|
| None | +0.574R | +0.702R | 18.5% |
| 1.0R | +0.107R | -0.067R | 17.7% |
| 1.5R | +0.185R | +0.121R | 20.4% |
| 2.0R | +0.251R | +0.121R | 15.2% |
| 3.0R | +0.375R | +0.121R | 18.8% |

No cell beat 18.5% beyond noise and every cell had a larger drawdown. The one genuine win was a 1.0R stop with reset-gated re-entry on B alone: daily breaches 16.6% to 6.6%, drawdown flat, at the cost of 60% of total R. It does nothing in the combination. Fills were at the stop with no gap modelling, and 10 of 146 stop-outs ran past it, worst 4.0R past, so the true stopped book is worse than these figures.

### Round 43 (16:35): correlation spreads, and post-release behaviour

Ninety-one two-pair combinations with a trailing 60-day correlation gate above 0.8. The gate subtracted in all six cells against an identical no-gate control, by 7 to 67bp. The control arm itself looked strong (7,181 to 10,079 trades, monthly t 2.47-2.96 against a 3.1 bar) but 73% of its profit came from 66 CHF relationships and 2013 at -238R against 2015 at +311R, which is the SNB peg and its break. Excluding CHF, monthly t 1.39-2.03. Funded odds 0.0% in every cell.

Post-release, 144 NFP and 77 FOMC events on four pairs, entering 30 minutes after the release: NFP fade -0.019R (t -0.97), NFP follow -0.037R (t -1.88), FOMC fade -0.073R (t -2.67), FOMC follow +0.018R (t 0.65). The only significant cell is negative: the move continues by about +0.045R gross and the round trip eats it. CPI was not tested because there is no historical release calendar available and dates were not going to be guessed into a backtest.

---
### Round 44 (16:37): days to pass, and what a bigger size buys

No deadline, 1.5% risk, 730-day horizon, a fresh attempt every three days.

| Book | Funded at 45d | at 60d | at 90d | at 180d | Days to pass (q1/median/q3) | Share of passes after day 45 |
|---|---|---|---|---|---|---|
| B plus C2 | 19.3% | 27.8% | 37.7% | 41.2% | 32 / 48 / 67 | 53.1% |
| B | 2.1% | 3.4% | 7.8% | 32.3% | 103 / 147 / 179 | 95.1% |
| 14-pair book | 8.1% | 12.5% | 24.4% | 49.8% | 60 / 92 / 128 | 83.7% |

Doubling 45 days to 90 multiplies funded 3.7 times for B, 3.0 times for the 14-pair book and 1.95 times for the combination.

This round also carried the first retraction of a claim made twice earlier that day, that the 45-day clock was the single most expensive constraint. At 1.5% risk that was wrong: 58.8% of combination attempts ended on one day's 3% loss limit, 50.2% for the 14-pair book, 57.7% for B, and the static 10% ended 0.0% of all three. Every failure was one bad day, and every one of those rates is optimistic, for the reason in section 1.

### Round 45 (16:40): the full size grid

Three books, six sizes, no deadline. Columns: funded inside 45 days, funded ever, mean days, median days, daily-limit deaths, maximum-loss deaths. Every daily-death figure here, and in every later table, is optimistic: it is measured at the daily close while the firm counts a brief intraday touch.

| Size | 45d | ever | mean d | median d | daily deaths | max-loss deaths |
|---|---|---|---|---|---|---|
| B 0.50% | 0.0% | 37.8% | 481 | 470 | 15.7% | 0.0% |
| B 1.00% | 0.0% | 50.8% | 279 | 239 | 49.2% | 0.0% |
| B 1.50% | 2.1% | 42.3% | 144 | 147 | 57.7% | 0.0% |
| B 2.00% | 3.0% | 40.1% | 113 | 107 | 59.9% | 0.0% |
| 14-pair 1.00% | 1.8% | 49.6% | 139 | 128 | 50.4% | 0.0% |
| 14-pair 2.00% | 17.5% | 55.8% | 80 | 68 | 44.2% | 0.0% |
| B+C2 0.50% | 0.2% | 98.8% | 241 | 225 | 0.0% | 1.1% |
| B+C2 1.00% | 7.6% | 59.2% | 94 | 88 | 34.9% | 5.9% |
| B+C2 1.25% | 13.8% | 56.5% | 73 | 70 | 39.7% | 3.8% |
| B+C2 1.50% | 19.3% | 41.2% | 51 | 48 | 58.8% | 0.0% |
| B+C2 2.00% | 24.4% | 34.6% | 35 | 36 | 65.4% | 0.0% |

The combination dominates both singles at every size on both measures. B never exceeds 3% inside 45 days at any size; the 14-pair book tops at 17.5% and needs 80 days; the combination reaches 24.4% inside 45 days and the highest eventual rate on the table. No cell wins both: size buys days with pass rate. Every one of these numbers was later voided by Round 49b.

### Round 46 (16:49): re-scoring every rejected book

Thirty-two books re-scored on days to 8% and daily-loss clustering, no re-optimisation, no refits. Nothing rejected on edge became viable on the challenge measure.

Pass rate at equal risk turned out to be leverage, not edge. Correlation spreads topped the table at 54.7% funded inside 45 days with a 516R drawdown, which is 7.7 accounts at 1.5% per R. Resize every book so its own drawdown is 10% and funded-inside-45 goes to 0.0% for 30 of 32 books. Only two survive at 3.0% and 1.0%, and neither is real.

The hypothesis about mechanism was right and rescued nothing. Books whose losses do not cluster do escape the daily limit, as predicted (a range-break book at 3.9% daily deaths against 96.4% for an opening-range book), and then die on the static 10% instead, with a negative edge. The measure changes where a book dies, not whether it had an edge.

One lead came out: a gold prior-day-extreme fill at +0.165R over 1,831 trades, 98.5% funded ever, 0.7% daily-limit deaths. It was not promoted, for four stated reasons: 2024-2026 only, one instrument, inside a gold bull run, and no stop so its R was an assumption rather than its own risk. Round 47 killed it.

Five earlier rounds could not be re-scored because they kept only aggregate statistics and no dated trade lists: cointegration, session effects, calendar flows, weekend gap fade, cross-sectional momentum.

### Round 47 (16:57): the gold lead, and the null test that becomes the standard

Dead at step one. With a real risk unit (buy yesterday's high, stop at yesterday's low, days taking out both extremes booked -1R), gold daily 2012-2026 gave 3,088 trades at +0.092R, t 5.84, +283.8R total, 206 trades a year.

| Null | Result |
|---|---|
| Synthetic zero-drift walk, same vol, 24 intraday steps | +0.092R (sd 0.010) |
| Synthetic with gold's own drift | +0.095R |
| Gold's own bars chained and shuffled | +0.118R (sd 0.028) |
| Gold real | **+0.092R** |

The rule sits at, slightly below, its own null. There is no edge to measure.

The mechanism is worth keeping: the denominator is yesterday's range and the numerator is only measured on expansion days. On a martingale the close sits mid-bar, and on an expansion day that middle is already past yesterday's extreme, so entering at the extreme and exiting at the close books about half the expansion. That is arithmetic, not liquidity, and it is why the rule was positive on 27 of 28 instruments. Universality was the tell.

This is the round where the chained-and-shuffled null test was proposed as a mandatory gate for every level-entry rule.

### Round 48 (17:07): the null gate, and every level-entry rule against it

Two nulls per rule: a synthetic zero-drift walk at matched daily volatility and intraday step count, and real bars with their shapes kept, chained (open equals last close) and order shuffled. Passing requires beating the 95th percentile of both. The self-test required a known artefact to fail and a rule with real serial dependence to pass, and both did.

| Rule | Real | Verdict |
|---|---|---|
| Crypto trend, BTC leg | +0.476R (n 459) | Passes, 4-5 sd above both nulls |
| Crypto trend, ETH leg | +0.374R (n 323) | Passes |
| Crypto trend, pooled | +0.4345R (n 782) | Passes |
| CHF/GBP four-pair cluster (B) | +0.574R (n 306) | Passes, 16 sd above its chained null |
| 14-pair reversion | +0.244R at z1.75, +0.286R at z2.00 | Passes |
| Prior-day fill, gold | +0.094R vs null +0.0895R | Fails, 68th percentile |
| Prior-day fill, silver | +0.223R vs +0.714R | Fails, 0th |
| Donchian-20 and -200, FX and gold | inside the null | Fails |
| Turtle 20/10, EURUSD, gold, ES | inside the null | Fails |
| Double bottom proxy | +0.029R | Fails, 90th |
| Anticipation, prior-day entries | -0.912R over 12,503 fills | 0th percentile: adverse selection measured |
| Opening range breakout | -0.173R | **Passes the gate and still loses** |

The last row matters as much as any: passing a null is not a licence to trade something that loses money.

The caveat given at the time and still true: the null rules out construction, not regime. A driftless walk is the wrong comparison for a trend rule on a rising asset, and part of what a trend rule earns on a rising series is the sample's drift. Persistence is the forward record's job.

### Round 49 (17:07 to 17:19): the independent audit

You asked to be reassured about the build, the data and the method by consulting other models. That is not something that can be done honestly, because a model reviewing a description of the work is only reviewing the description. Instead an independent audit was run by a fresh worker with no stake in the conclusions and not told what the answers should be. It re-derived three headline numbers with its own code, hunted for lookahead and selection leaks, checked the data, and compared the gate against published multiple-testing standards.

What held: the trade list and mean of the four-pair book reproduced (306 trades, +0.572R, auditor t 5.46 against 5.45); the crypto book reproduced (782 trades, +0.434R against +0.435R); the pass simulation reproduced to a tenth of a point; entry causality was clean in all three claims, with no lookahead in signal construction and costs charged on both legs of the spread book.

What did not hold was worse than anything already delivered, which is why it led:

1. The pass simulation never marked floating equity, so it reported 0.0% static-limit deaths in every book. B at 1.5% risk touches -12.4% in February 2013.
2. The crypto book was not an edge measure. 99 of 99 trend cells were positive, the reported cells ranked 58th and 87th, long beat short 5:1, and random entries with identical exits earned +0.280R against the rule's +0.675R.
3. The significance bar was hand-typed. At 5,700 trials it was a 14.1% test wearing the language of 5%.
4. One script printed a PASS from a fixture it never called.
5. Two walk-forwards were unpurged.
6. The 15 January 2015 CHF closes were wrong, affecting 7.9% of book B.

The audit also compared the gate against deflated Sharpe, probability of backtest overfitting, minimum backtest length, combinatorial purged cross-validation and three reality-check families, with sources.

### Rounds 49b and 50 (17:11 to 17:21): the fixes, and every pass figure replaced

Six fixes plus two additions, in order.

**Floating equity.** Open positions are now marked at every daily close from entry to the day before exit; the booked result lands on exit day and the mark drops out. The 3% daily limit is applied to the change in marked equity against the higher of the day's opening balance and opening equity, and the static 10% is per phase on marked equity. Validated against the auditor on the same date: B bottoms -12.09% on 2013-02-25 against the auditor's -12.4%, with the open book at -18.9R against -19.3R.

The mechanism is the answer to the whole challenge: these books hold four to fourteen positions at 1R = 100bp with no stop on the reversion side, so an ordinary day's marked swing is several times a 3% allowance. Booked at exit it is invisible. Marked daily it kills 74-95% of attempts. The clock was never the constraint.

Marked results, columns as in Round 45. The daily deaths are still measured at the close, so they remain optimistic in the direction given in section 1.

| Book and size | 45d | ever | median d | daily deaths | max-loss deaths |
|---|---|---|---|---|---|
| B 0.50% | 0.0% | 35.3% | 543 | 22.8% | 0.0% |
| B 1.00% | 0.0% | 34.6% | 234 | 52.5% | 12.7% |
| B 1.50% | 0.6% | 26.9% | 168 | 66.1% | 7.0% |
| B 2.00% | 1.0% | 18.3% | 118 | 71.2% | 10.5% |
| 14-pair 1.50% | 2.4% | 3.7% | 35 | 95.2% | 1.1% |
| Crypto alone 0.50% | 0.0% | 69.4% | 269 | 10.9% | 13.7% |
| Crypto alone 1.50% | 3.4% | 18.2% | 100 | 81.2% | 0.6% |
| B+C2 0.50% | 0.1% | 74.3% | 198 | 25.5% | 0.2% |
| B+C2 1.00% | 4.4% | 22.7% | 81 | 73.9% | 3.3% |
| B+C2 1.25% | 5.2% | 15.5% | 67 | 80.9% | 3.6% |
| B+C2 1.50% | 4.2% | 10.0% | 53 | 88.9% | 1.1% |

What was said and is now wrong: B+C2 at 1.25% "56.5% funded, 73 days" is 15.5% funded and 5.2% inside 45 days. B at 1.5% "42.3%" is 26.9%. The 14-pair book at 1.5% "49.8%" is 3.7%. Only the ordering survived. The one honest survivor is the combination at 0.50%: 74.3% eventual, 25.5% killed by the daily limit, 198 days median. Slow, and the only configuration where the account almost always survives long enough to fund.

**The crypto control.** Entry was worth +0.253R against a +0.181R random-entry baseline with the same exits: 58% of the result is entry, 42% is drift, clearing all four cells but ETH only at 1.6-1.8 sd. The honest description of the crypto book is a trend filter with a real but modest entry component, not a discovery.

**Deflated Sharpe and overfitting probability.** B: 0.82 and 0.31. Crypto: 0.98 and 0.01. 14-pair book: 0.67 and 0.90, which is dead.

**The computed bar.** 570 trials for the armed books, about 840 project-wide. The 5% bar is 3.93 at 570 trials and 4.45 at 5,700; adjusting for the effective number of independent trials, 14 for the reversion book and 4 for crypto, gives bars of 2.91 and 2.50. The hand-typed 4.2 had been a 1.9% test at 570 trials.

**Code and data.** The fixture now actually runs; the gate is called in 20 files; a 20-day purge and embargo are in place, which moved one walk-forward from t 4.07 to 3.55 and showed a rotation selection layer to be a random draw (29.3% of 300 random books beat it). FX daily prices were rebuilt from one-minute data for 2015-2024 with the Sunday stamping corrected, and every trade re-derived. B went from +0.575R to +0.526R (t 5.00). The 14-pair book went from +0.642R to +0.535R (t 3.12), because one trade, a GBPCHF short opened on 15 January 2015, was booked +11.03R when it was actually -7.22R: the close on the SNB de-peg bar was still the old peg. An 18.2R swing on one trade had inflated the headline by 8%.

**Construction.** An ATR-based risk unit failed (it makes the worst trade worse, because normalising to volatility without a stop shrinks the unit while the tail stays put in price terms). A concurrent position cap is the cheap win: capping at three keeps 99.0% of mean R and 84.5% of total, and at 1.00% risk improves survival from 41.7% to 48.8% funded with daily deaths from 47.0% to 35.3%.

### Round 50b (17:20): the daily limit at 3, 4 and 5 per cent

One parameter moved on corrected prices. The 3% column reproduced the earlier table exactly, so nothing else had drifted.

At 5%, four cells reach double digits inside 45 days; at 4% none; at 3% the best is 5.6%. Every daily-death figure in this table carries the close-versus-intraday caveat.

| Configuration | 45d | ever | median d | daily deaths | max-loss deaths |
|---|---|---|---|---|---|
| 5% limit, B+C2 2.00% | 14.9% | 25.3% | 40 | 69.2% | 5.5% |
| 5% limit, B+C2 1.50% | 14.2% | 36.3% | 54 | 48.7% | 14.9% |
| 5% limit, crypto 2.00% | 11.2% | 42.8% | 74 | 52.2% | 5.0% |
| 5% limit, B+C2 1.25% | 10.2% | 41.4% | 72 | 42.6% | 16.0% |
| 4% limit, best (B+C2 2.00%) | 9.9% | | | | |
| 3% limit, best (B+C2 2.00%) | 5.6% | | | | |

The four double-digit cells are the highest-risk cells, with continuous marked drawdown of -24% to -39%. They fund 15% in 45 days because the surviving paths ran 8-13% in six weeks at 2% per R. That is not an argument for 2%.

Where freed daily deaths go, moving from 3% to 5%: for B at 1.00%, daily deaths fall 46.9% to 21.9%, 25.0 points are freed, and 14.9 convert to passes while 10.1 become static-limit deaths. About 40% of what is freed is a different way of dying.

The cell recommended if the real limit is 5% was B+C2 at 0.50%: 94.7% funded ever, 223 days median, 4.1% daily deaths, 1.0% static. Both of those numbers were later retracted, the 94.7% because it assumed the 1% per-idea rule is not enforced, and the 4.1% because the simulation marks the close while the firm counts an intraday touch.

### Round 50c (17:21): the decisive answer, and the rule that binds

The 1% per trade or trade idea rule is the binding constraint, not the daily limit, and under the firm's rulebook nothing found funds inside 45 days. That is not a contradiction with the rounds above. The daily limit is what ends attempts at the sizes those rounds used; once sizing is cut to the 0.16% and 0.48% per R the 1% rule allows, the daily limit stops being what kills (crypto at 0.50% dies on it in 10.9% of attempts) and the 1% line itself becomes what makes the clock unreachable. The two statements describe two sizings, not two findings.

B cannot qualify. Its worst single trade is 6.37R, because it has no stop and exits on a z-score cross, so the 1% rule caps the book at 0.16% per R. At 0.16% per R, 306 trades over 13 years is +26% in total, and phase one alone needs about 50R, which is roughly three years. B funds 0.0% of attempts and 100% of paths are still open at 730 days.

| Book | Worst loss the ceiling is built on | Size at which that loss would just fit the 1% rule | Funded ever | Median days | Funded inside 45d |
|---|---|---|---|---|---|
| B | 6.37R, worst single trade | 0.16% | 0.0% | never | 0.0% |
| Crypto (C2) | 2.08R, worst trade idea | 0.48% | 77.9% | 301 | 0.0% |

Only the crypto book qualifies, at 0.48% per R, and even then it takes ten months, not seven weeks. Adding B to it at legal sizes gives 78.1% against 77.9%: B is decoration.

Read the ceiling column for what it is. It is the size at which the historical worst trade would not have breached the 1% rule, not a compliant size and not a safe size. It is derived from a loss that already happened and it says nothing about the next one. For the two stopless books the maximum loss is unbounded by the strategy's own rules: the only exits are a z-score cross and a 120-day hold, so a future trade can lose more than any observed one, and no per-R ceiling bounds it. The 1% line is a target size, not a maximum loss.

Two crypto worst-trade figures appear in this record and they measure different things. 2.08R is the worst trade idea, counting a long and a short on the same instrument as one idea, which is the unit the 1% per-idea rule is written in. 1.43R is the worst single trade. The 0.48% per R ceiling comes from the 2.08R figure, because the rule is per idea; sized on the single trade alone it would be 0.70% per R, and that is not the size this record uses anywhere.

Compliance items found in the same round: the crypto book runs same-instrument long and short on 44 days, which is the prohibited hedging, and filtering it costs 16 of 782 trades and 4% of edge, so it cannot be traded without that filter. B holds opposing exposure across pairs sharing a currency on 40% of days (2,148 of 5,367), which is not same-instrument but could be read as opposing the euro leg and needs a written answer from the firm.

### Round 51 (17:31): the Murphy rules, and a defect in our own gate

Six rules coded from the book you sent, on the standard eight-pair, 2015-2024 design. None cleared.

| Rule | Expectancy | t |
|---|---|---|
| Price against the 200-day average | -0.082R | -1.54 |
| 50/200 cross | -0.113R | -1.53 |
| RSI 30/70 | +0.024R | 0.37 |
| Stochastics 14/3 | +0.081R | 2.41 |
| MACD | -0.017R | -0.45 |
| Breakaway gap | -0.004R | -0.09 |

Stochastics is the only one past the chained null and it sits at the 20th percentile of the synthetic walk, so it is bar shape rather than edge. The families that were not run had already been killed by earlier rounds: trendlines, channels, triangles, flags, pennants, wedges, head and shoulders, double tops and bottoms, support and resistance, Fibonacci, Elliott, and anything volume-based, since the feed has no volume.

The declared defect in our own gate: the null generator at one step per day produced bars where open, high, low and close were all equal, so a stop only fired on closes, holds ran to the horizon, and the synthetic null was too heavy-tailed. "Fails the synthetic null" was therefore weak for long-hold rules. That defect is what Round 52 fixed.

### Round 52 (17:33): the gate rebuilt, nine rules re-run, zero pass

The generator was rebuilt with open at the previous close, a real intrabar excursion outside the body, and the scale factor set analytically so the null's expected true range matches the instrument's own. The gate statistic became median R with a 5% trimmed mean as a cross-check, on 100 paths.

| Rule | Median R | Trimmed | Mean R | t |
|---|---|---|---|---|
| M1 | -0.400 | -0.313 | -0.082 | -1.54 |
| M2 | -1.014 | -0.367 | -0.113 | -1.53 |
| M3 | -0.446 | -0.088 | +0.024 | 0.37 |
| M4 | +0.077 | +0.023 | +0.081 | 2.41 |
| M5 | -0.190 | -0.126 | -0.017 | -0.45 |
| M6 | +0.017 | -0.053 | -0.004 | -0.09 |
| Engulfing | +0.028 | -0.062 | -0.001 | -0.05 |
| Hammer | -0.005 | -0.041 | +0.021 | 0.38 |
| Doji with close above high | -0.232 | -0.147 | -0.093 | -2.08 |

Nine rules, zero pass. Candlesticks are the weakest family tested anywhere in the project. Solid regardless of the gate: all nine make -0.11R to +0.08R per trade after 2.5bp on eight pairs over 2015-2024, and only one is positive with t above 2 and it fails the trimmed-mean check.

The structural finding from this round is now standing policy: for a long-hold payoff with capped downside, the null's median trade is about -1.0R because the stop fires first, while the null's mean 95th percentile is +0.25 to +1.09R. The two statistics point in opposite directions, so every gate must state which statistic it gates on.

### Round 53 (17:43): the book you sent, scored against this work

A framework extracted with page references and scored against all four books and the harness.

Stricter here than the book: a computed multiple-testing bar from an explicit trial ledger, deflated Sharpe, overfitting probability, the two-null gate, marked-to-market equity against both prop limits, data provenance, and a written record with every variant count and retraction.

Weaker on exactly two: no trade-resampling Monte Carlo on any book at that point, and zero days of incubation anywhere.

Per book: the EURGBP book fails the trade count (83 against 120-400 for four parameters) and cannot be fixed without dropping timeframe, which dies on cost, so it cannot meet that framework at any effort. The CHF/GBP cluster passes the trade count at 306, passes the drawdown test (median 12.1% against a 40% limit), passes ruin (7.9% against a 10% limit) and beat all 200 random four-pair draws, and fails the out-of-sample definition, because the four pairs were selected from 19 on mean return. That is hindsight, it is the weakest point in the set, and it is now named. The 14-pair book's six-monthly re-pick of a 36-cell grid is exactly what a 70% parameter-spread rule targets, and it was never scored. Crypto passes: 782 trades, deflated Sharpe 0.979 and 0.918, overfitting probability 0.01, median maximum drawdown about 15% at legal size, entry +0.253R over random.

The thresholds kept from that framework: five to ten years of data (ten intraday), 30-100 trades per rule and per parameter (120-400 for a 2x2), out-of-sample as the most recent 10-20%, walk-forward of four years in and one year out rolling, 70% or more of parameter iterations favourable, Monte Carlo median drawdown at or under 40% with ruin under 10%, and three to six months of incubation checked monthly.

The priority change accepted at this point: the calendar became the binding constraint, not the search.

### Round 54 (17:43): Kaufman, and a lectures index

Two rules coded from one book: Bollinger 20/2 reversion, 1,589 trades, median -0.006R, trimmed -0.013R, mean -0.012R, t -1.18, 60th percentile of the synthetic null and 92nd of the chained one, fail. Keltner 20/1.5 breakout, 821 trades, median -0.477R, trimmed -0.251R, mean -0.133R, t -3.62, significantly negative, fail.

A lecture index on quantitative research methods produced ten lectures and seminars, all methodology, none stating an entry or an exit, so nothing was coded. Worth recording: it is the same school as the deflated Sharpe and overfitting tools used here, so it is not a source of edges.

Running tally for that evening: six rules from one book, three candlestick rules, two from the other book, and zero coded from the lectures. Eleven rules, eleven failures. The best two were stochastics at +0.081R and the hammer at +0.021R, and neither clears a robust statistic.

One source could not be fetched at all: a document behind a reader page with the text paywalled, no archive copy, and the identifier surfacing only an unrelated upload. It was not triaged from its title.

### Round 55 (17:44): the Monte Carlo

Ten thousand resampled paths per book, which is the one criterion we were weaker on than the framework you sent. What it cannot do is stated after the table, and it applies to every number in it.

| Book | Size | Median max DD | 95th pct max DD | Risk of ruin |
|---|---|---|---|---|
| EURGBP alone | 0.18%/R | 1.5% | 3.0% | 0.0% |
| CHF/GBP cluster | 0.16%/R | 2.0% | 3.4% | 0.0% |
| Crypto | 0.48%/R | 5.8% | 9.1% | 0.03% |
| EURGBP alone | 1.0%/R | 8.6% | 16.5% | 4.2% |
| CHF/GBP cluster | 1.0%/R | 12.4% | 21.1% | 3.8% |
| Crypto | 1.0%/R | 12.2% | 19.0% | 1.9% |
| 14-pair book, as proxy | 1.0%/R | 29.1% | 51.4% | 25.2% |

All clear a 40% drawdown limit and a 10% ruin limit at the sizes the historical worst trade would just fit the 1% rule, which are not compliant sizes and not safe ones (Round 50c). The 14-pair row fails, and it is driven entirely by one trade: EURCHF from 14 August 2014 to 30 January 2015 at -14.76R, the SNB de-peg, held four and a half months. Every book's worst trade was a four to five month hold, not a stop-out, which is what prompted the next question.

The resampling is too kind for the CHF cluster (its actual drawdown sits at the 59th percentile of the resampled distribution) and materially too kind for the 14-pair proxy (84th percentile); a five-trade block bootstrap lifts median drawdown 18% and 30% respectively. It is pessimistic for the EURGBP book (9th percentile) and crypto (22nd).

The limits of this test, which attach to every ruin figure above. It resamples trades that happened, so it cannot price a tail that did not happen, and a 0.0% ruin figure is a property of the sample, not a guarantee. The five-trade block bootstrap is short for books that hold for weeks: five consecutive trades do not span the weeks a position is actually open. The correct test is portfolio-level resampling of synchronized daily returns, preserving simultaneous open positions and the currency exposure they share, and it has not been run. Until it is, every drawdown percentile and every ruin number here is a lower bound on the risk.

### Stopless books (17:44)

The open question from the Monte Carlo closed the wrong way. The EURGBP book and the CHF/GBP cluster have no stop at all: the only exits are the z-score reversion and a 120-day maximum hold. The 5-6R tails are not failed stops, they are unbounded adverse excursions held for up to four months.

Three consequences. The 1% per-idea rule does not bound any single trade in either book, so "1% risk per trade" is the intended size, not a maximum loss, which is why the ceiling came out at 0.16% per R, and maximum loss in both books is unbounded by the strategy's rules, because a future trade can lose more than any observed one. The daily limit can be breached by an unrealised move on a stopless position at any size. And the crypto book is the only one with a stop, with a worst single trade of 1.43R and a worst trade idea of 2.08R, which is the figure the 0.48% ceiling is built on (Round 50c), which is why it fits the 1% per-idea rulebook by construction rather than by edge.

### Exit construction (17:50)

You asked whether anything could be forged from these books. The answer was no, and twenty-six exit variants close it: time exits at 20, 40 and 60 days, volatility exits at 1.5, 2 and 3 times, catastrophic stops at 4, 6, 8 and 10 ATR, and combinations. Zero variants met the target of a worst trade under 3R while keeping 70% of the base expectancy. The closest was a 4 ATR stop, which keeps 71.0% of the edge, cuts the tail from 5.29R to 4.40R, and still funds 0.0% of attempts.

The mechanism is the finding: the tail is created at entry, not at exit. These books enter when the z-score is beyond 1.75, which is a volatility expansion already in progress, and the damaging losses happen in the first days after entry. Time exits halve the edge without shortening the tail. Volatility exits raise the mean and never touch the tail. A 3R tail requires a 2-3 ATR stop, which costs 63-73% of the edge.

### The volatility exit, and a retraction of our own gate (17:51 to 17:53)

The volatility exit was the only thing that evening that improved a number, and it was dead by 17:53.

On the crypto book, mean R went 0.4336 to 0.3973, 0.4038, 0.4296 and 0.4341 at 1.25, 1.5, 2 and 3 times. Funded ever went 68.6% to 79.9%, 62.5%, 64.9% and 66.5%. The one cell that raised the funded rate by 11.3 points cost 8.4% of mean R and pushed the median time to fund up by 17.5 days. No cell improved median days by more than 4.5 days.

Then the gate itself was retracted. The claim that the reversion books fail the null on median R was withdrawn: a stopless reversion exit manufactures a stream of small wins on a driftless walk, so the null's median trade is positive by construction. The null's median 95th percentile is +1.0923 at 20 paths and +1.0928 at 300, because it is not noise. Median R compares exit asymmetry, not edge. Applying a median gate to a stopless payoff was the error.

With the null rebuilt to use the same entry and exit as the book, on synthetic zero-drift bars at matched range and on chained real-bar shapes, the corrected picture is:

| Book and statistic | Real | Synthetic p95 | Chained p95 | Percentile |
|---|---|---|---|---|
| EURGBP, median | +0.7400 | +1.0923 | +0.9369 | 24th / 64th, fail |
| EURGBP, trimmed mean | +0.5744 | +0.5889 | +0.5636 | 95th / 96th, misses |
| EURGBP, mean | +0.4625 | +0.4391 | +0.4900 | 96th / 94th, misses |
| Cluster, mean | +0.5260 | +0.4886 | +0.2171 | 97th / 100th, clears both |
| Cluster, trimmed mean | +0.5515 | +0.6689 | +0.3051 | 86th / 100th, fails |
| EURGBP at 2x volatility, trimmed | +0.6513 | +0.5852 | +0.5281 | 97th / 99th, clears both |
| EURGBP at 2x volatility, mean | +0.6428 | +0.4362 | +0.4681 | 100th / 99th, clears both |

So the CHF/GBP cluster clears both valid statistics on the mean, and the EURGBP book clears both only at twice its normal volatility, where it still cannot fund because 83 trades and a 0.19% per-R ceiling fail the trade count.

### The nineteen-pair test (17:56): what the selection is worth

The same rule across nineteen crosses, with the engine validated against the frozen book (trade counts 72, 107, 84 and 75, means within 0.02R). Per-pair lift from the volatility exit was 10 of 19 pairs at 1.25 times, 12 of 19 at 1.5, 11 of 19 at 2.0, and the pooled differential against the mean of both nulls was -0.0098, +0.0148 and +0.0229R. The pooled book fails the synthetic null and clears the chained one. Median R sits at the 16th and 100th percentile: not the instrument for this payoff, confirmed again.

Mean pairwise monthly correlation across the nineteen pairs is 0.070, giving an effective independent count of 8.4, because the euro appears in six pairs, the franc in five and the yen in five. So "10 to 12 of 19" is really four or five of eight. Only EURGBP (+0.148R at 1.5 times, +0.179 at 2) and GBPCHF (+0.308 at 2) keep the effect. The pair it was discovered on is one of the two survivors, which is the signature of an 83-trade fit.

The more important result: the nineteen-pair universe earns +0.1609R trade-weighted against the four-pair cluster's +0.5260R. Fifteen of the nineteen are flat or negative, including CADJPY at -0.525R, CHFJPY at -0.559R and GBPAUD at -0.413R. The cluster is the top of a selected universe, so its edge is partly the picking. That prices the selection, and it is the same weakness the framework audit named from the other side.

### The G10 carry simulation (18:05): the last question of the evening

With carry surviving as a replication, the question became whether it can fund this challenge. Two thousand random starts per cell, across 36 cells of volatility target, horizon and daily limit.

| Configuration | Both phases | Breach first |
|---|---|---|
| Carry plus value, 10% vol, 5% limit, 1 year | 19.3% | 20.0% |
| Carry plus value, 15% vol, 3% limit | 29.9% | 50.7% |
| Best 45-day cell, any configuration | 2.9% | 6.4% |
| Carry plus value, 15% vol, 5% limit | 33.1% | 42% |

Breach is at or above the pass rate in 35 of 36 cells. The single exception is value at 10% volatility with a 45-day horizon and a 5% limit, 1.5% against 1.2%, which is inside sampling error. Raising the daily limit from 3% to 5% halves breaches in the low-volatility rows without moving the pass side, improving every ratio and never taking one above 1.

The money framing: at 19.3% per attempt, each funded account costs about $3,400 in fees on average. At 33.1% with a 5% limit it costs about $1,970, with a 42% breach rate. Whether a funded account is worth that is a decision about your money, not a backtest question.

The Swing add-on does not change the verdict. Carry and value are multi-week holds so the funded stage needs it, but doubled commission is immaterial at about 0.4 position changes a year, and 1:30 leverage does not bind a 10%-volatility carry book at roughly 1.3 times notional.

---
## 4. What survived

One thing survived: currency carry, and only as a replication of a published result.

### The numbers

Fourteen currencies, long the high-yielders against the low-yielders, monthly rebalance, 345 months from 1998 to 2026.

| Measure | Value |
|---|---|
| Return | 3.99% a year long-short |
| Sharpe | 0.53 |
| t-statistic | 2.80 |
| 1999-2024 subsample | 3.70% a year, t 2.42 |
| 2015-2024 subsample | 3.01% a year, t 1.43 |
| Decomposition | +5.55% a year from interest accrual, -1.74% a year from spot |
| Skew | -0.95 |
| Worst months | October 2008 -12.8%, March 2020 -9.5% |
| Permutation null | p < 0.0005 |
| Fama regression on the forward premium | beta 0.17, t -3.26, so uncovered interest parity is rejected cross-sectionally |

Lagging the signal by an extra month makes it stronger (4.38% a year, t 3.23), so the publication lag in the interest-rate data is not the source.

### Why it counts as evidence anyway

It fails the multiple-testing bar. Across 39 tests in that round the Bonferroni threshold is |t| > 3.22, and carry's 2.80 does not clear it. Its deflated Sharpe is 0.45 against an expected maximum of 0.55 across 39 trials. What justifies it is not its own t-statistic but that the literature predicted the sign, the size, the split between interest and spot, and the crash profile, and all four matched. That is a replication, and it is the only thing in this record that is one.

### The downgrade that matters

The premium is not in the currencies you can trade. The five US dollar legs inside our eight-pair set earn 0.35% a year at t 0.30. The premium lives in MXN, ZAR, KRW and CNY, and a policy-rate version adds BRL and INR. None of those are on the 41-instrument list.

Two carry numbers run through this record and they are different constructions, not a contradiction. 0.35% a year at t 0.30 is the five US dollar legs inside our eight-pair set: five dollar pairs, each long the higher-yielding side, no cross-section and no ranking. 2.94% a year at t 1.66 is the seven-currency G10 cross-section ranked in thirds, long the top third against the bottom third, monthly rebalanced. The second is the construction that applies to a tradeable account, because it uses the firm's instrument list as a cross-section rather than as five separate pairs, and it is the one whose 45.2% drawdown and t 1.66 are quoted everywhere else in this record. The first is a diagnostic: it is what carry looks like when the premium is not there to be earned.

Restricted to the currencies that are, on the G10 subset the account actually offers:

| Book | Return | Sharpe | t | Maximum drawdown |
|---|---|---|---|---|
| Carry, 7 G10 currencies | 2.94% a year | 0.33 | 1.66 | -45.2% |
| Value, 5-year real exchange rate | 1.25% a year | 0.17 | 0.69 | -24.7% |
| Carry plus value, 50/50 | 3.39% a year | 0.45 | 2.35 | -26.3% |

Carry by era: 7.62% a year at t 2.74 from 1999 to 2007, -0.85% at t -0.19 from 2008 to 2015, and 2.08% at t 1.31 from 2016 to 2026. Worst month October 2008 at -12.6%; the combination's worst month was January 2015 at -7.9%, cushioned by value.

So the tradeable version is a third of the headline, with a t of 1.66 and a drawdown that would breach the 10% limit on its own if held at any size that earns anything.

### What it does to the challenge

It cannot fund 45 days at any leverage that survives the daily limit. It gives a year's odds: 19.3% to clear both phases against a 20.0% chance of breaching first. That is the honest case for the clock being the part that has to go, and it is a statement about arithmetic, not about a strategy being good.

One caveat to keep attached: carry is a rate-differential proxy here. There is no forward or swap data in the feed, so the accrual is modelled from policy rates rather than measured from the platform's swap quotes.

---

## 5. Every retraction

This is the section that matters most. Each row is a claim that was made and then withdrawn, with what replaced it. Nothing here is softened, and nothing is left out because it was embarrassing.

### Claims about performance

| What was claimed | What replaced it |
|---|---|
| Asian range break: GBPUSD +0.140R net on 1,367 trades (t 4.00), EURUSD +0.110R, USDJPY +0.109R, stable out of sample | Independent rebuild on a different feed: GBPUSD -0.003R (t -0.11), EURUSD -0.047R (t -1.71). Eight variants and a plus or minus three hour clock sweep could not get cable's gross above +0.092R, under half the original |
| Range break passes 94% of attempts in a median 80 days | 23.3% at 0.5% risk, 24.7% at 1.0%, 4.0% at 1.5%. The old figure assumed every loss was exactly -0.715R; the real sequence has a 29-trade losing streak and a worst day of -2.52R |
| Confidence: 75-80% the edge is real, 60-70% pass at 1% risk, 40% funded and still funded at six months | Withdrawn entirely. No confidence number until a forward record exists |
| EURUSD overnight: 0.66 Sharpe, then 1.10 | 1.10 was the corrected figure (the old one measured from the wrong close and included the weekend gap), but the rule is swap-dependent and dies at a 1.0-pip spread. It is a drift measurement, not a strategy |
| Pass rates of 44%, 55% and 70% for the overnight book | Wrong: the simulation let the 10% floor trail instead of staying static. Corrected to 6.00% volatility giving a 612-day median and 65% inside two years; 4.50% giving 880 days and 37%; 3.17% giving 1,307 days and 8%; a zero-edge control still funds 25% |
| 4.75% volatility is a safe setting | No: the worst night lands at -5.003% and 17% of paths die |
| 92% pass rate on NAS100 | 34% at 4% volatility, 53% at 5%, 64% at 6%, 76% at 7.5%, against a 2-18% baseline. Sharpe 1.27, not 1.32. The panel had dropped March 2020 |
| 2018 lost 8.5% at 7.5% volatility | Withdrawn: it used an unreliable spread column. No negative year; worst rolling twelve months -1.2%; maximum drawdown -6.8% |
| NAS100 overnight Mon+Tue drift of 12.84bp per night | Dead. It depends which end of the night is called Monday; the version that works is supplied almost entirely by 2020 (+53.7bp differential), NQ futures disagree in the wrong direction (-13.49bp), and a one-hour shift in entry kills it |
| Carry exists on cable (+2.32bp, t 4.30), GBPJPY (+3.24bp, t 3.93) and AUDNZD (+6.73bp, t 12.88) | All three were the 22:00 UTC bid step in the data feed, the rollover. Entry shifted to 22:30 halves it, to 23:00 all six pairs negative. Real post-rollover drift is zero to negative |
| Carry was untested | It had been tested, as holding drift on cable: +3.08bp gross, +1.39bp net, t 1.89. Cross-sectional carry was the untested thing, which is a different test |
| Gold prior-day-extreme break: +16.45bp, t 10.41, positive in 10 of 10 years | Artefact. Two errors: gap-throughs booked at the level instead of the open, and 303 days where both extremes broke silently skipped. Honest numbers: gap-through at the open -1.36bp (t -0.44), genuine intraday fill +9.04bp (t 4.71), hourly version resolving order +8.18bp (t 1.32) |
| Gold prior-day-extreme fill at +0.165R, 98.5% funded ever, is the one lead worth rebuilding | Dead at its own null. +0.092R real against +0.092R on a zero-drift walk, +0.095R with gold's drift, +0.118R on chained real bars. The rescore row had used the variant that skipped whipsaw days, which the earlier round had already discarded |
| Round 14's +9.04bp intraday stop fill is genuine | Contaminated by the same construction. The only honest number from that round is the hourly path version at +8.18bp (t 1.32) on 415 trades |
| Diversification is the only lever that works (19-cross portfolio) | Withdrawn. Monthly t 1.34, below the best single pair (2.58) and the four-pair cluster (3.97). Excluding CHF it is +0.8% a year at t 0.68, because the book was holding CHF. A first version of that test reported -346% a year at t -11.12 from marking cumulative level instead of daily change; void |
| The four-pair cluster's monthly t of 4.87 is a real selection result | 2,000 random four-pair draws from the same pool reach 4.68. The cluster is barely above cherry-picking. The defensible unit is EURGBP alone (monthly t 2.93), which was named before the sweep |
| The 14-pair reversion book earns +70bp a trade (t 4.07) | +59.6bp (t 3.41) after a purge gap, then +53.5bp (t 3.12) after the CHF price fix. It sits under the multiple-testing bar |
| The 14-pair book's headline of +0.700R per trade | +0.642R, then +0.535R. One GBPCHF short opened 15 January 2015 was booked +11.03R when it was -7.22R, because the close on the SNB de-peg bar was still the old peg: an 18.2R swing, 8% of the headline |
| The CHF/GBP cluster is the only book that passes every criterion | Wrong at 1.5% risk. Marked to market it breaches -12.4% on 25 February 2013, with four positions open and floating -12.7R against +4.5R realised, no stops on any of them. Any account at that size would have been closed in February 2013 |
| Crypto funds 17-22% inside 45 days | Corrected to 13-15%, then to 11.3% for a single 45-day budget, with 8.9% for the recent era. The same number was corrected three times in one day, and each correction went the same way |
| The crypto book will show in about 90 days whether the recent weakness is decay or noise | About 13 months. At 8 trades per 45 days, 90 days is about 16 closed trades, and the standard error of that is roughly the size of the edge. A two-sigma read needs about 70 closed trades |

### Claims about the simulation and the method

| What was claimed | What replaced it |
|---|---|
| Pass rates from the size grid (B+C2 at 1.25% funding 56.5%, B at 1.5% funding 42.3%, the 14-pair book at 1.5% funding 49.8%) | All void. The simulation booked each trade's result on its exit day and never marked open positions. Marked daily: 15.5%, 26.9% and 3.7% |
| The static 10% limit kills almost no attempts (0.0-1.5%) | True only on realised profit and loss. Marked to market, maximum-loss deaths reach 12.7% for the CHF/GBP cluster at 1.0% risk and 13.7% for crypto at 0.5% |
| The 45-day clock is the single most expensive constraint | Withdrawn. At 1.5% risk the daily 3% limit ends 58.8% of combination attempts and the static limit ends 0.0%. The clock costs about two thirds of eventual passes; the daily limit is what kills accounts |
| A 4.2 significance bar | Hand-typed. It was a 1.9% test at 570 trials and a 14.1% test at 5,700. The computed bar is 3.93 at 570 trials and 4.45 at 5,700; adjusting for independent trials, 2.91 and 2.50 |
| The crypto book is an edge | It is 58% entry and 42% drift. Entry is worth +0.253R over a +0.181R random-entry baseline with the same exits, clearing all four cells but ETH only at 1.6-1.8 sd |
| Return per unit drawdown of 6.62, 6.49 and 5.9 for the FX book | Measured from closed-trade equity by exit date. Marked to market the same book is 3.20, because maximum drawdown is -5.2% not -2.5%. Sized to a 10% drawdown it makes about 2.3% a year, not 4.9%, so 8% takes about 3.5 years, not 1.6 |
| The reversion books fail the null on median R, so the null gate condemns them | Withdrawn within two minutes. A stopless exit manufactures small wins on a driftless walk, so the null's median is positive by construction (+1.09R at both 20 and 300 paths). Median R measures exit asymmetry, not edge. With the null rebuilt on the book's own exits, the CHF/GBP cluster clears both valid statistics on the mean (97th and 100th percentile) |
| The EURGBP book's response to a volatility exit is jagged | It is monotone up to 2 times (+6.1%, +28.8%, +39.0%) and the 3-times cell is a no-op because the trigger never fires. The CHF/GBP cluster is the jagged one (-18.3%, -10.2%, +10.8%, +2.9%) |
| The missing stop is the flaw in the reversion book and the next thing to fix | Withdrawn after the test. A stop truncates the edge: B goes from +0.574R to +0.107R at a 1.0R stop, and no stop size improves the combination's funded rate beyond noise |
| The 5% daily limit cell at B+C2 0.50% funds 94.7% of attempts in a median 223 days | That cell assumed the 1% per-idea rule is not enforced. With it enforced the CHF/GBP cluster is excluded and crypto alone gives 77.9% at a median 301 days: ten months, not seven |
| Daily-death rates of about 4.1% in the best cell | The simulation marks the close; the firm counts a brief intraday floating touch. Every daily-death figure in this record is optimistic in the same direction, and the honest rate is worse |
| The edge description of "EURGBP plus four franc crosses, 60-day z, 1.75/0.25/120" is the +70bp book | Two different books were mixed. The +70bp, 330-trade book is the 14-pair ex-JPY walk-forward, mostly the 500-day lookback. The 60-day version has the weaker record |
| A compression result of +9.83bp, t 19.45 | +0.74bp. The first pass skipped days where both extremes broke, which is unknowable at entry. Same shape as the gold t 10.41 |
| Weekday seasonality of t 4.15-8.82 across Monday to Friday | Artefact of the 21:00 and 23:00 UTC columns in the data feed. Void. The clean version has a short-Friday effect at t 3.77 against a bar of 3.91, which is not a candidate |
| CPI is a second event edge, and the pooled FOMC plus CPI table is the headline | CPI failed once the null was matched for weekday (81 of 85 FOMC dates are Wednesdays and Wednesday carries its own drift). The pooled table is void. FOMC alone holds, p 0.0033 (1/301, zero exceedances in 300 permutations) |
| An NFP effect at a fixed 13:30 UTC bucket | A daylight-saving error: NFP is 08:30 New York, which is 12:30 UTC in summer. Re-aligned over 118 releases, every bucket from two hours before to two hours after is under t 1.5 |
| One script reported a PASS | It printed the result from a fixture it never called. Now calls it, and the failure mode was verified by making the fixture fail |
| The walk-forwards were clean | Two were unpurged. With a purge and embargo, one went from t 4.07 to 3.55 and a rotation selection layer was shown to be a random draw: 29.3% of 300 random books beat it |
| A true change log of about 1,500 variants exists | It does not, and one was not invented. The count and every rule change are now recorded at the time, in the results file, from that point onward |
| Required Sharpe for the 45-day goal is 45% divided by volatility: 7.5 at 6%, 3.0 at 15%, 1.5 at 30% | Wrong numerator and wrong arithmetic. The phase targets compound to 13.4%, and 0.134 / (vol x sqrt(45/365)) gives 6.36 at 6%, 2.54 at 15% and 1.27 at 30%. The conclusion, that the goal is a volatility problem before it is a strategy problem, is unchanged |
| The seven majors earn 0.35% a year at t 0.30 | Two constructions were mixed. 0.35% is the five dollar legs inside the eight-pair set; the seven-currency G10 cross-section, which is the tradeable one, is 2.94% a year at t 1.66 |
| Books A and B wrote GBPUSD and EURUSD rows on the first session | Wrong. A is EURGBP alone and B is the four-pair CHF/GBP cluster, and neither has traded. The two rows belong to the range-break recorder, which is a separate book |

### Predictions of mine that were wrong

| Prediction | Outcome |
|---|---|
| Entering at a level in anticipation of a breakout will show adverse selection, with worse fills and a lower hit rate | Wrong. Anticipation enters 0.65 ATR better and keeps it, +0.11 to +0.19R per signal across 24 combinations, positive in all 22 instrument-years, and a higher win rate (41-43% against 35-37%). The two arms still end within 0.05R per book, because the better price buys more mediocre trades |
| The volume of operational advice in an edge-finding thread would concentrate in selection and sizing | Not confirmed. The split was flat, 4 rules, 4 filters, 4 sizing changes, 2 frequency changes, and the sample is too small to carry the claim either way |
| GBPJPY's daily range is about 1.4 times cable's, so its cost is a smaller share of its range | 1.14 times, and its spread is wider in basis points. On the Asian session range the cost is 6.7% of the range against 8.4% on cable, but gross shrinks with it: gross over cost 0.93 against 0.94 |
| The book survived the SNB de-peg by luck, having no position | It was short GBPCHF, which is long CHF, and profited from the 17% move. The mean-reversion logic read three years of a pinned floor as an extreme, which is why it was positioned correctly. The risk is two-sided, decided by which way the z leaned, and worth about 1,600bp |

---
## 6. What is still running, and what would change the answer

Six recorders write forward rows: three FX paper books (A, B and C), the range-break recorder, the crypto trend recorder and the FOMC recorder. A seventh record, the appearance log, logs every appearance of a book's setup condition rather than trading a book of its own. As of 7 December the only forward rows in existence are the two from the range-break recorder: A, B and C have none, the crypto recorder has none, the FOMC recorder's first event is 9 December, and the appearance log has nothing to log for A, B or C because none of their setup conditions has appeared. None of them is a strategy recommendation; they exist because a forward record is the only test that cannot be fitted to its own data.

**The three FX paper books.** Frozen rules, no backfill. Book A is EURGBP alone, the defensible single unit. Book B is the four-pair CHF/GBP cluster. Book C is the fitted 14-pair version, the deliberately overfitted one, run on paper next to the two defensible books so that if it underperforms A or B the fitting was the edge. None of the three has traded yet, so none of them has a row.

**The range-break recorder.** A separate book, not one of A, B or C. It logs the Asian range break on cable and euro, the rule whose backtest was withdrawn earlier in section 3, so that a forward record can show whether the market behaves like the rebuild or like the original. Its first session, 7 December at the London settle, wrote the only two rows in the project so far: GBPUSD long at 1.29955 with the stop at 1.29772, closed on the clock at 1.29933 for -0.241R; EURUSD long at 1.08378 with the stop at 1.08190, closed at 1.08672 for +1.496R. Day total +1.255R over two sessions. One session means nothing and it was not reported as anything.

| Recorder | What it logs | Rows yet |
|---|---|---|
| Book A | EURGBP alone, the defensible single unit | none |
| Book B | the four-pair CHF/GBP cluster | none |
| Book C | the fitted 14-pair version, the deliberately overfitted one, on paper next to the two defensible books | none |
| Range-break recorder | the Asian range break on GBPUSD and EURUSD, a separate book from A, B and C | two, 7 December |

**The crypto trend recorder.** BTC and ETH, two frozen rules, 1.5% risk, 0.04% commission per side, the 1:2 leverage cap checked and not binding. Anchored 7 December with no backfill. At 8 trades per 45 days, a two-sigma read on whether the recent weakness is decay or noise needs about 70 closed trades, which is roughly 13 months. Ninety days will be a plumbing check, not a verdict.

**The FOMC forward recorder.** The first event is the FOMC announcement on Wednesday 9 December 2026. The event time is 14:00 America/New_York (EST, UTC-5), which is 19:00 UTC and 21:00 on the platform's UTC+2 clock. The entry is 48 hours before the announcement: Monday 7 December 2026 at 14:00 New York, 19:00 UTC. The exit is at the announcement: Wednesday 9 December 2026 at 14:00 New York, 19:00 UTC. The hold is the 48 hours ending at the announcement. An earlier version of this section gave the 7 December entry date next to the 9 December event date without saying which was which, which read as a contradiction. The specification is frozen, with a pre-stated stopping rule: a sequential probability test with a null of 0bp per event against an alternative of +37bp, sd 105bp, boundaries +2.773 and -1.558. About 38 events, or 4.7 years, to confirm; about 21 events, or 2.6 years, to declare failure. It can distinguish an edge that is gone from one that is still there in about 50 events, but a fall from 37bp to 20bp would need about 235 events, roughly 29 years. That is the honest resolution limit and it is worth stating before the first event rather than after.

**The appearance log.** Every appearance of each book's setup condition, taken or skipped, resolved to its exit under the book's own rules and written in R. That makes the value of selection measurable rather than assumed: the difference between what the rule produced and what a person taking only some of its signals produced. Fifty appearances gives a forward answer on that question.

### What is genuinely open

**The clock or the 1% line.** Neither is the firm's rule. The 45-day target is yours, and the 1% per trade or trade idea line sits in the Responsible Trading Policy rather than the hard-breach list, so its enforcement is unclear. Dropping the clock takes the best book from 11.3% funded on the 45-day budget to 33.7% on 180 days, and the honest answer becomes a 12-to-18-month plan. Dropping the 1% line lets the CHF/GBP cluster be sized at the 0.48% to 1.0% per R where it actually funds, but it puts the account over a written policy. Which of the two you care about changes the answer more than any further search would, and it has not been answered.

**Aggregate risk across a shared currency.** Every ceiling in this document is per R of a single position, and none of them accounts for positions that share a currency. A book holding four pairs that share a currency at 0.5% each carries 2% on one event, which is twice the 1% per-idea line if the firm reads those four as one idea. Book B holds opposing exposure across pairs sharing a currency on 40% of days (2,148 of 5,367) and the crypto book runs same-instrument long and short on 44 days; both were found as compliance items in Round 50c and neither was modelled. Aggregate exposure by currency against the 1% per-idea rule was never computed for any book, so no funded figure here has been tested against it.

**A written answer from the firm** on three clauses, before any purchase: whether the 1%-per-idea line binds a book that holds four to fourteen positions, whether varying position count is a problem under the position-count clause, and whether a VPS is allowed given that the same page permits full automation. Those three decide whether a systematic multi-position book is even permitted.

**Your own trade list.** You said you do not have opening-range trades, so there is nothing to test on your discretionary selection. Twenty appearances would be enough to tell whether your selection beats the rule. Until then that question stays dormant, and it is the only asset in this project that cannot be obtained from a data feed.

**A second broker's index data**, for the NAS100 question that was parked: the CFD version showed no decay while the futures version halved after 2021, and one broker's synthetic pricing is what the whole answer rests on.

### What would not change the answer

More search. About 5,700 configurations have been tested, and the multiple-testing bar rises with every one of them. The last four rounds that added cells raised the bar faster than they produced results. The remaining uncertainty in this record is not "is there another rule we have not tried"; it is whether the two things that survived hold up out of sample, and that is a matter of time, not effort.

---

## 7. Method

Enough to reproduce the reasoning, not the code.

**Fix the objective before testing anything.** Return per unit of drawdown and probability of hitting a target before a limit are different objectives and they pick different strategies. Every round here was scored on the challenge's own arithmetic: 8% then 5%, static 10% including floating, a daily limit measured from the higher of the day's opening balance or equity, and the number of attempts that end in a pass, a daily-limit breach or a static-limit breach.

**Count every trial.** Every configuration tested goes into a ledger, and the ledger sets the significance bar. At 570 trials the 5% family-wise threshold is |t| 3.93; at 5,700 it is 4.45. Adjusting for the effective number of independent trials, which is 14 for the reversion book and 4 for crypto because the instruments move together, gives 2.91 and 2.50. A hand-typed bar is not a bar.

How the reduction from thousands to 14 and 4 is derived, and where it stops being defensible. Three counts are involved and they are different numbers. Total configurations attempted is about 5,700 project-wide, of which about 840 are for the books that reached the bar and 570 for the ones scored against it. The number of genuinely independent hypotheses is far smaller, because cells inside a family share data, instruments and often parameters: the nineteen-cross sweep measured the effective independent count of that universe at 8.4, since the euro appears in six pairs, the franc in five and the yen in five, and the nine coins were described at the time as two or three independent bets. The reduction to 14 and 4 comes from that instrument-correlation argument, not from a count of independent tests. Written out plainly: 14 and 4 are defensible as instrument-level counts and are not defensible as a full accounting of every parameter, filter and universe choice made on the way to them. A ledger that would support the second reading does not exist for the rounds before 7 December, which is the retraction in section 5. Where the two readings disagree the higher bar applies: 3.93 at 570 trials rather than 2.91 at 14.

**Two nulls, both mandatory.** A synthetic zero-drift walk at matched daily volatility and matched intraday step count, and the real bars with their shapes kept, chained so each open equals the last close, and order shuffled. A rule passes only if it beats the 95th percentile of both. The self-test is that a known artefact must fail and a rule with real serial dependence must pass. The null rules out construction, not regime: a driftless walk is the wrong comparison for a trend rule on a rising asset, and part of what a trend rule earns on a rising series is the sample's drift.

**Match the statistic to the payoff shape.** This was learned the hard way and it is the single most useful thing in the method.

- For a rule with a stop, R is capped at about -1 and the null's median trade is about -1R, so median R is a low bar and the mean is the strict one. Gate on both.
- For a stopless rule, the exit manufactures a stream of small wins on a driftless walk, so the null's median trade is strongly positive by construction (+1.09R here) and median R compares exit asymmetry rather than edge. Gate on the mean or a trimmed mean, and say which.
- For anything with a fat tail, strip the five best trades first. If the edge does not survive the strip it was a tail: metals kept 13% of its edge, indices and energy went negative, and the two real survivors kept 80-93%.

**Walk forward with a purge gap.** Parameters are chosen only on trades closed at least seven days before the block they trade, so no trade's outcome leaks into the choice that then takes it. Without that, one book's expectancy fell from +70bp to +59.6bp and its t from 4.07 to 3.41, which moved it from above the bar to below it.

**Mark to market.** Open positions are marked at every daily close, the daily limit is applied to the change in marked equity against the higher of the day's opening balance and opening equity, and the static limit is applied per phase on marked equity. This single correction removed 74-95% of the funded attempts in every book and is the reason the daily limit, not the clock, turned out to be the binding constraint.

**Resample the trades.** Ten thousand paths drawn with replacement from the realised trade list, reporting median and 95th percentile maximum drawdown, risk of ruin and the probability of a losing year. Independence is too kind to a book whose losses cluster, so a five-trade block bootstrap is run alongside; it lifts median drawdown 18% for one book and 30% for another. What neither test can do: they resample trades that happened and cannot price a tail that did not, so a 0.0% ruin figure is a property of the sample and not a guarantee, and a five-trade block is short for a book that holds for weeks. The test that would settle it is portfolio-level resampling of synchronized daily returns with simultaneous open positions preserved, and it has not been run.

**Charge real costs, then double and triple them.** Cost is the reason most of these rules fail, not the reason they succeed: on a three-minute bar one ATR is 0.063% of price, so a 4-6bp round trip is 1.4-1.7R per trade, and the best raw signal in that grid was also the worst net one.

**The assumptions, stated once.** They are scattered through the rounds above, and this is the one place they are collected.

| Item | What the record uses |
|---|---|
| R denominator, stop-based rules | The distance from entry to the initial stop. Range break: the opposite side of the 00:00-07:00 UTC range. Trend and breakout rules: the initial stop, set in ATR. Crypto: the initial stop, with a 3 ATR chandelier exit and a 250-day maximum hold. Gold prior-day rule: yesterday's high to yesterday's low. Opening range and double-bottom tests: the stated stop, so risk is often 0.2-0.3% of price. |
| R denominator, stopless reversion books | 100bp of price per 1R, with no stop; the only exits are a z-score cross and a 120-day maximum hold. R here is a fixed assumed unit, not a risk the strategy enforces. |
| R denominator, three-minute moving-average book | The strategy's stop, not one ATR. One ATR on a three-minute bar is 0.063% of price and a 4-6bp round trip is 1.4-1.7R, which implies a stop of about 2.4-4.3bp, roughly half an ATR. The earlier text gave the 1.4-1.7R figure without stating that relationship, which is why it read as inconsistent. |
| Costs, FX daily families | 2.5bp round trip on the eight-pair work, from bid-ask in the rebuilt one-minute data, plus $5 per lot commission, or $10 with the Swing add-on. The 28-pair panel used real bid-ask plus $10 per lot. |
| Costs, intraday and index work | 4-6bp round trip, with the break-even cost computed per rule: 4.9bp on the NAS100 opening range, 0.293R on the three-minute book. |
| Costs, crypto | 10-20bp round trip, assumed rather than measured and stated as an assumption at the time. The paper recorder charges 0.04% per side. |
| Measured against a real feed | FX bid-ask, from one-minute data rebuilt for 2015-2024; the commission schedule, from the firm's published rates; the cost of the opening range and three-minute books, from the spread series. |
| Estimated, not measured | Crypto spreads and slippage; swaps and rollover, because the feed has no forward or swap data and carry accrual is modelled from policy rates; the platform's own spreads, minimum lots and swap rates, which are not published anywhere; slippage beyond gaps. |
| Time zones | Signals and entries in UTC unless a session is named. Sessions named in London and New York local time. Events in New York time. The platform's daily reset is 00:00 platform time, UTC+2 in winter, which is 17:00 New York, and that is why the overnight family is dead on this account. Session labels are local clock times, so they move with the daylight-saving offset; no separate rule is applied on top. |
| Stop fills | Filled at the stop price in the earlier tests. Where a bar gapped through the level, the rebuilt versions fill at the next available price, which is what turned the gold prior-day result from +16.45bp into -1.36bp at the open. Round 42 filled at the stop with no gap model and 10 of 146 stop-outs ran past it, worst 4.0R past, so that table is optimistic. Crypto marks drawdowns at daily closes, so its bust figures are floors. |
| Version pinning | Every result here names its rule, universe and sample in the text, but the earlier rounds kept only aggregate statistics and no dated trade lists, so a code version and data range cannot be attached to them retrospectively. That pinning exists from 7 December onward. |

**Reimplement before believing.** A backtest that has not been rebuilt from its own written specification on a different data source is not evidence. The one candidate that looked strongest in this entire project died exactly there, and the tell was visible in a payoff table that had already been produced: a rule whose stop implies a 1R loss cannot lose 0.644R.

---

## 8. What this record does not claim

It does not claim that no strategy can pass this challenge. It claims that nothing tested here does, at a size the account survives, inside 45 days.

It does not claim the CHF/GBP cluster is a real edge. It passes every validity test we applied within the sample, and it has not passed independent selection validation, because its four pairs were selected from nineteen after looking at all nineteen. That is why it is on paper and not on money.

It does not claim the crypto book is worth running. Its per-trade value is a quarter of what it was before 2022, it needs about 18 months at a size the 10% limit permits, and its entry component is worth +0.253R over random, which is real but modest.

It does not claim any book is safe. Every ruin figure here comes from resampling trades that happened, and a 0.0% ruin rate is a property of the sample rather than a guarantee; the portfolio-level test that would price the tail has not been run. For the two stopless books the maximum loss is unbounded by the strategy's rules, and every per-R ceiling in this record is the size at which a past worst trade would have fit the 1% line, not a size that complies with it.

It does not claim carry is tradeable on this account. The tradeable subset earns 2.94% a year at t 1.66 with a 45% drawdown, and the challenge's own limits cap it below the size where it matters.

And it does not claim the 45-day goal is impossible in principle. It claims that the goal, not the strategy, is what has been failing: the firm imposes no clock, and every honest configuration that survives is a year-scale plan rather than a six-week one.
