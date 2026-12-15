# The time constraint, and what intraday data the replication would need

8 December 2026. Items 1 and 2 of the approved work. Item 1 is finished and reported here. Item 2
is a coverage audit only: **the experiment is not defined and nothing has been run**. It needs a
decision from him on the data position and the session mapping before a preregistration can be
written.

---

## 1. Pass by day, under both phase conventions

**Basis.** Monthly start dates, 2005-2025, filtered book at the frozen 0.9074 cut, 0.75% of equity
per daily standard deviation divided by the 2005-2025 daily sd of 1.7366R, 3% daily limit, 10%
static floor, both phases. Horizons are 43, 64, 86, 129 and 179 business days, which are 60, 90,
120, 180 and 250 calendar days at this book's 261 trading days a year.

Start set is restricted to the **244** monthly starts that have a full 179-business-day runway, so
every horizon is measured on the same starts. That is why the 60-day row reads 7.8% here against
the 7.6% in the record: the last six 2025 starts, all of which pass 0%, are excluded by the runway
restriction.

| calendar days | business days | fresh account, pass | 95% CI | still open | median bd to pass | median calendar | continuous floor, pass | 95% CI | still open | median bd to pass | median calendar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 43 | 7.8% | [4.1,11.5] | 92.2% | 33 | 44 | 11.9% | [7.8,15.9] | 88.1% | 33 | 44 |
| 90 | 64 | 25.4% | [18.4,31.4] | 74.6% | 51 | 70 | 31.6% | [25.4,36.9] | 68.4% | 49 | 67 |
| 120 | 86 | 36.5% | [29.2,43.0] | 63.5% | 55 | 76 | 41.4% | [35.2,47.5] | 58.6% | 53 | 74 |
| 180 | 129 | 57.8% | [50.8,63.9] | 42.2% | 71 | 98 | 61.1% | [54.7,67.1] | 38.9% | 62 | 85 |
| 250 | 179 | 79.5% | [70.3,87.3] | 20.5% | 94 | 130 | 81.6% | [72.9,88.9] | 18.4% | 83 | 114 |

**Where the 60-day wall actually is.** Completion time on the same book with no time limit, 229
starts, median and deciles in business days: 10th 48, 25th 64, **median 111**, 75th 163, 90th 212
under the fresh-account convention, and 10th 41, 25th 57, median 101, 75th 157, 90th 198 under the
continuous floor. In calendar days that is a median of about 155 and 141 respectively.

So the deadline sits **below the 10th percentile of completion time** in both conventions. The 60-day
window catches roughly the fastest tenth of the runs this book produces. It is not a wall that a
slightly better implementation gets over; it is a filter that selects the fast tail.

The curve is steep immediately after the deadline and flattens: fresh account 7.8% at 60 days,
25.4% at 90, 36.5% at 120, 57.8% at 180, 79.5% at 250. The first extra 30 days are worth more than
any three of the improvements in the optimisation list.

**The two conventions diverge most at short horizons**, which is exactly the horizon in question:
4.1 points apart at 60 days, 6.2 at 90, 4.9 at 120, 3.3 at 180, 2.1 at 250. The phase structure
matters most for fast runs, because a fresh Phase 2 floor is what stops a fast Phase 1 from
carrying through.

**What this does not say.** It does not say the objective should move. It describes the shape of
the time constraint the objective sits on, and stops there. The 60-day objective is his, and the
number above is the cost of it, not an argument against it.

---

## 2. Data coverage for the five named instruments

What is actually in the environment, checked file by file:

| instrument | intraday held | granularity | dates | rows | per-bar spread | daily held |
|---|---|---|---|---|---|---|
| EURUSD | yes | 15-minute | 2020-01-01 to 2026-03-30 | 155,456 | **yes**, `spread_pips` plus model and backtest variants | yes, 2001-2026 |
| EURGBP | **none** | - | - | - | - | derivable from the Fed H.10 matrix, 1971-2026 |
| GBPCHF | **none** | - | - | - | - | derivable from the Fed H.10 matrix, 1971-2026 |
| UK100 | **none** | - | - | - | - | FTSE 100 daily, 2001-2026 |
| GER40 | **none** | - | - | - | - | DAX daily, 2001-2026 |
| GBPUSD (incumbent) | yes | 1-minute | 2005-2025, yearly HistData archives | 3.85M bars | no, bid-only | yes |
| GBPJPY (incumbent) | yes | 1-minute | 2005-2025, yearly HistData archives | 3.88M bars | no, bid-only | yes |

**Corrections to the data position as described to me.** There is no EURGBP minute data in this
environment. The EURGBP work in the harness reads a daily JSON at `/downloads/data/fx/EURGBP_1d.json`,
and that file is not present either, so even the daily EURGBP series has to be rebuilt. GBPCHF has
no file of any kind; its daily history is derivable from the ten-currency H.10 matrix that is here
(1971-2026), which is a usable daily series for a range filter and useless for an opening range.
EURUSD is present but only from January 2020, so it covers 6.2 of the 20 years the frozen test
window needs. UK100 and GER40 have daily closes in the 35-market daily file and no intraday at all,
as he thought.

**What a pull would involve.** EURUSD, EURGBP and GBPCHF at minute granularity from 2005 is the same
shape of pull that produced the incumbent book, so it is feasible on the same route if the source is
still serving those years. It is three symbols times twenty-one years, roughly 4 million bars each.
The indices are a different problem: the source that supplied the incumbent FX minutes may not carry
index data at all, and I will not assume it does. That has to be checked before anything is promised.

**One asset worth naming.** The EURUSD and USDJPY 15-minute files carry a measured spread per bar,
not a modelled one. That is the closest thing to bid/ask in the environment, and it covers 2020-2026
only. It is a genuine improvement for the cost model in that window and it says nothing about
2005-2019.

---

## 3. Bid/ask: what exists and what does not

He asked for bid/ask tick data where available. Stated plainly:

- **Available**: per-bar measured spread, 15-minute, for EURUSD and USDJPY (2020-2026) and
  `spread_pips` for GBPUSD, AUDUSD and XAUUSD on the same files.
- **Not available**: any bid/ask or tick data for EURGBP, GBPCHF, UK100 or GER40, at any date.
- **Not available**: tick data for any instrument at any date. The incumbent book is built on
  bid-only minute bars, which is why its cost model is a constant per pair in basis points.

So the replication can use measured spreads for EURUSD 2020-2026 and a conservative constant
everywhere else, and it will say which was used for which instrument and window. It cannot be a
tick-level test, and I will not describe it as one. For the two indices a constant in basis points
taken from FX would flatter them badly, because index spreads are wider relative to their ranges.

---

## 4. The session mapping, stated before any run

The frozen strategy is a 08:00-09:00 Europe/London range on daily bars, a stop-entry at the range
extreme, a stop at the opposite extreme, and an exit at 16:00 London, with the prior day's range
over ATR20 as the filter. GBPUSD and GBPJPY are both 24-hour pairs with **no opening auction**, so
"the London open" in the incumbent book already means a clock time, not an opening print. That
matters for how the new instruments map.

- **EURUSD, EURGBP**: mapping unchanged. 08:00-09:00 London range, entry at the extreme, stop at the
  opposite extreme, exit 16:00, same filter. These are 24-hour pairs exactly like the incumbents, so
  this is the same object the strategy was fitted on, not an adaptation.
- **UK100**: the cash market opens at 08:00 London, which is the range start itself. The 08:00-09:00
  window is then the first cash hour including the opening auction. Defensible, but it is a
  different object: an auction plus the first hour rather than a slice of continuous trading.
- **GER40**: Xetra opens at 09:00 Frankfurt, which is 08:00 London. Same situation, plus a pre-open
  phase before it.
- **The choice of series changes the answer for both indices.** A cash index series has no bars
  before 08:00 London, so the range starts at the auction. A broker's near-24-hour CFD series does
  have earlier bars, and if the window is taken from that series the range includes pre-cash trading
  that the cash market never saw.

If the mapping does not transfer mechanically, that is the finding and it gets reported as the
finding. The session is not adjusted per instrument to make the results look better.

---

## 5. Decisions I need before writing the preregistration

1. Authorise the minute-data pull for EURUSD, EURGBP and GBPCHF, 2005-2025, on the same route as the
   incumbent book, subject to the source still serving those years.
2. For UK100 and GER40: cash index or the broker's CFD series, or drop both from the experiment. I
   would rather drop them than map them loosely and report a number that means something different
   from the one he asked for.
3. Confirm the confirmation period. The frozen book used 2005-2024 for fitting and 2025 as the blind
   year. For new instruments I propose the same split, with 2025 held back entirely until the
   portfolio result is computed once.

What the preregistration will contain, for his check before anything runs: one experiment, five
instruments or fewer, no per-instrument retuning, the portfolio result as the test and the
best-instrument result as description only, a correction for the whole project's trials rather than
this experiment's alone, measured spread where it exists and a named conservative constant
elsewhere, and a stated bar the portfolio has to clear. If the portfolio does not clear it, the
experiment fails even if one instrument looks good. I am not defining those parameters until the
data position above is settled.
