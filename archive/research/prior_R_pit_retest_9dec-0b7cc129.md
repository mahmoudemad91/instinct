# The cable prior_R gate, rebuilt point-in-time

**Result: the original result does not survive.** On a series whose every input is known before the trade
opens, the frozen cut at 0.9074 keeps 52.5 percent of days and selects *worse* trades than no gate:
+0.0425R against +0.0862R ungated, return-to-drawdown 1.34 against 8.56, and on the held-out window
2016-2025 it earns +0.0033R a trade, +4.44R in ten years, at a return-to-drawdown of 0.05.

The claimed figure was 17.3. Every row that rested on the stored series is already withdrawn (T575 to
T599) and this does not restore any of them.

**Provenance caveat, carried as instructed.** The 0.9074 cut was frozen on the look-ahead series. On that
series it kept about 34 percent of days; on the point-in-time series the same number sits at the 47.8th
percentile and keeps 52.5. So the cut does not transfer as a percentile, and this test is of the frozen
*number*, not of the rule's best level. Because the cut was chosen by looking at an outcome produced by
look-ahead data, a fail here is clean evidence and a pass would not have been. What follows is a fail.

---

## 1. The construction

Rule unchanged from S38 (T357-T375), the only legitimately backward filter the project ever built:

| element | definition |
|---|---|
| day | London calendar day |
| kept days | at least 1,000 one-minute bars in the day |
| rng(d) | that day's high minus its low |
| atr20(d) | mean of rng over the 20 kept days ending at d-1 |
| prior_R(d) | rng(d-1) / atr20(d) |
| gate | keep the trade when prior_R > 0.9074, one trade a day, no other filter |

Panel: the patched M1 series, 2005-01-03 to 2025-12-31, HistData minute bars with the 2023 hole spliced
from FXCM public bid data at clock offset 0 (`mirror_book.panel`, `fxcm2023.py`). 2023 session bars come
to 121,916 against 105,513 unpatched. 5,398 kept days over 21 years, 253 of them in 2023 against 222 on
the unpatched panel.

Cross-check that this is the same construction as the independent S38 rebuild: its 60th percentile was
recorded at 1.0186; this series gives 1.0186, and the median here is 0.9257 against the stored series'
0.772.

---

## 2. Point-in-time by demonstration

Every input to the gate, and when it becomes known relative to the trade:

| input | last bar used | known at | trade entry | gap |
|---|---|---|---|---|
| rng(d-1), the numerator | 23:59 London on d-1 | 00:00 London on d | 09:00-10:00 London on d | 9 to 10 hours |
| atr20(d), the denominator | same, the 20 kept days ending d-1 | 00:00 London on d | same | 9 to 10 hours |
| the cut 0.9074 | frozen constant | before the sample | - | - |

Nothing from day d enters either term, and no term uses a bar that had not closed by London midnight.

**Measured over all 5,046 trade days:** the last bar entering the gate closes a minimum of **9.02 hours**
before the entry, median 9.42 hours, first percentile 9.02 hours, maximum 64.18 hours (holiday and weekend
gaps). Violations, meaning a gap of zero or less: **0**.

**Leakage test.** For 315 trade days sampled 15 per year, the gate value was rebuilt from the raw panel
*truncated at that trade's entry timestamp* - every bar at or after the entry deleted - and compared with
the full-panel value. Reconstructions compared: 315. Mismatches: **0**. The test has teeth: my first pass
at it disagreed on early-2005 days, and the cause was a window off-by-one in the test itself (the 20-day
average was taken one day too early), which it exposed rather than absorbed.

Two days of coverage are lost to the warm-up: 21 of 5,046 book days have no gate value because fewer
than 21 kept days precede them. That is 0.4 percent, all at the start of the sample.

---

## 3. The four checks (METHOD_NOTES 17)

### Check 1, held out. **Fails.**

The cut is frozen and never fitted here, so training and holdout are both scored at the same number.

| window | n | mean R | total R | max DD | ret/DD |
|---|---|---|---|---|---|
| gated, full 2005-2025 | 2,637 | +0.0425 | +111.94 | -83.37 | 1.34 |
| gated, training 2005-2015 | 1,308 | +0.0822 | +107.50 | -50.78 | 2.12 |
| gated, held out 2016-2025 | 1,329 | **+0.0033** | **+4.44** | -83.37 | **0.05** |
| ungated, full | 5,025 | +0.0862 | +432.96 | -50.57 | 8.56 |
| ungated, training | 2,457 | +0.1057 | +259.77 | -48.31 | 5.38 |
| ungated, held out | 2,568 | +0.0674 | +173.18 | -50.57 | 3.42 |

The gate does not just fail to add: it takes the best trades out. Held out, the excluded set averages
+0.1362R against the kept set's +0.0033R. The gate's max drawdown is worse than the ungated book's at
every horizon because it keeps a smaller, worse sample with the same losing runs in it.

### Check 2, shuffled control. **Fails, decisively.**

prior_R relabelled across dates, 1,000 draws, the identical single-cell rule rescanned, held out 2016-2025.

| | value |
|---|---|
| real gated mean | +0.0033R (n 1,329) |
| shuffled distribution mean | +0.0681R, sd 0.0308 |
| shuffled 5th / 95th percentile | +0.0207R / +0.1209R |
| real percentile | **0.9** |

The bar is above the 95th percentile. The real gate sits below the 1st: 99 percent of random
relabellings of the same feature pick better trades than the rule does. The shuffled mean also reproduces
the ungated mean (+0.0674R), which is what a feature with no information should do and confirms the test
is calibrated.

### Check 3, sequential challenge frame. **Fails.**

Non-overlapping, one attempt at a time on the actual trade sequence, 3 percent daily cap, 10 percent
static floor, +8 then +5 percent, established calendar (4,898 days 2005-2025, 2,585 from 2016), which
reproduces the published ungated frame to the attempt (19.6 percent and 25.0 percent at 60 days, 44.8 and
48.2 unclocked).

| window | frame | risk | gated pass | ungated pass |
|---|---|---|---|---|
| 2005-2025 | unclocked | 1.25% | 36.2% (25/69) | 44.8% (47/105) |
| 2005-2025 | 60-day | 1.25% | 10.4% (14/134) | 19.6% (31/158) |
| 2005-2025 | 60-day | 1.50% | 13.4% (19/142) | 31.3% (56/179) |
| 2016-2025 | unclocked | 1.25% | 33.3% (12/36) | 48.2% (27/56) |
| 2016-2025 | 60-day | 1.25% | 12.5% (8/64) | 25.0% (20/80) |
| 2016-2025 | 60-day | 1.50% | 14.5% (10/69) | 34.1% (30/88) |

The claim this row is tested against was a 47.5 percent pass at weight 0.50 and risk 1.50 percent, on a
blend that adds an ungated yen arm. The yen arm is not rebuilt here (its panel carries the same 2023 hole
and patching it is separate work), so the comparison above is cable against cable on one frame. The cable
arm alone falls from 34.1 to 14.5 percent at 60 days and 1.50 percent risk. A gate that removes a third
of the cable book's mean edge cannot be carrying a blend to 47.5 percent; the blend would have to be
entirely the yen arm.

### Check 4, cost per R before the edge. **Passes, and is not the explanation.**

Median round turn on the gated set 0.0300R, on the ungated book 0.0312R, 90th percentile gated 0.0534R.
All well under the 0.10R drop line. The gate's failure is not a cost artefact: it fails gross.

---

## 4. What the relation looks like, descriptively only

Recorded because it explains the failure, not because it is a candidate. No cut is chosen from it, nothing
below was used to set 0.9074, and it is not a proposed replacement. A reversed rule would be a new variant
and would need its own registration.

corr(prior_R, net R) = **-0.0203** overall, -0.0211 in training, -0.0198 held out, Spearman +0.0064.

Quintile edges fitted on 2005-2015 and applied forward, mean R per quintile:

| quintile | all | held out 2016-2025 |
|---|---|---|
| Q1 lowest prior_R | +0.1654 | +0.1627 |
| Q2 | +0.1225 | +0.1168 |
| Q3 | +0.0299 | -0.0210 |
| Q4 | +0.0626 | +0.0539 |
| Q5 highest prior_R | +0.0447 | +0.0112 |

On the stored series the ladder ran the other way, top quintile +0.591R, and that was the whole basis of
the gate. On a clean series the relation is weak, slightly negative, and if anything the low-volatility
half is the better one. The stored ladder was measuring the trade day's own range, which it contained.

---

## 5. What this establishes and what it does not

Establishes: at the frozen cut, on a series every input of which is known at least nine hours before the
entry, the cable gate fails all three substantive checks. It keeps the wrong half of the book, its held-out
mean is indistinguishable from zero and below 99 percent of random relabellings of the same feature, and it
halves the challenge pass rate on the cable arm. The 17.3 return-to-drawdown was a property of the stored
series, not of the rule.

Does not establish: that no prior-range gate can work. The cut's level was inherited from a look-ahead
series and sits at the wrong percentile here; a differently placed cut is a different question and would
need its own registration. The descriptive ladder hints the sign is inverted, which is a finding about the
stored series rather than a candidate.

Does not touch: the ungated book, whose patched baseline stands as recorded in METHOD_NOTES 20; the gold
and index gates, which were local backward reconstructions on their own instruments; the cross-market
holdout, which stays untouched.

## 6. Reproduction

| file | what it is |
|---|---|
| `pit_priorR2.py` | builds the patched panel, the point-in-time series, the gate applied to the book |
| `pit_priorR_gbpusd.csv` | the series: rng, atr20, prior_R, numerator day, last input timestamp, 5,398 kept days, 5,378 with a value |
| `pit_leak_test.py` | the 315-day truncation test |
| `pit_gate_final.py` | the four checks on the established calendar; writes `pit_gate_sequential.csv` |
| `pit_calendar_check.py` | shows which calendar reproduces the published ungated frame |
| `book_gbpusd_patched.csv` | the patched cable book, 5,046 trades, unchanged |

Known limits: the 2023 splice is FXCM bid at offset 0, verified against HistData elsewhere; the yen arm is
not rebuilt, so the blend's 47.5 percent is not re-measured, only the cable arm; 21 trades (0.4 percent)
have no gate value; cost is the existing per-pair model, unchanged.
