# Candidate C — SPX500 opening range breakout

Frozen specification and preregistration. Written 8 December 2026, 21:35 EET.
Status: UNRUN. No rule in this document has been applied to a price bar.

---

## 0. What this document is

The complete rule set, the data verdict, the timestamp verdict, the cost arithmetic, the period split, the kill criteria, and the exact fill logic — in his order, written before the first run so that nothing can be chosen after the result is known.

The only numbers taken from price data here are data-quality facts and the distribution of the opening range's width. Both are inputs to the cost gate. Neither is a performance measurement, and none has been computed by running the strategy.

---

## 1. The retrieved stop and exit

Retrieved from the research record and used as written. Not reconstructed from memory, not substituted, not re-derived.

- **R1 — Stop.** At the opposite extreme of the opening range. 1R is the width of the range in price terms. *(11_final_record.md lines 55-60)*
- **R2 — Exit.** Closed at 16:00 London, or at the stop, whichever comes first. *(11_final_record.md lines 55-60)*
- **R3 — No additions.** No target, no trailing stop, no pyramiding, no re-entry after a stop. *(14_replication_preregistration.md lines 33-35)*
- **R4 — Frequency.** One trade per instrument per day; at most two positions at once. *(11_final_record.md lines 55-60)* The second clause is inoperative here: C trades one instrument.
- **R5 — Entry.** A stop order at the range extreme, live from the end of the range. Where both extremes carry an order and both are touched inside one minute, the trade is dropped as ambiguous and counted *(14_replication_preregistration.md lines 30-32)* — inoperative here, because the filter leaves one order. *(11_final_record.md lines 55-60)*

**Why this is the original, on evidence rather than on instruction.** On the 2,579 live GBPUSD trades of 2015-2024 the recorded stop equals the opposite extreme of the range in 2,579 of 2,579; the exit reasons are stop 1,434, clock 1,144 and one gap_end data quirk; and the largest gross outcome in the book is +12.56R, which a 2R intrabar exit would have capped at 2.0.

**Three near-misses in the record, named so that none is substituted later:**

- an ATR stop variant (opposite side, or 1.0 x ATR14 on M15) — *report_order27.md lines 33-39* — lost;
- a 2R intrabar exit — *report_order27.md lines 33-39* — lost;
- a different index ORB on the US cash session with a Fibonacci retracement entry — *08_findings.md lines 845-846* — lost.

---

## 2. Instrument and contract

FundingPips 2-Step Standard, symbol SPX500 (US SPX 500), cash index CFD.

- **Contract size.** 1 lot = 1 index unit, so $1 per index point per lot. Notional of one lot is about $7,200 at the 8 December 2026 level.
- **Commission.** None on indices. FundingPips' own commission schedule lists Forex and Metals at $5 per lot and Energies/Indices at no commission on Standard accounts. (The $10-per-lot Lite schedule does not apply.)
- **Cost is therefore the spread alone**, one crossing per round turn.
- **Leverage.** 1:20 on indices on the two-step standard account. Platform cap is 20 lots per trade.
- **Swap.** Indices keep paying swap even under the swap-free add-on. C is flat by the exit clock, so no overnight charge can accrue.

---

## 3. Data, and the gate that runs before any rule

**Source.** HistData SPXUSD, one-minute ASCII archives, 16 yearly files, 2010-11-14 to 2025-12-31.

**Raw counts.** 4,400,515 bars over 4,697 dates. 415 duplicate timestamps, all byte-identical repeats (830 rows, 415 dropped). Zero bars with an impossible open/high/low/close relationship. Six one-minute moves larger than 3%: five are the Sunday 18:00 reopen gap, one is the 16 March 2020 limit-down open. Nothing that looks like a bad tick.

**Usable window: 2018-01-01 to 2025-12-31.** The feed tracks the cash index far worse before 2018. Median absolute difference between the CFD's cash-session high and the official index high, by year, in index points:

| 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.34 | 3.81 | 4.26 | 4.52 | 4.86 | 6.18 | 5.36 | 2.57 | 0.73 | 0.26 | 0.36 | 0.37 | 0.45 | 0.28 | 0.30 | 0.42 |

The share of minutes whose high equals their low tells the same story: 14-27% before 2018, 0.2-7.6% after. The pre-2018 files stay on disk, are excluded from every calculation, and cannot be added back later without restating this document.

**Gate 0 — data.** Runs before any rule touches a bar, and stops the run if it fails.

- **G0.1** the 09:30-09:45 window holds 15 one-minute bars. 3,667 of 3,827 dates pass; 1,986 of those fall inside the usable window.
- **G0.2** the range is not carried by a stale print: a date is excluded if the range is under 1 point and its high or low is set by a bar with high equal to low.
- **G0.3** the filter candle is eligible under R15.
- **G0.4** March 2023 is the degraded archive the programme already found elsewhere: whole hours are missing (2023 carries 197 complete ranges against roughly 255 in a normal year). Dates failing G0.1 are dropped and counted, not repaired.

---

## 4. Session, timestamps and daylight saving — settled against the data

**The finding.** The archive's timestamps are neither New York local nor fixed UTC-5. They are **UTC-5 plus European summer time**. In about 96% of the year that is New York local. In the two windows where the American and European changeovers are out of step, the stamp runs **one hour behind New York**.

**Evidence 1 — the official index itself.** The cash index's own daily high and low are reproduced by the label window 09:30-16:00 and by no other window. Median absolute difference between the CFD's extreme inside the window and the official S&P 500 daily extreme, 2018-2025, 2,010 dates: 0.37 points on the high and 0.73 on the low for 09:30-16:00; 0.91 and 1.15 for 08:30-15:00; 0.69 and 1.17 for 10:30-17:00. At an index near 5,000 that is one to two basis points. On the in-step dates the labels are New York aligned, and that anchor is independent of the feed's own documentation.

**Evidence 2 — the session break.** The venue's break is the last print at 16:15 New York and the reopen at 18:00, and it is fixed in New York. Where the break is the day's largest gap — 1,416 dates — the last bar before it is stamped 16:14 and the next 18:00. On exactly the out-of-step dates the same two stamps read 15:14 and 17:00, checked date by date (2020-03-17, 2022-03-16, 2023-03-15, 2024-03-19 all show 15:14 to 17:00). A fixed offset cannot put the same break hour in both seasons, and a New York-local stamp cannot move it at all. Only a European-summer calendar on a UTC-5 base produces both.

**Evidence 3 — the range itself.** Read at face value, the window on those dates sits at 08:30-08:45 New York: before the cash open and across the 08:30 release. Corrected, out-of-step dates give a median 15-minute range of 11.52 points against 10.71 on normal days, the same distribution. Uncorrected they give 9.51, systematically smaller: a pre-open window, not the open.

**Evidence 4 — the cash open.** The median one-minute range steps from 1.5 points at 09:29 to 3.73 at 09:30, and holds 2.0-2.8 through the session, in corrected New York time.

**Correction applied.** +1 hour to every bar on dates where American summer time is in force and European summer time is not: 293,949 bars, 6.7% of the panel. No other conversion. Every time in this document is true New York time.

- **R6 — The range.** High and low of the 09:30:00-09:44:59 New York one-minute bars, after the correction above.
- **R7 — The exit clock.** 16:00 Europe/London, computed as a London time and converted per date. That is 11:00 New York on all but the out-of-step dates, where it is 12:00 New York.
- **R8 — The order's life.** The entry order is live from 09:45:00 New York until the exit clock. If it has not filled by the exit clock, there is no trade that day.

**Consequence, stated plainly.** With the exit clock at 16:00 London, a trade that fills at 09:50 is closed about seventy minutes later, and the order has a 75-minute window in which to fill. The record's 16:00 London was an FX session end. An index's session end is 16:00 New York. For scale: the high of the 09:30-11:00 window sits a median 4.5 points below the day's own high, so the literal clock closes the trade well before the day's extreme. Built literally as instructed; the alternative is S1 in §13.

---

## 5. The strategy, frozen

- **R9 — Direction.** The H1 filter (§6) picks one side for the day. Long only if the filter is up, short only if it is down, no trade if it is neutral.
- **R10 — Entry.** A stop order at that side's extreme: buy stop at the range high, sell stop at the range low.
- **R11 — Stop.** The opposite extreme. 1R = the range width in points.
- **R12 — Exit.** The stop, or the clock in R7, whichever comes first. No target, no trail, no partial exit, no re-entry after a stop.
- **R13 — One trade per day.** No fill by the exit clock means no trade. A stop means the day is over.

---

## 6. The H1 trend filter, exactly

- **R14** H1 candles are built on New York clock hours from the corrected panel.
- **R15** A candle is eligible only if it contains at least 50 of its 60 one-minute bars. Ineligible candles are dropped from the series, never filled or interpolated. The 16:00 hour carries 15 minutes and the 17:00 hour is absent on every date, so both are always ineligible.
- **R16** The filter is read **once**, at 09:30 New York, from the most recent eligible candle that completed at or before 09:00 New York — normally 08:00-09:00, which is complete on 91% of dates. The 09:00-10:00 candle is open at that moment and is never used. The filter does not update intraday.
- **R17** Filter value = close of that candle minus the 20-period exponential moving average of eligible H1 closes up to and including it, alpha = 2/21, seeded with the simple mean of the first 20 eligible closes in the series. Up if positive, down if negative, neutral at exactly zero or with fewer than 20 eligible closes available.
- **R18** Neutral means no trade that day.

**Why read once.** A filter that re-reads at the entry bar makes the day's direction depend on when the entry happened, which cannot be known in advance — it would smuggle the outcome into the condition. Reading it at 09:30 also guarantees every candle it uses was complete before the order existed.

---

## 7. Fills, stops, and the lookahead closure

- **R19** The entry order cannot be live before 09:45:00, because the range is not complete before then. No bar at or before 09:44 can fill it.
- **R20 — Fill rule, long (mirror for short).** The first one-minute bar at or after 09:45 whose high is at or above the entry level. Fill price = max(entry level, that bar's open). A bar that opens beyond the level fills at its open, not at the level.
- **R21 — Same-bar rule.** If the filling bar's low is at or below the stop, the stop is taken on that bar. When both levels are touched inside one minute, the stop is assumed first. This is the conservative reading and the one candidate B used.
- **R22 — Stop fill.** At the stop level, except when a bar opens beyond it, in which case the fill is that bar's open. No improvement is ever assumed on a gap.
- **R23 — Exit fill.** The open of the first one-minute bar at or after the exit clock.
- **R24 — No lookahead.** No fill may use a high or low that occurred before the order existed; no exit may use a price before the exit clock. The one-minute panel is the only source of prices and nothing is interpolated between bars.
- **R25 — Optimistic row.** The same-bar rule is also run the generous way (stop not taken on the filling bar even if touched) and reported. It is not used to select anything. On candidate B this row made the result worse, not better.

---

## 8. Cost, and the gate that comes before the run

Cost is one spread per round turn, no commission.

FundingPips publishes no index spread. The programme's measured comparables are US30 at 1.40 points (0.28 bp) and NAS100 at 1.00 live and 3.05 weekly average (0.38 / 1.15 bp). SPX500 is carried at **0.6 points, marked unconfirmed**, with a sensitivity ladder of 0.3 / 0.6 / 1.2 / 2.0.

**Opening range width, 2018-2025, 1,986 dates with a complete window:** median 10.75 points (0.26% of the index), p10 5.0, p90 24.0. The width scales with the index level, so cost per R has fallen over the sample.

**Cost per R at the 0.6-point baseline, by year:**

| 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | median |
|---|---|---|---|---|---|---|---|---|
| 9.4% | 9.3% | 5.3% | 5.7% | 3.1% | 5.3% | 6.0% | 3.9% | **5.6%** |

Sensitivity: 2.8% at 0.3 points, 11.2% at 1.2, 18.6% at 2.0. On the narrowest tenth of days, a 5.0-point range, the baseline spread is 12.0% of R.

**Gate 1 — cost.** If the median cost per R at the baseline spread exceeds 20%, the family closes before a single rule is run. It is 5.6%. The gate passes.

**What this means before anything else is measured.** On candidate B the round turn took 41.2% of R before any edge was counted, and that alone was enough to kill the family. Here it takes 5.6%, and even a spread four times the unconfirmed estimate — 2.0 points, wider than any index spread the programme has measured on this account — leaves it at 18.6%. Cost is not what will decide candidate C. That is the one structural advantage a 15-minute range on a $7,200 index has over a five-minute stop on gold.

---

## 9. Sizing and the 0.75% ceiling

- **R26** Risk per trade is one constant fraction f of account equity, applied to every trade in every period.
- **R27** f is set once, from the development period only: f = 0.75% / sd(daily R on development), where daily R is the trade's R on days with a trade and zero on days without.
- **R28** The same f is applied unchanged to validation and out-of-sample. No refitting, no rescaling, no per-period optimisation.
- **R29** C holds at most one position, so the ceiling binds pointwise: no day can carry more than one trade's risk.
- **R30** The pointwise 0.75% daily-standard-deviation ceiling, the $5,000 account, the 3% daily-loss configuration and the static 10% maximum loss are unchanged from the programme's frozen challenge configuration. Strategy A, its filter and its harness are untouched.

---

## 10. Periods

| Period | Dates | Dates with a complete range |
|---|---|---|
| Development | 2018-01-01 to 2021-12-31 | 1,017 |
| Validation | 2022-01-01 to 2023-12-31 | 455 |
| Out-of-sample | 2024-01-01 to 2025-12-31 | 514 |

Only development is run first. Validation and out-of-sample are not read, not counted, not glanced at, until the development report exists and its kill criteria have been applied.

---

## 11. Preregistered kill criteria

- **K1 — Sample.** Fewer than 200 development trades: the result is labelled an insufficient sample, not a finding, and nothing is concluded either way.
- **K2 — Edge.** Net expectancy at or below 0R per trade, or the day-clustered t-statistic below 2.0, on development: the family closes. Validation and out-of-sample are never opened. Closing here is a result, not a failure.
- **K3 — Cost death.** If net expectancy is negative while gross is positive, and the gap is within one standard error of the modelled cost, it is reported as a cost death rather than an edge death, and the family closes either way.
- **K4 — Pass probability.** C is compared with the frozen Strategy A baseline on the same clock. If C's 60-day pass probability does not exceed A's, C is not carried forward, whatever its Sharpe.

No criterion may be revised after the development report has been read.

---

## 12. What the development report will contain

Gross and net expectancy per trade and per day; trade count and fill rate (orders placed against fills); profit factor; Sharpe on daily R; maximum drawdown; worst day; the daily R distribution (mean, standard deviation, skew, kurtosis, 1st and 99th percentiles); yearly performance; the cost sensitivity ladder; the optimistic same-bar row; and the FundingPips Standard 2-Step pass probability at 60 calendar days, with phase-1 completion, phase-2 completion, timeout, daily-loss failure and maximum-loss failure reported as separate lines, on identical bootstrap starts for A and C.

Baseline to beat, from the record: Strategy A at 0.75%/sd passes 7.4% of 60-day attempts, 23.8% at 90 days, 36.5% at 120, 59.0% at 180 and 81.6% at 250.

---

## 13. Choices that are mine, and can be struck

- **S1 — The exit clock.** Built as 16:00 London per the record, which closes an SPX500 trade at 11:00 New York. The alternative is 16:00 New York, the cash close: the London clock was an FX session end, an index's session end is the cash close, and the literal rule throws away the afternoon in which an index breakout typically earns or loses its day. Striking S1 changes R7 and R8 only.
- **S2 — The order's life.** Literal: live from 09:45 to the exit clock, 75 minutes. If S1 is struck, the order lives until the cash close.
- **S3 — The filter.** EMA(20) on H1 closes, read once at 09:30. Alternatives: close against the close four hours back; close against SMA(50). The definition is mine — the record's ORB had no trend filter, and he asked for one without specifying it.
- **S4 — The spread baseline**, 0.6 points and unconfirmed. A measured figure from his own platform replaces it; the ladder is reported either way.
- **S5 — The usable window starting in 2018.** The alternative is to keep 2010-2017 and accept a feed that tracked the index 4-6 points wide.
- **S6 — The daylight-saving correction.** Not really a choice: it is what the data says. Listed because it moves 6.7% of bars and a reader should be able to challenge it.

---

## 14. Provenance

- **R1-R5, the original-versus-near-miss determination and the 2,579-trade evidence:** read in the source documents and cited directly (11_final_record.md lines 55-60; 14_replication_preregistration.md lines 30-35; report_order27.md lines 33-39; 08_findings.md lines 845-846). Checked line by line on 8 December 2026: 11 lines 55-60 carry the stop at the opposite extreme, 1R as the range width, the 16:00 London exit, one trade per day and the two-position cap; 14 lines 33-35 carry the same stop and exit with no target, no trailing stop, no pyramiding and no re-entry after a stop. report_order27.md and 08_findings.md were not supplied to this agent, so the two near-miss citations rest on the retrieving agent's relay.
- **Contract, commission, leverage, lot cap:** FundingPips help centre, 2 Step Standard and Get Started pages, fetched 8 December 2026. Indices carry no commission on Standard; 1:20 on the two-step standard; 20-lot platform cap.
- **Notional per lot and the US30/NAS100 spread comparables:** the programme's cost model of 8 December 2026 (fundingpips-cost-model.json).
- **Price data:** HistData SPXUSD M1, 16 yearly archives 2010-2025, held at /downloads/spx.
- **Every count, median and cost figure in §3, §4, §8 and §10:** measured by this agent on that panel and reproducible from it.
- **Out-of-step dates (the +1 hour correction applies on these):** 2019 03-11 to 03-28 and 10-28 to 10-31; 2020 03-10 to 03-26 and 10-26 to 10-29; 2021 03-15 to 03-25 and 11-01 to 11-04; 2022 03-14 to 03-24 and 10-31 to 11-03; 2023 10-30 to 11-02; 2024 03-11 to 03-27 and 10-28 to 10-31; 2025 03-10 to 03-27 and 10-27 to 10-30.
