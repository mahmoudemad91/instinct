# Published-systems program: tranche 1 preregistration

8 Dec 2026. This file was written before the first test. Its purpose is to make the trial count
honest: every rule, every parameter I had to fix, and every instrument cell is fixed here, so
nothing can be added to the count later and nothing can be quietly swept out of it.

## 0. State before running: nothing has run, and I cannot run yet

This agent's filesystem is empty of the project. `/downloads` contains no files; a search of the
whole filesystem for `*.parquet` returns nothing; there is no `/downloads/harness`, no
`/downloads/data/cot_tff.json`, no `S_m15_a` / `S_m15_b` / `W_m1_fx_1y` / `xau_m1`. `/memory`
holds only stub files (no strategy workstream, no data inventory). Everything in section 3 below
is recovered from the update log of todo-01M94P1HSC0B9MVSQHE5QMFP1T, not from files I can open.

So: zero trials have been executed. What follows is the specification set. To run it I need the
parquet files and the harness (or a path where they live), and for condition 2 the project's
existing trial count, which lives in the ledger the harness writes.

One note that is not a complaint but a risk to the whole program: if the other agents spawned
this morning see the same empty filesystem, every result they report this week is built on
missing data. Worth checking before trusting any of it.

## 1. The bar, unchanged

A candidate is a hit only if all four hold:

1. It holds out of sample, on data the specification never saw.
2. It survives correction for the whole project's trials, not just this agent's.
3. It is still positive at twice the modelled spread.
4. It beats a zero-edge baseline on the probability of +8% before -10% inside 60 days.

Nothing here softens those, and no intermediate result goes to Mahmoud.

## 2. Counting convention

One trial = one (rule specification x free-parameter set x instrument). A pooled result over
several instruments is the same trials aggregated, not a new one. A change in any stated
parameter is a new trial, even a small one, because the selection was made after seeing
something.

Tranche 1 registers **66 trials** across ten specifications, all in `trial_ledger.csv`. Where a
source leaves a range open, I fix one value as primary and list the alternates as `held`; held
cells are not counted unless they are actually run, and if run they enter the count.

The project total for condition 2 is 66 plus whatever the existing ledger holds. I do not have
that number.

## 3. Data, and the three defects that can fake a result

From the project's own inventory (todo update log):

| file | contents | span |
|---|---|---|
| S_m15_a | M15 whole day, EURUSD/GBPUSD/USDJPY; XAUUSD | 2020-01-03 to 2026-03-30; gold 2020-01 to 2025-12-29 |
| S_m15_b | M15 whole day, AUDUSD; AUDCAD/EURCHF/NZDCAD | AUDUSD 2018-01-01 to 2026-04-27; crosses 2016-12-30 to 2026-06-08 |
| W_m1_fx_1y | M1, 11 crosses plus US30Cash/USTECHCash/WTI | 2025-11-03 to 2026-11-06 |
| S_m1_gold / xau_m1 | M1 gold | damaged, see below |
| data/cot_tff.json | CFTC TFF positioning | range to be verified on first open |

Three defects carried forward, all found earlier by other agents in this project:

- **Stale first print.** In S_m15_a the first bar of each session opens at its own low far more
  often than chance (20.9% vs 2.8% at its high), which manufactured a +0.256R, t = 5.66 gold long.
  Any rule in tranche 1 whose entry is at or near a session's first bar must be checked against
  that artifact before its result is read. S5, S6 and S9 all touch session boundaries, so this
  applies to three of the ten.
- **Gold M1 is Mondays and Fridays only.** No M1 rule is registered in tranche 1 for gold.
- **Index history is one year.** US30/USTECH exist only in the 1-year M1 file, which cannot
  support a 60-day bootstrap with any power. S8 is therefore registered on gold only; the index
  leg and the turn-of-month and intraday-momentum rules are data-blocked, not tested.

## 4. Costs

FX: 2.5bp round trip in R terms, both sides charged. Gold: measured median spread of $0.208,
charged on both sides. Fills are gap-aware: when the bar opens through the stop or the entry
level, the fill is the open, not the level. Every cell is run at 1x and at 2x spread, and the
2x number is the one that decides condition 3. An intraday rule that opens and closes once per
day pays two round trips per day; that is charged, not assumed away.

## 5. The ten specifications

### S1 Turtle System 1 (Faith, Original Turtle Rules, 2003)
Rule: buy one unit when price trades one tick above the highest high of the previous 20 days,
sell one unit one tick below the lowest low of the previous 20 days. Skip the signal if the last
breakout in that market was a winner, where a breakout counts as a loser if price moved 2N
against it before a profitable 10-day exit occurred. When a 20-day signal is skipped, enter at
the 55-day breakout instead. Exit on a 10-day opposite extreme. Initial stop 2N below entry,
N = 20-day exponential average of true range. Daily bars built from M15.
Free parameters: none. All of the above is stated by the source.
Cells: 8 (seven pairs plus gold). Prior: a real risk premium in FX, but slow; the question is
whether 20-day breakouts survive cost at 2.5bp. Expect small positive gross, thin net.

### S2 Turtle System 2 (same source)
Rule: identical, but entry is the 55-day breakout with no filter, and the exit is the 20-day
opposite extreme. Stop 2N.
Free parameters: none.
Cells: 8. Prior: fewer trades, longer holds, lower cost drag. This is the variant with the best
chance of clearing condition 3, which is why it is in tranche 1.

### S3 Turtle Soup (Connors & Raschke, Street Smarts, 1995, ch.4)
Rule: today makes a new 20-day low; the previous 20-day low was made at least four trading
sessions earlier; after price trades below that previous low, a buy stop sits 5-10 ticks above
it, good for the day only; protective stop one tick under today's low. Shorts mirror.
Free parameter: the exit. The book trails it at the trader's discretion. I fix two proxies and
count both: **P1** a 2N chandelier trail, which is the project's own trail convention and matches
the book's instruction to trail; **P2** exit on the first close beyond the 5-day moving average,
which is Connors' own exit convention elsewhere in the same literature. Entry ticks: 5, the low
end of the published range, because our spreads are not the book's.
Cells: 16 (two exit proxies x eight instruments). Prior: the entry is a fade of a crowded
breakout, which is a real microstructure effect; but it is a short-hold rule, so cost is the
enemy. Expect gross positive on gold, negative on the crosses after 2.5bp.

### S4 Turtle Soup Plus One (same book, ch.5)
Rule: the market makes a new 20-day low with the previous 20-day low at least three sessions
earlier and the close of that low day at or below the previous low; the next day a buy stop sits
at the earlier 20-day low, cancelled if unfilled; protective stop one tick under the lower of
the two days' lows.
Free parameter: partial profits are taken somewhere in bars two to six. I fix three bars (the
midpoint) and exit the remainder on the 2N chandelier trail. Bars 2 and 6 are held.
Cells: 8. Prior: same as S3 with one extra day of confirmation; expect the same cost problem.

### S5 Ranaldo time-of-day (Ranaldo 2009, JBF 33(12))
Rule, in GMT four-hour blocks exactly as published: long USD from 08:00 to 12:00 against
EUR/CHF/DEM; short USD from 12:00 to 16:00 against CHF/DEM/JPY and from 16:00 to 20:00 against
EUR. The published performance table reports 6.7% to 16.7% a year for the combined long-short
version, Sharpe 0.96 to 2.41, and a break-even cost of 4 pips on EURUSD.
Coding decisions: pairs are EURUSD, USDJPY and GBPUSD. GBPUSD is outside the published pair set,
which is a deviation and is counted as its own cells. EURCHF stands in for the published
EUR-vs-CHF leg where needed.
Cells: 9 (three variants x three pairs): long leg alone, short leg alone, combined.
Prior: the strongest structural prior in tranche 1, because the author reports the cost the edge
can bear and 4 pips is above our 2.75-pip EURUSD round trip. Watch the stale-first-print defect
at 08:00 and 12:00 GMT boundaries.

### S6 Ranaldo day-of-week (same source, Table 3)
Rule: the S5 combined long-short, restricted to Mondays and Thursdays, which the paper reports at
roughly 20% a year and Sharpe above 3.5.
Free parameters: none beyond the day filter. That the filter came from the same sample is the
weakness, and it is the reason this is registered separately rather than folded into S5.
Cells: 3. Prior: probably in-sample selection. Registered to be refuted, not to be believed.

### S7 Commercial COT index (Williams 2005, ch.4)
Rule: for each week, commercial net position index = (current net minus the 156-week low)
divided by the 156-week high minus the 156-week low, times 100. Long when the index is below 20,
flat or short when above 80. Weekly bars, held for months.
Free parameters: window 156 weeks and thresholds 20/80 are the source's; the 3-year extreme
(0/100) version is held, not counted.
Cells: 7 (gold plus six currency futures in the TFF report). Prior: positioning data is a
genuinely untested axis for this project, and the trade count is small, so cost is not the
binding constraint. The risk is that the CFTC history is short and the rule is slow.

### S8 Pre-FOMC drift (Lucca & Moench 2015, JF 70(1))
Rule: be long from 24 hours before a scheduled FOMC announcement until the announcement
(14:15 ET before 2013, 14:00 ET after). Only scheduled meetings; unscheduled calls excluded.
Meeting dates from the Board's published calendar.
Free parameters: none.
Cells: 1 (gold, 2020-2025, about 48 meetings). The index leg is data-blocked. Prior: the
published effect is on equities; gold is an extension and may be a different animal. With 48
events the standard error is wide, and I will say so rather than call a coin flip a result.

### S9 Month-end hedge flow (Melvin & Prins 2015, JFM 22)
Rule as published: the month's equity return sets the direction of currency flow into the 16:00
London fix at month end. Registered variant, because the equity history needed for the published
version does not exist here: the calendar-only version, position into the fix on the last
business day and exit after it, with direction taken from the month's return on the same
currency's equity index where the one-year file covers it, and dropped where it does not.
Free parameters: the fix is 16:00 London; the entry is the 15:00 London bar open (one hour
ahead), which I choose because the flow is documented as building into the fix.
Cells: 4 (four majors). Prior: structural and monthly, so cheap to hold; the honest risk is that
the effect is mostly in the equity-hedging direction variable, which I cannot compute on this
data, leaving only a calendar drift that may not exist.

### S10 Volatility-managed exposure (Moreira & Muir 2017, JF 72(4))
Rule: scale next period's exposure by c divided by the previous month's realized variance, with
c set so the scaled series has the same unconditional volatility as the unscaled one.
Free parameters: the variance estimator is daily squared returns within the month, as published.
Cells: 2, applied to the two books this project actually has: the pooled FX trend book from S2
and a long gold position. Prior: an overlay that improves Sharpe by cutting exposure in
turbulent months; it cannot create an edge where the underlying has none, so it is only useful
if S2 shows gross positive.

## 6. Queue, and what is blocked

Queued, runnable if tranche 1 finishes: Connors RSI(2) with the 200-day filter; IBS at 0.2/0.8;
Moskowitz-Ooi-Pedersen 12-month time-series momentum with monthly rebalancing; Menkhoff et al.
cross-sectional momentum on a seven-currency cross-section (a large deviation from the published
48-currency universe, which must be counted as such).

Blocked on data, not rejected: turn-of-the-month (McConnell & Xu), market intraday momentum
(Gao et al.), pre-FOMC on indices, all carry and funding rules (need forward points or rates),
index-rebalancing pressure (needs constituent histories), and the equity-direction leg of S9.

## 7. Ledger and falsification

`trial_ledger.csv` holds 66 rows, one per cell, with the source, the family, the instrument, the
variant, the parameter set actually fixed, and the cost model. Results columns are added as cells
run; nothing is deleted from the file. If a rule dies at the gross stage it is recorded as dead
with the number that killed it.

A specification is retired, not tuned, if it needs a parameter sweep to show anything. If
tranche 1 produces nothing, the ledger still shows exactly how much searching was paid for,
which is the one thing the last twelve rounds did not produce.
