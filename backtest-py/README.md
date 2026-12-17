# Monday long - Python backtest (backtesting.py)

EURUSD, long only, one position at a time, at most one entry per week.

This is the same strategy the MT5 EA (`../mt5-ea/`) implements, run on a
self-contained data file with `backtesting.py` so the broker is out of the
equation: same data, same costs, same arithmetic on both sides, plus an equity
curve and a trade log.

## Files

| file | what it is |
| --- | --- |
| `backtesting_monday_long.py` | the strategy, the backtest, the summary and the challenge simulation |
| `eurusd_5m_2011_2025.csv` | EURUSD 5-minute bars, 2011-01-02 17:00 to 2025-12-31 16:55, 1,109,564 rows (52 MB) |
| `requirements.txt` | pinned versions |
| `trades_week_open.csv` | trade-by-trade output of the default run (782 rows), committed as evidence |
| `run_output.txt` | verbatim output of `python backtesting_monday_long.py --sensitivity` |

## Run it

On a clean machine with Python 3.10+:

```
pip install -r requirements.txt
python backtesting_monday_long.py
```

Nothing is downloaded. The script defaults to the CSV shipped beside it.

Options:

```
python backtesting_monday_long.py --entry monday_close --exit time --hold-days 4
python backtesting_monday_long.py --cost 2.5
python backtesting_monday_long.py --sensitivity          # 1.0, 1.8 and 2.5 pips
python backtesting_monday_long.py --trades-csv my.csv
python backtesting_monday_long.py --data path/to/other.csv
```

Plot (not committed: the HTML is 46 MB for this sample):

```
python backtesting_monday_long.py --plot plot.html
```

## The rules

* **Entry** at the first bar of the new trading week (Sunday 17:00 New York
  open in this data). `--entry monday_close` enters at the close of the Monday
  bar instead.
* **Stop** 30 pips below the entry fill, **target** 30 pips above it, both
  attached to the entry as bracket orders rather than managed in a loop.
* **Time exit**: if neither barrier is touched, close at the Friday session
  close. `--exit time --hold-days 4` closes at the close of the 4th trading day
  after the entry day instead.
* **Size**: 1% of equity risked per trade, `size = equity * 0.01 / 30 pips`.
* One entry per week, one position at a time.

## Costs, and exactly how 1.8 pips is mapped

`backtesting.py` applies `spread` and `commission` **twice**, once at entry and
once at exit. The 1.8 pip round trip is therefore split per side:

| component | per side | round trip | how it is applied |
| --- | --- | --- | --- |
| `spread` | 0.50 pip | 1.00 pip | fraction of price, `0.00005 / 1.10` (anchored at 1.10), applied to the entry fill and to the exit fill |
| `commission` | 0.40 pip | 0.80 pip | callable, `abs(size) * 0.00004` in cash per side |

Total 1.8 pips. The spread part drifts with the price level (1.8 pips at 1.10
becomes 1.72 pips at 1.05, 1.88 at 1.15); the commission part does not. If your
own engine charges the whole 1.8 pips as one spread, the numbers will differ by
that drift, which is under 0.1 pip per trade across this sample.

`--cost` rescales both parts proportionally. `--sensitivity` prints 1.0, 1.8 and
2.5 pips side by side.

## Output on the shipped data (2011-2025, 1.8 pips)

```
trades                   : 782
win rate                 : 53.1%  (415 wins)
avg R per trade (gross)  : +0.095
avg R per trade (net)    : +0.035
avg pips per trade (gross): +2.85
avg pips per trade (net) : +1.05
avg holding period       : 14.7 hours (0.61 days)
exit reasons             : target 415 (53.1%), stop 361 (46.2%), time 6 (0.8%)
final equity             : 12,620.31 (+26.20%)
max drawdown             : -35.99%
buy & hold return        : -11.98%
two-phase challenge      : phase 1 77.0%, phase 2 given phase 1 90.5%, joint 69.7%
```

Cost sensitivity on the same data:

| cost (pips) | trades | win % | pips/trade | R net | final equity | joint pass |
| --- | --- | --- | --- | --- | --- | --- |
| 1.0 | 782 | 53.6% | +1.71 | +0.057 | 15,013 | 70.7% |
| 1.8 | 782 | 53.1% | +1.05 | +0.035 | 12,620 | 69.7% |
| 2.5 | 782 | 52.4% | +0.36 | +0.012 | 10,562 | 67.3% |

## Read this before believing the 2011-2025 numbers

The shipped window is the favourable half of the history. The same script on
2001-2025 (data not shipped: 90 MB) gives:

| sample | trades | win % | gross pips/trade | net pips/trade | final equity | joint pass |
| --- | --- | --- | --- | --- | --- | --- |
| 2001-2025 | 1,302 | 49.4% | +0.64 | -1.16 | 5,654 (-43%) | 42.1% |
| 2011-2025 (shipped) | 782 | 53.1% | +2.85 | +1.05 | 12,620 (+26%) | 69.7% |
| 2015-2025 | 574 | 56.1% | +4.67 | +2.87 | - | - |

Over the full history the edge is a coin flip that costs eat. Over the last
fifteen years it is positive and the drawdown is still 36%. That split is the
honest description of this strategy, and it matches the earlier simulation,
which found 0.6% joint pass on 2001-2013 against 66.8% on 2014-2025.

Alternative mode (`--entry monday_close --exit time --hold-days 4`), same data,
same costs:

| sample | trades | win % | gross pips/trade | net pips/trade | final equity | joint pass |
| --- | --- | --- | --- | --- | --- | --- |
| 2001-2025 | 1,301 | 48.0% | -0.21 | -2.01 | 3,915 (-61%) | 0.7% |
| 2011-2025 (shipped) | 783 | 47.9% | -0.27 | -2.07 | 5,604 (-44%) | 1.1% |

The Monday-close entry is worse than the first-tick entry on every measure,
which is what the earlier simulation found too.

## Data

* Source: HistData.com free 1-minute ASCII quotes for EURUSD, one file per year,
  concatenated and resampled to 5 minutes. Timestamps are the vendor's Eastern
  Standard Time with no daylight-saving shift, so the week opens at 17:00
  Sunday all year.
* 5-minute bars, not 1-minute: 1-minute over fifteen years is about 270 MB as a
  CSV, over GitHub's 100 MB per-file limit. Five minutes keeps it at 52 MB.
* The bar size does not move the answer. On 2015-2025, 1-minute and 5-minute
  bars give the same result: 574 trades, 56.1% win rate, +4.67 versus +4.64
  gross pips per trade. With 30 pip barriers a 5-minute bar rarely hides a
  barrier the 1-minute bars would have caught first.
* `Volume` is not in the file; `backtesting.py` fills it with NaN and nothing
  uses it.

## Where backtesting.py forced a deviation from the specification

1. **Fill timing.** `backtesting.py` fills a market order at the *next* bar's
   open, so entry orders are placed on the last bar before the week starts,
   which fills at the true first bar of the week. Session-close exits are placed
   one bar before the last bar of the session, so they fill at that last bar's
   open: one 5-minute bar before the close, never across the weekend gap. This
   affects the 0.8% of trades that reach a time exit.
2. **Bracket prices.** `backtesting.py` takes absolute stop and target prices, so
   the script reads the next bar's open (the price the order will fill at) and
   attaches the bracket to it. That is what a broker does at fill; it is not a
   decision input.
3. **Order type.** The entry is sent as a limit at that same next open rather
   than a plain market order, because `backtesting.py` rejects a bracket whose
   target sits on the wrong side of the current price, which happens when the
   week opens beyond a 30 pip gap. A limit at the open always fills at the open,
   so the behaviour is identical and the gap case is handled.
4. **Same-bar barriers.** On 3 entries (2015-01-04, 2016-12-04, 2020-03-15) the
   week opened with a gap wide enough that both the stop and the target sat
   inside the entry bar. `backtesting.py` will not resolve stop-before-target
   inside one bar and defers the barrier to the next bar, warning that the
   trade is "somewhat dubious". The script counts these and prints the count.
5. **Stop-before-target inside a bar.** When one bar touches both barriers,
   `backtesting.py` processes the stop first, which is the conservative
   assumption and matches the simulation.

## Challenge simulation

8% then 5%, static 10% floor, 1% risk per trade, started from every possible
trade index rather than only the first. Phase 1 passes when equity reaches
+8% before falling to -10%; phase 2 then runs from the balance at that moment,
needing +5% before -10% of that balance. Joint = phase 2 passes / all start
indices. It is computed from the net R of each trade, so it inherits the cost
assumption: on the Monday-close variant, gross R gives 13.6% joint against 0.7%
net, so treat the challenge figure as a function of the cost model, not as a
property of the strategy alone.
