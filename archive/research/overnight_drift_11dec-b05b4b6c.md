# Overnight drift: long the index from the cash close to the next cash open

Written 2026-12-11. Register frozen 05:47 EET, before any number (`REGISTER_overnight_11dec.md`,
SHA-256 f5ac2623...2f7d). Code `overnight.py`, tables `overnight_results.json`, per-night legs
`overnight_ndx_legs.csv` and `overnight_qqq_legs.csv`. Nothing deployed, no orders.

## The answer in six lines

- **The drift is there gross, and it replicates.** +0.0546% a night on the CFD (t 2.31) and +0.0378%
  on the ETF (t 2.29). Two feeds, two instruments, same magnitude, same significance. It is the only
  effect tonight that survives that test.
- **His broker's carry eats 79% of it.** Spread 0.0153% plus swap 0.0279% is 0.0431% of notional a
  night against 0.0546% gross. Net +0.0114% a night, t **0.48**.
- **It fails the decisive bar.** t 0.48 against 3.3. At twice the modelled spread the net is
  -0.0038% a night. Break-even swap is **10.34%** against his actual 7.33%.
- **On the ETF it is worse, not better.** The constant 2.4-cent spread is 0.0304% of a 90-to-400
  dollar share, so break-even swap on QQQ is 1.86%. At his 7.33% carry the same trade is
  -0.0217% a night.
- **Most of the drift is in the true gap, not the post-close tail.** Gap +0.0451% a night and +94.2%
  cumulative; tail +0.0095% and +16.0%. So the ETF can reach 83% of it, and the tail is not the
  explanation.
- **A day-of-week filter would look like an edge and is forbidden.** Tuesday +0.1063% against Monday
  -0.0988%, difference t 2.53. That is the fitted answer this register existed to refuse.

## 1. What was run

Long one unit of notional at the cash close, out at the next cash open, every session, one position,
never held for a second night. On the CFD the close is the 22:59 server bar (16:00 ET) and the open is
the next session's 16:30 bar (09:30 ET); on the ETF, 15:59 to the next 09:30. Nothing else: no
filter, no signal, no sizing.

## 2. The CFD, 1,625 nights, 2019-01-02 to 2025-12-31

| | mean | median |
|---|---|---|
| Overnight leg (the trade) | **+0.05457%** | +0.09819% |
| Intraday leg (contrast) | +0.03892% | +0.10846% |
| Spread, both fills | -0.01526% | |
| Swap, 7.33%/365 x calendar days | -0.02788% | |
| **Net** | **+0.01143%** | +0.05931% |

Net t **0.48**, Newey-West lag 5 t 0.51, 54.0% of nights positive, mean 1.388 calendar days held.
Cumulative: overnight +125.4%, intraday +67.1%, buy and hold +246.1%.

At a 20,000 index one lot is $400,000 of notional, so this is **$46 a night net against $172 of
cost**, gross $218. The cost line is not a rounding term here: it is four times the net.

**The leg decomposition, which is the one place this feed could have fooled us:**

| Leg | mean per night | cumulative |
|---|---|---|
| Cash close to session end (~16:00 to 16:38 ET) | +0.00952% | +16.0% |
| Session end to next cash open (the true gap) | +0.04511% | +94.2% |

83% of the cumulative return sits in the gap that the ETF also has. The tail his feed carries is not
where the money is, so the transposition to the ETF loses little.

**Per year, net per night:** 2019 +0.0622, 2020 +0.0597, 2021 +0.0084, 2022 **-0.1345**, 2023 -0.0010,
2024 +0.0721, 2025 +0.0270. Five positive years of seven, and one large negative one, which is 2022.

**Day of week.** Two label conventions, because the first version of this table was ambiguous and
the ambiguity matters. Every night has two ends, and "Monday" means opposite things depending on
which end you label by. Both are given, net of cost, in basis points:

| Labelled by | Mon | Tue | Wed | Thu | Fri |
|---|---|---|---|---|---|
| **Entry day** (the close it buys at) | +10.93 | +4.83 | +0.41 | -2.68 | -8.28 |
| Exit day (the open it sells at) | -9.88 | +10.63 | +4.47 | +0.80 | -0.98 |

The exit-day row is the entry-day row shifted one business day, and it is the row this document
first published. Read by entry day, Monday and Tuesday are the two good nights and Friday is the
worst. Gross of cost the same table reads +14.46, +8.38, +3.96, +1.02, -0.71 by entry day. Section 6
says why neither row is a candidate.

## 3. The ETF, 2,522 nights, 2014-01-02 to 2024-01-10

| | mean | median |
|---|---|---|
| Overnight leg | **+0.03783%** | +0.07600% |
| Intraday leg | +0.03600% | +0.08649% |
| Spread, both fills | -0.03042% | |
| Swap | 0 (cash ETF) | |
| **Net of spread** | **+0.00741%** | +0.04272% |

Net t 0.45, 53.6% of nights positive, 1.451 calendar days held. Cumulative overnight +137.9%,
intraday +114.9%, buy and hold +411.3%.

**This is not the same trade and the register says so.** No financing is charged because an ETF in a
cash account pays none. For comparability only: with the same 7.33% carry deducted it is
**-0.0217% a night**, and the break-even swap rate on this feed is **1.86%**. The reason is the
spread: 2.4 cents a share is 0.0304% of notional across the file, because the ETF's price is a
fortieth of the index while the spread is a fixed number of cents.

## 4. The number that settles it

**Break-even annual swap rate, CFD: 10.34%.** His actual long rate is 7.33%. So the trade is not
killed by carry, but it clears the carry by three points with a t of 0.48, and at twice the modelled
spread it is negative before the swap is even considered. A rule that survives only inside a
three-point window on a cost input, at half a standard error, is not a candidate.

## 5. The beta test

The registered test was whether the overnight leg earns more per unit of exposure than the intraday
leg. It does on the CFD, clearly: +0.0546% against +0.0389% a night, a 40% margin. On the ETF it does
only nominally: +0.0378% against +0.0360%, a margin of 0.0018pp, 5% relative. So the decomposition is
real on the index and barely visible on the ETF, which is worth stating because the two feeds are
otherwise agreeing on everything else.

It is also the reason to be careful. The overnight leg is long the index with no hedge, and 2022 shows
what that means: -0.1345% a night, one year wiping out two good ones. Of the +125.4% cumulative
overnight return, the buy-and-hold benchmark over the same window made +246.1%. The rule is not
earning an excess over being long; it is holding a long position for 16 hours a day instead of 24, and
paying the broker for the difference.

## 6. The forbidden variant, and why it is in this document

By entry day the two good nights are Monday and Tuesday: +10.93 and +4.83 basis points net, against
-8.28 on Friday. A book that took only those two nights would be +7.74bp a night at **t 2.27 over 658
nights** on this feed and +6.86bp at t 2.82 over 989 on the ETF. Both are below the 3.3 bar, and more
to the point they are a weekday filter picked after looking at this exact table. The exit-day reading
that this document first published looked like a contradiction of two earlier notes; it was not, it
was the same nights labelled from the other end, and three documents picking three different pairs of
weekdays is itself the finding. The register forbade day-of-week, gap-size and regime filters in
advance, and no subset of these tables is a candidate.

## 7. The bar, applied

| Item | CFD | ETF |
|---|---|---|
| 1. mean net per night > 0 at t >= 3.3 | +0.0114%, t 0.48 **fail** | +0.0074%, t 0.45 **fail** |
| 2. survives the true 7.33% swap | break-even 10.34% **narrow pass** | n/a (no swap); at 7.33% it is -0.0217% fail |
| 3. survives at 2x spread | -0.0038% **fail** | -0.0230% **fail** |
| 4. overnight beats intraday per unit of exposure | +0.0546 vs +0.0389 **pass** | +0.0378 vs +0.0360 **pass** |
| 5. replicates on the second feed | **pass**, with the basis caveat below | |
| **Result** | **2 of 5, fails** | **1 of 5, fails** |

On item 5, precisely. Gross overnight on the overlap window (2019-01 to 2024-01, 1,153 CFD nights and
1,265 ETF nights): +0.03822% against +0.02765%, same sign, 0.011pp apart. Net of spread on both:
+0.0208% against +0.0096%, same sign, 0.011pp apart. On the as-reported basis the signs differ, but
only because one side carries swap and the other does not, which is not a like-for-like comparison.
The replication passes on the like-for-like basis and the caveat is stated rather than hidden.

One further fact from the overlap, and it cuts against the full-panel significance: inside the overlap
window the gross overnight drift is t 1.31 on the CFD and t 1.00 on the ETF. The full-panel t of about
2.3 leans on the years outside the overlap. So the effect is real in the pooled sample, weaker in the
middle of it, and its significance is not stable across subperiods.

## 8. What this cannot support

- No holdout in either panel. A long-only overnight rule on an index that tripled is the most
  beta-exposed thing in the programme and the least likely to mean what it looks like.
- The ETF version is not the CFD version: no swap, no tail, back-adjusted prices, public data.
- The result does not depend on the tail: 83% of the cumulative overnight return is in the true gap,
  which is the one thing here that transfers cleanly between the two feeds.

## 9. Files

`REGISTER_overnight_11dec.md` and `.sha256`; `overnight.py`; `overnight_results.json`;
`overnight_ndx_legs.csv` and `overnight_qqq_legs.csv`, one row per night with both legs, both cost
components and the net.
