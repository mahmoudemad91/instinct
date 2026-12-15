# S07 closure: gold dollar-stop-risk eligibility

**Registration:** S07-REGISTRATION-v1.0, SHA-256 409efebf90923e96f90c1f75119942cd0323e9372be98593b7f44a73c7e235ab, verified against the delivered file before the run. Nothing in the registration was adjusted.

**Engine:** the canonical package with the two corrections already reported, `min_days = 3` and the validation-only position set. Control is the frozen configuration on that engine.

## 1. Control skip boundary, confirmed before the run

`src/sim.py:241`, inside the regime E branch: `if raw < step / 2: return ... "reject"`. The control refuses a trade when the required size, computed before rounding, is below half a lot step, which is 0.005 lots on both instruments. That is exactly "skip when the required size falls below half a minimum lot" and matches the registration's description.

It also has an arithmetic identity worth stating because it decides what this slot can and cannot do. With `rpl` the dollar risk of one lot and `I` the intended dollar risk, `raw = I / rpl`, so `raw < 0.005` is the same condition as `R_min > 2 I`, where `R_min` is the dollar risk of one minimum size. The control's boundary is a ratio of 2.0; the treatment's is 1.5. The treatment is therefore strictly tighter, and it can never take a trade the control skipped. Measured on the primary portfolio: 0 of 475 control skips would be taken by the rule.

## 2. Results

Three portfolios, 85 starts each, identical starts in both arms, min_days = 3, closed-balance pass trigger.

| Portfolio | Arm | 60-day | Wilson 95% | Eventual | Breach | Median days |
|---|---|---|---|---|---|---|
| A3 + NDX (primary, the registered control) | control | 35 (41.2%) | 31.3-51.8 | 58 (68.2%) | 2 (2.4%) | 51 [28-95] |
| A3 + NDX (primary, the registered control) | S07 | 22 (25.9%) | 17.8-36.1 | 66 (77.6%) | 0 (0.0%) | 93 [52-178] |
| Four-cell book A2 + A3 + B1 + NDX | control | 35 (41.2%) | 31.3-51.8 | 40 (47.1%) | 17 (20.0%) | 23 [13-29] |
| Four-cell book A2 + A3 + B1 + NDX | S07 | 26 (30.6%) | 21.8-41.0 | 55 (64.7%) | 8 (9.4%) | 66 [36-128] |
| Three gold cells pooled | control | 28 (32.9%) | 23.9-43.5 | 30 (35.3%) | 17 (20.0%) | 33 [26-46] |
| Three gold cells pooled | S07 | 10 (11.8%) | 6.5-20.3 | 47 (55.3%) | 4 (4.7%) | 141 [63-326] |

Paired, on identical starts:

| Portfolio | Delta 60-day | Paired 90% interval | Against / for | McNemar p | Delta breach | Eras |
|---|---|---|---|---|---|---|
| A3+NSX | -15.3 | -22.4 to -8.2 | 14 / 1 | 0.001 | -2.4 | -19.4 (12->6) -10.3 (9->6) -16.0 (14->10) |
| all4 | -10.6 | -20.0 to -1.2 | 17 / 8 | 0.108 | -10.6 | +0.0 (9->9) -20.7 (11->5) -12.0 (15->12) |
| gold_only | -21.2 | -29.4 to -12.9 | 21 / 3 | 0.000 | -15.3 | -22.6 (11->4) -24.1 (7->0) -16.0 (10->6) |

**Gate on the primary portfolio: fails four of five conditions.** Point estimate -15.3 points against a +5 requirement, lower 90% bound -22.4 against a requirement above zero, breach 0.0% (passes, and it is the only one), era consistency 0 of 3. Compliance is clean. All three portfolios fail the same way.

The one thing the slot does deliver is survival: eventual completion rises from 58 to 66 on the primary portfolio and breach falls from 2 to 0, while the 60-day rate falls by 15 points. That is the signature of a de-risking rule, not a granularity repair: it buys eventual survival with calendar time, and the target is a 60-day one.

## 3. The registered attribution check

Measured on the control's own path, primary portfolio: every gold entry attempt in the control run, with the rule's decision evaluated at that entry from the control's own equity and multiplier. 3,738 gold entry attempts, 3,263 taken and 475 skipped.

| Set | n | Mean net_R | Median net_R | Win rate | Dollar sum under control sizing | Mean dollars | Share of the book's gold loss | Mean lots |
|---|---|---|---|---|---|---|---|---|
| Taken by control, skipped by the rule | 170 | -0.116 | -0.425 | 30.6% | -139.05 | -0.82 | 2.3% | 0.01 |
| Skipped by control, taken by the rule | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| Taken by both | 3093 | +0.069 | -0.669 | 31.1% | +4,144.25 | +1.34 | 97.7% | 0.027 |
| Taken by both, at a different size | 2281 | +0.061 | -0.803 | 30.5% | +3,648.92 | +1.60 | 86.7% | 0.0331 |

**How many trades the rule changes.** 170 gold entry decisions change (4.55% of gold entries), all in one direction: taken to skipped. None go the other way, for the structural reason in section 1. A further 2281 trades (73.7% of the gold trades the rule keeps) stay taken at a different size, from a mean of 0.0331 lots to 0.01. The rule is not inert: it changes 4.6% of decisions and 73.7% of the sizes it keeps.

**Reading it against the registered interpretation.** The rule does exactly what the hypothesis says on the narrow set it targets: the 170 trades it removes were the ones where one minimum size overshot the intended risk, and under the control's sizing they lost $139.05 in total, a mean of $0.82 each, 2.3% of the book's gold losses. That is a real granularity artefact, correctly identified, and it is worth almost nothing.

The registered test cannot be applied in the direction it was written, because there is no completion gain to explain: the point estimate is negative on all three portfolios. What the decomposition shows instead is where the cost comes from. The rule's price is not in the 170 trades it removes; it is in the 2,281 trades it keeps at one third of the control's size. Cutting gold risk by about 70% is what takes the 60-day rate from 41.2% to 25.9%.

The failure mode the registration warned about, a rule that simply removes losers, is also not what happened: the removed set has a mean net_R of -0.116 and a 30.6% win rate, but they carry 2.3% of the book's losses, so they are neither the losers nor the source of the effect.

## 4. Verdict

S07 fails the gate and is rejected. The hypothesis that the gold stop-width expansion is a granularity problem rather than a regime problem is not supported: the granularity artefact exists, is correctly located by the rule, and is too small to matter, while the rule's own pricing mechanism, taking one minimum size on everything it keeps, costs fifteen points of 60-day completion.

## 5. Reproducibility

- `s07_run.py` runs both arms on the three portfolios; `s07_analyze.py` produces the gate and the attribution.
- `results/s07_attempts.csv`, `results/s07_rule_logs.pkl`, `results/s07_summary.json`.
- Engine: `src/sim.py` with `s07` and `s07_mult` config fields defaulting to off; the equivalence guard still reproduces the delivered engine on 85 attempts with 0 field mismatches.
- Holdout not read: the run set is the same 1,803-position validation set, latest exit 2024-12-31 16:45.

