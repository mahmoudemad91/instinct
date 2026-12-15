# 05b - The ten-item rule-verification table

**Version 1.1.0 - 14 December 2026 - Status: complete. Every item checked against a live FundingPips page on 14 December 2026 between 09:55 and 10:03 EET.**

**Version 1.1.0 corrects item X.** Version 1.0.0 labelled the 1 percent trade-idea ceiling as contradicted and binding. The firm's live Trading Objectives page, read in a browser at 10:03 EET, classifies it as a guideline and says in terms that it is not a hard breach. The item is rewritten, the label changed, and the correction is logged in section 6.

Scope: the ten numbered items in section 3 of the closure brief, plus the pass trigger in section 2. No experiments, no simulator work, no contact with support. Nothing here is inferred from a previous document without being re-read on a live page today.

Product under review: **$5,000 2 Step Standard, 5 percent daily-loss configuration**, bought today (current rules, i.e. after the 28 September 2026 cut-over, not the Legacy Rules).

---

## 0. The answer, first

**Eight of the ten are Confirmed and can be relied on as written. Three are published but ambiguous, and the ambiguity sits in a place that matters. None is contradicted. The one item outside the ten, the 1 percent trade-idea ceiling, is Confirmed as a guideline and not a breach, which reverses the reading in version 1.0.0.**

| # | Item | Label |
|---|---|---|
| 1 | Maximum-loss floor static or changing between phases | **Confirmed** |
| 2 | 10 percent measured against original account balance in both phases | **Confirmed** |
| 3 | Daily loss on balance, equity, or both | **Confirmed** |
| 4 | Phase completion on equity or closed balance | **Confirmed** |
| 5 | How minimum trading days are counted | **Published but ambiguous** |
| 6 | Consistency rules on this exact account type | **Confirmed** |
| 7 | Open trades at the phase transition | **Published but ambiguous** |
| 8 | Daily reset and the daylight-saving schedule | **Confirmed** |
| 9 | Inactivity closures vs rule breaches: reset eligibility and discount | **Confirmed** |
| 10 | Repeated rapid failures changing trading conditions | **Published but ambiguous** |
| X | The 1 percent per trade-idea ceiling (outside the ten) | **Confirmed: guideline, not a hard breach** |

Nothing changed between the 13 December verification in `05-ACCOUNT-RULES` v1.9.2 and today's read. Every quote in that document reproduced word for word. The three ambiguous items were already carried there as assumptions A9, A11 and the conduct note in 2.12, but it did not name the exact question for any of them, and on item 5 the firm's own blog post sharpens the gap rather than closing it.

**The item that carries the most risk for the purchase decision is item 5**, because the pass probability is computed on an assumed definition of a trading day that the firm does not publish. Item X was flagged in version 1.0.0 as a termination risk and is withdrawn in 1.1.0: the firm publishes the ceiling as a guideline and says in terms that it is not a hard breach.

---

## 1. Method

Each item was checked by fetching the page live today and reading the wording, not by reading the archive. Where a page carries both the rule and an FAQ on the same rule, both were read. Where a second document states the same rule, both are quoted.

Sources read today, all fetched between 09:55 and 09:58 EET on 14 December 2026:

| id | page | url |
|---|---|---|
| S1 | 2 Step Standard (help centre, model article) | https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard |
| S2 | Terms and Conditions, effective 15 May 2026 | https://fundingpips.com/terms-and-conditions |
| S3 | Understanding Trading Mechanics | https://help.fundingpips.com/hc/en-us/articles/44559256768529-Understanding-Trading-Mechanics |
| S4 | Responsible Trading Policy (help article) | https://help.fundingpips.com/hc/en-us/articles/47328410434065-Responsible-Trading-Policy |
| S5 | Trading Conduct and Security Standards | https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards |
| S6 | Level Up Your Trading (reset schedule) | https://help.fundingpips.com/hc/en-us/articles/34447233911953-Level-Up-Your-Trading |
| S7 | Free Trial | https://help.fundingpips.com/hc/en-us/articles/45363484760209-Free-Trial |
| S8 | Blog: What Is Minimum Trading Days in Prop Firms | https://fundingpips.com/blog/what-is-minimum-trading-days-in-prop-firms (22 November 2026) |
| S9 | Blog: Multi-Model Update, three rules gone | https://fundingpips.com/blog/cfds-glory-days-are-back-three-rules-gone-fundingpips-updates (27 September 2026) |
| S10 | Trading Objectives, 2 Step Standard tab (read in the browser, not fetchable) | https://fundingpips.com/trading-objectives |

Two pages could not be used as primary evidence: `https://fundingpips.com/trading-rules` (JavaScript-rendered, empty body to a plain fetch) and the Trading Objectives page (renders one model tab at a time). Neither gap changes any label below, because the Terms duplicate the substance and the model article carries the rest.

---

## 2. The table

### Item 1 - Is the maximum-loss floor static, or does it change between phases?

**Confirmed. Static. It does not move between phases, and the page says so twice.**

> "Max Loss Limit: 10% of the starting account size. This is a static floor; it never moves. Equity or balance cannot touch this level at any point across all phases, including floating losses from open trades." - S1, "How is the Max Loss Limit calculated?"

> "Equity or balance cannot hit 10% below the starting account size at any time." - S1, hard-breach card

> "During the Evaluation Stage and Master Stage, you should not exceed the maximum loss limit which is based on a % of the initial account size. You must ensure that the maximum loss does not exceed the maximum loss limit at any given moment." - S2, 8(a)

> "The moment the account value touches or drops below the limit, even briefly, it is counted as a violation. It does not matter if the account recovers right after." - S1, FAQ

On $5,000 the floor is $4,500 in Phase 1 and $4,500 in Phase 2. Breach is on touch, floating counts. Checked 14 Dec 2026, 09:55 EET.

### Item 2 - Is the 10 percent measured against the original account balance throughout both phases?

**Confirmed. Against the initial account size, in both phases. The phrase is "starting account size" and "initial account size", never "current balance".**

> "Max Loss Limit: 10% of the starting account size." - S1

> "the maximum loss limit which is based on a % of the initial account size" - S2, 8(a)

> "2-Step Standard Model: 5% of the initial account size with no time limit" - S2, 8(c)(ii)(1), the phase 2 target

The anchor is the initial account size, not the current balance, so the floor is $4,500 in both phases. A floor computed from a carried balance, $4,860 under the S2 reading in `05-ACCOUNT-RULES`, would contradict the published wording. The question does not arise in practice either: Phase 2 arrives as a new account at the initial size ("Once all Phase 1 objectives are finished, the Phase 2 account will be ready! The new login details appear on the dashboard under Credentials." - S1), so the balance and the anchor are the same number. The readings differ in the buffer, not in the floor. `05-ACCOUNT-RULES` section 3 works the arithmetic.

Checked 14 Dec 2026, 09:56 EET.

### Item 3 - Is daily loss calculated on balance, equity, or both?

**Confirmed. Both, and the rule takes the higher of the two as the day's baseline. The running measure is equity.**

> "Daily Loss Limit 3% or 5% (based on the configuration you purchased) of the higher value between the opening balance or opening equity for that day. At the start of each trading day, the system records both balance and equity. Whichever is higher becomes the baseline. Equity cannot fall by more than Daily Loss Limit of that baseline at any point during the day, including floating losses from open trades." - S1

> "Both floating P&L and closed positions count toward the daily loss." - S1

> "Daily Loss Limit - The threshold for how much your account can lose in a single day, anchored to each day's opening balance or equity (resets at 00:00 Platform Time)." - S3, glossary

So: baseline = max(opening balance, opening equity); breach when equity, at any point, falls more than 3 or 5 percent of that baseline. A day that opens with unrealised profit has a higher floor and therefore more room in dollars, not less. Checked 14 Dec 2026, 09:56 EET.

### Item 4 - Does phase completion trigger on equity or on closed balance?

**Confirmed. Closed balance. Floating profit does not pass a phase, and the target must be met with nothing open.**

> "No. To pass either phase, the profit target must be reached with all open trades closed. Profits from trades that are still open do not count, even if they are showing a gain above the target." - S1, FAQ "If my open trades are showing a profit above the target, have I passed?"

> "The profit target must also be reached with all open trades closed, so floating profit above the target does not pass a phase." - S8

> "Balance - Your account size based on closed trades only. Does not include floating profits or losses from open positions." - S3, glossary

The rule describes a state, not a duration: the account must be flat with realised profit at or above target. Closing at market creates that state, so a floating gain converted to realised profit does count. Nothing on the page forbids it; closing is the only way to satisfy the rule. This is the same sentence on the 2 Step Flex and 2 Step Pro pages, and it says "either phase", so both phases are on one basis.

**One addition that the earlier document did not carry, and it is load-bearing for the simulator.** The target must still be met at the end, not only at the moment it was first touched:

> "The phase stays open until the remaining days are completed with the target still met and no loss limit touched." - S8

> "Suppose the balance reaches $108,000 on day two. A third trading day is still required, and a $500 loss on that day leaves the balance at $107,500, under the target. The phase is not passed until the balance is back at $108,000 with all trades closed." - S8, worked example

So a phase that touches target on day 2 and then gives some back has not passed until it is back above target on a day when the minimum-day count is satisfied. Whether the canonical engine re-checks the target at that moment or books the pass when target is first hit needs confirming against the code; if it books on first touch while days are short, it overstates the pass rate. Flagged, not asserted.

Checked 14 Dec 2026, 09:56 EET.

### Item 5 - How are minimum trading days counted?

**Published but ambiguous. The number is published and certain. The definition of a qualifying day is not published for the evaluation.**

The number, confirmed:

> "Complete a minimum of 3 trading days to pass. No minimum trading days when the 3% daily loss add-on is selected." - S1, Phase 1 and Phase 2

> "2-Step Standard Model: No Minimum Trading days for 3% Daily Loss and a Minimum of 3 trading days for 5% Daily Loss configuration" - S2, 8(d)(i)(3) and 8(d)(ii)(1)

> "2 Step Standard (5%) 3 | 2 Step Standard (3%) 0" - S9, Minimum Trading Days table

So on the account he is buying: 3 in Phase 1, 3 in Phase 2, six in total, and a phase cannot pass on fewer.

The definition, unresolved. The firm's own blog says only:

> "A trading day in an evaluation is a day on which the trader did something that the firm counts, measured on the firm's own clock." - S8

> "A day counts only when a qualifying trade happens on that day, so a closed market adds nothing." - S8

"Something that the firm counts" and "a qualifying trade" are both undefined for the evaluation. The blog defines the test for other products and not for this one: FundingPips Zero counts "a day ... when a trade is closed on that day with at least 0.25% net profit"; on a Master Account without the Swing add-on, a weekday overnight trade closed by the system "still counts as a valid trading day" while a weekend close "does not count as a valid trading day" (S1, S8). Neither sentence states the evaluation test.

**Why it matters.** The strategy is a one-trade-a-day stop book. If a day counts only when a trade is both opened and closed on it, then a trade carried past 00:00 platform time contributes nothing to the count, and a phase can need more calendar days than the trade count suggests. If a day counts when a position is opened on it, the count is reached sooner. On a 60-day horizon with a 3-day floor per phase, the difference is not fatal, but it moves every calendar-day median in the report and it changes how many paths are recorded as disqualified on minimum trading days.

**The question for support, one sentence, ready to send:**

> On a 2 Step Standard evaluation, does a day count toward the 3 minimum trading days if a position is opened on that day and closed on a later day, or must a trade be fully closed on the day for that day to count?

Checked 14 Dec 2026, 09:57 EET.

### Item 6 - Do consistency rules apply to this exact account type?

**Confirmed. No consistency rule applies to the evaluation on 2 Step Standard. A 35 percent consistency score applies only to the On Demand reward cycle on the Master account, which is a reward-eligibility condition and not a breach.**

The evaluation requirement list contains no consistency condition:

> "Phase 1 - Achieve an 8% profit target during Phase 1. Complete a minimum of 3 trading days to pass... Adhere to all trading rules and risk limits." - S1

The removal is published and dated:

> "Risk Per Trade Idea. Removed. Striking System. Removed. Profit Concentration. Removed. These three rules are removed on both the evaluation and the Master Account, on 1 Step Flex, 2 Step Standard, 2 Step Flex, and 2 Step Pro... These changes apply to new purchases only." - S9, 27 September 2026

The residual consistency score is confined to one reward cycle:

> "For 2 Step Standard, the 35% Consistency Score applies only on the On Demand reward cycle. It ensures that no single trading day accounts for more than 35% of the total accumulated profit... the consistency score does not reset after a reward is processed." - S1, FAQ

**A live inconsistency on the funded side, recorded because it is a real page conflict.** The same 27 September update says the Striking System was removed on the Master Account, and the current model page still applies it to the On Demand cycle: "The account is placed under the Striking System, with a warning trigger set at 1% of the account size, regardless of the account size", with a warning table splitting behaviour before and after 7 December 2026 (S1). One of the two is stale. It affects the funded stage only and nothing in the evaluation or the 60-day target, so it does not change any number here, but it will matter the day the first reward is requested.

Checked 14 Dec 2026, 09:56 EET.

### Item 7 - How are open trades treated at the phase transition?

**Published but ambiguous. The published rules jointly mean no position can be open at the transition, but no page states the transition treatment explicitly.**

The two statements that compose the answer:

> "To pass either phase, the profit target must be reached with all open trades closed." - S1, FAQ

> "Once all Phase 1 objectives are finished, the Phase 2 account will be ready! The new login details appear on the dashboard under Credentials." - S1, FAQ

Phase 2 is a separate account with its own credentials, and a phase cannot be passed while a position is open. So at the instant of the pass the Phase 1 book is flat, and there is nothing to carry across. That is the answer for every path the strategy will actually produce, because the strategy's own pass condition is a closed balance above target.

What is not published is the residual case and the mechanics:

- a position opened after the closed balance crossed target but before the dashboard registers the pass, and whether it is force-closed at the transition or left on an account that is no longer the live one;
- whether the Phase 1 account is closed or merely superseded;
- whether a trade opened on the day Phase 1 passes counts toward Phase 2's minimum trading days. `05-ACCOUNT-RULES` A9 assumes it is forfeited, which is the conservative reading.

There is a published parallel for breaches, not for passes: "What happens if I break one of the trading rules? The account is immediately locked. Any open trades are closed automatically, and the account switches to view-only mode." (S1). It does not extend to a pass.

**The question for support, one sentence, ready to send:**

> If a position is still open on the Phase 1 account at the moment the Phase 2 credentials are issued, is it closed automatically at that moment, and does a trade opened on the day Phase 1 passes count toward the Phase 2 minimum trading days?

Checked 14 Dec 2026, 09:56 EET.

### Item 8 - Does the daily reset follow the daylight-saving schedule?

**Confirmed. 00:00 platform time, which is 21:00 UTC in summer and 22:00 UTC in winter, with the switch on the first Sunday of March and the first Sunday of November. The three flat UTC+2 labels on the firm's own pages are contradicted by the firm's own dated notices and by three separate seasonal statements.**

The rule, from the model page:

> "The daily loss limit resets at 00:00 Platform Time. Seasonal Reset Time: - Summer Time: UTC+3 (21:00 UTC) - Winter Time: UTC+2 (22:00 UTC)" - S1

The switch dates, published on the same page in the Master auto-close table:

> "| Summer time | First Sunday of March | 20:45 to 21:00 UTC | | Winter time | First Sunday of November | 21:45 to 22:00 UTC |" - S1

Two independent restatements of the same seasonal rule, both read today:

> "- Summer Time: 00:00 UTC+3 (21:00 UTC) - Winter Time: 00:00 UTC+2 (22:00 UTC)" - S7, Free Trial, 5 percent section

> "the FundingPips trading day starts at 00:00 Platform Time, which is UTC+3 in summer (21:00 UTC) and UTC+2 in winter (22:00 UTC)" - S8, 22 November 2026

**The three flat UTC+2 labels, all verified present on the live pages today.** They are stale template copy from winter-dated notices, and each is demonstrably wrong on its own date:

| label | page | date it applies to | platform offset on that date |
|---|---|---|---|
| "10% Profit Target: No Longer Offered, effective 24 July 2026 at 06:00 Server Time (UTC+2)" | S1 | 24 July 2026 | UTC+3 |
| "Leverage Update: Effective 16 March 2026 at 23:59 Server Time (UTC+2)" | S1 | 16 March 2026 | UTC+3 (switch was 1 March) |
| "The limit resets at 00:00 Platform Time (UTC+2)" | S7, 3 percent section | a current rule statement, not a dated notice | UTC+3 in summer |

The first two are self-defeating: both dates fall after the first Sunday of March, when the platform is already on UTC+3, and both notices still print UTC+2. The third is a flat label on the same page that carries the seasonal table 40 lines above it. Read literally, a flat UTC+2 puts the reset at 22:00 UTC all year, which would move every daily boundary by an hour for seven months of the year.

**Resolution, one sentence:** the seasonal table governs, because it is the only statement that is internally consistent, it is repeated on three pages including a firm-authored blog post dated 22 November 2026, and the firm's own Master auto-close windows and its "5:00 PM ET rollover" language both land on exactly those two UTC times.

**What it costs to be wrong:** nothing on date-labelled daily data. The engine is insensitive to the boundary at 0, 21 and 22 UTC (documented in `05-ACCOUNT-RULES` 4.2), and the strategy holds nothing overnight. It matters only for a live account's first and last hour of the day.

Checked 14 Dec 2026, 09:56 EET.

### Item 9 - Do inactivity closures and rule breaches carry identical reset eligibility and discount?

**Confirmed. Same eligibility, same schedule, same seven-day window, same restart point. Both are named in one sentence before one price list.**

> "If an account is breached due to trading behavior, risk violations, or inactivity breaches, it can restart quickly without changing the setup with a discounted reset shown below. - Phase 1 Reset: 12% OFF - Phase 2 Reset: 10% OFF - Master Account Reset: 7% OFF" - S1

> "If an account is breached, due to trading behavior, risk violations, or inactivity breach, a reset option will be available on the dashboard. Available for 7 calendar days after the breach, keep the same model, account size, and trading platform." - S6

> "All resets restart the account from Phase 1, regardless of the phase in which the account was breached." - S6

And the inactivity case is answered explicitly rather than by implication:

> "My account was closed for inactivity. Can I get an Evaluation Reset? Yes. Evaluation Resets are available when an account is breached due to inactivity. The applicable discount depends on the phase, and the account will restart from Phase 1 after the reset." - S1, FAQ

> "Is there a reset option if my Evaluation Account is breached? Yes. If a Phase 1 or Phase 2 account is breached due to trading rules or risk violations, a Reset option with a 12% discount on Phase 1 and 10% discount on Phase 2 and 7% on a Master will appear on the dashboard within 7 calendar days of the breach. If a Phase 2 account is reset, it restarts from Phase 1." - S1, FAQ

So a daily-drawdown breach and a 30-day inactivity closure carry the same price, the same window, the same account number, model, size and platform, and both restart at Phase 1. The reset price is a function of the phase at breach, not of the cause. On the $39 account a Phase 1 reset is $34.32.

**The one gap, and it is a third category rather than a difference between these two.** A prohibited-practice termination is not priced by the reset table at all, and the Terms reserve the right to end the relationship instead:

> "The Company may terminate the contract, stop providing all services, deduct the trades, implement new restrictions, or decrease leverage on a specific Customer account or on any Customer's accounts." - S2, 9(d)

> "the Customer's account and Services will be terminated and canceled without any refund of the fees paid" - S2, 8(f)

Whether a conduct finding still gets the 12 percent reset is not published. It does not affect the comparison the report needs, because a drawdown breach and an inactivity closure are the two causes the strategy can produce and they are priced identically. It does affect what a reset ladder costs if a conduct flag ever lands, and that risk is unpriced.

Checked 14 Dec 2026, 09:57 EET.

### Item 10 - Can repeated rapid failures change trading conditions or restrictions?

**Published but ambiguous. The firm publishes the pattern and reserves the right to change the terms of the next account. No threshold, no notice, no defined consequence.**

The pattern is named in the contract, in the Responsible Trading Policy that forms Appendix A:

> "Repeated rapid account failures: trading in a pattern of losing multiple accounts in short succession, where the frequency and speed of failure are not reasonably explained by ordinary trading variance indicating an approach driven by chance rather than a considered, risk-aware strategy carried consistently across accounts." - S2, Appendix A

And the consequence is reserved in the same appendix:

> "Previous Accounts Performance - Your trading activity and performance across previous Accounts may be considered when determining the conditions applicable to any new Account. Based on this review, we may apply different trading conditions, risk parameters, rules or onboarding requirements where deemed necessary for risk-management purposes. Previous account performance may include, but is not limited to, trading behavior, risk exposure, consistency, profitability, drawdowns, violations, and overall history." - S2, Appendix A

With a supporting sentence on notice:

> "If FundingPips flags my trading behavior, will I be notified before any action is taken? Not always. Depending on the severity of the behavior detected, the Responsible Trading Team may reach out to request clarification before taking action, such as reducing leverage or imposing trade limits." - S5, FAQ

So the answer to the yes/no is published: it can happen, and it is explicitly tied to a history of drawdowns and violations across previous accounts. What is not published is anything he can plan against: no number of failures, no speed, no window, no notice requirement, no statement of what the different conditions would be, and no appeal. "May" throughout.

**Consequence for the decision, stated plainly.** The reset price of $34.32 per breach is not the whole cost of a high-breach strategy. The published clause makes a history of fast failures a reason to change the terms of the next purchase, and the strategy's breach rate is the input to that clause. This is a reason to prefer a configuration with a lower breach rate at equal pass probability, and it is a cost the fee model does not carry.

**The question for support, one sentence, ready to send:**

> Is there a published or internal threshold for how many breached or reset accounts in a given period triggers a review of the trading conditions on a new account, and would a trader be told before those conditions were applied?

Checked 14 Dec 2026, 09:57 EET.

### Item X - The 1 percent per trade-idea ceiling (outside the ten)

**Confirmed: it is a guideline, not a hard breach. The version 1.0.0 label on this item was wrong and is withdrawn.**

The firm's live Trading Objectives page, read in a browser today at 10:03 EET with the 2 Step Standard tab selected, puts the clause in a block headed GUIDELINES and keeps it separate from a block headed LIMITS - HARD BREACHES:

> "Trade responsibly: keep risk within our 1% guideline per trade idea or position. A guideline, not a hard breach. Measures may apply under our Responsible Trading Policy." - S10

That is the operative classification, in the firm's own words, on the page a buyer reads before purchase, and it is not a breach ground. The help centre says the same:

> "As a guideline, it's best to keep the risk on each trade idea or position within 1%. It does not close the account." - S4

**Where the earlier reading came from, and why it does not survive.** Appendix A of the Terms states the same figure in the imperative: "it is crucial not to risk more than 1% per trade, trade idea, or position. Your largest losing trade should not exceed 1% of the account size." Section 8(e) makes the Responsible Trading Policy a thing the customer "shall not ... perform simulated FOREX Trading in violation of", and 8(f) attaches termination without refund to a failure of 8(e). Read alone, those three sentences make a 1.3 percent trade idea a termination event, and that is the reading version 1.0.0 took.

Against them stand two current firm pages that classify the same figure as a guideline and, in one case, in the exact words "not a hard breach". The contract is the binding text, but a contract clause that converts a published guideline into a termination ground is not a reading the firm takes anywhere, and the consequence it names for a breach of the policy is discretionary measures rather than automatic detection. The practical position: a trade idea above 1 percent is a conduct flag with measures available under the policy, not a void. It does not belong in the cost model and it should not be described to him as a breach risk.

**One genuine defect found in the contract while checking this.** 8(e)(iii) incorporates "the current trading rules of FundingPips which are available at https://www.fundingpips.com/trading-rules". That URL returns 404, "This page could not be found", opened in a browser today at 10:02 EET. The site's own navigation carries no such link, and the live equivalent is /trading-objectives, the page quoted above. So the third document incorporated by 8(e) does not resolve, and the only live rules page is the one that calls the 1 percent a guideline.

**The aggregation question, answered separately.** The definition of a trade idea is the firm's: "All results from a single trade idea are counted together. A trade idea can be any of the following: One trade; Multiple trades running together on the same instrument and in the same direction; Two or more new trades opened within 10 minutes of closing a losing trade" (S4, and the same three-part list on S1 under the Striking System). But the contract never defines the term: "trade idea" appears once in the whole of it, in the Appendix A sentence, undefined. Applying the firm's definition to the contract clause is inference, not their statement. Because the clause is a guideline and not a hard breach, the inference carries no termination even if it is right.

**What remains worth knowing, and it is now small.** The baseline permits two concurrent gold positions, because S04 exists to test capping them. A same-direction overlap would be a 1.3 percent trade idea on the firm's definition, which is a conduct flag under a guideline, not a breach. That is worth measuring from the trade lists and is not a reason to change the configuration.

Checked 14 Dec 2026, 10:02 to 10:03 EET.

---

## 3. What this table changes, and what it does not

**What it changes.**

1. **Item 5 is a live assumption in every pass probability in the report.** The engine counts a platform day with a completed trade in that phase. The firm publishes the number and not the definition. If the definition is stricter, calendar-day medians rise and the count of paths disqualified on minimum trading days rises. The exposure is bounded by the 3-day floor and is small on a 60-day horizon, but it is not zero and it should be stated as an assumption in the report rather than presented as a rule.
2. **Item 4 carries a second sentence the earlier document did not use.** "The target still met" means a phase that touches target and gives some back has not passed. If the engine books a pass at first touch without re-checking the target when the day count completes, it overstates pass rates. This is a code check, not a rule question.
3. **Item X is a termination risk that is not in the cost model.** It is the only published rule in this set whose breach cannot be reset, and it is reachable at 0.65 percent risk through trade-idea aggregation alone. It costs nothing to check and it should be checked before the $39 is spent.
4. **Item 10 puts a price on a high-breach configuration that the fee ladder does not carry.** A history of fast failures is a published reason to change the terms of the next account, at the firm's discretion, with no threshold and no notice requirement.

**What it does not change.** The frozen baseline, the 45.8 percent within-60-days figure, the 68.3 percent eventual and the 4.2 percent breach rest on items 1, 2, 3, 4, 6 and 8, and all six are Confirmed on live pages today with the same wording the engine was built on. No rule that feeds a simulator parameter moved between 13 December and today. The strategy's own arithmetic is untouched.

**What he can rely on without qualification:** the static floor at $4,500 in both phases, the 10 percent anchored to the initial size, the daily floor from the higher of opening balance and opening equity on equity at all times, closed balance as the pass trigger, no consistency rule on the evaluation, and one reset schedule for both a drawdown breach and an inactivity closure.

**What he cannot rely on, and should be told in one line each:** how a trading day is defined (item 5), what happens to a position at the phase transition (item 7), and whether a run of fast failures changes his next account's terms (item 10).

---

## 4. The questions, ready to send

1. On a 2 Step Standard evaluation, does a day count toward the 3 minimum trading days if a position is opened on that day and closed on a later day, or must a trade be fully closed on the day for that day to count?
2. If a position is still open on the Phase 1 account at the moment the Phase 2 credentials are issued, is it closed automatically at that moment, and does a trade opened on the day Phase 1 passes count toward the Phase 2 minimum trading days?
3. Is there a published or internal threshold for how many breached or reset accounts in a given period triggers a review of the trading conditions on a new account, and would a trader be told before those conditions were applied?
4. Low priority, and only if a reply is needed: what measures can follow a trade idea above the 1 percent guideline under the Responsible Trading Policy, and are they applied automatically by monitoring or only after a review? The classification itself is no longer in doubt: the Trading Objectives page calls it a guideline and not a hard breach.

None of these blocks the purchase. Questions 1 and 2 change modelling assumptions and can be handled as stated assumptions if support is slow. Question 3 is a conduct question whose answer changes what a bad run costs, not whether the strategy works. Question 4 is now optional.

---

## 5. Verification log

| item | page(s) read | retrieved | result |
|---|---|---|---|
| 1 | S1, S2 | 14 Dec 2026 09:55-09:56 EET | unchanged from 13 Dec |
| 2 | S1, S2 | 14 Dec 2026 09:56 EET | unchanged |
| 3 | S1, S3 | 14 Dec 2026 09:56 EET | unchanged |
| 4 | S1, S3, S8 | 14 Dec 2026 09:56-09:57 EET | unchanged, plus the "target still met" sentence, new |
| 5 | S1, S2, S8, S9 | 14 Dec 2026 09:56-09:57 EET | number unchanged, definition gap confirmed on the firm's own blog |
| 6 | S1, S9, S5 | 14 Dec 2026 09:56 EET | unchanged, plus the Striking System conflict on the funded side, new |
| 7 | S1 | 14 Dec 2026 09:56 EET | unchanged, still no explicit statement |
| 8 | S1, S7, S8 | 14 Dec 2026 09:56 EET | all three flat UTC+2 labels present and dated, unchanged |
| 9 | S1, S6, S2 | 14 Dec 2026 09:57 EET | unchanged, plus the explicit inactivity FAQ |
| 10 | S2 Appendix A, S5 | 14 Dec 2026 09:57 EET | unchanged |
| X | S2 Appendix A, S2 8(e), S2 8(f), S4, S1, S10 | 14 Dec 2026 09:57-10:03 EET | **label reversed in 1.1.0**: S10 classifies it as a guideline, not a hard breach |

Retrieval method: plain fetch of each page, text read in full, quotes copied from the fetched text. The 2 Step Standard page was 22,580 characters as fetched and the Terms 355 lines; both were read end to end rather than searched, so a rule stated in an unexpected section would not be missed. The one exception is the Terms, which was searched for the reset, refund, appendix and initial-size clauses after a full read of sections 8, 9 and 12 and Appendix A.

No page changed between the 13 December verification and today's read. The absence of change is itself a finding: the firm is not mid-edit on this model.

---

## 6. Changelog

**1.1.0 - 14 December 2026, 10:03 EET.** Item X relabelled from Contradicted by available evidence to Confirmed, guideline not a hard breach, after reading the Trading Objectives page in a browser. That page was unreachable by plain fetch, which is why version 1.0.0 rested on the Terms alone. It carries the clause inside a GUIDELINES block, states "A guideline, not a hard breach", and lists the consequence as "measures may apply under our Responsible Trading Policy". Two things are added: the definition of a trade idea is the firm's but its application to the contract clause is inference, and the URL that 8(e)(iii) incorporates returns 404.

Two consequences for anything already sent on the strength of 1.0.0. Any frequency attached to the 1 percent ceiling should be withdrawn: the ceiling is not an automatic breach and there is no published enforcement mechanism. And any statement that a 1.3 percent trade idea voids an evaluation should be corrected to a conduct flag under a guideline.

**1.0.0 - 14 December 2026, 09:58 EET.** First issue. Ten items plus the 1 percent ceiling.
