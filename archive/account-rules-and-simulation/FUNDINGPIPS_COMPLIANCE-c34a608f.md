# FundingPips: phase structure, EA compliance, and Master Account restrictions

8 December 2026. Every statement below is quoted from FundingPips' own current pages, fetched today.
URLs are given for each. Where the documentation does not answer a question, I say so and say which
reading is more defensible.

---

## 1. The phase structure, which decides the number

### What the documents say

**The contract, on the loss limit.** Terms and Conditions, section 8(a):

> "(a) During the Evaluation Stage and Master Stage, you should not exceed the maximum loss limit
> which is based on a % of the initial account size. You must ensure that the maximum loss does not
> exceed the maximum loss limit at any given moment."
>
> "(5) 2-Step Standard Model: 10% Maximum loss limit."

https://fundingpips.com/terms-and-conditions

**The contract, on the two phases as two accounts.** Same section:

> "(c) During the Evaluation Stage, you are required to meet specific simulated profit targets based
> on the initial account size and the model they are following ...
> (i) The Student account: ... (5) 2-Step Standard Model: 8% of the initial account size with no
> time limit;
> (ii) The Practitioner account: ... (2) 2-Step Standard Model: 5% of the initial account size with
> no time limit;"

So the contract names Phase 1 "the Student account" and Phase 2 "the Practitioner account", and
expresses each target as a percentage **of the initial account size**. Two accounts, two targets, one
percentage basis each.

**The help page, on the floor.**

> "Max Loss Limit: 10% of the starting account size.
> This is a static floor; it never moves. Equity or balance cannot touch this level at any point
> across all phases, including floating losses from open trades."

and the worked example:

> "Account size: $100K
> 10% of $100K = $10K. Equity or balance cannot drop to $90K at any point."

https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard

**The help page, on Phase 2 being a separate account.**

> "When will I receive my Phase 2 account after passing Phase 1?
> Once all Phase 1 objectives are finished, the Phase 2 account will be ready! The new login details
> appear on the dashboard under Credentials."

> "If a Phase 2 account is reset, it restarts from Phase 1"

> reset terms: "Keeps the same account size"

### What no document says

**Nowhere in either the contract or the help centre is the opening balance of the Phase 2 account
stated.** I searched the 2 Step Standard page, the Terms and Conditions, the Trading Conduct
standards, the Compare Account Models page, the 1 Step Flex and 2 Step Flex pages, and the Get
Started page. The question "does Phase 1's profit carry into Phase 2" is not addressed in writing.

The phrase that creates the ambiguity is "at any point across all phases". On its face it can mean
one floor spanning both phases, or it can mean the floor applies in every phase. Nothing in the
sentence distinguishes those readings.

### Which reading is more defensible: per phase, Phase 2 at the purchased size

Four reasons, in order of weight.

1. **The operative contractual clause is per account.** "based on a % of the initial account size"
   and "10% Maximum loss limit". Phase 2 is an account, it is issued at the account size purchased
   (a reset "keeps the same account size"), so its initial account size is the purchased size and its
   floor is 10% below that. If the floor were one continuous line drawn from Phase 1's start, the
   contract would have to say so, because that is a materially different promise.

2. **The contract would otherwise be describing a 5% target measured from a balance it never
   defines.** Under the continuous reading, Phase 2's "5% of the initial account size" would be 5%
   of 108% of the purchased size, and its floor would be 18% below the balance it starts with. The
   document says neither of those things, and a two-phase evaluation whose second phase starts 18%
   above its floor would not be testing much.

3. **"Static floor, never moves" is a statement about trailing, not about spanning accounts.** The
   point of that sentence is that the floor is not a trailing drawdown, unlike the Zero and Labs001
   models, which the contract explicitly describes as trailing. "Across all phases" is best read as
   "in whichever phase you are in, at every moment", which is the same thing the 1 Step Flex page
   says for its single phase: "equity or balance cannot touch this level at any point, including
   floating losses from open trades" — no phase language at all, because there is only one phase.

4. **The alternative reading makes the second phase nearly free.** If Phase 2 opened at +8% with the
   floor still 10% below the original size, it would start with 18% of room to make 5%. On my own
   rebuild that reading is worth **12.1%** against **7.5%** for the per-phase reading — a 4.6-point
   difference for the same book, same size, same window. That is too large a gap to leave to a
   sentence that could be read either way.

**So: 7.6% is the number to quote, and it is also the conservative reading.** If the per-phase
reading is wrong, the true probability is higher than the number he plans against, not lower. The
error is in the safe direction. That is the reason I would not hold the decision for it.

**What would settle it definitively, and it is cheap:** the Phase 2 account's own dashboard shows a
starting balance and a max-loss figure on the day it is issued. One line of written confirmation
from FundingPips support before purchase would close it. I would ask rather than rely on my reading,
because the firm is the only authority on its own terms and a support answer is in writing.

---

## 2. Personal EA ownership and documentation

FundingPips' Trading Conduct and Security Standards:
https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards

> "Default rule (third-party EAs): permitted only when used strictly as a trade or risk manager. Any
> other use of a third-party EA will result in denial of the evaluation or reward and closure of the
> account."

> "Personal EA Exception: Full Automation with Proof of Ownership
> If the EA is your own, developed by you, full automation is permitted with proof of ownership. The
> Responsible Trading Team has discretion on what counts as sufficient. Examples of proof that may
> be accepted:
> - Source code files (uncompiled .mq5, .mq4, or equivalent platform source).
> - Version control history showing iterative development.
> - Development environment evidence (screenshots, compile logs, file paths under your user
>   directory).
> - An explanation of the EA's logic on a live call with the team.
> A compiled binary on its own is not proof. Every trader has the compiled file after downloading any
> EA."

And the FAQ on the same page:

> "Personal EAs developed by you are different. Full automation is permitted on your own EA, provided
> you can supply proof of ownership when asked (source code, version control history, development
> environment evidence, or an explanation of the EA's logic on a live call). A compiled binary on its
> own is not proof."

**What this requires of our implementation, concretely.** Full automation is permitted, so the
strategy can run unattended. What has to exist at the moment of a review:

- the **uncompiled source** on the platform the account trades on (.mq5/.mq4, or the equivalent for
  whatever platform is used), not only an .ex5;
- **version history** showing the thing was built iteratively rather than downloaded;
- **development evidence** (compile logs, file paths under the user's own directory, screenshots);
- the ability to **explain the logic on a live call**, which the record already supports in detail.

The programme's research record and scripts are strong evidence on the second and fourth points. The
gap to close is the first: the deliverable that runs on the account must be source we can show, in
the platform's own language.

**Discretion is explicitly retained** ("The Responsible Trading Team has discretion on what counts as
sufficient"), so this is a judgement the firm makes, not a checklist that guarantees approval.

**Forbidden strategies, checked against ours.** The same page lists:

> "Trading strategies such as gap trading, high-frequency trading, server spamming, latency
> arbitrage, hedging, long-short arbitrage, reverse arbitrage, tick scalping, server execution
> exploits, opposite account trading, and churning and burning are not allowed. Copy trading between
> different users' accounts, and account management by a third-party vendor, are also not allowed."

Our book takes one position per pair per day at a London opening-range break, holds it for hours, and
closes it the same session. It is not gap trading (it holds nothing overnight, so it takes no gap
risk by design), not high-frequency, not latency-dependent, not hedging (two long-GBP positions are
not offsetting), not tick scalping, and not account management by a third party. Nothing in that
list touches it.

One item to keep in mind rather than act on: the Terms and Conditions list "Repeated rapid account
failures" and "Churning: buying and burning through accounts in a pattern that seeks to pass by
chance, reset exposure, or work around our risk rules" as reviewed behaviours. The modelled plan
averages about one attempt per funded account, so this is not a live risk, but it is the reason not
to plan on buying a series of attempts in quick succession.

### The one restriction that could actually stop an automated implementation

> "VPN and VPS Restrictions
> Connecting to a VPN or VPS while accessing your trading account is not permitted. Make sure your
> VPN/VPS is disabled to access your trading account."

> "The region of your IP address used to purchase the evaluation, log into the FundingPips website,
> and access your account during both the Evaluation Phase and on your Master Account must remain
> consistent. If our Responsible Trading Team detects a change in your IP address region, they may
> request proof to verify your location."

> "IP activity is logged to verify the account holder is the one trading."

**This is the material operational constraint on automation, and it is easy to fail by accident.**
Automated strategies are usually hosted on a VPS for uptime. Here that is prohibited outright, and
the IP region has to stay consistent across the purchase, the website, the evaluation and the Master
Account. In practice the EA has to run on a machine in Egypt with a stable connection, on during the
trading window. The window is 08:00-16:00 London, which is 10:00-18:00 Cairo in winter and 11:00-19:00
in summer, so it is not an overnight-uptime problem, but it is a machine-must-be-on problem.

If a VPS is used, both the VPS rule and the IP-region rule are breached, and the consequence under
"Trading Conduct" is account termination. I would treat this as a hard design constraint, not a
preference.

---

## 3. Master Account restrictions that touch this strategy

All from the 2 Step Standard page.

**Overnight and weekend holding is not allowed on the Master Account** without the Swing add-on:

> "On the Master Account, holding trades overnight and over the weekend is not allowed on 2 Step
> Standard Master Accounts. All open trades will be automatically closed by the system unless you
> have the Swing add-on."
>
> Auto-close window: summer (from the first Sunday of March) 20:45 to 21:00 UTC; winter (from the
> first Sunday of November) 21:45 to 22:00 UTC.

Our book closes at 16:00 London, which is 15:00 UTC in summer and 16:00 UTC in winter. That is 5h45m
before the auto-close window opens in both cases. **The strategy is compliant without the add-on, and
avoiding the add-on matters for cost:** the commission schedule is "$5/lot standard · $10/lot (Swing
or Swap-Free)", so buying Swing to hold overnight would double the per-lot cost the book's net R is
built on.

**News, on the Master Account only.** Evaluation has none: "There are no news trading restrictions
during the Evaluation phase. Trades can be held and managed during the news events." On the Master
Account it is a soft breach:

> "Trades can be held during news events on the Master Account, however specific rules apply to
> trades opened or closed near high-impact news and speeches events."
>
> "the window runs from 5 minutes before or 5 minutes after high-impact news"
>
> "Trades opened 5 hours or more before a high-impact event or speech are excluded from the
> restriction and can be closed within the restricted window. Profits from these trades will count."

> "Purposely trading news in both evaluation phase and master phase is prohibited and will lead to
> account closure."

Our trades open around 08:00-09:00 London and close by 16:00, so most are opened more than five hours
before any afternoon event and are protected by the 5-hour exception. The residual exposure is a
winning clock exit at 16:00 landing inside a ±5 minute high-impact window on GBP or USD, where that
day's profit would be deducted. It is a deduction risk, not a closure risk, and only on the Master
Account. It is not a reason to change the strategy; it is a reason to know that Master-stage returns
will come in slightly below model.

**Consistency score, On Demand cycle only:**

> "A 35% consistency score must be achieved: no single trading day can account for more than 35% of
> total profit."
>
> "For 2 Step Standard, the 35% Consistency Score applies only on the On Demand reward cycle ... If
> the best day accounted for more than 35% of everything earned, reward requests are blocked until
> the score comes back down. Weekly and Bi-Weekly reward cycles are not subject to the 35% rule."

This matters for this book because its profit is concentrated in the widest days. Over the full
record the best single day is a small fraction of cumulative profit, so it is unlikely to bind at the
book level, but it can bind inside a single On Demand cycle after a big day. Weekly (60%) or
Bi-Weekly (80%) carry no such rule.

**Master onboarding takes up to four working days after Phase 2 is passed:**

> "the Master Account is issued once the standard Master Account onboarding process is complete. This
> includes KYC verification, a review by the Responsible Trading Team (up to 2 working days), Customer
> Agreement signing, and connection to the risk management framework (a further 2 working days)."

For a 60-calendar-day objective, the clock should be read as ending when Phase 2 is passed, not when
the Master Account is live. KYC should be done before purchase so it cannot sit in that queue.

**Registration fee refund:** "when you reach your 4th reward on a 2 Step Standard Master Account, the
original registration fee is refunded. The 4th-reward refund applies only to 2 Step Standard."
(https://help.fundingpips.com/hc/en-us/articles/44390730743825-Get-Started)

**Inactivity:** 30 days with no completed trade breaches the account. The book trades most days, so
this cannot bind.

**Minimum trading days:** Phase 1 and Phase 2 each require 3, but "No minimum trading days when the
3% daily loss add-on is selected." The 3% configuration is the one priced in the record, and at
0.75%/sd the 3% daily limit is 6.76R away against a worst historical day of 4.02R, so the tighter
daily limit costs nothing for this book.

---

## 4. 1 Step Flex, background only

From https://help.fundingpips.com/hc/en-us/articles/34501697434385-1-Step-Flex:

> "One phase, to Master: a single Evaluation phase, then the Master Account."
> "Achieve a 12% profit target during Phase 1."
> "Max Loss Limit: 12% of the starting account size. ... Equity or balance cannot fall 12% below the
> starting account size."
> "Daily Loss Limit 2% or 3%"

The product page adds: "A single-phase challenge with no consistency rule and no minimum trading days
- pass in as little as one day." (https://fundingpips.com/1-step-flex)

So the description given to me is correct: 12% target, 12% floor, one phase, and no consistency rule.

**Price at $5,000, from FundingPips' own published list:**

| program | $5K, 2% daily | $5K, 3% daily |
|---|---|---|
| 1 Step Flex | **$52** | **$74** |
| 2-Step Standard (for comparison) | - | **$32** (3%), $39 (5%) |

Source: https://fundingpips.com/blog/fundingpips-vs-blueberry-funded-challenge-fees, table "List
Prices for Every Program and Account Size", base list prices before discount codes. The 2-Step
Standard figure confirms the $32 already in the record for the 3% configuration.

A 12% target against a 12% floor is a different arithmetic problem from 8% then 5% against two 10%
floors, and it is out of scope by his instruction, so I am not offering a view on it.

---

## 5. What I could not verify

- **The Phase 2 opening balance.** Not stated in the contract or the help centre. My reading is
  per-phase at the purchased size, and it is the conservative one. Written confirmation from support
  would close it.
- **Whether "across all phases" was drafted with one continuous floor in mind.** The sentence is
  consistent with both readings; the surrounding contract language is what decides it for me.
- **The checkout price for a specific configuration.** The published list price is above; the
  checkout page is rendered client-side and shows the configurator rather than a fixed number.

---

## Sources

- 2 Step Standard: https://help.fundingpips.com/hc/en-us/articles/34501809112081-2-Step-Standard
- Terms and Conditions: https://fundingpips.com/terms-and-conditions
- Trading Conduct and Security Standards: https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards
- Understanding Trading Mechanics: https://help.fundingpips.com/hc/en-us/articles/44559256768529-Understanding-Trading-Mechanics
- Get Started (commissions, models, refund): https://help.fundingpips.com/hc/en-us/articles/44390730743825-Get-Started
- 1 Step Flex: https://help.fundingpips.com/hc/en-us/articles/34501697434385-1-Step-Flex
- 1 Step Flex product page: https://fundingpips.com/1-step-flex
- Published list prices: https://fundingpips.com/blog/fundingpips-vs-blueberry-funded-challenge-fees
