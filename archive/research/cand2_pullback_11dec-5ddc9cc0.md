# Candidate 2: 1H direction with an hourly pullback entry. Result

11 Dec 2026. Pre-registration frozen at sha256 `db667f101dac7c85df1bd0ccc76c8fff93565ee2d86a7556e51fa2a8caac2fe7`
before any data was read. Twelve cells, all reported. Ledger rows T765 to T776 for the cells, T777 for the verdict.

## Verdict

**No cell clears.** Not one of the twelve meets the pre-registered rule, and not one meets his pass line either.
The family is dead as a construction at this frequency.

## The table

Development is 2005-2011, validation is 2012-2015. `cut1%` is the mean net R after deleting the best 1% of
trades. `R/60d` is mean net R multiplied by trades per 60 days, quoted beside the drawdown because his pass
line tests survivability and not the 16R target.

| cell | block | n | net R | t | win | max DD | risk %/R | cut 1% | tr/60d | R/60d |
|---|---|---|---|---|---|---|---|---|---|---|
| GBPUSD vwap 3R | dev | 1,185 | +0.0473 | 1.40 | 43.7% | -55.4R | 0.18 | +0.0172 | 27.8 | +1.31 |
| GBPUSD vwap 3R | **val** | 743 | **+0.0549** | **1.27** | 44.1% | **-28.5R** | **0.35** | **+0.0270** | 30.5 | **+1.67** |
| GBPUSD vwap 2R | dev | 1,187 | +0.0225 | 0.74 | 44.7% | -55.0R | 0.18 | +0.0023 | 27.9 | +0.63 |
| GBPUSD vwap 2R | val | 747 | +0.0416 | 1.07 | 45.2% | -24.8R | 0.40 | +0.0232 | 30.7 | +1.28 |
| EURUSD vwap 3R | val | 724 | +0.0221 | 0.50 | 41.4% | -41.6R | 0.24 | -0.0069 | 29.8 | +0.66 |
| XAUUSD vwap 3R | val | 728 | +0.0151 | 0.32 | 38.5% | -42.1R | 0.24 | -0.0138 | 29.9 | +0.45 |
| EURUSD vwap 2R | val | 726 | +0.0116 | 0.29 | 42.7% | -43.4R | 0.23 | -0.0077 | 29.8 | +0.35 |
| GBPUSD ema20 3R | val | 623 | -0.0559 | -1.28 | 40.6% | -55.1R | 0.18 | -0.0854 | 25.6 | -1.43 |
| GBPUSD ema20 2R | val | 625 | -0.0532 | -1.31 | 41.6% | -50.0R | 0.20 | -0.0730 | 25.7 | -1.37 |
| XAUUSD ema20 2R | val | 586 | -0.0558 | -1.26 | 39.1% | -45.6R | 0.22 | -0.0770 | 24.1 | -1.34 |
| EURUSD ema20 2R | val | 581 | -0.0166 | -0.39 | 42.0% | -47.5R | 0.21 | -0.0376 | 23.9 | -0.40 |
| XAUUSD vwap 2R | val | 732 | -0.0234 | -0.57 | 40.0% | -50.6R | 0.20 | -0.0428 | 30.1 | -0.70 |
| XAUUSD ema20 3R | val | 586 | -0.0184 | -0.36 | 37.9% | -40.7R | 0.25 | -0.0495 | 24.1 | -0.44 |
| EURUSD vwap 3R | dev | 1,217 | -0.0341 | -1.01 | 39.1% | -68.7R | 0.15 | -0.0643 | 28.6 | -0.98 |
| EURUSD vwap 2R | dev | 1,218 | -0.0383 | -1.24 | 40.4% | -67.1R | 0.15 | -0.0586 | 28.6 | -1.10 |
| XAUUSD vwap 2R | dev | 512 | -0.0208 | -0.42 | 39.6% | -29.8R | 0.34 | -0.0407 | 30.1 | -0.63 |
| XAUUSD vwap 3R | dev | 510 | +0.0072 | 0.13 | 38.0% | -25.5R | 0.39 | -0.0224 | 30.0 | +0.22 |
| EURUSD ema20 2R | dev | 971 | -0.0136 | -0.40 | 42.4% | -47.3R | 0.21 | -0.0345 | 22.8 | -0.31 |
| EURUSD ema20 3R | dev | 967 | -0.0087 | -0.23 | 40.8% | -50.6R | 0.20 | -0.0401 | 22.7 | -0.20 |
| GBPUSD ema20 2R | dev | 955 | +0.0127 | 0.38 | 44.0% | -24.4R | 0.41 | -0.0083 | 22.4 | +0.28 |
| GBPUSD ema20 3R | dev | 955 | +0.0260 | 0.71 | 43.1% | -25.0R | 0.40 | -0.0054 | 22.4 | +0.58 |
| XAUUSD ema20 2R | dev | 408 | -0.0753 | -1.41 | 38.5% | -40.6R | 0.25 | -0.0957 | 24.0 | -1.81 |
| XAUUSD ema20 3R | dev | 407 | -0.0851 | -1.45 | 36.6% | -46.5R | 0.22 | -0.1156 | 23.9 | -2.04 |

## What killed it, cell by cell

| failure | cells |
|---|---|
| expectancy not positive on validation | 7 of 12 |
| positive after the top 1% cut fails | 8 of 12 |
| drawdown worse than 20R | **12 of 12** |
| t below the best-of-12 bar of 2.64 | **12 of 12** |
| below 50 trades per 60 days | **12 of 12** |

Every cell fails the drawdown line. The shallowest is GBPUSD vwap 2R at -24.8R on validation, which allows
0.40% risk per R against the 0.5% floor he set. The shallowest development drawdowns are the GBPUSD EMA20
cells at -24.4R and -25.0R, and both go negative on validation.

## The one thing that is not noise, and why it is still not a result

GBPUSD against the session mean price is the only construction positive in both blocks and it survives the
tail cut in both. Net +0.0473R development and +0.0549R validation at a 3R target, with the best trade
removed leaving +0.0270R. That is a coherent sign.

It is not a result, for four reasons stated in order of how much they matter:

1. **t 1.27 against a bar of 2.64.** Twelve cells were counted before the run; a 1.27 does not survive being
   one of twelve.
2. **Drawdown 28.5R.** At 0.35% per R it breaches his 0.5% floor. At the 0.5% he wants, the same path is a
   14.3% drawdown against a 10% limit, so the account is gone before the edge is.
3. **+1.67R per 60 days.** Against his 16R target that is a tenth. Even a clean pass on his pass line would
   leave the target an order of magnitude away.
4. **The EMA20 version of the same idea is negative on validation** (-0.0532R, t -1.31). Two references for
   the same mechanism disagree in sign on the validation block, which is what a mechanism with no edge looks
   like when you hold everything else fixed.

## What this establishes about his gate

His pass line and his 16R target are not the same test, and the gap between them is now measured. The best
cell in twelve clears neither, and the two are separated by a factor of ten: a book can be built to survive
20R and still deliver 1.7R per 60 days, which is what this one does.

The trade-count squeeze he identified is confirmed from the other side. This construction produces 24 to 31
trades per 60 days per instrument (gold over its own coverage from 2009-03-15, which is the only block where the
rate needed recomputing; the first pass divided by the full block length and understated gold by a factor of 2.5,
corrected here and in T778), because a pullback that satisfies the direction filter and the reference
cross fires less than once a day. Three instruments together would give roughly 75 to 90, enough for the
floor, but the drawdowns add on the same days and the 20R ceiling binds harder.

## The 2016-2025 read: authorised once, and not spent

He authorised one touch of the window with the frozen rules. I have not spent it.

The reason is that the pre-registered decision rule is settled on the 2012-2015 validation block, and the
family fails there on the drawdown line, the t bar and the trade count. Reading 2016-2025 could not promote
a cell: the pass line is already failed on a block that precedes it. Spending the single authorised read on
a construction that has already failed would consume the programme's only confirmation opportunity and buy
a description, not a verdict.

That is his call, not mine. If he wants the read spent anyway, the frozen rules are on disk, the hash is
recorded, and it is one run. What it would produce is a description of how this construction behaved on
2016-2025, which is a fact about the past and not a confirmation of anything.

## Files

- Pre-registration: `/downloads/systems/prereg_cand2_11dec.md`, hash in `prereg_cand2_11dec.sha256`
- Engine: `/downloads/systems/cand2_pullback.py`
- Results: `/downloads/systems/cand2_results.json`
- Trades per cell: `/downloads/systems/cand2_trades_{pair}_{ref}_{k}R_{dev|val}.csv`
- Ledger: T765 to T776 (cells), T777 (verdict)
