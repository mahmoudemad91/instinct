# USDJPY London ORB 90m / 16h — MT5 run sheet

The cell is ledger **T525 / T543 / T549**: USDJPY, opening range 08:00–09:30 London, entry on the first break of either extreme, stop at the opposite extreme, exit 16:00 London, one trade a day, no filter.

---

## 1. What this run answers, and what it cannot

It tests **our fills and our tape against an independent one**. It does not test the selection: the same cell, the same years, the same instrument. The specific failure it can detect is universal slippage, because one pip is **0.0378R** at the mean risk and the cell dies somewhere around **1.5 pips** of it.

**The strategy tester cannot answer the slippage question.** Its fills are simulated against the broker's tick history. A clean tester result means the tape agrees with ours, nothing more. Only the demo forward run measures real fills, and that takes weeks, not minutes. Do not let a good tester number be read as a fill-quality result.

The order of work, as agreed: tester first (free, covers the decade), demo forward second (the only fill evidence).

---

## 2. The cell, exactly as registered

| Element | Rule |
|---|---|
| Instrument | USDJPY |
| Range window | 08:00:00 to 09:29:59 London. High = highest bid in the window, low = lowest bid |
| Entry | the first minute after 09:30 in which the bid trades above the range high or below the range low |
| Entry price | the level, or the market when the break is faster than the tape |
| Direction tie-break | if one minute breaks both extremes, the direction is the side of the range midpoint where that minute opened |
| Stop | the opposite extreme, attached at entry, never moved |
| Exit | market at 16:00 London, whatever the position is doing |
| Trades a day | one. The first break only. No re-entry after a stop |
| Filters, targets, trails | none |

---

## 3. The clock: London and server

FundingPips runs an EET server clock: **GMT+2 in winter, GMT+3 in summer**. The UK switches on the same two weekends at the same hour (01:00 GMT, last Sunday of March and October), so the gap between London and their server is **two hours all year**.

| London | Server (December, GMT+2) | Server (summer, GMT+3) |
|---|---|---|
| 08:00 range opens | **10:00** | 10:00 |
| 09:30 range closes, orders live | **11:30** | 11:30 |
| 16:00 hard exit | **18:00** | 18:00 |

In December his server is **GMT+2**, and London is GMT+0. If the terminal clock reads 10:00 when London is 08:00, the mapping is right. The one-hour switch happens at 01:00 GMT, nowhere near the session, so no trading day is affected.

**What to set:** `InpBrokerWinterGmtHours = 2`, `InpBrokerEuDst = true`. Nothing else touches the clock. The EA prints the full mapping at start and **refuses to run** if 08:00 London does not land between 07:00 and 11:00 server, or if the terminal's own reported server offset disagrees with the configured rule by more than 15 minutes.

---

## 4. What the EA refuses to run on

It stops with a printed reason rather than trading something adjacent, when:

- the chart symbol is not USDJPY (a suffix such as `USDJPY.pro` is fine, another pair is not);
- digits are not 3 or 5, or the tick size is not the point size;
- the contract size is not 100,000;
- the symbol is not open for full trading;
- 08:00 London does not map into 07:00–11:00 server;
- the live terminal reports a server offset that contradicts the configured rule;
- a day's range window has fewer than 88 of its 90 minutes on the tape;
- a day's range is narrower than the broker's stops level, so the stop cannot sit at the opposite extreme.

It prints, at start: symbol, digits, point, tick size and value, contract size, stops level, freeze level, filling mode, server offset (configured and measured), and the three session times in server clock.

---

## 5. Run 1 — the strategy tester

| Setting | Value |
|---|---|
| Symbol | the USDJPY entry in Market Watch, exact name |
| Chart timeframe | M1 |
| Model | **1 minute OHLC** for the decade run (matches the resolution of our own tape) |
| Period | 2016-01-01 → 2025-12-31, then 2005-01-03 → 2025-12-31 |
| Deposit | 10,000 USD, leverage 1:100 |
| Spread | Current |
| Optimisation | off. No input is optimised; nothing here is a search |
| Inputs | `InpLots=0.1`, `InpMagic=900903`, `InpCsvTag=_A` (use `_B` for the second pass) |

A second pass on **Every tick based on real ticks**, over whatever window their tick archive actually covers, is worth one run: it shows the spread distribution their tick history carries. If the archive is short, say so and do not present it as a decade result.

**Output:** the EA writes `ORB_USDJPY_90_16_A.csv` to the terminal's `Common\Files` folder, one row per trade plus a summary line. Everything needed for the comparison is in that file, including the fields the tester's own report does not give.

---

## 6. What run 1 should produce

Two references, because the EA does not use the same day rule as the registered cell. The registered cell dropped any day whose 08:00–16:00 session had fewer than 470 of its 480 minutes; the EA cannot test that at 09:30 without look-ahead, so it trades every day with a full range window. Both builds are in the folder.

**Against the EA's own rule** (`py_orb_usdjpy_90_16_all_days.csv`). This is the headline comparison:

| | 2016–2025 | 2005–2025 |
|---|---|---|
| trades | 2,559 | 5,347 |
| net R per trade | **+0.1020** | **+0.0920** |
| gross R per trade | +0.1396 | +0.1258 |
| mean risk | 27.00 pips | 26.72 pips |
| stop share | 41.7% | 41.0% |
| long share | 52.0% | 52.5% |

**Against the registered cell** (`py_orb_usdjpy_90_16.csv`, the 470-minute rule), which is the check on the intersection of dates:

| | 2016–2025 | 2005–2025 |
|---|---|---|
| trades | 2,433 | 3,974 |
| net R per trade | **+0.1130** | **+0.1024** |
| gross R per trade | +0.1510 | +0.1375 |
| mean risk | 26.46 pips | 27.34 pips |
| stop share | 41.6% | 41.1% |
| long share | 52.2% | 52.2% |

The 0.011R between them is the 126 thin-tape days and nothing else. A second build of the same cell elsewhere landed at +0.0826R on 2,553 trades, and the reconciliation is worth knowing before any comparison is read: the count difference is the day rule, and the rest of that gap is a cost of about 0.89bp a round turn against our 0.59bp, not a tape difference. Rule and cost have to match on both sides, or the band is wider than the fill effect being measured.

**What to look at, in this order.**

| Check | Should be | If it is not |
|---|---|---|
| trade count 2016–2025 | 2,400–2,600. MT5 will trade about **126 extra days** that our tape dropped for thin minutes (see §10) | far fewer: the clock or the symbol is wrong. far more: the range window is wrong |
| mean risk, pips | 26.5 (2016–2025), 27.3 (full) | a different mean risk means the range or the stop is not the registered one |
| first entry time in the CSV | 09:30–09:35 London, and 29% of all entries in that first minute | entries clustered at 10:30 London mean the server offset is an hour out |
| stop share | about 41.6% | |
| **net R per trade** | **+0.102 ± 0.015** on the full set and **+0.113 ± 0.015** on the intersection, using the like-for-like column `net_R_at_059bp`. `net_R_money` should sit within about 0.002R of it | outside that, work through §9 before believing anything |
| gross R per trade | about +0.1510 minus roughly one spread | a large gap means the fill model is charging something we are not |
| spread at 08:00 London | p50 near **0.1 pip** on USDJPY, with the p90 and max shown | a fat open spread is a real finding and it changes the cost model |
| commission | about **0.029R** per trade at $5 a lot round turn | |

The two columns `net_R_money` and `net_R_at_059bp` differ on purpose. `net_R_money` is what the account was actually charged. `net_R_at_059bp` charges our own 0.59bp round turn instead, so the tape and the fills can be compared against +0.1130 without a cost difference hiding in the number.

---

## 7. Run 2 — the demo forward run

Same EA, same inputs, on a **demo account on their server**, from the day it is attached. It needs no intervention: the EA places its own bracket at 09:30 London, manages the stop, and closes at 16:00.

Before it is left alone: check one day by hand against the log. The range it prints should match the high and low of 08:00–09:30 on his chart, and the entry line should appear within a minute of the break.

---

## 8. What run 2 should produce

| Metric | Column in the CSV | Target |
|---|---|---|
| **fill against the range level** | `fill_vs_level_pips` | **mean inside 1.5 pips**, and that is the number the cell lives or dies on. 0.5 pip is 0.019R |
| fills achieved against breaks | row count vs the log's "range … " lines | every break that should have filled, filled |
| spread at the open and at the exit | `spread_open_pips`, `spread_exit_pips` | near 0.1 pip at both ends; a wide open is the main live risk |
| realised R per trade | `net_R_money` | it will take **months** to mean anything. Ten trades say nothing |

After a few weeks, `compare_mt5.py` reads that CSV against our trade list and prints the mean fill, the spread distribution and the R difference. The verdict lines are already in the script.

---

## 9. If a number is off, check in this order

1. **Trade count.** Wrong count means the clock, not the edge.
2. **Mean risk in pips.** Not 26.5 means the range window is wrong. Compare `range_pips` in the CSV against the log's printed range.
3. **First entry time.** 09:30 London is the test that the server offset is right.
4. **Stop share and long share.** 41.6% and 52.2%.
5. **Then the fills**: `fill_vs_level_pips`, `spread_entry_pips`.
6. **Only then** the R difference, and only on the intersection of dates.

---

## 10. Where this EA differs from the Python cell

Said plainly, because each one moves the number slightly:

1. **Thin-tape days.** The Python cell only traded a day whose 08:00–16:00 session had 470 of its 480 minutes. An EA cannot know that at 09:30 without look-ahead, so it trades any day with 88 of 90 range minutes. In our data that excluded 1,373 days with a break, **126 of them in 2016–2025**, and those 126 averaged −0.11R on the truncated tape. MT5 will trade them and its raw average will sit up to about 0.01R below ours. `compare_mt5.py` therefore reports the intersection, which is the number to quote.
2. **Which price fills the break.** We fill the level from the bid series. MT5 fills a buy at the ask. Across a round trip that is one spread, and pricing that spread is the whole point of the run.
3. **Fast breaks.** We fill at the minute's open when the break gaps through the level; MT5 fills at the tick. On a one-minute model they agree; on real ticks MT5 may fill better. This affects 41 trades in 2016–2025 (1.7%) in our tape.
4. **Ambiguous minutes.** When one minute touches both the entry and the stop, we resolve it against the strategy (stop first). MT5's tick generator chooses its own order. Expect a few trades to differ; ours is 4 such trades in 3,974.
5. **The 16:00 exit.** We use the 15:59 bar close; MT5 closes at the first tick at or after 16:00:00 London.

None of these changes the verdict. They are the size of the noise band, and they are why the tolerance is 0.015R rather than 0.002R.

---

## 11. Compliance, two lines

EAs are allowed on their challenge and funded accounts: a **personal** EA may run fully automated, with proof of ownership available if asked (source files, version history, development evidence, or explaining the logic on a call). A compiled binary alone is not proof, so keep the `.mq5` and this run sheet.

One operational catch on the same page: connecting to a **VPN or VPS** while accessing the trading account is not permitted. An EA needs a machine that stays on through 08:00–16:00 London, so that is his own always-on machine, not a rented VPS, unless the team says otherwise in writing.

Source: `https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards`

---

## 12. QuantConnect: what it would add

It would add a **second independent tape** (their FX comes from OANDA, not from FundingPips) and a Python code path that can be read line by line against ours, which is a stronger check on the rule implementation than an MQL5 file. It would not add anything on fills, because its backtests are simulated too, and it carries the same selection problem. Cost: the **free tier** runs cloud backtests at minute, hour and daily resolution with community data, which is enough for a minute-resolution check of this cell; **tick and second resolution needs the paid Researcher tier at $84 a month** ($844 a year). So the free tier is the right first step, and it is only worth doing if the MT5 tape agrees with ours: if it does not, the difference is the thing to chase, not a third vendor.
