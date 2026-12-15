# NAS100 overnight drift: long Monday night and Tuesday night

A self-contained research note. Everything below was computed from one 8-year one-minute price file plus public futures data. Nothing in it depends on any prior conversation, and every number is reproducible from the checks in section 10.

**Summary.** Hold NAS100 long from the New York cash close to the next cash open, on Monday and Tuesday nights only. On 2018-2026 one-minute cash CFD data the two traded nights averaged 12.84bp gross against 1.76bp for the other three nights (t = 2.72, p = 0.007). After a realistic 0.5bp spread and a 2.3bp swap the strategy nets a Sharpe of 1.13 and about 10.2 percent a year at 9 percent volatility. At a position size that survives a gap the sample does not contain, a Funding Pips 2-step $5k challenge passes within two years roughly 31 to 62 percent of the time depending on size, against a 2 to 11 percent baseline for a strategy with no edge.

The effect is real enough to be worth trading and much weaker than its raw numbers suggest. Section 2 explains why, and section 9 lists what would kill it.

---

## 1. The strategy

### In plain language

US equity indices have tended to drift up overnight and give part of it back during the cash session. That drift is not evenly spread across the week. On this data it is concentrated in the two nights that run from Monday's close to Tuesday's open, and from Tuesday's close to Wednesday's open. The other three nights are flat or negative. The trade is therefore: buy the index five minutes before the New York cash close on Monday, sell at Tuesday's cash open, repeat on Tuesday into Wednesday, do nothing for the rest of the week.

### Exact rules

| Item | Rule |
|---|---|
| Instrument | NAS100 / NDX100 / US Tech 100 cash CFD, or NQ futures (same effect) |
| Direction | Long only |
| Entry | Market buy at 15:59 New York on Monday and on Tuesday |
| Exit | Market sell at 09:30 New York the following morning |
| Nights held | Monday night and Tuesday night only |
| Position size | Fixed fraction of equity from the volatility table in section 7, recomputed monthly from trailing realised volatility |
| Stop | None in the base case. Section 7 prices a wide stop and explains the trade-off. |
| Time in market | 40 percent of calendar nights, about 104 trades a year |

Times in the three zones that matter:

| | New York | Cairo | UTC (winter / summer) |
|---|---|---|---|
| Entry | Mon, Tue 15:59 | 22:59 | 20:59 / 19:59 |
| Exit | Tue, Wed 09:30 | 16:30 | 14:30 / 13:30 |

Cairo is 7 hours ahead of New York for most of the year. For roughly seven weeks each spring, between the US daylight-saving switch in March and the Egyptian switch in late April, and for a few days around the end of October, the gap is 6 hours, so the Cairo times become 21:59 and 15:30. Set alarms on New York time and this never matters.

### What it deliberately does not do

It does not trade Wednesday, Thursday or Friday nights. It does not hold over the weekend. It does not short. It does not adapt to conditions, use a trend filter, or take discretionary overrides. Each of those was tested; section 5 has the numbers.

---

## 2. Why it might work, and the evidence

### The mechanism

Three things plausibly push the overnight session up and the intraday session down, and all three are strongest early in the week.

1. **Overnight risk premium.** Someone has to hold index exposure while the cash market is shut. Overnight index returns have historically exceeded intraday returns because the holder of that risk is paid for it. This is a long-documented pattern in the academic and practitioner literature, not an artefact of one dataset.
2. **Early-week information flow.** The weekend accumulates news, and the first two sessions of the week carry most of the week's macro releases and most corporate guidance. Overnight repricing absorbs that flow. By Thursday the week's information is largely priced and the overnight drift fades.
3. **Monday's close is a liquidity low.** Systematic sellers work during the cash session and are less active into Monday's close, and the closing auction is thinner early in the week. A thinner close means a lower entry for the same end-of-night value.

None of this is proven here. These are reasons a real effect would be expected, and they explain why it should concentrate in the first two nights rather than spread evenly.

### The weekday table

Gross close-to-open return by night, on the 8-year cash CFD file, before any cost. A night is labelled by its **entry** day: "Monday night" means bought at Monday 15:59 and sold at Tuesday 09:30.

| Night | Entry to exit | Nights | Mean gross | Per-night Sharpe |
|---|---|---|---|---|
| Monday | Mon 15:59 to Tue 09:30 | 461 | +13.24bp | 2.28 |
| Tuesday | Tue 15:59 to Wed 09:30 | 464 | +12.44bp | 2.29 |
| Wednesday | Wed 15:59 to Thu 09:30 | 461 | +1.12bp | 0.16 |
| Thursday | Thu 15:59 to Fri 09:30 | 464 | -2.25bp | -0.37 |
| Friday | Fri 15:59 to Mon 09:30 | 455 | +6.48bp | 0.97 |
| All nights | | 2,305 | +6.20bp | |

The per-night Sharpe column annualises that night's returns as if it were traded 252 times a year. It measures the strength of the signal per night. It is **not** the strategy's Sharpe, which is lower because the strategy is only in the market two nights in five; the portfolio figure is given below.

Read three things off this table. The two traded nights are the two best by a wide margin, and they are nearly identical to each other, which is what a real effect looks like rather than one lucky night. The Thursday night is negative and excluded on its own merits. The Friday night is positive gross at 6.48bp but is excluded because it pays a triple swap: at 2.3bp a night that is 6.9bp, more than the entire edge.

### The portfolio Sharpe, stated properly

With non-traded nights counted as zero returns, which is how the account actually behaves:

| Measure | Value |
|---|---|
| Gross Sharpe, full sample | 1.44 |
| Gross Sharpe, discovery (2018-2021) | 1.46 |
| Gross Sharpe, holdout (2022-2026) | 1.43 |
| Gross mean per traded night | 12.84bp |
| Gross mean per non-traded night | 1.76bp |
| Share of traded nights positive | 56.4% |

### Discovery and holdout

Split at 31 December 2021, fixed before the final measurement and never moved.

| Sample | Dates | Nights | Gross mean per traded night | Gross Sharpe |
|---|---|---|---|---|
| Discovery | 2018-01-03 to 2021-12-31 | 415 | 14.56bp | 1.46 |
| Holdout | 2022-01-03 to 2026-12-04 | 510 | 11.44bp | 1.43 |

On this file the holdout nearly matches the discovery. Two cautions. First, most published strategies degrade out of sample, and a holdout that beats discovery is often a regime artefact rather than robustness; here the two are within 0.03 Sharpe on 925 nights, which is reassuring for this file and suspicious for the same reason. Second, the futures data below behave the way a decaying effect behaves, and that is the more independent evidence.

### Permutation test

Shifting the Monday/Tuesday mask by a random offset of 1 to T sessions and recomputing the Sharpe 2,000 times gives p = 0.0020 for the actual placement. The specific weekday choice is not something 1 draw in 20 would reproduce. This test only asks whether the weekday placement matters. It says nothing about multiple testing, which is the next item.

### Futures cross-check: a different market and a longer window

The same overnight calculation on continuous NQ and ES futures one-minute data. Futures are a different instrument with no CFD spread and no swap, and the window starts two years earlier than the CFD file. Costs are charged at 1bp round trip, generous for a futures contract whose tick is 0.25 index points.

| Market | Window | Traded nights | Mean gross | Other nights | Portfolio gross Sharpe | Net Sharpe at 1bp | Discovery / holdout net |
|---|---|---|---|---|---|---|---|
| NQ futures | 2016-06 to 2026-10 | 1,012 | +10.27bp | +2.38bp | 1.28 | 1.16 | 1.52 / 0.75 |
| ES futures | 2016-06 to 2026-10 | 1,017 | +7.32bp | +1.62bp | 1.08 | 0.94 | 1.12 / 0.69 |
| This cash CFD | 2018-01 to 2026-12 | 925 | +12.84bp | +1.76bp | 1.44 | 1.13 at 2.8bp | 1.18 / 1.08 |

Difference-in-means tests, Monday/Tuesday nights against the other three: NQ +7.89bp, t = 2.35, p = 0.019. ES +5.69bp, t = 2.01, p = 0.044. Cash CFD +11.08bp, t = 2.72, p = 0.007.

The effect is present and independently significant on both futures markets, which is the strongest external support in this note. But the futures holdout is materially weaker than the futures discovery: NQ goes from 1.52 to 0.75 net, ES from 1.12 to 0.69. **The futures data say the effect has roughly halved since 2021.** The CFD's flat 1.18 to 1.08 split does not show that decay, which is a reason to distrust the CFD's stability rather than to celebrate it. A reasonable forward expectation is nearer the futures holdout, in the 0.75 to 1.1 net Sharpe range, than the CFD's full-sample 1.13.

### The multiple-testing caveat

294 strategies across 21 families were tested on this same file (section 5). The best holdout Sharpe of the whole search was 1.36, which is this rule. To calibrate what 1.36 means, the same search was rerun 500 times with the trade mask circularly shifted at random. The maximum holdout Sharpe across 294 strategies in those runs has a median of 1.38, a 95th percentile of 1.92 and a 99th percentile of 2.99. The actual best result, 1.36, sits at the 47th percentile of that null distribution.

**Taken on its own, the fact that this rule won a 294-strategy search proves nothing.** The case for it rests on three other things: it was identified before the wide search rather than by it; its permutation p-value on the weekday placement is 0.0020; and it replicates on NQ and ES futures with independent significance. A reader who weighs only the search result should treat the strategy as unproven.

---

## 3. Results

### Cost basis

Two costs are charged on every traded night.

- **Spread: 0.5bp round trip**, about 1.35 index points at an index level of 26,949. Both the entry (one minute before the cash close) and the exit (the cash open) are liquid US-session moments, so this is the right window for the spread rather than the much wider Asian-session spread.
- **Swap: once per night held**, at the broker's NAS100 long rate. Published rates for this instrument in late 2026 run from 3.4 to 8.3 index points a night across 141 MetaTrader brokers, which is 1.1bp to 3.0bp at 26,949. A zero-markup broker quoted 6.228 points, 2.3bp. **2.3bp is the central case; the table below shows the range.** The strategy never holds a Friday night, so the triple swap never applies.

### Net Sharpe by swap assumption (0.5bp spread included)

| Swap per night | Total cost | Net Sharpe | Discovery | Holdout | Annual return at 9% vol |
|---|---|---|---|---|---|
| 0bp | 0.5bp | 1.38 | 1.41 | 1.37 | 12.5% |
| 1bp | 1.5bp | 1.27 | 1.31 | 1.25 | 11.5% |
| 2bp | 2.5bp | 1.16 | 1.21 | 1.12 | 10.5% |
| 2.3bp (central) | 2.8bp | 1.13 | 1.18 | 1.08 | 10.2% |
| 3bp | 3.5bp | 1.05 | 1.11 | 1.00 | 9.4% |
| 4bp | 4.5bp | 0.94 | 1.01 | 0.87 | 8.4% |

The cost assumption is the largest single uncertainty in the net numbers. Between a zero swap and a 4bp swap the net Sharpe moves by 0.44, and everything downstream, including the pass rates, moves with it. At the central 2.8bp: 10.2 percent a year at 9.0 percent volatility, 10.04bp net per traded night.

### Per-year returns

At the central 2.8bp cost, position size set to a 6 percent and a 7.5 percent volatility target.

| Year | 6% vol | 7.5% vol |
|---|---|---|
| 2018 | +0.5% | +0.5% |
| 2019 | +2.6% | +3.2% |
| 2020 | +25.0% | +31.9% |
| 2021 | +6.5% | +8.1% |
| 2022 | +17.1% | +21.8% |
| 2023 | +2.9% | +3.6% |
| 2024 | +2.9% | +3.6% |
| 2025 | +3.3% | +4.1% |
| 2026 (to 4 Dec) | +4.0% | +4.9% |

No negative year at these sizes under this cost assumption. 2018 is close to flat, and an earlier version of this table showed 2018 at -8.5 percent when the spread was priced off the source file's own spread column; section 6 explains.

### Drawdown and distribution at the central cost

| Vol target | Max drawdown | Worst rolling 12 months | Share of 12m windows positive | Worst single night |
|---|---|---|---|---|
| 4% | -4.6% | -0.8% | 98% | -2.13% |
| 6% | -6.8% | -1.0% | 98% | -3.21% |
| 7.5% | -8.5% | -1.3% | 98% | -4.02% |

Other distribution facts at 1x, unscaled: worst night -4.80 percent of index on 2018-02-06; worst intra-night excursion against the entry -7.2 percent; longest run of consecutive losing nights 7; worst calendar month -4.44 percent (June 2022), about -3.0 percent of the account at a 6 percent vol target; best month +10.91 percent; 63 percent of months positive.

### Pass rates, against the zero-edge baseline

Simulation of the Funding Pips 2-step $5k challenge, 3,000 to 4,000 paths per cell, bootstrapped from the empirical nightly returns, with a two-year horizon of 208 trading nights (two trades a week). The baseline is the same simulation with the same volatility and the mean return set to zero.

| Vol target | $5k lots | $10k lots | Pass in 2y, full sample | Zero-edge baseline | Pass in 2y, holdout nights only | Median nights to pass |
|---|---|---|---|---|---|---|
| 4.0% | 0.08 | 0.16 | 31% | 2% | 21% | 157 |
| 5.0% | 0.10 | 0.21 | 50% | 6% | 36% | 141 |
| 6.0% | 0.12 | 0.25 | 62% | 11% | 51% | 128 |
| 7.5% | 0.15 | 0.31 | 73% | 18% | 66% | 113 |

The holdout column is the more honest forward estimate, because the futures data say the effect has decayed since 2021. The edge multiplies the odds of passing by roughly 4 to 16 times depending on size, which is the real measure of whether the strategy is worth trading. It does not make passing likely at a size that can survive a gap.

Probability of failing on the 10 percent total-loss floor within two years, at the central cost: 0 percent at 4 percent vol, 1 percent at 5, 2 percent at 6, 6 percent at 7.5. The rest of the non-passing paths are unfinished rather than failed, which matters because the 2-step has no time limit.

### The challenge rules the pass rates were computed under

Funding Pips 2-step, $5k Standard account, from the firm's published trading objectives:

- **Step 1:** profit target 8 percent of the starting balance, $400 on $5,000.
- **Step 2:** a further 5 percent, $270 on the $5,400 balance after step 1.
- **Maximum loss:** static 10 percent of the initial balance, $500, so the account fails at $4,500. Static means it does not trail the equity high.
- **Daily loss:** 5 percent of the higher of the day's opening balance or equity, measured at the platform-day boundary. That boundary is 00:00 server time, which is 21:00 UTC while the server runs on summer time.
- **Minimum trading days:** 3.
- **Time limit:** none on the 2-step.
- **Fee:** $39 for the $5k Standard account. Swing add-on +$3.90, Swap-Free add-on +$3.90 (section 8 explains why Swap-Free buys nothing here).

Modelling assumptions in the simulation, stated so they can be attacked:

1. Each traded night is one platform day's profit and loss. This is right for this strategy because the entry is at 15:59 New York and the 21:00 UTC boundary falls inside the hold, so the whole night lands in a single platform day.
2. A night whose loss exceeds 5 percent of equity counts as a daily-limit failure. The platform measures equity continuously, so a night that dips past 5 percent intra-night and recovers still fails; the simulation is therefore slightly generous. On the minute data, 1.6 percent of nights dipped more than 3 percent below the entry at 1x, which is 2.0 percent of equity at a 6 percent vol target, so the gap between simulation and reality is small but not zero.
3. The step-2 floor is set 10 percent below the step-2 starting balance. The firm's text is unambiguous about the static 10 percent for the account; this is the conservative reading for step 2.
4. Returns are bootstrapped independently, which destroys the mild autocorrelation in the real sequence and slightly understates both good and bad runs.

---

## 4. The data

| Item | Detail |
|---|---|
| File | A single-instrument MT5 export, USTECHCASH (US Tech 100 cash CFD), one-minute bars |
| Rows | 2,777,751 |
| Range | 2018-01-02 10:00 UTC to 2026-12-04 23:14 UTC |
| Columns | time, open, high, low, close, tick_volume, spread, real_volume |
| Sessions | 2,305 cash sessions, defined as bars timestamped 09:30:00 to 15:59:59 New York, Monday to Friday |
| Session open / close | First bar at or after 09:30 New York, last bar before 16:00 New York |
| Traded nights | 925: the previous session was a Monday or a Tuesday, and the exit session is within 4 calendar days |

### Exclusions, and why they matter

**Holiday and thin sessions are kept.** The CFD quotes on some US market holidays with a few hundred bars and reduced liquidity. These are included in the headline panel because they are real sessions a real account could have traded, and dropping them flatters the result. A variant that keeps only sessions with at least 350 bars in the cash window (56 sessions dropped) raises the net Sharpe at the central cost from 1.13 to about 1.24. That variant is **not** preferred, because it drops real crash days, including 2018-02-05 and 2018-02-06 where the worst night in the sample occurs. A bar-count filter on this kind of panel silently removes exactly the days that matter for risk. Do not use one.

**March 2020 is corrupted.** Around 2020-03-12 to 2020-03-18 the source file is misaligned: the 2020-03-16 session begins at 11:58 New York rather than 09:30, the 2020-03-13 session runs to 18:14, and one close in that window is more than 10 percent away from the actual index level. Any close-to-open return computed across those days is unreliable. The headline results include them as they stand, which is the conservative choice for the mean, but the tail of the distribution cannot be estimated from them. This is the largest data weakness in the study and section 9 treats it as such.

**What was not used.** No volume weighting, no tick data, no intraday path beyond each minute bar's high and low, no survivorship adjustment (one instrument, so none is needed).

### How spread and swap were priced

The file's own `spread` column was **rejected as a cost measure.** It is internally inconsistent over time: 11 index points on a 7,000 index in 2018 (about 16bp) and 1 point on a 19,000 index in 2024 (about 0.05bp). That is a broker-side setting that changed, not a market spread. Using it produced a mean cost of 5.4bp a night and cut the net Sharpe by about half.

The spread was therefore priced externally at 0.5bp round trip, and the swap from published broker rates as described in section 3. This is a modelling choice, not a measurement, and it is the first assumption to attack if the results look too good.

---

## 5. What was tried and failed

This section exists so the work is not repeated. Everything below was tested on the same file with the same cost basis and the same discovery/holdout split.

### The opening range breakout, and why it fails on a cash CFD

The most common published intraday NAS100 system: mark the first 15 or 30 minutes of the cash session as a range, buy a break of the high, sell a break of the low, stop out on the other side.

- **Plain ORB on this cash CFD, no filters:** gross Sharpe 0.00, net Sharpe 0.00, max drawdown -14 percent, challenge pass rate 20.1 percent against a 20.3 percent zero-edge baseline. No edge at all, before any cost.
- **ORB on NQ futures, cost sensitivity:** full-sample Sharpe 0.73 at 0.5 index points round trip, 0.53 at 1 point, 0.12 at 2 points.
- **ORB on ES futures:** -1.17 at 1 point round trip.

The reason is mechanical and generalises. An opening range breakout needs several trades a day, each paying the full spread, and its edge per trade is a fraction of that spread. On a cash CFD the spread is wide in index points and the breakout has no room to clear it. At futures costs the same system is marginal; at CFD costs it is dead. **Any high-frequency intraday rule on a retail index CFD should be assumed dead until proven otherwise.**

### The 294-strategy search

294 rules across 21 families, all with the same cost model, scored on net Sharpe, drawdown at a 7.5 percent vol target, and the discovery/holdout split. Families: overnight variants, IBS, RSI reversion, Connors, gap fades, Monday seasonality, momentum, moving-average crosses, channels, pivots, volatility contraction, MACD, stochastic, Williams percent R, intraday weekday effects.

4 of 294 cleared the bar of a net Sharpe above 0.77 in both halves.

| Strategy | Discovery | Holdout |
|---|---|---|
| Overnight, Monday and Tuesday nights (this strategy) | 1.30 | 1.36 |
| Monday close to Wednesday close, after a down Monday | 1.21 | 0.93 |
| Gap fade of 0.50 percent, hold 1 day | 1.17 | 0.84 |
| Overnight after an up day | 0.85 | 0.79 |

The discovery and holdout columns are the search's own convention. Its net Sharpe for this rule came out at 1.32, which is **not** comparable with section 3's 1.13: the battery charged a different spread and selected nights by exit day. Use the ranking and the split, not the level. The split also looks more favourable here than in section 2 (holdout above discovery rather than level with it) for the same reason: selecting by exit day pulls in the nights that follow a holiday Monday, which the entry-day rule correctly skips because there is no Monday close to enter at.

The second and fourth rows are variations of the same overnight effect, not independent discoveries. The gap fade is a separate idea and marginal: a holdout of 0.84 against a 0.77 bar, with no permutation p-value below 0.05.

Distribution of the search: median holdout Sharpe 0.34, 95th percentile 0.85. 88 of 294 strategies lost more than 0.4 Sharpe between discovery and holdout. 93 percent had a positive net Sharpe over the full sample, which is a warning about these particular eight years rather than about the strategies: a long-biased rule in a rising market looks profitable for free.

Best holdout Sharpe by family:

| Family | Rules | Best holdout | Median holdout |
|---|---|---|---|
| Overnight | 20 | 1.36 | 0.46 |
| IBS | 39 | 1.23 | 0.08 |
| RSI reversion | 100 | 1.12 | 0.53 |
| Intraday weekday | 5 | 1.04 | -0.26 |
| Gap | 18 | 0.94 | 0.34 |
| Monday seasonal | 9 | 0.93 | 0.40 |
| Trend plus dip | 9 | 0.84 | 0.48 |
| Momentum | 16 | 0.62 | 0.42 |
| Connors | 6 | 0.54 | 0.42 |
| MACD | 1 | 0.15 | 0.15 |

### The published strategies that were specifically tested

Taken from published sources: quantifiedstrategies.com on RSI mean reversion and on QQQ mean reversion, therobusttrader.com on internal bar strength, traderforecasts.com on NDX systems, backtest.substack.com on buying Nasdaq weakness, plus the common "Turnaround Tuesday" folklore. Net Sharpe at a 2bp swap plus spread, the same convention as the search table above, so compare rows with each other rather than with section 3.

| Strategy | Net Sharpe | Discovery | Holdout | Verdict |
|---|---|---|---|---|
| Turnaround Tuesday, Monday close to Tuesday close | 0.60 | 0.99 | 0.22 | Fails out of sample |
| Turnaround Tuesday, Monday close to Wednesday close | 1.01 | 1.30 | 0.74 | Holdout just below the bar |
| Turnaround Tuesday, Monday close to Thursday close | 0.76 | 1.30 | 0.34 | Fails out of sample |
| Connors, above MA200, 7-day low, exit 7-day high | 0.48 | 0.56 | 0.41 | Too weak to trade |
| Connors plus ATR filter, exit at MA20 | 0.03 | -0.38 | 0.40 | No edge |
| Dual momentum, 12-month and 10-month, monthly | 0.52 | 0.82 | 0.24 | Fails out of sample |
| Absolute momentum, 12-month, monthly | 0.67 | 1.07 | 0.34 | Fails out of sample |
| Plain ORB control | 0.00 | 0.05 | -0.04 | No edge before costs |
| Reference: this overnight rule | 1.06 | 0.89 | 1.28 | Survivor |
| Reference: the same rule one day late (Tuesday and Wednesday nights) | 0.49 | 0.09 | 0.82 | Wrong nights, near zero |

The last two rows are the single most useful pair in the note. Moving the same rule one day later destroys the discovery half and leaves something that looks acceptable only in the holdout. A real effect does not behave like that; a weekday-specific effect does.

### Also rejected

- **Buy and hold.** Net Sharpe 0.61 on this file because the nightly swap costs about 5 percent a year, and it breaches the challenge's daily loss rule routinely.
- **A 12-month trend filter.** Pass rate 36.6 percent at 5 percent vol against a 9.7 percent baseline, no better than chance once costs are charged.
- **Intraday-only long on Monday.** Net Sharpe 0.81, holdout 1.04 against a discovery of 0.56, drawdown -18.8 percent, and it is the mirror image of the overnight effect rather than an independent rule.
- **Wednesday through Friday nights, individually and combined.** All flat to negative, and the Friday night pays a triple swap.
- **A tight stop.** Section 7.

---

## 6. Corrections made during the work

Each of these changed a number that had already been quoted somewhere. Anyone holding an older version should replace it with the value on the right.

| What was said | Why it was wrong | Corrected value |
|---|---|---|
| The rule trades "Tuesday and Wednesday nights" | Off-by-one in the weekday label: nights were identified by their exit day instead of their entry day | It trades **Monday and Tuesday nights**, entering at Monday's and Tuesday's closes. The one-day-late version nets 0.49, not 1.13 |
| Net Sharpe 1.32 | Computed on a panel that had silently dropped the March 2020 sessions and other short sessions via a bar-count filter, with a spread charged at 2bp and nights selected by exit day | **1.13** on the full calendar at the central 2.3bp swap, **1.16** at a 2bp swap. 1.32 is reproducible only with the filter that removes crash days |
| Gross Sharpe 2.28 | Annualised as if the strategy were in the market 252 nights a year | **1.44** on a portfolio basis, with non-traded nights counted as zero. 2.28 is the per-night conditional Sharpe of the traded nights alone |
| Pass rate 92 percent | Assumed no time limit and used the filtered panel | **62 percent** at 6 percent vol and **73 percent** at 7.5 percent vol within a two-year horizon, against an 11 to 18 percent baseline. With no time limit at all it climbs back toward 95 percent, but that is not a plan |
| 2018 lost 8.5 percent at a 7.5 percent vol target | The spread was priced off the source file's own spread column, which charges about 5.4bp a night, roughly five times a realistic cash-session spread | **2018 is +0.5 percent** at both 6 and 7.5 percent vol with the spread at 0.5bp. No negative year at realistic costs |
| A 1 percent stop cuts the Sharpe to 0.38, and any stop destroys most of the edge | Computed on a return series that was misaligned with the excursion series, so the stop was being applied to the wrong nights | A 1 percent stop gives **0.71**, a 2 percent stop gives **1.08** against 1.13 with no stop. The conclusion that a tight stop is expensive holds; the conclusion that any stop is catastrophic does not (section 7) |
| The effect is strong enough to ignore multiple testing | The 294-strategy search put the best result at the 47th percentile of its own null distribution | The effect survives on the permutation test and on the futures replication, not on the search. Both caveats belong in any summary |

---

## 7. Trade mechanics

### Position sizing

Volatility targeting at a fixed level, recomputed monthly from the trailing realised volatility of the strategy's own nightly returns. The table uses an index level of 26,949 and a contract size of one index unit per lot, so one lot is $1 per index point and one lot's notional is $26,949. **Check the contract size in the broker's specification before converting to lots.** Funding Pips' index contract sizes differ from other brokers; the broker-independent figure is the notional exposure, which is the vol target multiplied by account equity.

| Vol target | Exposure | $5k lots | $10k lots | Worst night in sample | Worst night, $5k |
|---|---|---|---|---|---|
| 4.0% | 0.44x equity | 0.08 | 0.16 | -2.13% | -$107 |
| 5.0% | 0.56x | 0.10 | 0.21 | -2.70% | -$135 |
| 6.0% | 0.67x | 0.12 | 0.25 | -3.21% | -$161 |
| 7.5% | 0.83x | 0.15 | 0.31 | -4.02% | -$201 |

The choice of row is not a preference. It is a decision about which risk to accept, and the binding constraint is the challenge's 5 percent daily loss rule rather than the 10 percent total.

- At **7.5 percent vol** the worst night in eight years costs 4.02 percent of the account, leaving about 1 percent of headroom to the daily limit. A night 25 percent worse than anything in the sample fails the account outright.
- A **March 2020 style gap**, roughly -12 percent on the index, costs -10.0 percent at 7.5 percent vol, -8.0 percent at 6 percent, -6.7 percent at 5 percent and -5.3 percent at 4 percent. Even 4 percent vol is breached by a gap that size, which is the honest reason to treat the daily rule as the real constraint on size.
- At **4 percent vol** the challenge takes about 157 traded nights, roughly 78 weeks.

### Stops

Measured on the minute data across all 925 nights: the maximum adverse excursion, that is how far the trade moved against the entry before the exit, and the effect of a hard stop at that level.

| Stop | Share of nights it is hit | Net Sharpe | Worst night |
|---|---|---|---|
| None | | 1.13 | -4.83% (net of cost) |
| -1.0% | 19.5% | 0.71 | -1.03% |
| -1.5% | 7.9% | 1.00 | -1.53% |
| -2.0% | 4.1% | 1.08 | -2.03% |
| -3.0% | 1.6% | 1.05 | -3.03% |

Read this carefully, because it does not support the folklore in either direction.

- **A tight stop is expensive.** At -1 percent the stop fires on nearly a fifth of all nights, and 5.5 percent of the nights it stops out would have closed positive. It costs 0.42 of Sharpe.
- **A wide stop is nearly free.** At -2 percent it fires on 4.1 percent of nights and costs 0.05 of Sharpe, while cutting the worst night from -4.8 to -2.0 percent of index. If the goal is to keep the account away from the 5 percent daily limit on a slow adverse night, that is cheap insurance.
- **No stop caps nothing.** The base case in this note has no stop because that is the cleanest measurement of the raw effect, and every number in sections 2 and 3 is computed without one.

What a stop cannot do is protect against a gap. A stop at -2 percent does not fill at -2 percent if the market opens through it, and the gap risk that matters for a prop account is exactly the case where it does not. Only position size addresses that. A -2 percent stop at an 8 percent vol target gives a 70 percent two-year pass rate against 74 percent with no stop, with a materially smaller slow-bleed tail.

One backstop is acceptable regardless: a broker-side stop at -5 percent of equity, which at a 6 percent vol target is 7.5 percent of index, further out than any night in the sample. It exists to close the position if the platform or the connection fails, not to manage risk.

### Holidays, half days and missed entries

- **No trade** if the entry day is a US market holiday, since there is no 15:59 cash close to enter at.
- **No trade** if the exit morning is a holiday or a half day, because the 09:30 open is not a normal auction. This drops the night before Thanksgiving, Christmas Eve and the July 3 session.
- **A Monday holiday** costs that week's Monday night only; the Tuesday night still trades.
- **If the 15:59 entry is missed, skip the night.** Do not enter later. A 19:00 entry is a different trade that was never tested, and the effect lives in the specific close-to-open window. Missing one night costs about 12.8bp of expected return; forcing an entry at a different time changes the distribution in ways this study cannot price.
- **If the 09:30 exit is missed**, exit at the first available moment and log the slippage. Do not hold into the day to wait for a better price; the intraday drift is negative on average, so waiting is systematically wrong.

---

## 8. Broker and prop-firm constraints

Specific to Funding Pips, read from the firm's own pages in December 2026. Re-verify before acting, because prop-firm terms change without notice.

**Overnight holding during the evaluation.** The 2-step evaluation permits holding positions overnight and over the weekend. Nothing in the strategy conflicts with it.

**The Master (funded) account needs the Swing add-on.** Funding Pips auto-closes positions in a window that starts at 20:45 UTC and runs to 21:00 UTC for accounts without the Swing add-on. The entry here is 15:59 New York, which is 20:59 UTC in winter and 19:59 UTC in summer. In winter it falls inside the window directly; in summer it does not, but the position is still open when the window begins, so it would be closed then. Either way the trade cannot survive without the Swing add-on, $3.90 on the $5k Standard account. **Without it the strategy is not tradable on the funded account at all.**

**The swap cannot be bought away.** Funding Pips' own help centre states that the Swap-Free add-on "applies to Forex and Metals only" and that "Energies, Indices, and Crypto still incur standard swap charges even with the add-on active." The extra $3.90 for Swap-Free buys nothing here, so the 1.1 to 3.0bp a night is unavoidable. That add-on also cuts index leverage from 1:20 to 1:5, which is not binding at these position sizes but should be checked.

**No commission on indices.** Funding Pips charges no commission on index CFDs. The cost is spread plus swap, which is exactly the model used here.

**Consistency score: unresolved, and it needs to be settled in writing before trading.** Funding Pips' published terms include a consistency requirement of some form at the payout stage, and its exact text was not verified for this note. This matters more than usual here because the strategy's exposure and its profit both concentrate on two nights a week: roughly 104 Monday and Tuesday nights a year carry everything, and a handful of large ones carry most of the year. A consistency measure that looks at the distribution of daily profit, or at the share of total profit earned in a single day or week, will see a strategy that looks lumpy even though no single night exceeds 3.2 percent of equity at a 6 percent vol target. Get the rule text from Funding Pips support in writing, ask specifically how a per-day or per-week consistency measure treats a strategy that trades twice a week, and do not fund the account until the answer is in hand. It is the one term that could invalidate the plan without changing any number in this note.

**Spread at 15:59.** The entry sits one minute before the cash close. Some brokers widen the index spread in the last minute and around month-end and quarter-end rebalancing. If realised spread at the entry is consistently above 3 index points, the net Sharpe falls by roughly 0.1 per extra point at current index levels. Log it for the first twenty nights.

---

## 9. Open questions, and what would invalidate the strategy

### Unresolved

1. **The tail cannot be measured from this file.** March 2020 is corrupted in the source (section 4), and it is exactly the window that would define the tail. The worst night actually in the sample is -4.80 percent of index, but the index gapped -12 percent on 2020-03-16, and nothing about this strategy prevents that on a Monday or Tuesday night. Every sizing decision in section 7 is a judgement about a gap that is not in the data.
2. **The exact broker swap is unknown.** The central case uses 2.3bp from a zero-markup broker's published rate. The true rate on the account must be read from MT5's contract specification in points per lot per night and plugged into section 3. Above 3.5bp the net Sharpe falls below 1.05 and the two-year pass rate at 6 percent vol below 60.
3. **The futures holdout says the effect has decayed.** NQ net Sharpe falls from 1.52 in discovery to 0.75 in holdout; ES from 1.12 to 0.69. The CFD does not show that decay, and the most likely reason is that the CFD's numbers are partly broker-specific pricing rather than pure market behaviour. Expect something nearer the futures holdout than the CFD's full-sample figure.
4. **Both halves of the CFD split are one bull market.** 2018-2026 contains one sustained drawdown (2022) and no secular bear market. An overnight long strategy in a market that falls for years has not been tested here.
5. **The consistency rule at the payout stage** (section 8).

### What would show the edge has decayed

Pre-commit to these before trading so the decision is not made in the moment.

- **The rolling 40-night mean of traded nights falls below zero.** In the sample the worst rolling 40-night mean was still positive. A sustained negative stretch has not happened; if it does, stop and re-measure.
- **Monday and Tuesday stop being the best two nights.** Compute the five weekday means over the last 100 traded nights. If the ranking no longer puts Monday and Tuesday at the top, the weekday effect is gone even if the overall overnight drift survives.
- **Realised slippage above 1.5 index points per side on average**, measured against the 15:59 and 09:30 prices. That is three times the modelled spread.
- **The swap rate rises above 4bp a night**, which alone takes the net Sharpe under 1.0.
- **The gross mean over 100 consecutive traded nights falls below 5bp**, less than half the sample's 12.84bp. At that level the net edge after a 2.8bp cost is under 2.2bp a night, which does not justify the gap risk.
- **The first 20 traded nights average below 4bp net, or any single night exceeds -3 percent of equity.** Stop and re-examine. Four bp net is well short of the sample's 10bp, and a night past -3 percent of equity at a 6 percent vol target means realised dispersion is running above the model, which invalidates the sizing as well as the edge.

### What would not invalidate it

A losing week or a losing month. The sample contains 7 consecutive losing nights and a -4.4 percent month. Those are inside the distribution.

---

## 10. Reproducing it

### What is needed

- **One-minute OHLC bars for a US tech index**, ideally both a cash CFD (NAS100, NDX100, USTECHCASH) and NQ futures for the cross-check. Minimum eight years. MT5 exports this directly: right-click the chart, Symbols, Bars, export to CSV.
- **The timezone of the export.** This is the most common source of silent error. Every session definition here is in New York time; an export in server time (typically UTC+2 or UTC+3) must be converted, and the conversion must handle the US daylight-saving switch, which is where the March 2020 misalignment in this file comes from.
- **A swap rate for the long side**, in points per lot per night, from the broker's contract specification.
- **A spread assumption.** Do not use the file's own spread column. Use a fixed round-trip cost in basis points, between 0.3 and 1.0 for the cash close and open, and test the sensitivity.

### The calculation, step by step

1. Convert every timestamp to New York time.
2. Keep bars with time between 09:30:00 and 15:59:59, Monday to Friday.
3. Group by calendar date. Session open is the first bar's open, session close is the last bar's close.
4. Sort by date. Nightly return = today's open divided by the previous session's close, minus one.
5. Label each night by the **entry** weekday, that is the weekday of the previous session, not the weekday of the exit day.
6. Keep nights whose entry weekday is Monday or Tuesday.
7. Subtract the round-trip cost, plus one swap per night held.
8. Annualise by dividing the mean by the standard deviation and multiplying by the square root of 252, treating non-traded nights as zero returns. The zero nights are part of the risk and must be included.
9. Split at 2021-12-31 and report both halves separately.

### Checks that must match before trusting any number

If a reproduction does not hit these, the difference is in the data handling, not in the idea.

| Check | Expected value |
|---|---|
| Sessions in the panel | 2,305 (2018-01-03 to 2026-12-04) |
| Traded nights | 925 |
| Gross mean per traded night | 12.84bp, within about 1bp |
| Gross mean per non-traded night | 1.76bp |
| Gross portfolio Sharpe | 1.44 |
| Discovery gross Sharpe | 1.46 |
| Holdout gross Sharpe | 1.43 |
| Monday night gross mean | 13.24bp |
| Tuesday night gross mean | 12.44bp |
| Wednesday night gross mean | 1.12bp |
| Thursday night gross mean | -2.25bp |
| Friday night gross mean | 6.48bp |
| Share of traded nights positive | 56.4% |
| Worst night | -4.80% (2018-02-06) |

The most likely failure is a bar-count filter. If a reproduction keeps only sessions with at least N one-minute bars, the crash days drop out and the gross Sharpe rises to about 2.5 with a much smoother equity curve. That is the filter that produced the inflated 1.32 net Sharpe in section 6. **A result materially better than the table above is evidence of a bug, not of a better implementation.**

The second most likely failure is weekday labelling by exit day instead of entry day, which turns this into a near-zero rule (net Sharpe 0.49) and is easy to miss because the equity curve still looks plausible.

### Code

No code is included; the calculation is short enough to reimplement unambiguously from the nine steps above. The parts that need care are the timezone conversion, the session boundary and the entry-day labelling. Everything else is a groupby and a mean.
