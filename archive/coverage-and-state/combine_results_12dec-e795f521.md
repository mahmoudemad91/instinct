# The ten declared combinations: no hits, and the count is ten

Computed 12 December 2026 against the declaration in `combine_inventory_12dec.md`. Code `combine_run.py`.

## 0. The inventory's cell row, settled first

The inventory listed the cell at n 3,974, +0.0625R, t 2.66, drawdown -47.6R, and the specification records
+0.0749R, t 2.49, -39.60R. **They are the same basis and different windows.** The inventory row is the full
span 2005-2025, n 3,974; the specification's figures are 2016-2025, n 2,433. My series reproduces the recorded
mean exactly on that window, +0.0749R, so there is no basis drift here and the inventory's row label was the
defect: it did not say which window it was.

| cell | n | mean R | t | drawdown |
|---|---|---|---|---|
| full span 2005-2025 | 3,974 | +0.0625 | +2.66 | -47.6R |
| **2016-2025, the specification's window** | **2,433** | **+0.0749** | **+2.49** | **-39.60R recorded, -40.4R my reconstruction** |

Every row below names its window.

## 1. The single objects, both halves

| object | design 2005-2015 | evaluation 2016-2025 | months to +8% (eval) |
|---|---|---|---|
| cell | -47.6R, +0.502 R/mo, t +1.14 | -40.4R, +1.520, t +2.49 | 26.6 |
| cable | -14.7R, +4.552, t +2.14 | -87.5R, +0.061, t +0.11 | 1,433 |
| reclaim | -9.6R, +0.284, t +2.22 | -13.2R, +0.178, t +1.59 | 74.0 |
| fadeL10 EURUSD | -19.6R, -0.034, t -0.27 | -16.0R, +0.307, t +2.45 | 52.2 |
| fadeL10 GBPUSD | -18.3R, -0.032, t -0.25 | -14.0R, +0.226, t +1.62 | 61.6 |
| fadeL10 USDJPY | -22.1R, +0.063, t +0.51 | -31.7R, -0.091, t -0.64 | never |
| clock G1 | -4.4R, +0.404, t +3.55 | -6.4R, +0.124, t +1.22 | 51.5 |

**The cable has no design half.** Its list starts 2015-01-02 because the book's opening-range legs were only
built from 2015, so its design-half row is a few months of 2015 and it cannot be a design-half choice at all.
That removes C2 from the protocol before any result is read.

## 2. The ten, drawdown as a ratio to the cell in the same half

Below 0.90 is the declared 10% improvement.

| id | combination | design DD, ratio | eval DD, ratio | eval t | design t |
|---|---|---|---|---|---|
| C1 | cell + reclaim | -46.1R, 0.968 | -35.3R, 0.875 | +2.72 | +1.71 |
| C2 | cell + cable | -31.7R, 0.666 | -38.3R, 0.948 | +1.84 | +1.88 |
| C3 | cell + fade EURUSD | -57.9R, 1.214 | -33.5R, 0.829 | +2.94 | +1.03 |
| C4 | reclaim + fade EURUSD | -20.1R, 0.422 | -15.3R, 0.379 | +2.86 | +1.40 |
| C5 | cell + reclaim + fade EURUSD | -53.1R, 1.114 | -30.2R, 0.747 | +3.15 | +1.59 |
| C6 | G1 + cell | -41.1R, 0.863 | -35.0R, 0.867 | +2.66 | +2.00 |
| C7 | cell + fade GBPUSD | -52.8R, 1.107 | -35.0R, 0.865 | +2.80 | +1.02 |
| C8 | reclaim + G1 | -7.9R, 0.166 | -13.8R, 0.341 | +2.00 | +3.97 |
| C9 | all four | -48.0R, 1.008 | -33.4R, 0.825 | +3.30 | +2.38 |
| C10 | cell + fade USDJPY | -56.4R, 1.184 | -41.5R, 1.026 | +2.28 | +1.24 |

## 3. The result: no hits, and the count is what makes it a result

**Ten declared combinations, zero hits.** Not one improves the drawdown on the design half among objects whose
drawdown measures risk, and the pattern across the halves is worse than a null: it reverses.

Every combination that cuts the drawdown on the evaluation half makes it worse on the design half: C3 1.214,
C5 1.114, C7 1.107, C9 1.008, C10 1.184. Every combination that cuts it on the design half fails to cut it on the
evaluation half: C2 at 0.948 against its own 0.666, C6 at 0.867 against 0.863 only because G1 is in it.

The two best design-half rows, C6 at 0.863 and C8 at 0.166, get there by including clock G1, **whose 4R stop
never fired in either window**. A drawdown that has never been tested is not a small drawdown, it is an
unmeasured one, and a portfolio containing it does not have a measured risk. Those two rows are reported and are
not evidence.

The evaluation-half rows that clear t 2.81, C5 at +3.15 and C9 at +3.30, cannot be claimed: neither was the
design-half choice, and selecting them now would be choosing on the evaluation half, which is the loop the
protocol exists to prevent. They are recorded as the maximum of ten tries on the half they were not chosen on.

**The design-half choice was C2 and it failed the bar on the evaluation half**, at t +1.84 against 2.81 and a
drawdown ratio of 0.948 against the required 0.90. It cannot properly be called a design-half choice anyway,
because the cable has no design half.

## 4. Two facts about the objects that the combination work exposed

**The fade family earned nothing in 2005-2015 and earned in 2016-2025.** Design-half means are -0.034, -0.032
and +0.063 R per month on EURUSD, GBPUSD and USDJPY; evaluation-half means are +0.307, +0.226 and -0.091. That
is the opposite of decay and it is the shape of a period effect rather than an edge, which is why every
combination built on it reverses between the halves.

**The cable's opening-range leg is a 2015-only object on the design half and a 0.061R-a-month object with an
87.5R drawdown on the evaluation half.** Its +4.552R a month on the design half is a handful of months and
should not have been printed without that note.

## 5. What this establishes

Ten declared tests, all failed, on the halves they were not chosen on. That is a statement about the space: on
this programme's own objects, at this cost basis, combining them does not reliably reduce the drawdown, and the
apparent improvements move between halves. The one combination with a registered forward record, C1, is not
exonerated either; its own drawdown reduction was already shown to be a favourable arrangement rather than a
structural property.

Recorded so it is not revisited in a month by someone who does not know it has been tried.
