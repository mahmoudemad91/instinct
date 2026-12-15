# Cross-engine verification of the four cells

14 December 2026. What has been checked, on which engines, over what period, and what has
not been checked at all. Written so that a reader who trusts none of our numbers can see
exactly how much of them has been reproduced by something other than the engine that
produced them.

## The short version

| what | engines | period | verdict |
|---|---|---|---|
| The four cells' 2026 rules | 2 (the programme's engine, and an implementation written from the spec alone) | 2026 | **reproduced exactly** |
| The four cells' 2025 trade lists | 2, same pair | 2025 | **reproduced trade for trade**, 2 exceptions in 373 |
| The account simulation's 60-day pass rate | 3 (programme, mine from the rules doc, mine event-driven) | 2020-2026 | **reproduced to 0.4 points** on the two-cell book |
| The account simulation's eventual pass rate | 3, same | 2020-2026 | **62 to 71 percent**, the range being a rule reading, not noise |
| The champion's four-cell 60-day figure | 3, same | 2020-2026 | **not reproduced**; withdrawn as a headline |
| The FX cells' full history | none | 2005-2024 | **unverified, no bars exist** |
| MT5, the external engine | prepared, not run | — | **unverified until he runs it** |

The number to plan against is the two-cell book, gold A3 plus Nasdaq A3 at 0.65 percent each:
**21.7 percent inside 60 days** (no-concurrency engine) or 13.5 percent (full-concurrency engine),
**64 percent eventual** on the strict reading of the pass rule, zero floor breaches at every
horizon. Everything else in the programme's headline table is either unverified or withdrawn.

## Route one: an independent implementation from the written spec

`SPEC-CELLS.md` states the rule completely enough to reproduce the 2026 trade lists. I wrote an
implementation from that document alone, without reading the programme's engine source, on
HistData minute bars from 2025-01-01 to 2026-11-13 converted to London wall clock.

The spec's own pass condition is "within one trade of the published count per cell". All four
counts are exact, and the moments agree to four decimal places:

| cell | n (mine / published) | mean gross R | mean net R | sd net R | at exactly -1.0 | winners |
|---|---|---|---|---|---|---|
| NSXUSD A3 | 165 / 165 | +0.1039 / +0.1042 | +0.0697 / +0.0700 | 2.5277 / 2.5277 | 60.0 / 60.0 | 26.7 / 26.7 |
| gold A2 | 164 / 164 | +0.1152 / +0.1147 | +0.1073 / +0.1067 | 1.4393 / 1.4392 | 15.2 / 15.2 | 36.0 / 36.0 |
| gold A3 | 170 / 170 | +0.1367 / +0.1369 | +0.1229 / +0.1231 | 2.3349 / 2.3349 | 47.1 / 47.1 | 27.6 / 27.6 |
| gold B1 | 164 / 164 | +0.0836 / +0.0832 | +0.0793 / +0.0789 | 0.6963 / 0.6962 | 0.6 / 0.6 | 40.9 / 40.2 |
| pooled | 663 / 663 | +0.1101 / +0.1100 | +0.0950 / +0.0949 | 1.8986 / 1.8985 | 30.9 / 30.9 | |

The nights distribution matches to one trade out of 663, and the published decile fingerprint
matches in nine deciles of ten; the tenth differs by one trade, which is the same trade.

On 2025, the only year where bars and trade lists overlap, the comparison is trade for trade:
gold A3 185 of 185 matched on date and side with 184 identical to one part in a million, and
Nasdaq A3 188 of 188 matched with 106 identical and the rest within a millibasis point of stop.
Two trades differ materially, both entered in the last two days of 2025, both where the
four-session exit window crosses New Year and a Sunday: gold 2025-12-30 differs by 1.92R,
Nasdaq 2025-12-31 by 0.93R. I tested the obvious explanation, that an invalid day does not count
as a session, and it is wrong: it degrades the 2026 reproduction on every cell. So the rule
counts calendar days, my implementation does the same, and those two trades stay unexplained but
bounded.

The 13 gold and 10 Nasdaq trades the published lists contain and I do not are all inside the
first 21 trading days of January 2025, which is the spec's own warm-up window. A series loaded
from 2025-01-01 cannot trade its own first 21 days; the published lists were built from a series
loaded years earlier. That is a property of my data window, not of the rule.

## Route two: the account simulation, on delivered R sequences

Three engines: the programme's event-driven simulator, an implementation of mine written from
the account rules document alone (post-trade booking, no floating state), and a second of mine
that holds every position open at once and measures the daily limit on floating equity.

The two-cell book, every trading day from 2020-01-03 to 2026-11-06 as a start date:

| horizon | mine (no concurrency) | programme's engine | mine (full concurrency) |
|---|---|---|---|
| 60 days | 21.7% [19.5-24.2] | 21.3% | 13.5% |
| 90 days | 34.8% | 32.9% | 24.9% |
| 120 days | 44.5% | 41.1% | 32.9% |
| 180 days | 52.6% | 51.2% | 51.2%* |
| unlimited | 64.1% [61.3-66.8] | 71.2% | 47.7%* |

\* the full-concurrency figures at 180 and unlimited are from a run with a 1,100-day cap and
differ in construction; they are indicative.

The 60-day figure, which is the number the plan rests on, reproduces to 0.4 of a point. The
eventual figure does not: 64.1 against 71.2, and the difference is the pass trigger, not the
strategy. My engines pass a phase only on a closing balance at or above target, which is what
the rules document requires in section 2.3; the programme's engine marks floating equity
continuously and can book a pass that is then flattened at market. Switching my inactivity
trigger to sizing-refusal only moved the number 2.1 points; extending the cap from 700 to 1,500
days moved it nothing. So the honest statement is 64 percent strict, 71 percent on the
mark-based reading, and the 60-day number is unaffected by the choice.

**The four-cell champion does not reproduce.** The programme's engine has it at 26.6 percent
inside 60 days; mine has it at 21.4, interval [19.4-23.5] excluding 26.6. The FX cells' marginal
value at 60 days flips from +5.3 points to -0.3. I then tested whether the cells were simply too
small to express at a $5,000 account, by raising their weights to 0.30 and 0.40 percent where the
0.01-lot step stops binding. On the no-concurrency engine that lifted the 60-day rate to 33.9
percent. On the full-concurrency engine it did not: pass stayed flat at 11 to 12 percent across
FX weights of 0.10, 0.20, 0.30 and 0.40 while breach went 15.4, 17.6, 27.6 and 45.9 percent.
**The +12 points was an artefact of an engine that counted the FX cells' drift and not their
concurrent exposure.** It is withdrawn.

What the full-concurrency engine adds that matters: 16 positions open at once, aggregate intended
risk of 6.0 to 7.3 percent of balance, and days above 3 percent of aggregate risk running from 7.7
to 55.5 percent of days depending on the FX weight. Zero floor breaches anywhere, which
independently confirms that the equity multiplier keeps the 4,500 floor out of reach. The failure
mode is the daily limit, and it is reached by eight correlated dollar positions stopping out
together, not by position size.

That engine is harsher than the programme's on the one book where both have an answer: 13.5
percent breach against 4.2, and 13.5 percent pass at 60 days against 45.8. Part of that is the
missing lockin trigger and part is that date-only gold and Nasdaq trades all exit at 22:00 in my
model, clustering losses onto one day. Its levels are therefore a lower bound on pass and an upper
bound on breach; its direction and slope are the usable part.

## Route two, second code path: backtrader

Implemented and run: entries and the trailing exit are backtrader stop orders filled by its own
broker, costs and R applied afterwards from the recorded fills. It does **not** reproduce the
cell, and I am reporting that rather than tuning it until it does.

| gold A3, 2026 | trades | mean gross R | mean net R | sd net R |
|---|---|---|---|---|
| backtrader | 155 | -0.0142 | -0.0280 | 1.6894 |
| my spec implementation | 170 | +0.1367 | +0.1229 | 2.3349 |
| the published target | 170 | +0.1369 | +0.1231 | 2.3349 |

The cause is visible in the data even though the harness fix did not close it: **85 of the 170
gold A3 trades in 2026 exit on their entry bar.** Mean gross R is -0.87 for those 85 and +0.957
for the other 85. The entry bar is the bar that broke the level, and on half of them price also
travels through the opposite extreme before the bar closes, which is the initial stop. A resting
stop order cannot fire on the bar that filled the entry, so backtrader cannot see those exits
without an explicit same-bar check. I added the check and the gap only partly closed, so there is
a second difference I have not isolated; I would not treat this route as evidence either way
until it is.

**The mechanism itself is a finding, and it travels to MT5.** Any engine that expresses the exit
as a resting stop order will under-report these trades, so the MT5 tester should be expected to
show fewer losing trades than our lists, with the gap sitting in the -1R bucket. Entry counts are
unaffected; R totals are not.

## Route three: MT5, prepared for him to run

The external engine is his own MT5 Strategy Tester on his FundingPips trial account. The package
is `ORB_London_Book_A1.set` plus `MT5-RUN-ORB-London.md`. It has not been run: there is no MT5
here and no account.

`ORB_London_Book` is the **A1 London opening-range cell**, one symbol per run, so the eight-pair
cell is eight runs. Checked against the delivered list rather than the file name: the list's 2025
entries run from 09:32 with the bulk in the 09:00 hour, and 1,355 of its 2,053 exits land in the
15:00 hour, which is the 16:00 London flat.

One trap that would have produced a plausible wrong answer: the base EA's default server
summer-time rule is Egypt, and FundingPips runs European summer time, so the session would have
been an hour out for part of the year. The `.set` sets the EU rule regardless of which EA variant
he compiles.

The expected numbers are in the run sheet, per pair and in aggregate, with the confirm and
contradict thresholds. The sheet also warns that the EA sizes from a percentage of the current
balance, so R must be computed trade by trade with a running balance and never from a single
divisor, and that a negative 2025 is agreement rather than contradiction because 2025 was a
losing year for this cell in our data.

## What is not verified, and why

- **2010-2024 bars.** HistData's free window starts at 2025-01. Every earlier month returns no
  download token. So the spec's section 11 full-sample reference table, and the whole 2010-2024
  history of the gold and Nasdaq cells, rest on the programme's single engine. The paid tier may
  unlock it; nobody has authorised spending on it.
- **The FX cells' history, 2005-2024.** Same reason, and there is no written spec for those two
  cells either, so Route One cannot reach them even in the window where bars exist. They are
  verified only through the account simulation, on their delivered R sequences.
- **The FX cells at any size.** The full-concurrency engine shows their marginal value flat at
  best and their breach cost rising steeply with weight. Until they are re-run on a larger
  account with real bars, their contribution is unestablished.
- **The MT5 run itself.** Prepared, not executed. Until he runs it, the most external engine
  available is unused.
- **The two year-boundary trades** in the 2025 comparison, at 1.92R and 0.93R.
- **The backtrader route**, unreconciled as described above.

## The numbers to use

Two-cell book, gold A3 and Nasdaq A3, 0.65 percent each, $5,000, 5 percent daily, static 10
percent floor, phase 2 fresh:

- **21.7 percent** pass inside 60 days on the no-concurrency engine, **13.5 percent** on the
  full-concurrency one. The true value is between those and closer to the lower one on a book
  that holds several positions at once.
- **34.8 / 44.5 / 52.6 percent** at 90 / 120 / 180 days on the no-concurrency engine.
- **64 percent** eventual on the strict reading, **71 percent** on the mark-based reading.
- **Zero floor breaches** at every horizon on every engine. The floor is not the risk. The daily
  limit is.

The four-cell champion's 26.6 percent inside 60 days should not be quoted. It is not reproducible
on a second engine, its FX weights do not survive their own lot granularity at $5,000, and when
the weights are raised until granularity stops binding the pass rate does not improve while the
breach rate quadruples.
