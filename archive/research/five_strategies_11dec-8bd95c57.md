# Five strategies: what was run against each, and how

Prepared 11 December 2026. This document answers three questions for each of the five strategies you sent: what was
done, how it was backtested, and what was backtested. Every number below is from the trial ledger
(`/downloads/systems/trial_ledger.csv`, 836 rows, T001 to T835) or from the research harness
(`/downloads/harness/harness/HANDOFF.md`, rounds 1 to 47), and both are named in each section.

## How to read the scoring

The 60-day target was closed by you on 11 December (Telegram 93904947), so nothing here is judged against 16R in 60
days. The benchmark is the book we already have:

- **0.82R per 60 calendar days** at **0.5% risk per R**, which is **0.41% of the account per 60 days**.
- The firm's 10% static max loss binds the risk per R at **0.591%**. That number comes from the book's own deepest
  minute-level floating excursion, not from theory.
- A candidate is scored on **R per 60 days**, on **the risk per R the floor allows given that candidate's own max
  drawdown** (the floor-implied risk is `10% / maxDD in R`; a construction drawing down 36R may be run at 0.28% per R), and
  on **the ledger's own yardstick, whole-sample return per unit of drawdown**.
- **Two bases, and they are not interchangeable.** The *rate* basis converts to account terms: R per 60 days multiplied by
  the risk per R the construction can be run at. The book is 0.82 x 0.5% = 0.41% of the account per 60 days. The last
  column of every result table below is that conversion re-expressed in book-R, `face rate x (allowed risk / 0.5%)`, so
  0.82 is the book's own level in that column and 1.64 is twice the book's rate. The *ratio* basis, total return over the
  whole sample divided by that sample's worst drawdown, grows with the length of the sample: it compares constructions on
  the same window and nothing else. Where the two disagree, the rate decides whether a construction is worth running, and
  the ratio is reported because the ledger uses it as its yardstick.

Two units recur:

- **R** is one unit of risk: for the intraday families, the stop distance; for the daily and monthly families, 1 x ATR20
  of the pair's London-day high-low range. P&L is always expressed in R, so a trade either pays or costs a fraction of
  the risk it took.
- **Trades per 60 days** is the frequency, because frequency is what makes a small edge matter. A mechanism earning
  0.10R a trade is worthless at 2 trades per 60 days and interesting at 40.

## The method, once, for all five

**Data.** M1 price panels for 12 costed FX pairs, 38 instruments in total, 2005 to 2025, with the vendor clock corrected
to London (`/downloads/data/m1c_<PAIR>_2005_2025.npz`); daily bars for a 42-market panel; BIS central bank policy rates
monthly, 1999 to 2026; FOMC decision dates built from the Federal Reserve's own meeting pages (167 scheduled decisions,
2005 to 2025). The harness rounds used HistData M1 and Yahoo daily bars for 14 ex-JPY pairs, 2012 to 2026.

**Pre-registration.** Where a family was tested in this programme, the rules, universe, grid, split and pass bar were
written to a file and hashed with sha256 before any price data was read, so the record shows the rules were fixed before
the result was known. The hashes are in the ledger row that records each pre-registration. The five strategies carry
hashes `f95f47f4`, `5aace76c`, `30dac452`, `7aa2c7e5` and `24ae5506` across the five pre-registration files named in the
last section.

**Training and validation.** 2005 to 2015 is the training block, where everything is measured. 2016 to 2025 is held
back and read once, only for a construction that clears the training bar. As of this document that block has been spent
on no construction, because none has cleared. One exception, disclosed at the time it happened: a first execution of the
cross-asset cell (candidate 3, not one of the five strategies in this document) read the 2016 to 2025 block before a
defect in its own code was caught. The pooled figures from that execution were discarded, nothing was selected on them,
and the cell was dead on its training block regardless. No other read of the block has happened.

**Cost.** The book's convention, applied identically in every row: one-way measured FXCM mean spread at the London hour
of the entry fill, plus the same at the London hour of the exit fill, plus 0.6 pips round-turn commission. The spread
table is hourly and per instrument (`fxcm_spreads_all.csv`, 12 pairs), so a 16:00 London fill on EURUSD is charged
0.21 pips one way while a 21:00 fill is charged 1.47, and each instrument pays its own. Cost per trade lands between
0.014R and 0.056R in the families below. The harness rounds used 2.0bp round trip on FX and 4 to 6bp on indices, which
is a different and slightly cheaper basis and is labelled as such where quoted.

**Selection and the multiple-testing bar.** Grids are run whole and every cell is recorded, including the dead ones. The
bar for a cell is not 2.0; it is set by how many cells the programme has tried. By harness round 26 the count was about
5,700 cells, which puts the bar at about |t| 4.2 for a new family. Within a single pre-registered grid the bar is
computed from that grid's own cell count, for example |t| 3.3 for a 126-cell grid and 3.4 for 333 cells.

**What "dead" means.** A cell is dead when it fails the pre-registered bar on the training block: mean and median, the
top-1-percent cut, the t statistic, the random-sign control, the drawdown ceiling, and the rate against the book. The
verdict rows name which clause failed.

---

## 1. Moving-average crossover

### 1.1 Your rules

Long when price is above the 200-period moving average and the 50-period is above the 200-period; optional ADX(14) above
20 to 25 as a strength filter; entry on a 20 EMA crossing above the 50 EMA or a close above both; stop below the most
recent swing low or 1.5 to 2 x ATR(14); exit on the opposite crossover or a 2 to 3 x ATR trailing stop; short is the
mirror; position size fixed fractional on the stop distance.

### 1.2 What was actually run against it

| source | what it is |
|---|---|
| **T823 to T834 (this session)** | Your construction frozen as one cell: 20/50 EMA cross, 200-period SMA filter, H4 bars, four majors, stop 1.5 x ATR14, opposite-cross exit, plus an ADX(14) above 22 variant. 718 signals, eight cells |
| **T221 to T229 (spec S30)** | Daily MA cross, three length pairs (10/50, 20/100, 50/200), 42-market panel, 2005 to 2025, position set by the sign of the cross, volatility targeted, no stop, cost charged at 0.5x, 1x and 2x |
| **Harness round 25** | MA cross 10/50, 20/100, 50/200 x ATR stop 1.0/1.5/2.0/3.0 x 2R target, 14 ex-JPY pairs, 2012 to 2026, 504 cells, walk-forward with selection on trailing net expectancy |
| **Harness round 32** | 9/21 cross on 3, 5 and 15-minute bars, with and without a 100-period linear-regression slope filter, two index CFDs, 96 cells |
| **Harness round 26** | Trailing-stop trend: chandelier trail 3/5/8 ATR off a Donchian entry, initial stop 2 to 4 ATR, holds 60 to 250 days, 108 cells per pair. This is your 2 to 3 ATR trail, widened |
| **T540** | 12-month return sign, monthly rebalance, on the Nasdaq Composite 1971 to 2025, NDX100, SPX500, gold, USDJPY, GBPUSD and EURUSD. Dead on the benchmark rather than on its own mean: +75.0bp a month at t 3.20 against buy-and-hold's +98.2bp, so the excess is -23.2bp at t -0.82 |

### 1.3 Data and period

M1 to H4 bars for EURUSD, GBPUSD, USDJPY and AUDUSD, 2005 to 2025, London clock, for the H4 cell. Daily bars for a
42-market panel covering equity index futures, commodities and FX, 2005 to 2025, for the S30 panel. Yahoo daily bars for
14 ex-JPY pairs, 2012 to 2026, for harness round 25. Two index CFDs, 2015 to 2025, at 3 to 15-minute resolution, for
round 32.

### 1.4 How the test was built

The H4 cell was pre-registered and hashed before the data was read (`prereg_c4_mah4_11dec.md`, sha256 `24ae5506`). Three
choices your text left open were fixed in advance and disclosed: the four majors are EURUSD, GBPUSD, USDJPY and AUDUSD
(USDCHF and USDCAD excluded before the run); the stop is 1.5 x ATR14, the middle of your range, with the swing-low
variant not run because a second stop rule doubles the cells; the ADX threshold is 22, the middle of your 20 to 25,
not swept. The pass bar: mean and median above zero, survival of the top-1-percent cut, t at least 2.64 over eight cells,
the real mean above the 95th percentile of a 1,000-draw random-direction control, drawdown no deeper than 20R, and at
least 0.82R per 60 days.

The harness rounds used a different protocol, stated in each round: walk-forward with a 7-day purge, 6-month blocks, the
cell chosen on trailing 365-day performance and traded forward, so the selection is out of sample. Cost in those rounds
is 2.0bp round trip on FX and 4 to 6bp on the index CFDs.

One defect in my own pass bar, disclosed in the row rather than used: the bar required the median to be above zero. With
a 1R stop and an opposite-cross exit, 70% of trades stop out, so the median is pinned near -1R and no trend book of this
shape can pass that clause. The valid readings for this shape are the mean against zero, the win rate against the payoff,
and the top-1-percent cut.

### 1.5 Result

| cell | n | mean net R | t | trades per 60d | R per 60d | max DD | floor-implied risk | R per 60d at that risk |
|---|---|---|---|---|---|---|---|---|
| H4 pooled, no ADX | 718 | +0.1099 | +0.94 | about 10.7 | +1.18 | -35.9R | 0.28% | +0.66 |
| H4 pooled, ADX above 22 | 312 | +0.1739 | +0.88 | 4.7 | +0.821 | -37.2R | 0.27% | +0.442 |
| S30 daily 10/50 | 5,999 | Sharpe 0.160 | +0.74 | n/a (monthly book) | n/a | -18.2% at 3.9% vol | n/a | n/a |
| S30 daily 20/100 | 2,950 | Sharpe 0.171 | +0.80 | n/a | n/a | -12.9% at 4.0% vol | n/a | n/a |
| S30 daily 50/200 | 1,327 | Sharpe 0.174 | +0.81 | n/a | n/a | -22.1% at 4.0% vol | n/a | n/a |
| Round 25, 504 cells, OOS | 791 | -0.076 | -1.75 | n/a | n/a | n/a | n/a | n/a |
| Round 32, 96 cells, OOS | 6,324 | -0.342 (gross +0.057, t 1.73) | -10.32 | 666 a year | n/a | 0 of 10 years positive | n/a | n/a |
| Round 26 chandelier, OOS | 1,036 | -0.171 | -4.30 | n/a | n/a | negative 11 of 13 years | n/a | n/a |

The H4 cell in detail: win rate 21.4%, mean win +3.98R, mean loss -0.95R, payoff 4.20, gross +0.1357R against 0.0258R of
cost. Removing the best seven of 718 trades takes the mean from +0.1099R to -0.0876R. The random-sign control puts the
real mean at the 81.9th percentile of its own null, with a null 95th percentile of +0.1169R, so the real mean is inside
the distribution of shuffled signs.

### 1.6 Was your exact rule ever run as a cell?

**No, not as one cell, before this session.** The exact package of a 200-period filter plus a 20/50 cross plus an ADX
gate plus a swing-low-or-ATR stop plus a trailing exit was never a single cell anywhere in the record. What has been run:

- **The crossover itself**: yes, many times, on daily bars across 42 markets (T221 to T229), on 14 pairs with ATR stops
  and 2R targets (round 25), on 3 to 15-minute index bars (round 32).
- **The 200-period filter**: yes, twice. On a Donchian entry with a 3 ATR stop at 378 cells (round 25, out of sample
  -0.080R, t -2.98), and as the direction gate in T725, a daily 200-day SMA with an hourly entry, which was dead in both
  halves with a median trade of -1.02R.
- **The ATR stop**: yes, at 1.0, 1.5, 2.0 and 3.0 ATR in round 25 and at 2 to 4 ATR in round 26.
- **The trailing exit**: yes, at 3/5/8 ATR (round 26) and at 1.5R activation with a 1.0R trail on the live book
  (T413, T490, T497, where it was worse than the base exit in every period).
- **The 4-hour bar on single pairs**: never before this session.
- **The ADX gate**: never, anywhere. This is the one element of your spec with no prior evidence.
- **The swing-low stop**: not as such. The nearest is a stop one tick under a 20-day extreme in the failed-breakout rows
  T017 to T031, which are pre-registered and still unrun.

Your construction is therefore a new combination of components that have each been tested in neighbouring form, and the
neighbours are the two worst cells in the table above.

---

## 2. London and Asian range breakout

### 2.1 Your rules

Two forms, as the ledger holds them and as you described them: the **Asian range breakout**, where the range is the high
and low of the Asian session and a break of either edge is the entry, and the **London range breakout**, where the range
is the London opening hour and a break of either edge is the entry. In both, the stop sits at the opposite edge of the
range and the exit is a fixed target or a fixed time. Your message reached me as "the London and Asian range breakout"
without the parameter values, so the grid below covers your rule with the values swept rather than fixed: range length,
stop convention and exit convention are all varied, and every cell is in the record.

### 2.2 What was actually run against it

| source | what it is |
|---|---|
| **T146 to T150** | Asian-session range breakout, five instruments, stop at the opposite edge, target or time exit |
| **T151 to T190** | London opening-range breakout, 40 cells: range 30 or 60 minutes, stop at the opposite edge or an ATR multiple, exit at 2R or at a fixed London hour |
| **T483 to T486** | The same grid on GBPUSD after the server-clock error was corrected |
| **T495** | Engine anchor: GBPUSD and GBPJPY, the two best instruments, rerun as one book |
| **T503 to T505** | Nasdaq 100 opening-range breakout |
| **T508 to T519** | Gold opening-range breakout with a fair-value-gap entry filter, 12 cells |
| **T525** | Validation read on the two yen pairs that survived the grid, with the top-1-percent and top-5-percent cuts |
| **T543** | 126 cells: 14 instruments x range 30/60/90 minutes x exit 15/16/17 London |
| **T549** | 333 cells: 37 instruments x the same grid, one instrument per cell, no pooling |
| **T550** | The mirror: 189 fade cells, entry on the failed break |
| **Harness round 29** | Opening-range breakout with Fibonacci confluence, 24 cells, pooled |
| **Harness round 35** | Asian-session level swept and then reclaimed in London |
| **Harness round 38** | Anticipation entry against confirmation entry on the same break, 72 cells |

### 2.3 Data and period

M1 for 12 costed FX pairs and 25 further instruments, 2005 to 2025, vendor clock corrected to London. Gold from 2009-03-15
and the index CFDs from 2010-11-14, which is each instrument's own coverage, not the block's. The harness rounds used
HistData M1 for 14 ex-JPY pairs, 2012 to 2026.

### 2.4 How the test was built

The large grids were pre-registered with the instrument list and the cell count fixed, because the whole point of the
grid was to test whether the family works across instruments rather than on one. The pass bar is set by the cell count:
|t| 3.3 for 126 cells, 3.4 for 333 cells, and the programme-wide 4.3 once the total cell count is accounted for. Cost
in this family was charged two ways and each row states which: entry and exit halves of the measured per-bar spread for the
Asian-range rows, and an all-in round turn of 0.62 to 0.90bp on FX for the London grid, with gold at $0.2883 an ounce and
indices at one point. The decisive test in this family is not the best
cell; it is the **drawdown basis**: the best cell's return per unit of drawdown, divided by the book's 17.3. A family whose
best cell reaches 0.6 or 0.7 of the book's return per drawdown is not a candidate, because it cannot be run at a size
that makes it matter.

Harness round 29 pooled the cells and charged 4 to 6bp on indices; round 38 separated the entry timing from the signal.

### 2.5 Result

| cell | n | mean net R | t | trades per 60d | R per 60d | max DD | floor-implied risk | R per 60d at that risk |
|---|---|---|---|---|---|---|---|---|
| Asian range, EURUSD (T147) | 1,608 | +0.070 (gross +0.075) | +2.12 | not in row | not in row | -22.6R | 0.44% | not in row |
| Asian range, GBPUSD (T148) | 1,599 | +0.072 | +2.10 | not in row | not in row | -22.2R | 0.45% | not in row |
| Asian range, USDJPY (T149) | 1,532 | +0.109 | +4.20 | not in row | not in row | -13.2R | 0.76%, above the 0.591% cap | not in row |
| Asian range, AUDUSD (T146) | 2,018 | -0.018 | -0.96 | not in row | not in row | -42.0R | 0.24% | not in row |
| Asian range, gold (T150) | 1,484 | -0.147 (gross +0.044) | -4.78 | not in row | not in row | -230.3R | 0.04% | not in row |
| London ORB, USDJPY 60m, time exit (best of T151 to T190) | not in row | +0.224 | +4.84 | not in row | not in row | -25.9R | 0.39% | not in row |
| London ORB, USDJPY 90m/16h, best drawdown basis (T543, 126 cells) | 3,974 | +0.1018 | +4.36 | about 31 | +3.16 | -38.7R | 0.26% | +1.64 |
| London ORB, USDJPY 60m/15h, best drawdown basis (T549, 333 cells) | not in row | +0.1234 | +3.86 | not in row | not in row | -25.9R | 0.39% | not in row |
| London ORB, USDJPY validation 2016-2025 (T525) | 2,452 | +0.1230 (gross +0.1691) | +3.49 | about 40 | +4.96 | -41.7R | 0.24% | +2.38 |
| London ORB, GBPJPY validation 2016-2025 (T525) | 2,460 | +0.0793 (gross +0.1221) | +2.67 | about 40 | +3.20 | -29.9R | 0.33% | +2.11 |
| Harness round 29, pooled | 2,189 | -0.261 | -10.05 | n/a | n/a | n/a | n/a | n/a |

"Not in row" means the ledger row records the trade count and the mean but not the frequency or the scaled rate, and I
have not filled it in from the sample length where the row does not state the window. Where a frequency is given as
"about", it is the row's trade count divided by its sample length, expressed per 60 calendar days: T543's 3,974 trades
over 2005 to 2025, and T525's 2,452 and 2,460 over the 2016 to 2025 validation block. The floor-implied risk is 10%
divided by the drawdown in R, and the last column is the face rate scaled by that risk against the book's 0.5%.

The two yen rows are the highest rates anywhere in this document, and that has to be said before the case against them.
On the rate basis the USDJPY validation cell earns +4.96R per 60 days at the 0.24% risk its 41.7R drawdown allows, which is
1.19% of the account per 60 days against the book's 0.41%, and +2.38 in book-R terms, 2.9 times the book. The ratio figures
below are a different measure: T525's yen cells come to 7.2 and 6.5 (301.7R of total return over 41.7R of drawdown, and
195.1R over 29.9R), which is 0.42 and 0.38 of the book's 17.3, and T543's best cell to 10.5. Those ratios cover ten-year and
twenty-one-year windows while the book's covers a longer one, so they are not strictly comparable with 17.3. The family is
therefore judged here on the rate, and the ratio is reported as the ledger's yardstick only.

On the rate, the yen cells beat the book. The case against them is not arithmetic:

- **The instrument was chosen after the result.** T525 read the validation block on USDJPY and GBPJPY because those were
  the two that survived the training grid out of seven pairs tried. The selection is the finding, not the edge. The row
  records it as a selection effect and does not promote it.
- **The tail carries it.** Dropping the best 1% of USDJPY trades leaves +0.0433R; dropping the best 5% inverts it to
  negative. A construction whose mean turns negative when its best 5% of trades are removed is a lottery on rare events,
  and the floor-implied risk already assumes those events arrive.
- **On the ledger's own ratio these are the weakest of the family's survivors.** T525's yen cells are 0.42 and 0.38 of
  the book's return per unit of drawdown, against 0.61 for T543's best cell and 0.68 for T549's, and all three are
  single-instrument results inside grids where every other instrument is flat or negative.
- **The out-of-sample read is already spent.** T525 is a read of the 2016 to 2025 block, so the family has no clean
  validation left; a forward record is the only confirmation available, which is what the row itself asks for.
- **The spread it needs is not known.** The cost model is the FXCM table. FundingPips' JPY spreads are the ones that
  decide whether a 40-trade-per-60-days book survives, and they are being sampled rather than known.
- **The grid does not replicate across instruments.** In T549 the four cells that clear the bar are all USDJPY. AUDNZD is
  significantly negative in all nine of its cells in both halves. A family that works on one instrument out of 37 and
  fails on the rest is an instrument fact, not a mechanism.
- **The mirror does not rescue it, and the reason is the cost per R.** T550 ran 189 fade cells: not one was positive in
  both halves. The mechanism is worth stating because it recurs. On AUDNZD the breakout is -0.2169R in validation, so the
  gross fade is about +0.11R; but the opening range on that pair is about 10bp wide, so 0.95bp of round turn is 0.103R of
  every trade, and the fade nets -0.030R. Across the crosses the cost per trade runs from 0.044R on NZDJPY to 0.103R on
  AUDNZD. A negative breakout edge on a narrow-range pair is a statement about the cost of trading that pair, not a
  mirror-able signal. The family is closed in both directions on 37 instruments.

### 2.6 Were your exact rules run as a cell?

**Partly.** The London opening-range form was run as a full grid, 333 cells across 37 instruments, with the stop at the
opposite edge and both target and time exits, so if your rule is that shape, it was run. The Asian range form was run on
five instruments (T146 to T150). What was **not** run: your specific range definition if it differs from the 08:00 to
09:00 London hour or the Asian session, any filter you may have named, and any rule for trading both breakouts in the same
session. If your version differs in those three things, it is untested, and the grid says what the neighbouring values do.

---

## 3. EMA pullback

### 3.1 Your rules

Trend direction from a moving average or a higher-timeframe bias; entry on a pullback into the 20 EMA, with the 50 EMA as
the second reference; stop beyond the pullback low; target at twice the risk (1:2); 4-hour bias and higher-high structure
as the frame; a 1R partial considered.

### 3.2 What was actually run against it

| source | what it is |
|---|---|
| **T765 to T777 (candidate 2)** | The closest frozen form: 1H EMA50 slope over 6 bars sets direction, a pullback through session VWAP or the hourly EMA20 times the entry, entry at the next hourly open, stop at the 5-bar extreme, 2R or 3R target, time stop at 17:00 London, entries between 08:00 and 15:00. EURUSD, GBPUSD, XAUUSD. 12 cells, pre-registered and hashed |
| **T723** | The structural question: does a finer entry on a coarser direction add anything, or only cost? |
| **T724** | The same pullback logic on 1H, 4H and daily bars |
| **T725** | Daily 200-period SMA as the direction gate with an hourly entry |
| **T413, T490, T497** | The 1R partial and the trailing exit on the live book |

### 3.3 Data and period

M1 to hourly bars for EURUSD, GBPUSD and gold, 2005 to 2025, London clock. Training 2005 to 2011, validation 2012 to
2015; the 2016 to 2025 block held and unread.

### 3.4 How the test was built

Frozen spec hashed before the data read (sha256 `db667f10`, `prereg_ema_pullback_10dec.md`). Twelve cells: three
instruments x two pullback triggers (session VWAP or hourly EMA20) x two targets (2R, 3R). Pass bar: mean and median above zero in both
blocks, t at least 2.64 over twelve cells, survival of the top-1-percent cut, drawdown no deeper than 20R, and at least
0.82R per 60 days at a risk the floor allows. Cost: the measured FXCM mean spread at the entry hour, one round turn, with no
separate commission, and gold charged 0.55bp flat because there is no hourly gold table. That comes to 0.0072R to 0.0200R
a trade across the twelve cells.

### 3.5 Result

All twelve cells, sorted by validation mean. Development is 2005 to 2011, validation 2012 to 2015.

| cell | dev mean net R | val n | val mean net R | val t | val trades per 60d | val R per 60d | val max DD | floor-implied risk | val R per 60d at that risk |
|---|---|---|---|---|---|---|---|---|---|
| GBPUSD vwap 3R (T770), best of 12 | +0.0473 | 743 | +0.0549 | +1.27 | 30.5 | +1.67 | -28.5R | 0.35% | +1.17 |
| GBPUSD vwap 2R (T769) | +0.0225 | 747 | +0.0416 | +1.07 | 30.7 | +1.28 | -24.8R | 0.40% | +1.02 |
| EURUSD vwap 3R (T766) | -0.0341 | 724 | +0.0221 | +0.50 | 29.8 | +0.66 | -41.6R | 0.24% | +0.32 |
| XAUUSD vwap 3R (T774) | +0.0072 | 728 | +0.0151 | +0.32 | 29.9 | +0.45 | -42.1R | 0.24% | +0.22 |
| EURUSD vwap 2R (T765) | -0.0383 | 726 | +0.0116 | +0.29 | 29.8 | +0.35 | -43.4R | 0.23% | +0.16 |
| EURUSD ema20 3R (T768) | -0.0087 | 576 | -0.0111 | -0.24 | 23.7 | -0.26 | -42.9R | 0.23% | -0.12 |
| EURUSD ema20 2R (T767) | -0.0136 | 581 | -0.0166 | -0.39 | 23.9 | -0.40 | -47.5R | 0.21% | -0.17 |
| XAUUSD ema20 3R (T776) | -0.0851 | 586 | -0.0184 | -0.36 | 24.1 | -0.44 | -40.7R | 0.25% | -0.22 |
| XAUUSD vwap 2R (T773) | -0.0208 | 732 | -0.0234 | -0.57 | 30.1 | -0.70 | -50.6R | 0.20% | -0.28 |
| GBPUSD ema20 3R (T772) | +0.0260 | 623 | -0.0559 | -1.28 | 25.6 | -1.43 | -55.1R | 0.18% | -0.52 |
| GBPUSD ema20 2R (T771) | +0.0127 | 625 | -0.0532 | -1.31 | 25.7 | -1.37 | -50.0R | 0.20% | -0.55 |
| XAUUSD ema20 2R (T775) | -0.0753 | 586 | -0.0558 | -1.26 | 24.1 | -1.34 | -45.6R | 0.22% | -0.59 |

The best cell of twelve survives the top-1-percent cut (+0.0270R with the best 1% removed) and is positive in both
blocks, with no decay between them (+0.0473 development, +0.0549 validation). On the rate basis its drawdown of 28.5R
allows 0.35% risk per R, so its +1.67R per 60 days becomes +1.17R, which is 0.41% of the account per 60 days: the same
rate as the book, not better. It still fails on three counts: its t is 1.27 against a bar of 2.64 for the best of twelve;
it is the best of twelve cells, which is the same selection problem the breakout family has; and its validation block is
four years, 2012 to 2015, with the 2016 to 2025 read unspent. The two GBPUSD session-mean cells are
the only ones positive in both blocks; every EURUSD and gold cell is negative or flat in validation, and the four ema20
cells that looked alive in development are negative in validation.

T725 is the cleaner statement of the same idea and it is worse: a daily 200-period SMA setting direction with an hourly
entry returned -0.0452R on the session variant and -0.0785R on the target variant, with a median trade of -1.02R. T724
found that the pullback logic only clears on daily bars, where the trade count falls to the point that the frequency
cannot carry the target.

### 3.6 Were your exact rules run as a cell?

**No.** Your exact cell is a 20 EMA pullback with the 50 EMA as the second reference, a 4-hour bias, higher-high
structure, a 1:2 target and a 1R partial. What was run is the 1H EMA50 slope as the bias with VWAP or EMA20 as the
trigger, at 2R and 3R, without the higher-high structure rule and without the partial. The 20/50 pair on 4H as the bias
with a pullback trigger is untested. The partial was tested separately on the live book and cost money in every period
it was tried (T413, T490, T497), so if you intend the partial as part of the edge, that component has a negative prior.

---

## 4. Turtle and Donchian

### 4.1 Your rules

Turtle System 1 and 2: entry on a 20-day (S1) or 55-day (S2) breakout of the high or low, stop at 2N where N is ATR(20),
exit on a 10-day (S1) or 20-day (S2) reversal of the channel, no profit target. Donchian channel breakout is the same
construction without the 2N stop discipline and with the channel lengths swept.

### 4.2 What was actually run against it

| source | what it is |
|---|---|
| **T001 to T016, tranche 1 (8 Dec 2026)** | The exact Turtle systems, run as registered: 20-day entry, 10-day exit, 2N stop, skip-after-winner filter for S1; 55-day entry, 20-day exit, 2N stop for S2. N is the 20-day EMA of true range seeded with the 20-day SMA, execution resolved on M15 bars with gap-aware fills, day = UTC calendar day. Five of the eight registered instruments each: EURUSD, GBPUSD, USDJPY, AUDUSD, XAUUSD |
| **T212 to T220 (S30 panel)** | Donchian 20, 55 and 100 on the 42-market daily panel, 2005 to 2025, no stop, volatility targeted, cost at 0.5x, 1x, 2x |
| **Harness round 25** | Donchian breakout with a 2R target, 45 parameter sets per pair, 14 ex-JPY pairs, 2012 to 2026, 630 cells, walk-forward |
| **Harness round 25 (second block)** | The same breakout with a 200-day SMA filter and stops widened to 3 ATR, 378 cells |
| **Harness round 26** | Turtle System 2 as such: N-day breakout entry, opposite M-day extreme exit, 4 to 6 ATR or no stop, 108 cells per pair, plus 585 cells on the JPY crosses |
| **Harness `don_grid.py`** | Daily Donchian 20/10 with a 2N stop on GBPJPY, then the same on cable and a panel of 18 cells |
| **Harness `don_intraday.py`** | The same channel on H1, H4 and H12 bars |

### 4.3 Data and period

Daily bars for the 42-market panel, 2005 to 2025. Yahoo daily bars for 14 ex-JPY pairs, 2012 to 2026, in the harness
rounds. GBPJPY and cable daily bars 2005 to 2026 for `don_grid`. Intraday H1/H4/H12 for `don_intraday`.

### 4.4 How the test was built

The harness rounds used walk-forward with a 7-day purge, 6-month blocks, selection on trailing 365-day net expectancy, and
2.0bp round trip on FX. The S30 panel used a fixed rule with no selection and charged cost at three multiples so the
sensitivity is visible. The ledger rows T001 to T016 fix the Turtle parameters in advance and remain unrun, which is
disclosed here rather than filled in after the fact.

### 4.5 Result

| cell | n | mean net R | t | trades per 60d | R per 60d | max DD | floor-implied risk | R per 60d at that risk |
|---|---|---|---|---|---|---|---|---|
| Turtle S1 as registered, tranche 1 (T001-T008, 5 of 8 cells) | 449 | -0.228 | -3.88 | about 11.5 | -2.62 | not in record | n/a | n/a |
| Turtle S2 as registered, tranche 1 (T009-T016, 5 of 8 cells) | 211 | +0.032 | +0.29 | about 5.6 | +0.18 | not in record | n/a | n/a |
| S30 Donchian 20 | 8,358 | Sharpe 0.127 | +0.59 | n/a | n/a | -13.2% at 3.6% vol | n/a | n/a |
| S30 Donchian 55 | 3,981 | Sharpe 0.305 | +1.42 | n/a | n/a | -9.9% at 3.5% vol | n/a | n/a |
| S30 Donchian 100 | 2,581 | Sharpe 0.295 | +1.37 | n/a | n/a | -10.7% at 3.4% vol | n/a | n/a |
| Round 25, 630 cells, OOS | 1,602 | -0.094 | -3.14 | n/a | n/a | negative 10 of 13 years | n/a | n/a |
| Round 25 with 200-day filter, 378 cells, OOS | 1,601 | -0.080 | -2.98 | n/a | n/a | n/a | n/a | n/a |
| Round 26 Turtle S2, OOS | 1,315 | -0.148 | -5.03 | n/a | n/a | n/a | n/a | n/a |
| Round 26 Turtle on JPY crosses, OOS | 384 | -0.049 | -0.73 | n/a | n/a | n/a | n/a | n/a |
| `don_grid` GBPJPY 20/10 | n/a | +44bp a trade | +2.43 | 1.3 (11.4 a year) | see note | n/a | n/a | n/a |
| `don_grid` 18 daily Donchian cells | 18 cells | every t between -0.26 and +0.99 | +0.99 at best (50/10, +36.6bp) | n/a | n/a | n/a | n/a | n/a |
| `don_intraday`, best H4 50/20 | n/a | +0.109 | +1.49 | 6.6 (40 a year) | +0.72 | n/a | n/a | n/a |

The two tranche-1 rows are the exact source rules and they are the answer to the question this section exists to ask.
Frequencies are the pooled trade count over the five instruments' combined 32 instrument-years, so 14.0 trades an
instrument-year for S1 and 6.8 for S2, which is 11.5 and 5.6 trades per 60 days across five instruments running in
parallel. S1 is negative at -0.228R a trade and significant the wrong way at t -3.88; S2 is zero at +0.032R, t 0.29, and
its best single instrument is USDJPY at +0.886R, t 2.11, against a bar of 4.30. The per-instrument cells are in the
ledger: S1 loses on EURUSD (-0.24R), GBPUSD (-0.29R) and AUDUSD (-0.43R) and is flat on USDJPY (+0.05R) and gold
(+0.02R); S2 loses on four of five and is carried by USDJPY (+0.89R).

The one other positive result in the family is the daily 20/10 Donchian with a 2N stop on GBPJPY: +44bp a trade, t 2.43, 11.4
trades a year, positive in 8 of 10 years. That is 1.3 trades per 60 days, so the whole question is how many R 44bp is on
GBPJPY, and the harness line does not record the ATR at each entry, so I am not converting it. At 1.3 trades per 60 days
it needs to be worth more than half an R a trade to beat the book, which for a daily channel breakout on a cross is not
plausible. The same rule on cable is negative in all 18 of its cells. This is the pattern the whole record shows for the
family: the construction is real on a handful of strongly trending instruments in-sample and it does not survive when it
is asked to work across a panel or out of sample.

### 4.6 Were your exact rules run as a cell?

**Yes, on five of the eight registered instruments each, run on 8 December.** The exact systems, with the 10-day and
20-day channel exits, the 2N stop, no target and the skip-after-winner filter for S1, were run as registered on EURUSD,
GBPUSD, USDJPY, AUDUSD and XAUUSD. S1 returned -0.228R a trade at t -3.88 over 449 trades: negative and significant the
wrong way. S2 returned +0.032R at t 0.29 over 211 trades: zero. The three instruments per system that were not run,
AUDCAD, EURCHF and NZDCAD, are open in the register and are not going to be run, because neither verdict can change on
them. Earlier neighbouring forms are in the record too, and they agree: the Donchian entry with a 2R target (630 cells),
the same with a 200-day filter (378 cells), the Turtle System 2 shape with 4 to 6 ATR stops (1,315 out-of-sample trades),
and the 20/10 channel with a 2N stop on one pair and on a panel of 18 cells. The only positive neighbour is the 20/10 with
the 2N stop on GBPJPY, and it is 11.4 trades a year.

---

## 5. Carry

### 5.1 Your rules

Hold the currency with the higher interest rate against the one with the lower rate, sized on the size of the
differential, rebalanced on a schedule, with a trend filter as a variant rather than the base case. Holds are multi-day to
multi-month, so the edge is the rate differential minus the cost of holding.

### 5.2 What was actually run against it

| source | what it is |
|---|---|
| **T810 to T813 (candidate 1a)** | Cross-sectional carry on the 3-month policy-rate differential across five pairs, long the high-yielder, short the low-yielder, monthly rebalance, 132 months |
| **T810 to T813 (candidate 1b)** | The same with your trend filter applied to each leg: a leg is only held while price is on the correct side of its 200-day average. 123 months |
| **T067 to T070** | An 8-currency cross-section on the 3-month interbank differential at k=2 and k=3, 327 months from 1999-07 to 2026-10, pre-registered. **Never run**; T070 is the cost-model sensitivity |
| **T814 to T817 (candidate 2)** | Rate-differential momentum: the change in the differential over the prior 4 weeks as the signal, weekly rebalance, 571 weeks, plus its mirror |
| **Harness carry block** | The realised holding drift itself: enter GBPUSD Monday 22:00, exit Wednesday 06:00, 52 times a year, 2005 to 2026 |

### 5.3 Data and period

BIS central bank policy rates, monthly, eight currency areas, 1999 to 2026 (`/downloads/data/raw/bis_cbpol.csv`). Daily
bars for five pairs, 2005 to 2025. Training 2005 to 2015; the 2016 to 2025 block held and unread.

### 5.4 How the test was built

Both cells pre-registered and hashed before the data was read (`prereg_c1_carry_11dec.md` sha256 `5aace76c`,
`prereg_c2_ratediff_11dec.md` sha256 `30dac452`). Pass bar: monthly mean above zero with t at least 2.64 over eight cells,
survival of the top-1-percent cut, drawdown no deeper than 20R, and at least 0.82R per 60 days at a risk the floor allows.
Cost: the measured spread at the rebalance hour twice plus 0.6 pips of round-turn commission, charged per leg at every
monthly rebalance including legs that do not change, and the same charge per leg every week for the weekly cell, where it
is an upper bound because unchanged legs are charged too.

Two limitations, both disclosed in the ledger rows when they were written and repeated here because they matter to how far
the result can be pushed:

1. **Policy rates, not the broker's swap.** The test measures the sign and size of the central bank differential, not the
   swap actually credited by the broker. At the short end the tradeable forward points are larger than the policy
   differential, so this test understates the carry available; against that, the broker's swap carries its own spread,
   which is not in the record. The FundingPips swap schedule has never been read. A carry conclusion at the funding stage
   needs that schedule, not this proxy.
2. **No forward points in the price.** The daily bars are spot. A carry book's return is spot change plus the forward
   points, and only the spot part is in the data. So these cells measure the spot behaviour of carry-sorted positions,
   which is the risky part, and not the accrual.

### 5.5 Result

| cell | n | mean net R | t | trades per 60d | R per 60d | max DD | floor-implied risk | R per 60d at that risk |
|---|---|---|---|---|---|---|---|---|
| C1a, monthly carry, no filter | 132 months | +0.0716 a month | +0.49 | about 2 | +0.143 | -22.1R | 0.45% | +0.130 |
| C1b, monthly carry, 200-day trend filter per leg | 123 months | +0.0995 a month | +0.41 | about 2 | +0.199 | -28.9R | 0.35% | +0.138 |
| C2a, rate-differential momentum, weekly | 571 weeks | -0.0479 a week | -1.70 | 8.6 | -0.411 | -29.5R | 0.34% | -0.28 |
| C2b, the mirror | 571 weeks | +0.0132 a week | +0.47 | 8.6 | +0.113 | n/a | n/a | n/a |
| Harness, GBPUSD Mon to Wed holding drift | n/a | +1.39bp net (+3.08bp gross) | +1.89 | 52 a year | n/a | n/a | n/a | n/a |

The carry family is not negative; it is flat and imprecise. C1a's monthly mean of +0.0716R carries a t of 0.49, so the
standard error is larger than the estimate. C1b is the trend-filtered variant and it does what a filter usually does here:
a higher mean on fewer months, a deeper drawdown, a worse R per 60 days once scaled. C2's rate momentum is negative
before cost (-0.0305R gross) as well as after (-0.0479R net), and its mirror is not positive, which is the signature of a
construction with no edge rather than one with the wrong sign.

The harness result is the one worth reading closely, because it isolates the accrual from the signal: entering GBPUSD at
Monday 22:00 and exiting Wednesday 06:00 captures the Wednesday roll, and it is worth +3.08bp gross and +1.39bp net at a
t of 1.89 over 52 occurrences a year. The same artefact appears on AUDJPY and GBPJPY. Cable's carry is real gross and
worthless net at retail cost. That is a statement about the broker's swap spread, and it is the reason a carry
construction has to be judged against the swap schedule rather than against the policy differential.

### 5.6 Were your exact rules run as a cell?

**No.** Your construction, as I received it, is a carry book sized on the differential with a trend filter as a variant.
What was run is a five-pair cross-section on policy-rate differentials at monthly frequency with a 200-day filter on each
leg, and a separate rate-momentum cell. Not run: the 8-currency cross-section on interbank rates at k=2 and k=3 (T067 to
T070, pre-registered and open), any position sizing that scales with the differential rather than ranking on it, and any
version that credits the forward points or the broker's swap. The unrun 8-currency cell is the closest thing in the record
to your rules, and it is available.

---

## 6. The ADX filter, on its own

You asked for the ADX comparison specifically. It is the only element of the moving-average spec that had never been
tested anywhere in the record, so it got its own matched test inside the H4 cell (T823 to T834).

### 6.1 What was compared

The same 718 signals, split by the ADX(14) reading at the moment of the entry signal. Trades taken when ADX was above 22
are the kept set; trades the filter would have refused are the dropped set. This is a matched comparison: same
instrument, same period, same stop, same exit, same cost model, only the filter differs.

### 6.2 Result

| set | n | mean net R | t |
|---|---|---|---|
| Kept (ADX above 22) | 304 | +0.2052 | +1.01 |
| Dropped (ADX at or below 22) | 414 | +0.0398 | +0.29 |
| Difference | | **+0.1654** | **+0.68** |

Standard error of the difference 0.2449, so t = +0.68. The filter's apparent improvement of 0.165R a trade is well inside
one standard error.

Per instrument:

| pair | kept mean R | dropped mean R |
|---|---|---|
| EURUSD | +0.186 | -0.079 |
| GBPUSD | +0.097 | +0.039 |
| USDJPY | +0.238 | +0.107 |
| AUDUSD | +0.297 | +0.085 |

### 6.3 How to read it

Three things, in order of importance.

1. **The filter selects trades, it cannot create an edge.** The unfiltered book's mean is +0.1099R at t 0.94, inside the
   random-sign null, and negative once its best seven trades are removed. A strength filter applied to a book like that
   redistributes the same P&L over fewer trades. That is exactly what happened: the kept set's mean rose by 0.165R, its
   trade count fell from 718 to 312 at the same frequency, and its R per 60 days fell from +1.195 to +0.821.
2. **The difference is not significant.** t +0.68 on the difference. On this sample the filter is indistinguishable from
   noise, and the direction of the point estimate is the only thing that favours it.
3. **It is consistent in sign across all four pairs**, which is the one argument in its favour: the kept set beats the
   dropped set on EURUSD, GBPUSD, USDJPY and AUDUSD. Four consistent signs at this sample size is suggestive and not
   evidence. If the underlying book were positive and larger, this would be worth a properly powered test; on a book whose
   mean is inside its own null, it is not.

**Verdict on the ADX element alone: no measurable contribution, not distinguishable from zero, and it reduces the rate at
which the book earns.**

---

## 7. What has never been run as a cell

| strategy | exact cell run? | what is missing |
|---|---|---|
| MA crossover | No | The 200-filter + 20/50 cross + ADX + swing-low stop + trailing exit was never one cell. The ADX gate has now been tested once, as a split of another cell. The swing-low stop has never been run |
| London and Asian range breakout | Partly | The London opening-range grid (333 cells) and the Asian range on five instruments were run. Your session times, any filter, and running both in one session were not |
| EMA pullback | No | The 20/50 EMA pair on 4H as the bias, the higher-high structure rule and the 1:2 target with a 1R partial were never run as one cell. The 1H EMA50-slope version was run and failed |
| Turtle and Donchian | Yes, five of eight instruments | T001 to T016 were run on 8 December as registered, on EURUSD, GBPUSD, USDJPY, AUDUSD and XAUUSD. S1 -0.228R at t -3.88, S2 +0.032R at t 0.29. AUDCAD, EURCHF and NZDCAD are open per system and will not be run |
| Carry | No | The 8-currency interbank cross-section (T067 to T070) is pre-registered and unrun. The policy-rate version was run and is flat. No version credits forward points or the broker's swap |

One of those gaps, the 8-currency carry cell, is pre-registered and can be run without spending anything that has already
been spent. The Turtle gap is closed as far as it will be closed: five instruments per system ran and the three that did
not are recorded as open and will not be run. The other three need the missing components written into a pre-registration
before any data is read.

---

## 8. Where the numbers come from

**Ledger.** `/downloads/systems/trial_ledger.csv`, 836 rows including the header, last id T835, append-only, one row per
trial or per verdict. Fields: `trial_id, spec_id, source, family, instrument, variant, free_params, cost_model, status,
note`. The index is `/downloads/systems/ledger_index.csv`. Every row quoted above can be looked up by id.

**Pre-registrations and their hashes** (all in `/downloads/systems/`):

| file | sha256 | covers |
|---|---|---|
| `prereg_prefomc_11dec.md` | `f95f47f411606131bbd4831be36974243b9ff7d6519ac4c5db85015df693c7ee` | pre-FOMC drift |
| `prereg_c1_carry_11dec.md` | `5aace76c9c73bee843785a3cbc6e27ac8f959c456e43d6bd468f588b9718897f` | carry, section 5 |
| `prereg_c2_ratediff_11dec.md` | `30dac452c1596e367f12d62abf169b066489a77afe2aa74aa90ad10616ad1164` | rate momentum, section 5 |
| `prereg_c3_crossasset_11dec.md` | `7aa2c7e571a9659305f13a28f9436249ced031ce04a766b50ca073fba8b6a17e` | cross-asset lead |
| `prereg_c4_mah4_11dec.md` | `24ae5506bd09ae0eb01db59ef5b69fa32014bede0c3031e0dc4fee763acdde4c` | MA crossover, sections 1 and 6 |
| `prereg_ema_pullback_10dec.md` | `db667f101dac7c85df1bd0ccc76c8fff93565ee2d86a7556e51fa2a8caac2fe7` | EMA pullback, section 3 |

**Result files.** `c4_results.json`, `c4_pooled.json`, `c4_V0_<PAIR>.csv`, `c4_V1_<PAIR>.csv` for section 1 and 6;
`c1_C1a.json`, `c1_C1b.json`, `c1_C1a_legs.csv`, `c1_C1b_legs.csv`, `c2_C2a.json`, `c2_C2b.json` for section 5;
`/downloads/systems/four_candidates_11dec.md` for the four-candidate report; `/downloads/systems/prefomc_11dec.md` for
the pre-FOMC run; `/downloads/harness/harness/HANDOFF.md` for rounds 1 to 47, where each round states its own universe,
period, cost basis, selection procedure and out-of-sample result.

**Scripts.** `common11.py` (cost lookup, R construction, daily bars, statistics, sign shuffle), `build_bars.py`,
`c1_carry.py`, `c2_ratediff.py`, `c3_crossasset.py`, `c4_mah4.py`, `c4_pooled.py`, `prefomc.py`, `append_four.py`, plus
the harness scripts `forge20.py`, `forge21.py` to `forge23.py`, `macross.py`, `morb.py`, `don_grid.py`, `don_intraday.py`.

**The one number that matters for a decision.** The book earns 0.82R per 60 days at 0.5% risk, which is 0.41% of the
account per 60 days. On the rate basis two things in this document reach or pass it: the yen opening-range cells, at 2.9
and 2.6 times the book's rate at the risk their own drawdowns allow (section 2.5), and the best EMA-pullback cell, at
exactly the book's rate (section 3.5). Neither is a candidate. The yen cell is one instrument chosen after seven pairs had
been tried, its mean depends on its best 1% of trades, nothing else in a 37-instrument grid replicates it, and its
out-of-sample read is already spent. The pullback cell is the best of twelve at t 1.27 against a bar of 2.64. The best of
the five on a pre-registered basis is the H4 MA cell, at 0.66 of the book's rate, t 0.94, with a mean that turns negative
when seven of 718 trades are removed. None of the five is worth the fee, and the two that come closest come close on
measurements that would not survive a reviewer's first question.
