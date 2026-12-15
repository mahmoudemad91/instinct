# 8. FundingPips Challenge Simulation Specification

**Version 1.0 — 15 December 2026**
**Status: specification. No new results in this document. Every rule statement is quoted from the page it was read on, and the reading date is given.**
**Purpose: a reader with the trade data and this document should be able to reproduce the simulation without reading the code.**

---

## 0. The finding that constrains everything below

At the 1 percent per-trade ceiling the Terms impose, the two-phase target is 13R: phase 1 needs 8 percent of the starting balance and phase 2 needs 5 percent of the same starting balance, and at 1 percent risk per trade each R is 1 percent of the balance, so $650 on a $5,000 account is 13R.

Spread over 40 trades in 60 calendar days, that is **0.32R per trade**. The best rule measured anywhere in this programme delivers 1.88R per 60 days, which is 0.047R per trade, a factor of **6.9 short**.

This is a constraint on the research target, not a defect in the simulation. No parameter of the engine described below changes it: the shortfall is in the edge available per trade and in the number of trades available, and both are properties of the strategy, not of the account model. Any run that appears to clear 13R inside 60 days under the 1 percent ceiling is either trading above the ceiling, or has more than 40 trades in the window, or is not measuring what it claims.

---

## 1. Scope

This document specifies how to simulate an attempt to pass a FundingPips 2-Step Standard evaluation, in a way that reproduces the programme's published results and can be checked against them.

It has three parts:

- **Section 2** states the rules, each quoted, each with its source.
- **Section 3** states what the rules do not settle, so a reader knows which conventions are the firm's and which are the simulator's.
- **Sections 4 to 6** specify the engine: the unit of analysis, the state machine, the clock, the sizing, the treatment of concurrent strategies, and the outputs.

The reference account throughout is **$5,000, 2-Step Standard, 5 percent daily loss configuration, three minimum trading days per phase**. Every rule below also applies at other sizes; only the lot arithmetic changes.

---

## 2. The rules, as published

All statements read live on 15 December 2026.

| Rule | Value | Source |
|---|---|---|
| Phase 1 target | 8% of the initial account size | 2 Step Standard help page; Terms 8(c)(i)(3) |
| Phase 2 target | 5% of the initial account size | 2 Step Standard help page; Terms 8(c)(ii)(1) |
| Maximum loss | 10% of the starting account size, static | 2 Step Standard help page |
| Daily loss limit | 3% or 5% of the higher of that day's opening balance or equity | 2 Step Standard help page; Terms 8(b) |
| Minimum trading days | 3 per phase at the 5% daily configuration; 0 at the 3% configuration | 2 Step Standard help page; Terms 8(d) |
| Phase boundary | A new account with new credentials, at the initial size, with its own floor and target | 2 Step Standard help page, FAQ; Terms 8(c)(ii) |
| Maximum risk per trade | 1% per trade, trade idea or position | Terms Appendix A (binding); help centre policy (guideline) |
| Inactivity | Breach if no completed trade in 30 consecutive calendar days | 2 Step Standard help page |
| Daily reset | 00:00 platform time, 21:00 UTC in summer and 22:00 UTC in winter | 2 Step Standard help page; settled in the rules document §2.1 |

### 2.1 The two phases

> "Achieve an 8% profit target during Phase 1." — "Complete a minimum of 3 trading days to pass. No minimum trading days when the 3% daily loss add-on is selected."
> "Achieve a 5% profit target during Phase 2." — same minimum-day wording.
> — https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard

Terms 8(c): "2-Step Standard Model: 8% of the initial account size with no time limit" (Student account) and "5% of the initial account size with no time limit" (Practitioner account). There is no time limit on either phase.

The 10 percent phase-1 target is retired: "10% Profit Target: No Longer Offered, effective 24 July 2026 at 06:00 Server Time (UTC+2)."

### 2.2 The maximum overall loss

> "Max Loss Limit: 10% of the starting account size." — "Equity or balance cannot hit 10% below the starting account size at any time."

It is measured **against the starting size**, not against a high-water mark, so it does not trail. It is breached **on touch**, and floating P&L counts: the equity of an open position is what is tested, not the balance after it closes.

### 2.3 The daily loss limit

> "At the start of each trading day, the system records both balance and equity. Whichever is higher becomes the baseline. Equity cannot fall by more than Daily Loss Limit of that baseline at any point during the day, including floating losses from open trades."

Terms 8(b): "based on a % of the starting equity or balance of the day. For the purpose of this rule, the higher value between equity and balance will be used ... based on the equity or balance at 00:00 CEST/server time and will remain in effect until the next 00:00 CEST/server time."

Three consequences for the engine: the baseline is **the higher of the two**, it is fixed **at the start of the day** and does not move during it, and the test is **on touch, intraday, on floating equity**.

### 2.4 Minimum trading days

Three trading days per phase at the 5 percent daily configuration, zero at the 3 percent configuration. A phase cannot be passed before the third trading day of that phase, even if the target is reached earlier. A trading day is a day on which at least one trade is executed.

### 2.5 The phase boundary

Phase 2 is a **new account**, not a continuation:

> "Once all Phase 1 objectives are finished, the Phase 2 account will be ready! The new login details appear on the dashboard under Credentials."

Its target is stated against the initial size ("5% of the initial account size", Terms 8(c)(ii)(1)), and its floor against the same reference ("10% of the starting account size"). The published reading is therefore: **each phase starts at the initial balance, with its own floor at 90 percent of it, and the drawdown does not carry across the boundary.**

### 2.6 The maximum risk per trade, and which document governs

Two live documents state a 1 percent standard and they do not agree on what it is.

Help centre, https://help.fundingpips.com/hc/en-us/articles/47328410434065-Responsible-Trading-Policy:
> "As a guideline, it's best to keep the risk on each trade idea or position within 1%. It does not close the account."

Terms Appendix A, https://fundingpips.com/terms-and-conditions:
> "it is crucial not to risk more than 1% per trade, trade idea, or position. Your largest losing trade should not exceed 1% of the account size."
> "Failure to comply with these requirements may result in actions against the trader, including suspension or termination of trading privileges."

The Terms make the appendix binding: 9(b) requires the customer not to trade "in violation of ... (iv) the Responsible Trading Policy set out in Appendix A", and 9(d) and 9(e) attach termination of the contract and the loss of any refund.

**The contract governs.** A simulation that assumes risk above 1 percent per trade is modelling something the agreement does not permit, whatever the help centre says about the account not being closed. The scope is all three of trade, trade idea and position, and the help centre defines a trade idea as:

> "One trade; Multiple trades running together on the same instrument and in the same direction; Two or more new trades opened within 10 minutes of closing a losing trade"

So the ceiling aggregates correlated positions rather than multiplying across them.

A separate and narrower 1 percent rule exists on the Master Account under the Striking System ("The Striking System applies when the closed and floating loss on one trade idea reaches 1% of the Master Account size"), with a warning ladder rather than an instant breach. It is not an evaluation rule and must not be applied to phases 1 and 2.

### 2.7 Inactivity

> "The account is breached if no trades are completed in 30 consecutive calendar days. At least one complete trade, opened and fully closed, must occur within any 30-day window to keep the account active."

A trade counts only when it is fully closed. Leaving a position open does not pause the timer.

### 2.8 The reset hour

The daily baseline resets at **00:00 platform time**, which is **21:00 UTC in summer and 22:00 UTC in winter**, the platform moving to UTC+3 on the first Sunday of March and back to UTC+2 on the first Sunday of November.

Note the site's own inconsistency: three places label platform time as a flat UTC+2, including two summer-dated notices on the 2 Step Standard page. The seasonal table, the trading-day definition in Understanding Trading Mechanics ("the close of the New York session: 5:00 PM ET"), and the Master auto-close window table (20:45 to 21:00 UTC in summer, 21:45 to 22:00 UTC in winter) all agree with each other and contradict the flat labels. The seasonal table governs. Full argument in the rules document, section 2.1.

### 2.9 Conduct constraints that bound what may be simulated

- **Hedging is prohibited.** Terms 9(b)(i) lists "hedging" among prohibited methods; the help centre states such activities "will result in account termination". Neither document defines what counts as hedging.
- **Concentration.** Terms 9(b) prohibits "opening substantially larger position sizes compared to the Customer's other trades" and "opening a substantially smaller or larger number of positions", and reserves the right to judge practices at its discretion.
- **Position caps.** A "20-Lot Max per Click / Trade" applies across all instruments, with a separate 1-lot cap on crypto. No aggregate lot cap and no maximum number of open positions are published.

---

## 3. What the rules do not settle

These are documentation gaps, not ambiguities between two published positions. Each is a convention the simulator must declare.

1. **The phase-boundary reset is supported but never stated in one sentence.** Three separate statements imply it (a new account, a target measured off the initial size, a floor measured off the starting size) and nothing contradicts it, but no page says "the drawdown resets". A run must state which reading it uses and must not present the other as impossible.
2. **Hedging is named but undefined.**
3. **No OCO rule is published anywhere.** A simulation must not assume one exists.
4. **Whether Appendix A's 1 percent is enforced in practice** is not published. The simulation treats it as binding because the contract does.
5. **The intraday path is not in the trade data.** Every published result rests on a trade-level approximation: one adverse excursion per trade, not a tick path. Where real intraday data exists (the Nasdaq excursion files) it should be used and the difference reported.

---

## 4. Simulation design

### 4.1 The unit of analysis: the attempt

One attempt is a fresh $5,000 account started on a given date and run until it **passes both phases**, **breaches a rule**, or **runs out of the evaluation window**. The unit is the attempt, not the trade, not the calendar block. Rates are the fraction of attempts with each outcome.

Attempts start on a fixed grid of dates (every 21 calendar days in the published validation work, giving 85 starts over 2020-2024), so that two arms can be paired on identical start dates and identical trade sequences.

### 4.2 State

Per attempt: phase (1 or 2), balance, equity, the day's opening baseline, the number of trading days completed in the phase, the number of calendar days elapsed, and the open positions.

### 4.3 The trade step

For each trade, in the order the strategy would have taken them:

1. Compute the position size from the risk rule (§4.6) and the trade's stop distance.
2. Record the worst point of the trade as the stop: equity during the trade falls to `balance − risk_amount` before resolving.
3. Test the floor and the daily limit **at that worst point** (§4.5), because both are breached on touch.
4. Resolve the trade at its realised R: `balance += risk_amount × R`.
5. Test the pass condition (§4.5).

Costs are already inside `R` in the programme's trade files (`net_R` is net of commission and spread); stop slippage is added separately as a sensitivity at 0, 0.05, 0.10 and 0.20R.

### 4.4 The daily boundary

At the start of each trading day: `baseline = max(balance, equity)`. The daily floor for that day is `baseline × (1 − daily_limit)`, fixed until the next reset. The reset happens at 00:00 platform time (§2.8).

With date-only trade data the engine buckets trades by their exit date and treats that label as the platform day. The reset hour therefore does not move a breach count on date-only data, and this must be stated rather than implied: no stream in the programme carries a time of day, so a trade cannot be placed on one side or the other of a 21:00 versus 22:00 boundary.

### 4.5 Breach and pass, in this order

Tested at every trade's worst point and at every close:

- **Floor**: `equity ≤ 0.90 × initial_size` for the phase → breach, cause `max_loss`.
- **Daily**: `baseline − equity ≥ daily_limit × baseline` → breach, cause `daily_loss`.
- **Inactivity**: 30 consecutive calendar days with no completed trade → breach, cause `inactivity`.

Passed, at a close only:

- `balance ≥ target` for the phase, **and** all positions are closed, **and** at least 3 trading days have completed in that phase.

Floating profit does not pass a phase: "To pass either phase, the profit target must be reached with all open trades closed." Phase 1 then advances to phase 2 with a fresh balance at the initial size.

When two conditions are touched by the same trade, the order above decides the **label**, not whether the attempt failed. Report both if both are touched.

### 4.6 Sizing, and how risk changes

Two sizing rules, both to be reported:

- **Fixed fraction.** `risk_amount = r × initial_size`. Constant for the attempt. This is the baseline the floor-aware rule is measured against.
- **Floor-aware multiplier.** `risk_amount = r × balance × m`, with `m` falling as equity approaches the floor: a reference form is `m = clip((equity − floor) / (k × initial_size), 0, 1)` with `k` declared. The engine actually used must state its own formula; the reference form is here so a reader can implement something and check the shape.

**Risk never increases after a loss.** No martingale, no recovery doubling. This is not a rule the firm publishes; it is a design constraint, because a strategy that increases size after losses is exactly the "recovering losses by taking larger positions" conduct Appendix A describes, and a simulation that assumed it would be modelling a prohibited practice.

**Quantisation.** Positions are whole lots at the instrument's minimum step (0.01 lot). At $5,000, one minimum gold lot risks roughly 0.4 to 0.6 percent of the account depending on the trade's stop width, so a 0.65 percent target is expressible only within that band, and a required size below half a minimum lot is a skip. Any run must report how many trades were skipped for this reason and what dollar risk each skip avoided.

### 4.7 The calendar clock

The clock is **60 calendar days** for the two phases together, not per phase. Attempts that have not resolved by day 60 are censored as `open_at_day_60` and reported separately: censoring is not failure, and merging the two inflates or deflates every rate.

Trades entered on or before the cut date are included; positions still open at the cut are closed at the last available mark or, in the harsher convention the programme adopted, truncated at the boundary and counted as open. The convention must be declared.

### 4.8 Losing streaks

A losing streak is not a special case in the engine: it is a sequence of trades whose combined floating excursion is tested against the daily limit at each step. Three things must be reported alongside the headline, because they are where streaks do their damage:

- the number of attempts whose breach cause was the **daily limit** rather than the floor;
- the worst single-day loss as a fraction of that day's baseline;
- the longest run of consecutive losses inside one day.

The payoff shape matters more than the edge here. At equal expectancy, a 1R-win/1R-loss shape at a 50 percent win rate needs the same edge as a 3R-win/1R-loss shape at 25 percent, but the second breaches the daily limit far more often, because a 75 percent loss rate makes runs of eight losses inside one day common. A low-win-rate, high-payoff strategy is the worst possible fit for a 5 percent daily limit, which inverts the usual intuition.

### 4.9 Multiple simultaneous strategies

The four cells of the book are **one account**, not four. That has three consequences the engine must implement:

1. **Aggregate equity.** The floor and the daily limit see the sum of all open positions' floating P&L, not each cell separately. A cell cannot breach alone; the account breaches.
2. **Correlated exposure.** Three of the four cells trade gold. Two positions in the same instrument and direction are one trade idea under the firm's own definition, so their combined risk is what the 1 percent ceiling applies to. Report the distribution of simultaneous same-direction exposure and the worst combined risk as a fraction of the account.
3. **Sequencing.** Overlapping signals consume the same daily budget. When two signals arrive while a position is open, the engine must record which was taken and which was skipped, and why.

Correlation between cells should be carried by a **block bootstrap on the joint trade stream** (resample 60-day blocks of all cells together, preserving the within-block ordering and co-movement) rather than by drawing cells independently. Independent draws destroy exactly the clustering that produces breaches.

### 4.10 Uncertainty

Two intervals, never merged into one:

- **Historical sampling uncertainty**: from the finite history, by block bootstrap over 60-day blocks (4,000 resamples in the published work).
- **Simulation uncertainty**: from the finite number of paths, where a parametric stream is used.

A single interval that combines them hides which of the two is driving the width, and the two have different remedies: more history, or more replicates.

### 4.11 Arms and pairing

Every arm runs on the same start dates and the same trade sequence as its control. The statistic is the **paired difference** between arms, attempt by attempt. Unpaired differences on 85 attempts are dominated by which starts happened to be lucky.

---

## 5. Outputs

For each arm, report:

| Output | Definition |
|---|---|
| **Probability of passing both phases** | Fraction of attempts reaching the phase-2 target with all positions closed, at any time inside the window |
| **Probability of breaching any rule** | Fraction of attempts breaching the floor, the daily limit or inactivity, split by cause |
| **Distribution of completion times** | Calendar days from start to the close that completes phase 2: median, 25th and 75th percentile, and the full survival curve |
| **The same three inside 60 calendar days** | Each of the above restricted to completions on or before day 60, with attempts unresolved at day 60 reported as censored rather than as failures |

Supporting detail, fixed for every run so results are comparable: phase-1 rate; phase-2 conditional rate; eventual completion with no time limit; stall rate; executed and skipped trades with skip reasons; maximum floating drawdown; maximum simultaneous exposure; worst combined same-direction risk; weekend-held positions; estimated fee cost per funded account.

---

## 6. Reproducibility checklist

A run is reproducible when a reader can answer all of these from the record:

1. The exact rules used, with the reading date of each source page.
2. Which phase-boundary convention was used (§3.1), and the sensitivity to the other.
3. The sizing rule, its parameters, and the multiplier formula if one is used.
4. The lot step and contract specification for every instrument.
5. The cut convention at day 60.
6. The block length, the number of blocks, the number of resamples and the seed.
7. The number of paths, for a parametric stream.
8. Code hashes, and the result of a reconciliation run against the frozen baseline.
9. The cost basis: commission, spread and swap per instrument, and whether `R` is net or gross.

The programme's own guard is a **field-by-field comparison of every attempt against the previous engine**, with the new switches at their defaults: 85 attempts compared, 0 mismatches, before any new number is read. A port that cannot pass that test is not a port.

---

## 7. Limitations

- **No intraday path before 2026 for gold.** Three of the four cells can only be simulated on a trade-level approximation for the whole history. Every gold result is approximate and must be labelled so.
- **The entry-bar question is unresolved.** A quarter to a half of the book's trades enter and stop out on the same recorded day (23.4 percent for gold A3, 50.4 percent for Nasdaq A3, full history). Whether that is legitimate depends on where the entry sits inside the bar, which the trade files cannot show, because they record dates and no prices.
- **Date-only data.** No stream carries a time of day, so the daily reset hour cannot affect a breach count, and a close that happened after the boundary is filed one day early.
- **The trade files do not record exit type.** The `exit_kind` column is the constant string "trailed" on every row of every cell, so a port cannot be reconciled against them by exit type.
- **The frozen baseline was developed with knowledge of the full history.** A paired comparison still measures an increment correctly, but the absolute level of the control is optimistic and must be labelled as such wherever it appears.

---

## 8. Sources

All read 15 December 2026.

| Page | URL |
|---|---|
| 2 Step Standard (targets, max loss, daily loss, min days, phase 2 credentials, inactivity) | https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard |
| Terms and Conditions (8(b), 8(c), 8(d), 9(b), 9(d), 9(e), Appendix A) | https://fundingpips.com/terms-and-conditions |
| Responsible Trading Policy, help centre version | https://help.fundingpips.com/hc/en-us/articles/47328410434065-Responsible-Trading-Policy |
| Trading Conduct and Security Standards (forbidden strategies, hedging) | https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards |
| Understanding Trading Mechanics (trading-day definition, worked loss examples) | https://help.fundingpips.com/hc/en-us/articles/44559256768529-Understanding-Trading-Mechanics |
| FundingPips Legacy Rules (28 September 2026 cut-off) | https://help.fundingpips.com/hc/en-us/articles/51307058233361-FundingPips-Legacy-Rules |
