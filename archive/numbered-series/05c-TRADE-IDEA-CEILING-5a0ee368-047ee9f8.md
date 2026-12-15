# 05c - Is the 1 percent trade-idea ceiling binding?

**Version 1.0.0 - 15 December 2026 - Status: complete, one item unresolved and named.**

Question put: the closure review finds the frozen configuration holds up to 2.57 percent of balance in a single trade idea against a 1 percent ceiling, on 95 percent of paths. Does that void the account, or not? Documentation question only. No simulation was run.

All pages read live on 15 December 2026 between 04:23 and 04:24 EET. Nothing quoted here is carried over from an earlier read without being re-read today.

---

## 1. The short answer

**The two readings are both correct about different things, and they reconcile. The frozen document is right that the 1 percent ceiling is not a hard breach. It is wrong only in where it locates the discretion: the route that can end an account is Appendix B section 7, which names the exact behaviour, and which the frozen document does not cite.**

Three layers, three different mechanisms, all published:

| layer | what it is | consequence | does the 1 percent appear? |
|---|---|---|---|
| Platform breach engine | daily loss, max loss, inactivity | automatic, server-side, final | **no** |
| Appendix A, the Responsible Trading Policy | contractual policy, incorporated by 8(e)(iv) | 8(f): marked not passed, terminated, no refund | **yes**, as "it is crucial not to" |
| Appendix B section 7 | prohibited practices, prevails over section 9 | 9(d)/9(e): termination, no refund, discretion | **no percentage at all**, but the behaviour is named |

So: a 2.57 percent idea will not trip the platform. It is not an automatic void, and no pass rate becomes void as a matter of rule. What it is, is a pattern that Appendix B section 7 prohibits in terms, decided by the firm at its own discretion. That is a conduct exposure, not a rule failure, and it is the one exposure in this programme that is correlated with success, because the paths that pass are the paths that took the trades.

---

## 2. The live text

### 2.1 The guideline, as the firm publishes it today

Read in a browser at 04:24 EET, with the 2 Step Standard tab selected. The clause sits inside a block headed **GUIDELINES**, separate from a block headed **LIMITS - HARD BREACHES**:

> "Trade responsibly: keep risk within our 1% guideline per trade idea or position. A guideline, not a hard breach. Measures may apply under our Responsible Trading Policy."

https://fundingpips.com/trading-objectives

The help centre says the same, and supplies the definition of a trade idea:

> "As a guideline, it's best to keep the risk on each trade idea or position within 1%. It does not close the account."
>
> "All results from a single trade idea are counted together. A trade idea can be any of the following: One trade; Multiple trades running together on the same instrument and in the same direction; Two or more new trades opened within 10 minutes of closing a losing trade"

https://help.fundingpips.com/hc/en-us/articles/47328410434065-Responsible-Trading-Policy

### 2.2 The contract, as it stands today

The Terms are unchanged. "Effective: May 15, 2026" still heads the page, and every clause below reads exactly as it did in yesterday's read.

> "(e) The Customer shall not perform simulated FOREX Trading in violation of: (i) the operation of real financial markets, (ii) the current General Terms and Conditions of FundingPips, (iii) the current trading rules of FundingPips which are available at https://www.fundingpips.com/trading-rules, or (iv) the Responsible Trading Policy set out in Appendix A or (v) the Prohibited Trading Practices set out in Appendix B."

> "(f) If the Customer fails to comply with the conditions specified in sections 8.a, 8.b, 8.c, 8.d, and 8.e during the Evaluation Stage, the Evaluation will be marked as "not passed." In such instances, the Customer's account and Services will be terminated and canceled without any refund of the fees paid."

Appendix A, under "Capital management and profit preservation":

> "Take a thoughtful, safe approach by not risking excessive profits; it is crucial not to risk more than 1% per trade, trade idea, or position. Your largest losing trade should not exceed 1% of the account size."

https://fundingpips.com/terms-and-conditions

### 2.3 Appendix B, which the earlier reading missed

Section 9(b) makes Appendix B the operative prohibited-practices list, and makes it prevail:

> "The following practices are prohibited during simulated trading. Each is described in more detail in Appendix B (Prohibited Trading Practices), which forms part of these Terms and prevails in the event of any inconsistency with this section"

Appendix B section 7 is headed **Excessive Risk Taking and Concentrated Exposure**:

> "Traders must apply sound risk management practices, maintaining appropriate position sizes, controlled exposure, and a disciplined approach to managing potential losses."
>
> "Prohibited practices include:
> - Using excessive leverage or substantially all available margin to pursue a single outcome.
> - Concentrating disproportionate exposure in one instrument, event, or group of correlated instruments.
> - Splitting a single trading idea into multiple positions to bypass a risk limit.
> - Repeatedly adding or reopening positions in a way that creates excessive exposure.
> - Using the maximum daily or overall loss allowance for a single speculative bet."

**Appendix B contains no percentage figure anywhere.** Checked by pattern over the whole appendix: zero matches. So the contract's prohibited-practices list does not adopt the 1 percent number; it prohibits the behaviour.

The consequence attached to Appendix B:

> "(d) ... The Company may terminate the contract, stop providing all services, deduct the trades, implement new restrictions, or decrease leverage on a specific Customer account or on any Customer's accounts. The Company reserves the right to determine, at its own discretion, whether certain trades, practices, strategies, or situations are Forbidden Trading Practices."

> "(e) ... In such a case, the Customer is not entitled to a refund of the fees paid."

### 2.4 What has not changed

Nothing in the text changed between the read on 14 December and the read today. The conflict the frozen document records is not a stale-document problem. It is an interpretation problem, and it sits in the documents as they stand.

One gap in this note: the frozen file itself, `frozen/05-ACCOUNT-RULES-299f5103.md` line 274, was not available to me. I am working from the wording quoted to me, "policy language rather than a hard breach, with discretion reserved under Terms 9(b)". If line 274 says more than that, this note should be checked against it.

---

## 3. The reconciliation

**Yes, they reconcile, and the reconciliation is not a fudge. The two documents describe two different enforcement systems that both exist.**

The platform has a breach engine: daily loss, max loss, inactivity. It is automatic, it is monitored server-side in real time, and the firm says its server-side data is final. The 1 percent ceiling is not in that engine, and the firm says so on the objectives page in the words "A guideline, not a hard breach". On that layer the frozen document is exactly right.

The contract has a conduct system: Appendix A as a policy the customer must not violate, Appendix B as a list of prohibited practices, and 8(f), 9(d) and 9(e) as the consequences. That system is not automatic and it is not triggered by an equity calculation. It is triggered by a review, and its outcomes are discretionary. On that layer the rule-verification reading is right that the contract provides for termination without refund.

The two are not in conflict because they answer different questions. "Is this a hard breach?" has the answer no. "Can this end my account?" has the answer yes, by a different route, at the firm's discretion.

**Where the frozen document is imprecise.** It reserves the discretion under Terms 9(b). 9(b) is the prohibited-practices section, and neither 9(b) nor Appendix B contains the 1 percent figure. The discretion that actually attaches to the 1 percent sentence is 8(f) via 8(e)(iv), on the Appendix A route. The route that matters more, and that the frozen document does not cite, is Appendix B section 7, which reaches the same behaviour without needing the 1 percent to be binding at all. So the substantive conclusion survives and the citation should be corrected.

**What it means operationally for a path holding 2.57 percent in one idea.** The account is not void. The platform will not close it. The pass is real when it happens. What is exposed is the account after the fact: a reviewer looking at four same-direction gold positions whose aggregate is two and a half times the published guideline has a named prohibited practice to reach for, and 9(d) gives the firm the sole right to decide whether the pattern falls under it. That is the exposure. It is not a rule the book breaches by construction, because intent is part of the test and intent is theirs to find. It is a pattern that a reviewer can characterise as a breach, and the characterisation is unreviewable.

---

## 4. What remains unresolved, and the question that settles it

The unresolved point is narrow and it is the whole case: whether independent signals from separate strategies that happen to land on the same instrument in the same direction count as "splitting a single trading idea into multiple positions to bypass a risk limit". The firm's own definition of a trade idea says they do count as one idea. Whether taking them is "splitting ... to bypass a risk limit" depends on intent, and nothing published decides it.

Draft for support, in his voice. **Not sent. It needs his approval of the wording first, and he should be told one thing before he approves it: asking puts the pattern on record with the firm before he has bought anything.**

> **Subject: 1% trade idea rule on a 2 Step Standard account**
>
> I am about to buy a $5,000 2 Step Standard and I trade a rules-based system, so I want this settled before I start rather than after.
>
> My system can hold two or more positions on the same instrument in the same direction at once, because two independent strategies fire on the same day. Each is about 0.65% risk, so together they can reach about 1.3% on one instrument.
>
> Your Trading Objectives page says 1% per trade idea is a guideline and not a hard breach. Appendix B section 7 says splitting a single trading idea into multiple positions to bypass a risk limit is prohibited.
>
> Which applies to me? If two independent strategies take the same direction on the same instrument on the same day, is that one trade idea being split, or two separate trades?
>
> And if you treat it as a breach, what happens first: a review, a restriction, or closing the account?
>
> I am not asking you to approve my setup. I want to know which rule applies before I trade it.

---

## 5. The consequence, stated plainly

**If Appendix A or B section 7 is treated as binding on every path:** the pass rates do not fall by a fraction, they fall to the attempts that never hold an overlap. On the closure review's own numbers, 81 of 85 control attempts hold at least one same-direction overlap and 55 percent of gold A3 positions sit in an overlapping pair. A per-event void therefore leaves roughly one attempt in twenty, and those are not a random twenty: they are the attempts that took fewer trades, which are the slower and less profitable ones. The honest statement is that the configuration as frozen has no viable pass rate under that reading, not that it has a lower one.

**If it is not binding, which is what the firm publishes:** the exposure is a discretionary review with termination and no refund available, on a pattern the firm has named. It is not priced anywhere in the programme. It is also correlated with success, which is the worst property a risk can have: the attempts that pass are the attempts that traded most, and the attempts that traded most are the ones holding four same-direction gold positions.

**Either way the fix is the same, and it is structural, not statistical.** Cap gold at one open position at a time and require a cooling-off longer than ten minutes after a losing gold close; do the same for NDX, which also reaches four simultaneous same-direction positions. With the cap, the largest possible trade idea is one position at 0.65 percent, which is inside the guideline, and neither Appendix A nor Appendix B section 7 is engaged at all. That is S04's mechanism plus a cooling-off, and it should move from a completion experiment to a compliance requirement.

**Two consequences of that move, both for the parent to schedule rather than for me to run.** First, every pass figure in the programme has to be recomputed on a book that cannot hold two same-direction positions, because the cap removes trades and the report's numbers were measured without it. Second, S04 was already flagged as approximate before 2026 for gold, since the gold cells have no intraday path before then; a compliance requirement cannot rest on an approximation, so the gold M1 history becomes a prerequisite for stating the capped pass rate rather than a nice-to-have.

**One interaction worth noting.** A 2.57 percent idea is 51 percent of the 5 percent daily loss budget in a single idea. That collides with S06 independently of any FundingPips rule: a rule that lets a position take at most 60 percent of the remaining distance to the daily limit would refuse that trade. So the capacity slots and the conduct issue point the same way, and the cap makes both easier to satisfy.
