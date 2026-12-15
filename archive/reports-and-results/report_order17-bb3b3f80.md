# Order 17 — the structure, priced

Zero edge throughout unless a book is named. $10,000 account, $100 fee (1% of size,
the ledger's figure), 80% split on the 10-business-day cycle, static 10% floor, 5%
daily loss limit unless stated. 8 intraday steps per day so the floating daily-loss
rule and the floor are checked the way the firm checks them.

## 0. Terms used, as published

| Term | Published rule | Source |
|---|---|---|
| Phase 1 / Phase 2 | +8% then +5%; target must be reached with all trades closed | help/34501809112081 |
| Max loss | 10% of the **starting** size, static, never moves, across all phases, equity including floating | same |
| Daily loss | 3% or 5% of the higher of opening balance or opening equity, intraday, including floating | same |
| Min trading days | 3 per phase; **none** when the 3% daily-loss add-on is selected | same |
| Reward cycles | Weekly 60% (7 days), Bi-Weekly 80% (14 days), On Demand 100% | same |
| Consistency score | 35% cap: "no single trading day can account for more than 35% of total profit". **"Weekly and Bi-Weekly reward cycles are not subject to the 35% rule."** | same, FAQ |
| On Demand extras | 7 profitable days ≥ 0.5% each, plus the Striking System (1% single-idea loss → split halved, then 20%, then breach) | same |
| Min reward | 1% of Master size **including the split** → gross profit ≥ 1.25% on $10k | help/34504564970385 |
| First payout | 14 calendar days after the first executed trade on Master; no other first-payout cap is published | same |
| News | Master only, ±5 min around high-impact events on the affected currency, profits deducted; trades opened ≥5h before are exempt | same |
| Inactivity | no completed trade in 30 consecutive calendar days = breach | same |
| After a payout | "the withdrawn profit leaves the account balance and the loss limits stay where the rules put them... the balance returns to $100,000 and the distance is $10,000 again" | fundingpips.com/blog/prop-firm-payout |
| Fee refund | registration fee refunded at the 4th reward | help/34504564970385 |

The balance-reset row is the load-bearing one: a payout returns the balance to the
initial size while the floor stays at 90%. That is what makes the loop an option.

## 1. Zero-edge expected value of the full loop

Funded account at 6% vol, every rule on (5% daily, 3 trading days, phase 2 fresh
login, 1% minimum reward, 10-business-day cycle, 4th-reward refund).

| challenge vol | P(Master) | P(no payout ever) | one attempt, net $ | per $1 of fee | 24m repeated, net $ | 24m per $1 of fee | median 24m | 5th pct | 95th pct |
|---|---|---|---|---|---|---|---|---|---|
| 4% | 1.9% | 99.0% | −96.9 | −0.97 | −103.7 | −0.97 | −100 | −200 | −100 |
| 6% | 11.6% | 92.8% | −75.2 | −0.75 | −101.6 | −0.80 | −100 | −200 | 62 |
| 10% | 29.8% | 79.6% | −11.7 | −0.12 | −73.9 | −0.40 | −200 | −300 | 588 |
| 16% | 34.9% | 73.5% | +36.5 | +0.37 | −10.8 | −0.04 | −100 | −500 | 850 |
| 25% | 33.8% | 72.7% | +56.8 | +0.57 | +61.0 | +0.18 | +7 | −700 | 1,000 |

Pass probability, barrier arithmetic vs simulation (no time limit, 5-year window):

| | closed form | sim 4% | sim 6% | sim 10% | sim 16% | sim 25% | sim 32% | sim 50% |
|---|---|---|---|---|---|---|---|---|
| P(phase 1) = 10/18 | 0.556 | 0.357 | 0.502 | 0.548 | 0.544 | 0.530 | 0.496 | 0.376 |
| P(joint) = ×10/15 | 0.370 | 0.144 | 0.289 | 0.353 | 0.358 | 0.346 | 0.300 | 0.185 |

The closed form is scale-free because both barriers are; the simulation falls below
it only where the horizon truncates the slow paths (4–6%) or the daily limit binds
(32%+). With the daily limit switched off, P(joint) is 0.319–0.358 across 4–50% vol.

**Value of one Master account, zero edge, run to ruin (10-year cap):**

| funded vol | 4% | 6% | 10% | 16% | 20% | 25% | 32% | 40% | 50% |
|---|---|---|---|---|---|---|---|---|---|
| expected total reward | 674 | 808 | 814 | 822 | 811 | 822 | 738 | 577 | 382 |
| median | 519 | 545 | 529 | 526 | 496 | 474 | 352 | 0 | 0 |
| P(zero payout) | 14% | 16% | 20% | 25% | 29% | 32% | 40% | 52% | 69% |
| median life, days | 1138 | 664 | 262 | 116 | 78 | 53 | 31 | 16 | 8 |

That ~$800 is not a coincidence. A driftless balance stopped at 0.90 has
E[total profit harvested] = 1.00 − 0.90 = 10% of size, and the trader keeps 80% of
it: 0.8 × 0.10 × $10,000 = **$800**, whatever the vol. The simulation lands at
$808–$822 for 6–25% vol, which is the identity plus the compounding it ignores.

## 2. The rules that claw it back

16% challenge vol, 6% funded, 24-month repeated purchase, starting from a
frictionless reference (no daily limit, no minimum days, phase 2 continues from
phase 1 equity, no minimum reward, payout available every day).

| rule added alone | net $ 24m | share of frictionless EV |
|---|---|---|
| frictionless reference | +121.5 | 100% |
| 3 trading days per phase | +121.5 | 100% |
| 5% daily loss limit | +121.5 | 100% |
| 3% daily loss limit | +82.1 | 68% |
| phase 2 as a fresh login at purchased size | +90.7 | 75% |
| reward only every 10 business days | +70.8 | 58% |
| 1% minimum reward (carry forward until ≥1.25% gross) | +52.1 | 43% |
| 35% consistency score, on the 100% on-demand cycle | −206.3 | −170% |
| **all of the above stacked** | **−6.7** | **−5.5%** |

Reward cycles at the same vols:

| cycle | net $ 24m | per $1 of fee | median payouts | P(no payout) |
|---|---|---|---|---|
| weekly 60%, 5 business days | −79.6 | −0.29 | 1 | 46% |
| bi-weekly 80%, 10 business days | −16.9 | −0.06 | 1 | 44% |
| on demand 100%, 35% consistency + 7 profitable days | −129.1 | −0.49 | 0 | 82% |
| on demand 100%, no consistency test | −48.2 | −0.18 | 0 | 65% |

Three of these need saying plainly.

- **The 3-trading-day minimum costs nothing** at 16% vol: the median pass takes 55
  days, so the rule almost never binds. It would bind at 40%+ vol, where the median
  pass is 9 days.
- **The 35% consistency score is the only rule that is fatal**, and it applies to
  exactly one cycle: the 100% one. On a driftless book total profit hovers near zero
  while the best day is positive, so the score sits above 35% almost permanently and
  the reward is blocked. It turns a 100% split into a 0-payout account. The 80%
  cycle is exempt from it and from the Striking System.
- **The 1% minimum reward is the quiet one**: it costs 57% of the frictionless value,
  more than the 14-day wait does. At 6% funded vol a 10-day profit is 1.20% of
  account (σ), so a 1.25% gross threshold is hit only in the tail of each cycle.

## 3. The edge on top

Challenge 25% vol, funded 16% vol, same rules, book returns block-bootstrapped in
21-day blocks from the book's own net daily series (financing inside the series).

| book | Sharpe at 1x | drift at 25% vol | P(joint) | funded value | one attempt, net $ | per $1 of fee | 24m net $ |
|---|---|---|---|---|---|---|---|
| zero edge baseline | 0 | 0 | 0.346 | 821 | +184 | 1.84 | +621 |
| carry 2018+ | 0.37 | 9.3% | 0.431 | 1,155 | +398 | 3.98 | +1,091 |
| pair inverse-vol | 0.56 | 14.1% | 0.460 | 1,364 | +528 | 5.28 | +1,524 |
| S3 ma5 | 1.55 | 38.9% | 0.817 | 14,160 | +11,469 | 114.7 | +3,012 |
| S3 ma5, top 9 days removed | 1.16 | 28.9% | 0.626 | 5,024 | +3,047 | 30.5 | +2,109 |

S3 ma5's row is arithmetic on a Sharpe the programme has already refused: nine
trades carry the book, and stripping them leaves a Sharpe of 1.16 that no
out-of-sample test in the ledger supports. It is in the table so the size of the
number is on the record, not as an expectation.

The edge does not create the value, it multiplies it. At zero edge the structure
already pays 1.84x the fee per attempt; carry adds $214 on top, the pair $344.

## 4. The question that decides the programme

Ten-year repeated purchase, zero edge, every rule on, 1,500–2,000 paths per cell.
Net dollars per $1 of challenge fee:

| challenge vol \ funded vol | 6% | 10% | 16% | 25% |
|---|---|---|---|---|
| 10% | 1.07 | 1.34 | 1.52 | 1.58 |
| 16% | 1.26 | 1.52 | 1.60 | 1.70 |
| 25% | 1.18 | 1.43 | 1.57 | 1.60 |

Refining the corner (per year, $10k account): 20/25 $428, 25/20 $483, 25/25 $556,
28/25 $621, 25/28 $563, 30/30 $653, 35/25 $624. Per $1 of fee the peak is at
20–25% challenge vol and 25% funded vol (1.68–1.70); per year it keeps climbing to
30/30 and then rolls over as the 5% daily rule starts killing challenges
(P(joint) 0.346 at 25% → 0.300 at 32% → 0.185 at 50%).

**The expected value is positive.** At 25% challenge / 25% funded, a zero-edge book
buys $1.60 of expected net cash for every $1.00 of fee, $556 a year on a $10k
account, and the 10-year outcome is negative in under 5% of paths. The optimum book
vol is 25–30% in both phases: as much variance as the 5% daily loss limit tolerates.
The strategy research was answering the wrong question. What the structure prices is
a variance budget, and the binding constraint on it is the daily loss limit, not the
edge.

What edge would be required to make it negative: none. The structure is positive at
zero edge because the trader keeps 80% of the upside and the loss stops at a static
floor. The number that matters instead is the drift floor. At 16%/16%:

| book drift | 0 | −3%/yr | −5%/yr | −7.5%/yr | −10%/yr | −15%/yr |
|---|---|---|---|---|---|---|
| 10-year net $ | +2,483 | +1,482 | +916 | +199 | −381 | −1,338 |
| per $1 of fee | 1.60 | 0.88 | 0.51 | 0.10 | −0.19 | −0.57 |

At 25%/25% the loop is still positive at −15%/yr (+$794 over ten years). The
crossing is about **−8%/yr at 16% vol** and beyond −15%/yr at 25% vol. Financing is
what sets that: 1.5%/yr on gross notional becomes 7.5%/yr of drag at 5x leverage, so
a book with zero gross edge levered to 25% vol sits at the crossing and earns
roughly nothing. Every book in the ledger that survives sits far above it: carry
2018+ at +9.3%/yr and the pair at +14.1%/yr when levered to 25% vol.

## 5. Deviations and what is not priced

- The 80% cycle is **14 calendar days**, not 10 business days; I used 10 business
  days as specified. 14 calendar days is the same cycle in trading time.
- There is **no published first-payout cap** on 2 Step Standard. The only first-payout
  constraints are the 1% minimum and the 14-day wait, both priced above.
- The 35% consistency score is priced on the cycle where it exists (100%). On the
  80% cycle it caps nothing, by the firm's own FAQ.
- **News deduction priced at zero drag.** Our books enter and exit at a fixed clock
  time; the restricted window is ±5 minutes around high-impact events. For a book
  with uniformly random timestamps the bound is 0.55% of gross profit (200 events/yr
  × 10 minutes out of 362,880 trading minutes).
- **Inactivity priced at zero.** Every book in the ledger trades daily. A book that
  trades less than once a month forfeits the whole structure.
- **Partial rewards are not priced.** The firm lets you leave profit in the account;
  leaving it in raises the cushion above the static floor and would raise every number
  in this report. The model always withdraws the full profit.
- **One account at a time.** The loop buys a new challenge when the last one ends.
  Parallel accounts would multiply the annual dollar flow by the number of accounts
  and leave the per-fee multiple unchanged.
- Not priced: counterparty. The terms let the firm change leverage, commission and
  the rules, fees are non-refundable, and the payout is real money against simulated
  performance.
- The fee is the ledger's $100 for a $10k account. Every multiple here scales as
  1/fee: at $119 the multiples fall by 16%.

## 6. Files

`order17_core.py` engine, `order17.py` ladder/rules/cycles/grid, `order17b.py`
challenge and funded prices, `order17c.py` books, `order17_curves.png`.
CSV: `order17_vol_ladder.csv`, `order17_distribution.csv`, `order17_challenge.csv`,
`order17_funded.csv`, `order17_rules.csv`, `order17_cycles.csv`, `order17_grid.csv`,
`order17_loop24.csv`, `order17_loop10y.csv`, `order17_drift.csv`, `order17_books.csv`.
