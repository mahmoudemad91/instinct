# Execution realism audit and slippage sensitivity

14 December 2026. Frozen A3+NDX configuration, $5,000 FundingPips 2-Step Standard, 5% daily,
0.65% nominal risk, regime E (skip under half a lot), pass trigger lockin.
Engine: `fundingpips-canonical-sim-c82ca3be.zip`, unmodified. Inputs: the ten files in its
MANIFEST, every sha256 verified.

**Reproduction first.** My run of the frozen configuration returns 55/120 inside 60 days
(45.8%, exact 36.7-55.2), 82 eventual (68.3%), 5 breaches (4.2%, 0 floor / 5 daily), 33 inactivity
closures (27.5%), median 39 days among passes. That is the frozen baseline to the count, so
everything below is measured on the same engine that produced it.

---

## 1. Two findings that outrank the slippage work

### 1.1 Commission is charged once. There is no double count.

The book's `net_R` is stated after spread, commission and swap, and the identity holds exactly on
every row of both trade lists:

```
net_R = gross_R - (cost_bp + swap_bp) / risk_bp
XAUUSD_A3: residual 0.000000 on 100.0% of 2,951 rows
NSXUSD_A3: residual 0.000000 on 100.0% of 2,374 rows
```

The engine reads `net_R` and adds no cost of its own on a normal exit
(`sim.py` line 100: `self.realized_R = d["net_R"] - (slip if self.is_stop else 0.0)`). The one
place a cost is added on top is the discretionary flatten in the lockin pass trigger
(`sim.py` line 443), which deducts a fixed dollar exit leg per open position before testing the
target: gold $0.29, Nasdaq $1.09. Those are charged against a **gross** mark, so one exit leg is
correct and no commission is counted twice.

Two caveats worth carrying:

- **Mislabelled units.** `config/baseline_E.json` calls those figures `exit_cost_R`. They are
  dollars. Read as R, Nasdaq's 1.09 would be more than a whole trade's risk. The number is right;
  the name will mislead the next reader.
- **Slippage is charged twice on gap trades.** 17 of 2,535 positions have `gross_R <= -1.05`
  (worst -3.395R) and already carry the gap; the slip is still subtracted. Pessimistic, which is
  the right direction, and the frozen report already says so.

### 1.2 The engine permits same-direction exposure far above the 1% trade-idea ceiling

The engine has no idea-level control at all. `O_ENTRY` (sim.py lines 314-348) checks sizing and
nothing else: no open-position check, no direction check, no cooling-off after a stop-out, no
per-instrument cap. Positions accumulate.

Measured on the 120 frozen attempts, summing the entry risk of every simultaneously open position
in the same cell and the same direction:

| | % of B |
|---|---|
| median peak idea risk | 1.86% |
| p90 | 2.23% |
| max | 2.61% |
| attempts whose peak idea risk exceeds 1.00% | **116 of 120** |
| attempts with any same-direction overlap at all (>0.65%) | 119 of 120 |

Split by cell: 80 attempts peak on gold, 40 on Nasdaq. Three concurrent same-direction positions at
full size is 1.95%, so the median attempt is carrying about three.

Two of 120 stay under the ceiling only because they never get a second same-direction entry.

On the re-entry limb of the same clause: of 977 consecutive same-cell same-direction entry pairs,
615 (62.9%) overlap in time and exactly **1** is a sequential re-entry within 10 minutes of a losing
close. So the overlap limb is what binds; the 10-minute limb is irrelevant to this book.

**This is the largest single result in this audit and it is not mine to settle.** Two readings are
in play and they are in the documents we already hold:

- `05-ACCOUNT-RULES-c045b1d3.md` line 280 and
  `fundingpips-verified-terms-and-ev-skeleton-339e1e02.md` line 102 both record the 1% figure as
  policy language and a guideline rather than a hard breach.
- The rule-verification work landing now reads Terms Appendix A as binding through section 8(e),
  with section 8(f) terminating the account without refund or reset on a breach.

If the binding reading is right, 116 of 120 attempts contain an event that ends the account, and
the 45.8% headline is not an achievable pass rate: it is a pass rate on a configuration the contract
forbids. If the guideline reading is right, the exposure is a conduct risk the firm reserves
discretion over (Terms 9(b), 9(d)) rather than a termination event. Either way the configuration as
specified carries a same-direction concentration the strategy documents never mention.

Enforcing the ceiling is a design change, not a bug fix: it would reject or defer most of the
second and third concurrent entries. That belongs in a registered slot, not in this audit, and it
should be settled before any further slot runs.

### 1.3 Pass booking: first touch, with no minimum-day re-check

The engine books the pass at the first moment the trigger clears (`sim.py` line 452,
`if trig >= target:`, then `p1_pass = True` at line 459). There is no minimum-trading-day
condition anywhere in the pass path.

On the evidence in this run the omission cannot change a single booked pass: of the 82 passes, the
earliest completes at 6 calendar days, and every one of the 82 has at least 5 weekdays elapsed
(minimum 5, distribution 5-193). No pass lands inside the first 3 trading days, so a re-check at the
end of the minimum days would have nothing to re-check.

That is a fact about this sample, not about the engine. On a faster book, or at higher risk, the
engine would book a pass the firm would not.

---

## 2. The full lifecycle, item by item

| Item | What the engine does | Status |
|---|---|---|
| Entry price | Gold: open of the M15/M1 bar at 09:30 New York on the trade date (2020-2025 M15, 2026 M1). Nasdaq 2010-2025: the range file's own `entry_price`; 2026: M1 bar. Median entry price tracks the real market: gold $1,769 (2020) to $4,446 (2026), Nasdaq 10,422 to 28,919. | Real prices, entry **time** for gold is a documented convention, not observed |
| Stop distance | `risk_price = entry_px x risk_bp / 1e4`, stop at entry minus/plus that. Gold median $11.82 (48.7bp), Nasdaq median 71.78 points (37bp). Stop widths widen over time on gold: 54bp in 2020, 69bp in 2026. | Real, from the trade lists |
| Position size | `budget = B x R x m`, `m = clip((equity-0.90B)/(0.10B),0,1)`, lots = budget / (risk_price x units). Gold 100 oz/lot, Nasdaq 20 units/lot. Median size 0.03 lots gold, 0.02 lots Nasdaq. | Implemented |
| Minimum lot | 0.01, step 0.01. Regime E refuses a target below 0.005 lots. 16.8% of entries refused; 46.7% of taken entries risk more than the sizer's budget for that moment through rounding up, the median such trade risking $27.65 against a $32.50 nominal. | Implemented; the floor binds only deep in drawdown |
| Price history | Gold paths from M15 bars 2020-2025 and M1 2026; Nasdaq 2010-2025 from real entry timestamps plus real path extremes; 2026 from M1. | Appropriate to the trade date |
| Spread | Not modelled in the engine. Enters only through `cost_bp` in the trade lists: gold 0.98bp round turn (p10 0.81, p90 1.40), Nasdaq 1.54bp (p10 1.27, p90 2.20). At $1,920 gold that is about $18.8 per lot round turn; at 20,000 Nasdaq about $61.6. | Inside net_R, provenance is the strategy backtest, not a venue measurement |
| Commission | Inside the same `cost_bp`. Charged once, verified above. Round-turn vs per-side is **not documented anywhere in the package**, and it is one of the two open items with support. | Unverified basis |
| Swap | Inside `swap_bp`: median 0.10bp on gold (61.8% of trades carry it), 0 on Nasdaq (32.2% carry it). | Implemented, small |
| Slippage | `slip` R subtracted from `net_R` on every trade with `gross_R <= -0.98` only. | Implemented narrowly, see section 4 |
| Gap through stop | Marks clipped at -1R while open; the gap is booked at the exit mark. 17 positions gap, worst -3.395R. | Partly implemented; trough between -1R and the exit is lost, so breach is a lower bound |
| Concurrent exposure | Max 8 positions open at once (median attempt maximum 6). Largest dollar exposure at stops $185.74 against a $250.00 daily allowance. Max floating drawdown 9.48% of B, i.e. inside the 10% floor by half a point. | Implemented, and it is the binding constraint |
| Daily loss | Baseline = `max(balance, equity)` at the 00:00 server roll (sim.py line 392), tested against floating equity at every event. All 5 breaches are daily; zero floor. | Implemented as the firm states it |
| Phase transition | 1.08B target, then the account is replaced at B with a static 0.90B floor and a 1.05B target; open positions discarded. The engine's own four rule tests pass: daily limit fires on a floating day, phase-1 pass at 8%, account replaced at B, floor static at 0.90B. | Verified by test |

---

## 3. Is the cost model conservative against his measured venue?

The engine uses **no spread of its own**. The whole cost comes from `cost_bp` in the trade lists,
which is a fixed dollar cost expressed in basis points of price (about $0.19/oz on gold), so it
shrinks in bp as the price rises: 2.1bp in 2010, 0.98bp now.

Three checks on whether it is conservative:

1. **Against the M15 file's own spread columns: cannot be tested.** The parquet carries
   `spread_pts`, `spread_pips` and `spread_price`, and `prep.py` never reads any of them. Their
   scale is also not credible as an executable spread: median 10.86bp of price ($2.08/oz), which is
   98% of the median M15 bar range, with 1% of bars recording a 1-point spread. That column cannot
   corroborate or contradict the book, and it should not be quoted as a measured gold spread.
2. **Against his USDJPY venue measurement: same order, not transferable.** His venue's USDJPY
   spread is 0.26bp (sparse) to 0.37bp (dense) median, with the wide evening hours at 11-12 pips.
   The book's gold cost is 0.98bp round turn including commission, roughly 3x that. Gold normally
   quotes wider in bp than a major FX pair, so this is consistent rather than reassuring, and it is
   a cross-instrument comparison, not a validation.
3. **Against a typical retail gold quote: realistic to slightly tight.** $18.8 per lot round turn
   is about a $0.10/oz spread plus $8/lot commission, which is achievable but at the tight end.
   The Nasdaq figure of $61.6 per lot round turn is on the conservative side.

**What it would cost if the round-turn basis is wrong.** If FundingPips charges commission per side
rather than round turn, every `cost_bp` doubles. That removes a further 0.022R per gold trade and
0.043R per Nasdaq trade, about 0.03R blended against a net of about 0.155R per trade: roughly a
fifth of the edge. That is the single open question with the largest lever on execution realism, and
it is already written up as a support question.

---

## 4. Slippage sensitivity: 0.05R, 0.10R, 0.20R per stopped trade

Regime E, the frozen configuration, 120 paired start dates, 2020-01-03 to 2026-11-06, pass trigger
lockin. Each row is a full re-run, not an adjustment.

| Slip | Pass inside 60 d | Eventual pass | Breach | floor / daily | Inactivity | Median days among passes |
|---|---|---|---|---|---|---|
| 0.00R | 55 = **45.8%** (36.7-55.2) | 82 = **68.3%** (59.2-76.5) | 5 = **4.2%** (1.4-9.5) | 0 / 5 | 33 = 27.5% | 39 |
| 0.05R | 51 = **42.5%** (33.5-51.9) | 73 = **60.8%** (51.5-69.6) | 6 = **5.0%** (1.9-10.6) | 0 / 6 | 41 = 34.2% | 37 |
| 0.10R | 51 = **42.5%** (33.5-51.9) | 72 = **60.0%** (50.7-68.8) | 4 = **3.3%** (0.9-8.3) | 0 / 4 | 44 = 36.7% | 36.5 |
| 0.20R | 43 = **35.8%** (27.3-45.1) | 59 = **49.2%** (39.9-58.4) | 3 = **2.5%** (0.5-7.1) | 0 / 3 | 58 = 48.3% | 34 |

Paired against zero slippage on identical start dates:

| Slip | Attempts that lose an eventual pass | that gain one | p | lose a 60-day pass | gain one | p |
|---|---|---|---|---|---|---|
| 0.05R | 9 | 0 | 0.004 | 4 | 0 | 0.13 |
| 0.10R | 12 | 2 | 0.013 | 5 | 1 | 0.22 |
| 0.20R | 24 | 1 | <0.001 | 13 | 1 | 0.002 |

**What this says.** The effect is monotone and one-sided. At 0.20R it is unambiguous: 24 attempts
lose their eventual pass and one gains it. At 0.05R the eventual pass rate is already down 7.5
points, which is significant on paired counts even though the marginal intervals overlap. The
60-day rate is only material at 0.20R.

**Where the loss goes, and it is not where you would guess.** Breach does not rise under regime E:
it falls, 5 to 3, while inactivity closures rise from 33 to 58. Slippage does not kill these
accounts through the daily limit; it eats the edge until the account dies of the 30-day inactivity
rule. Under regime A (forced minimum lots) the opposite happens: breach climbs 18.3% to 34.2%
(floor breaches 18 to 36, p<0.001), because the floor is already doing the killing there.

**Time to completion.** Median days among passes falls, 39 to 34, and the upper quartile falls from
84 to 70. Slippage does not lengthen the attempts that pass; it removes the slow ones. The time
cost shows up as the 25 extra attempts that never complete at all.

### 4.1 A wider charge than the engine applies, as a stated counterfactual

The engine charges slippage only on trades with `gross_R <= -0.98`. Every exit in both trade lists
is a trailed exit, and 60.5% of gold and 43.9% of Nasdaq trades exit above that line (32% of gold
trades exit in profit). If a trailing stop also slips, the charge should cover those too. Charging
every exit, with the engine otherwise untouched:

| Slip on every exit | Pass inside 60 d | Eventual pass | Breach | Inactivity |
|---|---|---|---|---|
| 0.05R | 47 = 39.2% | 68 = 56.7% | 5 = 4.2% | 47 = 39.2% |
| 0.10R | 43 = 35.8% | 62 = 51.7% | 5 = 4.2% | 53 = 44.2% |
| 0.20R | 35 = 29.2% | 51 = 42.5% | 5 = 4.2% | 64 = 53.3% |

Roughly double the damage at each level, and breach again does not move. This is a counterfactual,
not the frozen result: it is what the same book looks like if the slippage assumption is applied to
every market exit rather than only to full stops.

---

## 5. Which assumptions materially change which number

| Assumption | 60-day pass | Eventual pass | Breach | Time to completion |
|---|---|---|---|---|
| Slippage 0.05R per stop | −3.3 pts, inside noise | **−7.5 pts, paired p=0.004** | +0.8 pts, noise | −2 days median |
| Slippage 0.10R per stop | −3.3 pts, inside noise | **−8.3 pts, p=0.013** | −0.9 pts, noise | −2.5 days median |
| Slippage 0.20R per stop | **−10.0 pts, p=0.002** | **−19.1 pts, p<0.001** | −1.7 pts (falls) | −5 days median |
| Slippage on every exit, not only stops | doubles the above | doubles the above | unchanged | same direction |
| Commission per side, not round turn | −0.03R per trade, ~⅕ of the edge | same | same | same |
| Cost doubling from any source | not run as an arm | | | |

Two things do **not** materially change any headline: the daily reset hour (already tested at 0, 21
and 22 UTC with identical counts) and the pass trigger, which is worth 0.9 points and one discordant
attempt out of 120.

---

## 6. Is this executable?

**No, not as it stands, and the reason is not slippage.**

- Execution realism is adequate in the places that are usually fudged: real prices on the trade
  date, real stop distances, real lot quantisation, gap losses in the book, floating equity marked
  continuously, the daily limit measured on the higher of balance and equity at the server roll.
- Slippage at 0.20R costs 10 points of 60-day pass rate and 19 points of eventual, and the
  counterfactual on every exit costs more. That is a material downgrade but it is measurable and
  it does not change the verdict on its own: the baseline is 45.8% either way, far from 70%.
- The 1% trade-idea ceiling is a different class of problem. If it binds, 116 of 120 attempts are
  terminated by the contract before they can pass, and the whole configuration needs a
  concentration rule before another slot runs. That question is with the rule-verification work and
  should be answered before any result from this programme is quoted to him.

---

## 7. Open items

1. **Is Terms Appendix A's 1% per-trade-idea ceiling binding, or a guideline?** The documents we
   hold disagree, and it decides whether the configuration is executable at all. Owner: rule
   verification. Evidence: Terms 8(e), 8(f), Appendix A, Terms 9(b)/9(d).
2. **Commission round turn or per side?** Doubles or halves the modelled cost. Owner: support
   question already drafted.
3. **Enforcing the idea ceiling** is a design change and needs a registered slot, not a patch.
4. **Gold entry time** is a convention (09:30 New York) for 2020-2025 and 2026, not an observed
   timestamp. Direction of the bias is unquantified.
5. **The M15 spread columns** should either be documented with their true scale or dropped from the
   manifest; as they stand they are a trap for the next reader.

---

### Reproduction

Everything here runs from the delivered package with no engine change:

```sh
python3 verify_inputs.py                       # all ten inputs, sha256 checked
unzip -o -q /downloads/xauusd_2026-*.zip -d /tmp/sim/m1xau
unzip -o -q /downloads/nsxusd_2026-*.zip -d /tmp/sim/m1nsx
python3 src/prep.py                            # 6 s
python3 sens.py 0.0,0.05,0.10,0.20 E all       # section 4, 36 s
python3 sens.py 0.0,0.05,0.10,0.20 A all       # regime A comparison
python3 counterfactual.py                      # section 4.1 plus exposure stats
python3 probe_overlap.py                       # sections 1.2 and 1.3
python3 audit_costs.py                         # section 2 cost identity
```

`results/sens_E_all.csv`, `results/sens_A_all.csv`, `results/sens_E_w1.csv`,
`results/sens_E_counterfactual.csv` and `results/overlap_probe.csv` carry every attempt.
