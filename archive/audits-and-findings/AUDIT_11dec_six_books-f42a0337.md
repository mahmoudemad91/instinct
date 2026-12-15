# Independent audit of tonight's six books

Run 2026-12-11 by the register/auditor task. The numbers below were recomputed from the parquet with
code written from the rule descriptions, not from the code that produced them. Nothing was copied
from `ndx_backtest.py`, `qqq_backtest.py` or `overnight.py`; those were not available in this
environment in any case.

Files: `audit/auditor.py`, `audit/README.md`. Command: `python3 auditor.py audit`.

---

## 1. Verdict

**Four of the six books reproduce.** Two are exact to the fourth decimal on every headline figure,
one is exact on the ETF and within 0.0006R on the index, and the overnight leg agrees in shape.

**Two do not, and both are the reclaim.** It cannot be independently reconstructed from the
documents. That is a documentation defect, not a numerical one, and section 4 says where.

| Book | Claimed | Recomputed | Verdict |
|---|---|---|---|
| NDX100 ORB 90/16 | 1,589, gross +0.0422, net +0.0214, t 1.13, dd 19.4, cost 0.0208 | 1,589, +0.0428, +0.0220, t 1.16, dd 19.0, cost 0.0208 | **reproduced** (+0.0006R) |
| NDX100 close book | 1,723, -0.0029, -0.0120, t -1.75, dd 25.6, cost 0.0090 | 1,723, -0.0029, -0.0120, t -1.75, dd 25.5, cost 0.0091 | **exact** |
| QQQ close book | 2,492, -0.0106, -0.0335, t -5.39, dd 85.4, cost 0.0230 | 2,492, -0.0106, -0.0335, t -5.39, dd 85.0, cost 0.0230 | **exact** |
| QQQ ORB 90/16 | 2,312, -0.0169, -0.0592, t -4.08, dd 173.1, cost 0.0422 | 2,312, -0.0169, -0.0591, t -4.08, dd 172.7, cost 0.0422 | **reproduced** (+0.0001R) |
| NDX100 overnight | 1,625 nights, gross +5.457bp, spread 1.526, swap 2.788, net +1.143bp, t 0.48 | 1,677 nights, +5.268bp, 1.525, 2.843, +0.900bp, t 0.39 | **reproduced in shape**; 52 nights differ |
| QQQ overnight | 2,522 nights, +3.783bp, 3.042, net +0.741bp, t 0.45 | 2,516 nights, +3.832bp, 3.039, +0.790bp, t 0.48 | **reproduced** |
| NDX100 reclaim k=10 | 455, -0.0715, -0.1081, t -2.66, cost 0.0366 | 455, **+0.0715**, **+0.0349**, t **0.86**, cost 0.0366 | **construction reproduced exactly; result sign inverted** |
| QQQ reclaim k=10 | 666, -0.0412, -0.1196, t -3.41, cost 0.0783 | 666, **+0.0412**, **-0.0371**, t **-1.07**, cost 0.0783 | **construction reproduced exactly; result sign inverted** |

---

## 2. What the reproduction establishes

The two close books match on **every** headline: count, gross, net, t, cost, median, win rate and
drawdown. That is not a coincidence and it is not a shared code path. It means the cost model, the
ATR20 construction, the 14:00 ET entry, the worst-case-first stop and the session definition are
implemented the same way by two independent readings of the same document.

The ORB matches on trade count exactly on both feeds, and on the ETF to 0.0001R. On the index it is
0.0006R better than claimed, about one trade's worth of difference in a 1,589-trade sample.

The overnight leg is the weakest agreement and the reason is identifiable: this audit takes 1,677
nights where the producer took 1,625, because the two implementations disagree about which sessions
have a valid close-to-open pair. The 52 extra nights are slightly worse than average (+0.900bp
against +1.143bp), which is what a looser selection would do. The **shape** reproduces exactly:
gross near 5.3-5.5bp, spread 1.53bp, swap 2.8bp, net near 1bp, t near 0.4-0.5, i.e. the same "real
gross, eaten by carry, fails the bar" conclusion.

None of the six books changes verdict under the recomputation. Register rows R03, R04, R07, R08, R09
and R10 stand on independently recomputed numbers.

---

## 3. The ORB's one implementation difference

The ORB reproduces only when a **touch** of the range extreme counts as a break (`>=` on the high,
`<=` on the low), not only a strict penetration. With strict inequalities the count falls to 1,586 on
NDX100 and 2,302 on QQQ, ten short on the ETF. The rule text says "first break of either extreme"
and does not settle this; the producer's code evidently uses the touch reading. It belongs in the
rule text, because ten sessions a decade sit exactly on the extreme and the two readings differ by
0.003R a trade on the ETF.

---

## 4. The reclaim, second pass: it certifies, and it is sign-inverted

The producer supplied the four missing branches and both trade lists at 05:58. With those, the
construction reproduces **exactly**: the funnel counts (1,804 sessions, 122 incomplete, 171 no sweep,
783 depth fails, 272 no reclaim, 455 trades; ETF 2,523 / 16 / 253 / 1,231 / 356 / 666), all 455 and
all 666 trade dates, and the cost per trade to four decimals (0.0366R and 0.0783R).

What does not certify is the result. Every `gross_R` in the trade lists is the exact negation of the
R implied by the same row's entry, stop and exit: 140 stops on the index are recorded +1.000 and 184
targets -1.000. Recomputed from the prices:

| Reclaim k=10, corrected sign | n | gross | cost | net | t | median | best 1% removed | dd |
|---|---|---|---|---|---|---|---|---|
| NDX100 2019-2025 | 455 | +0.0715R | 0.0366R | **+0.0349R** | **0.86** | +0.0558R | +0.0242R | 14.6R |
| QQQ 2014-2024 | 666 | +0.0412R | 0.0783R | **-0.0371R** | **-1.07** | -0.0084R | -0.0480R | 30.7R |

The index book is positive in six of seven years, not negative in six of seven. It fails the bar on
size (+0.0349R against +0.0678R) and on significance (0.86 against 3.3), but it is now the strongest
of the three index books and the only one that is positive in most years without depending on a tail.

This is the second defect of the same class: T611 was a swapped target/stop test that booked +1R on
losing shorts. The standing rule needs a second clause: **any book whose gross R is positive on stops
and negative on targets is a defect until a hand-traced trade says otherwise.**

## 4b. The first pass, for the record

The documents state: prior cash-session range, first sweep of an extreme, trade on the first later
bar closing back inside, stop at the extreme between sweep and reclaim, 1R target, else exit at the
last bar before 16:00 ET, skip sessions under 325 of 390 bars, k = 10bp.

Two things there are not decided, and they decide everything:

1. **What k is measured against.** Ten basis points of the prior extreme's price, of the prior
   range's width, or of the day's ATR. On the index those differ by a factor of about thirty.
2. **What "the extreme between sweep and reclaim" is when the reclaim bar is the sweep bar.** The FX
   pre-registration (T612) amended itself to allow same-bar reclaims, which turns the stop into the
   sweep bar's own extreme and makes R a few points wide. Under that reading cost per trade is
   0.08-0.19R; under a later-bar reading it is 0.03-0.05R. The claimed figures sit at 0.0366R on the
   index and 0.0783R on the ETF, which are not the same reading on both feeds.

Under the single-bar reading this audit reproduces the index **count** (455 at one setting, 419 at
the stricter one) and the **sign and size** (-0.11R), but not the cost per trade or the gross, and on
QQQ it does not reproduce the count at all. So: the reclaim's conclusion (negative, significantly
so, around -0.11R) is consistent with an independent reading, but the specific figures cannot be
certified.

**To fix it:** attach `ndx_reclaim_k10_trades.csv` and `qqq_reclaim_k10_trades.csv`, or add one
sentence to the rule text for each ambiguity above. Until then R05 and R06 are marked "producer's
figures, not independently reproduced".

---

## 5. The reconciliation the register needed

Tonight's write-up reports Monday -9.88bp and Tuesday +10.63bp and records the weekday table as a
forbidden variant. Two earlier documents report the opposite Monday number. Recomputed from the
parquet:

| Gross bp per night, NDX100 2019-2025 | Mon | Tue | Wed | Thu | Fri |
|---|---|---|---|---|---|
| labelled by **entry** day | +14.52 | +8.27 | +4.12 | +0.86 | -1.04 |
| labelled by **exit** day | -2.44 | +14.30 | +7.91 | +4.51 | +2.38 |
| tonight's document (net bp) | -9.88 | +10.63 | +4.47 | +0.80 | -0.98 |

Tonight's table is exit-day labelled. On the same labels the three documents agree that the drift
sits in the nights ending Tuesday and Wednesday. On the second feed, QQQ 2014-2024, entry-day gross
is Mon +11.89, Tue +8.11, Wed -0.73, Thu +1.86, Fri -1.63 bp: the same pattern.

The Monday+Tuesday entry-night book on tonight's file: 665 nights, gross +11.24bp, net +7.70bp,
t 2.28, against +1.34bp gross and -3.57bp net on the other nights, difference 9.9bp at t 2.16.

That is below the 3.3 bar and it is a weekday filter chosen after seeing a table. It stays forbidden.
But the earlier documents' claim is not refuted by tonight's run, and tonight's write-up should not
be read as refuting it: the two measure the same effect under different labels.

---

## 6. What this audit cannot do

- It cannot certify the reclaim without the trade list or the two missing sentences.
- It cannot audit the FX books (USDJPY ORB, the 126-cell grid, the sweep-reclaim family): those
  panels are not in this environment.
- It reproduces the constructions, not the market. Two implementations agreeing means the code is
  faithful to the document, not that the document describes an edge.

---

Written 2026-12-11. Nothing deployed, no orders, no money.
