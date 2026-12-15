# Five candidates: ledger overlap, data on disk, and the gate

11 Dec 2026. Scope and feasibility before any run. No test has been started. Nothing in this file is a
result for a new candidate; every number quoted from the ledger is labelled with its row.

## 1. What the five candidates are, and what the ledger already says

| # | candidate | ledger status | rows |
|---|---|---|---|
| 1 | Session-open breakout basket, 15-30 min range, fixed 1:2 target, time stop, on EURUSD, GBPUSD, XAUUSD, US30, NAS100 | **Already run, including the 1:2 target exit**, on EURUSD, GBPUSD, AUDUSD, USDJPY and XAUUSD. Fails his own drawdown gate on every FX major. US30 has no minute data. | T150-T190 (50 rows, 10 variants x 5 instruments); T543 (126 cells); T549 (333 cells, 37 instruments); T548 (108 cells) |
| 2 | Intraday trend pullback: 1H EMA slope sets direction, 5-15 min pullback to VWAP or MA, fixed R exit | **Genuinely untested as a form, with one hard constraint on the entry timeframe.** T723 states "Form (b), higher timeframe direction with a lower timeframe entry, has no row", and in the same breath forbids a sub-hourly entry: the spread table is an hourly mean by London hour, so an hourly entry is legitimate and a sub-hourly one is already tested and dead. | T723 (gap and constraint), T619 (five-minute stretched clock, 36 cells, all negative after cost), T636, T548 |
| 3 | RSI(2) or VWAP overshoot on index CFDs, exit at VWAP | **Closed 10 December.** Pre-screen passed, then a frozen hashed holdout rejected it on its own registered metric. | T537 (pre-screen), T538, T539 (survival), **T754** (rejection), T756, T759 (inference corrected, verdict unchanged) |
| 4 | Gold volatility expansion: compression (narrow BB or ATR percentile), break and retest | **Mechanism never tested.** One documented lead exists and was never followed: the quietest quintile of prior-day-range/ATR20 was positive in both halves on the gold opening range. It was one bucket of five chosen after the fact. The cost wall on gold is the binding problem, not the signal. | T523 (quintile ladder); T508-T514, T519, T150-T190 (gold breakouts, all dead on cost) |
| 5 | One rule set across many liquid pairs, correlated exposure capped | **This is T549.** One rule set, 37 instruments, 333 cells, dead as a family except the yen plateau. The six-pair widening decision was closed on floor normalisation. | T549; six-pair closure; T543 |

### 1a. Candidate 1 in detail, because it is the one he will expect to be new

The session-range-breakout family ran exactly his construction: opening range of 30 or 60 minutes, entry
at the range extreme, stop at the opposite extreme, and both a **fixed 2R target** and a time exit, on
AUDUSD, EURUSD, GBPUSD, USDJPY and XAUUSD. The 2R rows, all-in net of cost:

| row | instrument | cell | n | gross R | net R | t | max DD in R | halves |
|---|---|---|---|---|---|---|---|---|
| T162 | EURUSD | r30 range 2R | 1,592 | +0.073 | **+0.064** | 1.91 | -38.0 | -0.01 / +0.13 |
| T163 | GBPUSD | r30 range 2R | 1,586 | +0.060 | +0.046 | 1.37 | -31.9 | +0.03 / +0.07 |
| T183 | GBPUSD | r60 range 2R | 1,596 | +0.067 | +0.057 | 1.84 | -23.2 | +0.07 / +0.04 |
| T182 | EURUSD | r60 range 2R | 1,609 | -0.001 | -0.008 | -0.26 | -56.5 | -0.05 / +0.03 |
| T165 | XAUUSD | r30 range 2R | 1,504 | +0.091 | **-0.430** | -11.53 | -659.1 | -0.45 / -0.41 |
| T185 | XAUUSD | r60 range 2R | 1,537 | +0.048 | -0.327 | -9.62 | -507.7 | -0.34 / -0.31 |

Three things follow, and the first two are arithmetic rather than judgement.

**It fails his first gate as measured.** His rule is 10% divided by the max drawdown in R must be at least
0.5% per R, so the max drawdown must be 20R or less. EURUSD r30 is -38.0R, which gives 0.26% per R.
GBPUSD r30 is -31.9R, 0.31%. GBPUSD r60 is -23.2R, 0.43%. Every FX major fails. Gold is an order of
magnitude past the gate at -507R to -659R.

**Gold is a cost problem, not a signal problem.** Gross is positive on both gold 2R cells, +0.091R and
+0.048R, and the round turn is 0.055 to 0.068R (T514), so net is -0.43R and -0.33R. Any gold construction
that takes a stop of roughly one range has to clear about 0.06R before it starts, and no gold breakout row
in the ledger does.

**The best cell is not a result.** EURUSD r30 2R at +0.064R with t 1.91 against a programme bar of 4.3,
with a negative first half (-0.01) and all of its edge in the second half (+0.13), is a cell that fails the
bar and is unstable across halves.

The basket part is new in presentation only. It also makes the drawdown gate worse, not better, because
correlated instruments add R at the same time; the 50-trade floor and the 20R drawdown ceiling pull in
opposite directions.

## 2. Data on disk, checked before any design

Every instrument below was read from `/downloads/data/m1_*_utc.npz` and its first and last bar and 2015-2024
bar count computed directly. Bars are UTC M1, `t` int64 epoch seconds.

| instrument | first bar | last bar | bars 2015-2024 |
|---|---|---|---|
| EURUSD | 2005-01-03 | 2025-12-31 | 3,671,080 |
| GBPUSD | 2005-01-03 | 2025-12-31 | 3,670,735 |
| USDJPY | 2005-01-03 | 2025-12-31 | 3,668,859 |
| XAUUSD | 2009-03-15 | 2025-12-31 | 3,490,436 |
| NSXUSD (NAS100) | 2010-11-14 | 2025-12-31 | 3,363,042 |
| SPXUSD (SPX500) | 2010-11-14 | 2025-12-31 | 3,039,802 |
| GRXEUR (GER40) | 2010-11-15 | 2025-12-31 | 2,316,807 |
| UKXGBP (FTSE100) | 2010-11-15 | 2025-12-31 | 2,783,935 |
| JPXJPY (JP225) | 2010-11-14 | 2025-12-31 | 2,894,175 |
| ETXEUR (STX50) | 2010-11-15 | **2019-02-01** | dead after 2019 |
| WTIUSD | 2010-11-15 | **2023-12-01** | dead after 2023 |

Corrections to two things I was told, both material:

- **FX minute data is 2005 to 2025, not 2015 to 2024.** The parent's brief said 2015-2024. It is wrong, and
  it matters: a fixed split with a usable validation block fits inside 2005-2015 without touching the
  reserved window.
- **US30 has no minute history on disk.** There is no Dow series among the 38 panels. I am not substituting
  SPX500 for it. Candidate 1's US30 leg cannot be tested and should be dropped from the basket rather than
  proxied. NAS100, SPX500, GER40, FTSE100 and JP225 are present and start in November 2010.

Cost to charge, from the measured FundingPips table at T545 rather than the sweep's upper bound: US30
0.28bp, NAS100 0.38bp live against a 1.15bp weekly average, SPX500 about 0.83bp unconfirmed, gold 0.55bp
London and 0.72bp weekly, cable 0.59, USDJPY 0.56, GBPJPY 0.91. The old sweep charged one index point and
$0.2883 an ounce, which T545 states is 1.8x to 2.9x the measured cost. Doubling for the stress arm is on
top of the measured figure, not on top of the old bound.

## 3. His gate, part by part

| gate item | how it is computed | what it needs |
|---|---|---|
| Minute-level floating drawdown | max drawdown of the R path computed on M1 bar extremes inside each trade, then 10% divided by that number in R must be at least 0.5% per R, so max DD in R must be 20R or less | M1 path for every instrument, which we have |
| At least 50 trades per 60 days | count of entries divided by the number of 60-calendar-day windows | A once-a-day opening range on one instrument produces at most about 43 entries in 60 calendar days, because there are only 43 weekdays. **The 50 floor cannot be met by a single-instrument daily construction.** It forces either a basket or a construction with several signals a day |
| Cost at real and doubled | measured spread per instrument at the hour of the trade, plus commission, then the same again at 2x | per-instrument measured spreads above; FX hourly spread table for the hour-of-day effect |
| Top 1% removed | delete the best 1% of trades by R and re-run the expectancy | nothing beyond the trade list |
| Fixed out-of-sample split, every variant counted | pre-register the split and the cell count before the run; report the count in the result | the pre-registration, written first |
| Rolling 60-day starts, pass rate, floor breach, clustering by year | simulate a start on every calendar day, report pass, floor breach, timeout, and the year distribution of passes | the R series and the FundingPips rules: +8% then +5%, 10% static floor, 3% or 5% daily of the higher of opening balance or equity |
| Correlation check across the basket on the same days | daily R correlation matrix and the share of days two instruments both trade | the per-instrument daily R series |

### The arithmetic his target implies

16R in 60 days at 0.5% per R. At 50 trades that is +0.32R per trade net. At a 1:2 target with a cost of
0.06R, expectancy is 3w - 1 - 0.06, so a 46% win rate is needed. At the doubled cost of 0.12R it is 48%.
For comparison, the best 2R cell in the ledger is +0.064R net (T162), roughly a fifth of the +0.32R his target needs, and it does not hold across halves.

At 50 trades a year that is not close; at 50 trades per 60 days the book has to be a basket or a
higher-frequency construction. This is the same wall the programme already hit from the other side: 16R per
60 days is roughly twenty times the current book's expectancy per unit time.

## 4. The window

2016-2025 stays reserved. It has been read 116 to 337 times depending on the parsing rule, it cannot serve
as confirmation, and reusing it needs his explicit word, which he has not given.

So the test structure for anything new is: **development 2005-2011, validation 2012-2015**, fixed and
hashed before the run, with the 2016-2025 block untouched and named as the only block that could confirm,
pending his authorisation. For the index instruments the same split becomes development 2010-2013 and
validation 2014-2015, because the data starts in November 2010, and I will say so in the pre-registration
rather than quietly shortening the sample.

A verdict from 2005-2015 is a development verdict. It is not a confirmation, and it will not be reported
as one.

### One exception worth knowing, because it changes what confirmation is possible

There is a class of data that has not been read and is not reserved: daily index history. T754 ran the
RSI(2) holdout on 1985-10-01 to 2005-12-31 and T540 ran the Nasdaq Composite back to 1971. So for a
**daily** index mechanism there is a genuinely untouched block in the pre-1985 record, and a mechanism
registered on it could carry a confirmatory verdict without touching anything reserved.

That does not help the five candidates as written, because they are all intraday, and our minute history
for the indices starts in November 2010. It does mean the programme is not entirely without a clean test
bed: it has one, on daily index data, and it has none on intraday FX. If he wants a confirmable result
rather than a development one, that is the trade to make explicit.

## 5. What I propose to run, and what I will not

| candidate | decision | why |
|---|---|---|
| 1 Session-open breakout basket | **Not re-run, except four new cells**: NAS100 and SPX500 at 30 and 60 minutes with the 2R target, because the index rows in T543/T549 used stop-at-opposite-extreme with 15/16/17 London time exits and never a 2R target. US30 dropped, no data. | The FX and gold cells exist and fail his drawdown gate as measured. Re-running them would be a repeat, not a test |
| 2 Intraday trend pullback | **Run, at an hourly entry, not 5-15 minutes.** This is the only one of the five with no ledger row against it, and the ledger says so itself. The entry timeframe change is forced by T723's cost constraint and must be documented as a change, per his own rule on specification changes. | Pre-register: 1H EMA slope sets direction, pullback to VWAP or EMA20 read on the same hourly bars, entry on the pullback close, stop beyond the swing, fixed 2R target, time stop at the session close. Cells: 3 instruments (EURUSD, GBPUSD, XAUUSD) x 2 pullback references x 2 target multiples (2R and 3R) = 12 cells, and the index set as a separate family only if the FX cells survive. Hourly entry also fixes the trade-count question, since several signals a day are possible without going below the resolution the spread table can charge |
| 3 RSI(2) index reversion | **Not run.** | Closed at T754 on a frozen, hashed holdout that was not the reserved window: 1985-10-01 to 2005-12-31, 546 non-overlapping trades, -0.351bp a day at 0.5bp cost, t -0.27 plain, -0.27 Newey-West, -0.25 bootstrap, against a 4.3 bar stated before the run. T759 restated the inference figures and left the verdict unchanged |
| 4 Gold compression expansion | **Pre-register as a separate experiment**, not as a repair of the gold breakout. The compression filter is the mechanism, and the ledger already has the one lead: the quietest quintile was positive in both halves at T523. | If it is run, it must state that the quintile was chosen after seeing the ladder, that it is one bucket of five, and that the gold round turn of 0.06R is the thing it has to beat. If the gross edge stays at +0.03R there is nothing to find |
| 5 Multi-instrument grid | **Not run as a grid.** | T549 already ran one rule set across 37 instruments and it is dead as a family except the yen plateau. Pooling instruments into one cell is forbidden by standing instruction, so the only honest form is separate cells, which is what T549 did |

## 6. Open questions for him, not for me to decide

1. US30 has no minute data. Drop it from the basket, or buy the data. I will not proxy it with SPX500.
2. The 50-trade floor cannot be met by any single-instrument daily construction. It requires a basket, which
   raises the drawdown in R against the 20R ceiling. He should know those two gate items pull against each
   other before either is applied.
3. Confirmation, as opposed to development, needs a block of data that has never been read. The only
   candidate is 2016-2025, which is reserved. Development on 2005-2015 can tell him whether a mechanism is
   worth his money. It cannot tell him it works.

## Sources

- `/downloads/systems/trial_ledger.csv`, 764 rows, T001 to T764.
- `/downloads/data/m1_*_utc.npz`, 38 instruments, first and last bar read directly.
- Rows quoted: T150-T190, T162, T163, T165, T182, T183, T185, T508-T514, T519, T523, T537, T538, T539, T543,
  T545, T548, T549, T569, T636, T723.
- Cost: T545, T527.
