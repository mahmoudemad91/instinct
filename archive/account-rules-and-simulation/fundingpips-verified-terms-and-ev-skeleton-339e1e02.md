# FundingPips 2-Step Standard: verified terms and EV skeleton

Consolidated from live reads on 13 December 2026 (09:57 to 10:38 EET). Written by the FundingPips terms and economics task agent at the point of expiry, 14 December 2026, because the substance existed only in two agent messages and in no file.

Every number below was read from FundingPips' own pages on that date. Third-party trackers are not sources here and are not used.

## Sources, with what each one was read for

| URL | Read for |
| --- | --- |
| https://fundingpips.com/2-step-standard | Fee per account size, both daily-loss configurations, the rule card at $5K, reward-cycle options offered at purchase |
| https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard | Phase targets, min trading days, max loss, daily loss, inactivity, news, overnight and weekend holding, leverage, commission, lot cap |
| https://help.fundingpips.com/hc/en-us/articles/34504564970385-Reward-Methods | Payout methods and minimums, processing times, 4th-reward registration fee refund |
| https://help.fundingpips.com/hc/en-us/articles/34447233911953-Level-Up-Your-Trading | Reset discounts and window, $400K max allocation, account merging |
| https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards | EA policy, forbidden strategies, copy trading, VPN and VPS |
| https://fundingpips.com/terms-and-conditions | Non-refundable registration fee language, breach consequences |
| https://help.fundingpips.com/hc/en-us/articles/44390730743825-Get-Started | Commission schedule, registration fee refund note, restricted countries |

Caution: https://fundingpips.com/trading-objectives defaults to a different model (10% / 8% targets, 12% max loss, 4% daily loss). Do not read 2 Step Standard numbers off it.

## 1. Challenge fee, USD, single payment

Read off the product page price widget by selecting each size, then each daily-loss option.

| Account size | 5% daily loss (default) | 3% daily loss variant |
| --- | --- | --- |
| $5,000 | $39 | $32 |
| $10,000 | $72 | $59 |
| $25,000 | $195 | $160 |
| $50,000 | $349 | $288 |
| $100,000 | $652 | $544 |

- Sizes offered on this model: $5K, $10K, $25K, $50K, $100K.
- Swap Free add-on: +10% on the price.
- No activation or monthly fee appears on the Standard pages.
- Live promotion on 13 Dec 2026: banner offering 20% off with code XMAS20, applied at checkout before payment. Expiring, not list price.
- The retired $32 / $37 / $48 / $99 ladder must not reappear. $32 is today's 3% daily-loss price at $5K, not the standard configuration price.

## 2. Reset

Percentages only, not a flat fee, and not scaled by account size:

- Phase 1 reset: 12% off. Phase 2 reset: 10% off. Master reset: 7% off.
- Window: 7 calendar days after the breach.
- Keeps the same model, account size and platform. Every reset restarts from Phase 1, including a Master reset.
- No published dollar reset price. Derived on the $5K fee of $39: $34.32, $35.10, $36.27. On the $32 variant: $28.16, $28.80, $29.76. These are arithmetic, not quoted figures.

## 3. Refund

Two official statements that pull against each other:

- Terms: registration fees are paid for access; the customer "is not entitled to a refund of the registration fees", and "No refund applies to the service".
- Help centre: reaching the 4th reward on a 2 Step Standard Master Account refunds the original registration fee. Only on 2 Step Standard, not Flex, Pro or Zero.

There is no refund on funding and none on the first payout. Fee recovery needs four payouts. If the EV leans on that refund, get it in writing.

## 4. Profit split

Chosen by reward cycle, not by account size. No split tiering by size or level found on any Standard page.

- Bi-weekly 80%: every 14 calendar days after the first executed trade on the Master account.
- On Demand 100%: requires a 35% consistency score (no single trading day above 35% of total profit, measured over the whole account history, does not reset after a reward) plus at least 7 profitable days of 0.5% or more of the starting Master size each, which does reset after each reward.
- The rules article also lists "Weekly 60%", but the purchase page's reward-cycle selector on 13 Dec 2026 offered only Bi-weekly 80% and On Demand 100%. Treat 60% weekly as legacy or unavailable until confirmed.

Interaction worth recording: the 100% split is gated by a rule that penalises concentrated winners, which is the shape of a strategy that depends on a few large days.

## 5. Payout eligibility

- Minimum reward request: 1% of the Master account size, including the firm's split. At $5K that is $50; at $50K, $500.
- Method minimums bite at small sizes: crypto 1% minimum, Rise $500 minimum, bank transfer $500 minimum. At a $5K account, Rise and bank need a $500 reward, which is 10% of the account. Card has no separate minimum stated beyond the 1%.
- Frequency: 14 days after the first executed Master trade on the 80% cycle, 7 days on the 60% cycle if it exists, on demand on the 100% cycle subject to the two conditions above.
- Before requesting: all trades and pending orders closed, at least 15 minutes since the last close, trading disabled during processing.
- Processing: 1 to 3 working days, plus 1 to 2 more for funds to land.
- Rewards only to accounts in the trader's own name.
- No separate minimum trading days before a first payout is stated anywhere read, beyond the cycle length.
- Master onboarding after passing Phase 2: up to 4 working days (KYC, Responsible Trading Team review up to 2 days, Customer Agreement, risk framework connection up to 2 more).

## 6. Funded-stage loss rules

- Max loss: 10% of the starting account size, static, "never moves", equity or balance cannot touch it at any point including floating loss. Same in both phases and on Master. At $5K that is $500.
- Daily loss: 3% or 5% depending on configuration, against the higher of that day's opening balance or opening equity, includes floating P&L, resets at 00:00 platform time (UTC+2 winter, UTC+3 summer).
- Touching a limit is a violation at the moment it is touched, even if the trade later closes in profit.
- Breach is a hard breach: account locked, open trades closed, view-only mode, dashboard and email notice. A breached Master can be reset at 7% off within 7 calendar days, and that reset restarts from Phase 1.

## 7. Inactivity

30 consecutive calendar days with no completed trade. A trade counts only once opened and fully closed; an open trade does not pause or reset the clock. The clock starts from account creation if nothing has been traded, otherwise the day after the last trade was fully closed. An inactivity breach is resettable. Applies in every phase including Master, so it is a personal-behaviour rule rather than a market one.

## 8. Phase targets and minimum trading days

- Phase 1: 8% target. Phase 2: 5% target. 10% max loss and 3% or 5% daily loss in both.
- Minimum 3 trading days per phase on the default configuration; the card showed 0 for both phases once the 3% daily-loss configuration was selected.
- No time limit on either phase.

## 9. Rules that would bite a one-trade-a-day stop-order strategy

- News: no restriction during evaluation, trades can be held through events. On Master, opening or closing within 5 minutes before to 5 minutes after high-impact news or speeches on an affected currency voids those profits; trades opened 5 or more hours before the event are exempt. "Purposely trading news" in either phase is prohibited and leads to closure.
- Overnight and weekend: allowed during evaluation on all instruments. Not allowed on the 2 Step Standard Master account without the Swing add-on; the system auto-closes positions daily inside a 15-minute window, 21:45 to 22:00 UTC in winter (23:45 to 00:00 Cairo) and 20:45 to 21:00 UTC in summer. Auto-close is not a breach. A weekday overnight trade still counts as a valid trading day; weekend holding does not.
- Expert advisors: a third-party EA is permitted only as a trade or risk manager. Full automation only on an EA the trader owns, with proof of ownership (source, version history, development evidence, or a walkthrough call). A compiled file alone is not proof.
- Prohibited outright: gap trading, high-frequency trading, server spamming, latency arbitrage, hedging, long-short arbitrage, reverse arbitrage, tick scalping, opposite account trading, churning and burning, third-party account management, inbound copy trading.
- Hard caps: 20 lots per click or trade at platform level; crypto 1 lot per click. FX leverage 1:100 standard, 1:30 Swing or Swap Free.
- 1% risk per trade idea is a guideline, not a hard breach, with possible measures under the Responsible Trading Policy.
- VPN and VPS access to the trading account is not permitted.
- Max allocation $400K shared across all evaluation and Master accounts.

## 10. Could not verify

- Phase 2 starting balance. No official page states whether the Phase 2 account opens at the Phase 1 closing balance or at the original size, or whether the 5% target is measured on the original size or the Phase 2 opening balance. The only related wording is "Once all Phase 1 objectives are finished, the Phase 2 account will be ready! The new login details appear on the dashboard under Credentials." This is what moves the headline pass rate between 91.9 and 86.4, so it cannot be settled from public pages. Question to put to support: does Phase 2 open at the Phase 1 closing balance or the original account size, and is the 5% measured on the original size or the Phase 2 opening balance?
- Commission basis. Standard pages say "$5 per lot" with no round-trip or per-side qualifier. Their Labs and EXP articles do write the qualifier when they mean it ("$25 per lot (round trip)", "$25 per round trip"), which is suggestive but not proof. Third-party trackers asserting round trip are repeating an assumption. Question: is the $5 per lot charged once per round turn covering open and close, or $5 on each side?
- Dollar reset price at $5K. Only the percentage is published.
- Anything behind the dashboard, including an actual reset quote for a breached account.

## 11. EV skeleton, verified inputs only

Verified on 13 Dec 2026: fee $39 at $5K on the 5% daily-loss configuration, or $32 on the 3% configuration; reset at 88%, 90% or 93% of fee by phase within 7 days; split 80% bi-weekly or 100% on demand; minimum payout 1% of account size; first payout no sooner than 14 days after the first executed Master trade plus 1 to 3 working days processing; registration fee refunded only at the 4th reward.

From the audit, not from this file: funded share 89.5% to 91.7% per attempt, time to funding 334 to 359 calendar days.

Unknown and deliberately not filled: the probability a funded account survives to its first payout without touching the 10% static max loss or the 3% or 5% daily limit; the profit the strategy actually generates on a Master account under the Master-only news window and daily auto-close; the resulting payout per cycle.

Shape of the calculation:

    E[net] = p_fund x p_survive_to_payout x E[payout x split] - fee - expected reset spend - cost of about a year of capital and attention

Illustrative arithmetic only, assumptions named: at $5K with the $39 fee, treating each failed start as one Phase 1 reset at 88% of fee, expected spend per funded account is 39 + (1 - p) x 34.32, so about $42.60 at p = 0.895 and $41.85 at p = 0.917. At $50K on the $349 fee it is about $381 at p = 0.895 and $374 at p = 0.917. This ignores censored paths and ignores that a retry might buy a fresh account rather than a reset, so it is an order of magnitude, not a cost model.

Timing on the median path: 334 to 359 days to funding, plus up to 4 working days of Master onboarding, plus 14 days to the first bi-weekly request, plus 1 to 3 working days processing. First cash therefore lands after roughly a year from purchase, and only if the Master account survives.

The sign of the EV turns on p_survive_to_payout multiplied by the payout size against a spend of tens to a few hundred dollars and about a year. With no published or verifiable funded-stage survival figure, the EV cannot be signed from official terms alone.
