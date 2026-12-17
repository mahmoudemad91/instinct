# Re-pricing the programme at his real venue cost

Sensitivity table on results that already exist. **Not pre-registered** — it is a re-pricing of finished runs at a different cost axis, and it changes no verdict. The cost axis is 0.5, 0.75, 1.0, 1.5 and 2.0 pips round turn per leg, replacing the flat 3.5/4.0 the programme has used.

## Why the axis moved

From his MT5 Quotes panel at 16:32 EET on 16 December: GBPUSD spread 0.0 points, USDCHF 0.2 pips, USDCAD 0.1, AUDUSD 0.2, USDJPY 0.6, GBPJPY 1.6, XAUUSD 24 cents, NDX100 one point. His symbol specification gives 5 USD per lot commission, charged once per trade, which is 0.5 pip of round turn on a pair where a lot is 10 dollars a pip. So a realistic round turn is 0.5 to 1.0 pip on GBPUSD including commission and a modest slippage allowance.

Two cautions, both of which belong in the report and not only in a message. **The reading was taken at 16:32 EET**, the London/New York overlap and the tightest hour of the day; spreads at the London open and at the 17:00 New York rollover will be wider, and his broker states in its own help article that spreads widen at rollover, sometimes dramatically. **A zero on GBPUSD is one observation, not an average.** So 0.5 pip is the optimistic end and 1.0 pip is the working number.

EURUSD is not in his panel. I have assumed it behaves like GBPUSD: the same 5 USD per lot commission is 0.5 pip round turn on a pair where a lot is also 10 dollars a pip. If EURUSD is a little tighter, every EURUSD number below improves slightly.

## 1. The four window cells and the composite: break-even toll

Break-even is the round-turn cost per leg at which net expectancy is zero, with its 95 percent interval from the t on the gross mean. Positive means the leg can pay a toll; negative means it cannot pay anything.

| cell | days | gross pips/day | t | break-even pips per leg | 95% interval |
|---|---|---|---|---|---|
| EURUSD EU short full | 5936 | +1.705 | +3.01 | +1.705 | ±1.109 |
| EURUSD EU short oos | 2325 | +0.297 | +0.45 | +0.297 | ±1.293 |
| GBPUSD EU short full | 5858 | +0.749 | +0.99 | +0.749 | ±1.483 |
| GBPUSD EU short oos | 2245 | +0.482 | +0.50 | +0.482 | ±1.891 |
| EURUSD US long full | 5872 | +1.490 | +3.84 | +1.490 | ±0.760 |
| EURUSD US long oos | 2275 | +0.203 | +0.45 | +0.203 | ±0.890 |
| GBPUSD US long full | 5782 | +1.749 | +3.74 | +1.749 | ±0.917 |
| GBPUSD US long oos | 2190 | +0.148 | +0.24 | +0.148 | ±1.214 |
| EURUSD COMPOSITE full | 5858 | +3.203 | +4.68 | +1.602 | ±0.671 |
| EURUSD COMPOSITE oos | 2272 | +0.438 | +0.55 | +0.219 | ±0.783 |
| GBPUSD COMPOSITE full | 5772 | +2.525 | +2.77 | +1.263 | ±0.894 |
| GBPUSD COMPOSITE oos | 2189 | +0.695 | +0.59 | +0.348 | ±1.146 |

The European short leg on EURUSD is the one you asked about: gross **−1.705 pips** of currency return a day, t −3.01, so as a **short** it earns +1.705 pips a day and its break-even toll is **1.71 pips per leg, ±1.11**. It is the strongest gross signal in the programme and it can survive a 1.7 pip round turn in the full sample. Out of sample the same leg earns 0.30 pips a day with a break-even of 0.30 ±1.29 — it can survive almost nothing.

| cell | sample | net @0.5 | t | @0.75 | t | @1.0 | t | @1.5 | t | @2.0 | t |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EURUSD EU short full | 5936 | +1.205 | +2.13 | +0.955 | +1.69 | +0.705 | +1.25 | +0.205 | +0.36 | -0.295 | -0.52 |
| EURUSD EU short oos | 2325 | -0.203 | -0.31 | -0.453 | -0.69 | -0.703 | -1.07 | -1.203 | -1.82 | -1.703 | -2.58 |
| GBPUSD EU short full | 5858 | +0.249 | +0.33 | -0.001 | -0.00 | -0.251 | -0.33 | -0.751 | -0.99 | -1.251 | -1.65 |
| GBPUSD EU short oos | 2245 | -0.018 | -0.02 | -0.268 | -0.28 | -0.518 | -0.54 | -1.018 | -1.06 | -1.518 | -1.57 |
| EURUSD US long full | 5872 | +0.990 | +2.55 | +0.740 | +1.91 | +0.490 | +1.26 | -0.010 | -0.03 | -0.510 | -1.32 |
| EURUSD US long oos | 2275 | -0.297 | -0.65 | -0.547 | -1.20 | -0.797 | -1.75 | -1.297 | -2.86 | -1.797 | -3.96 |
| GBPUSD US long full | 5782 | +1.249 | +2.67 | +0.999 | +2.14 | +0.749 | +1.60 | +0.249 | +0.53 | -0.251 | -0.54 |
| GBPUSD US long oos | 2190 | -0.352 | -0.57 | -0.602 | -0.97 | -0.852 | -1.38 | -1.352 | -2.18 | -1.852 | -2.99 |
| EURUSD COMPOSITE full | 5858 | +2.203 | +3.22 | +1.703 | +2.49 | +1.203 | +1.76 | +0.203 | +0.30 | -0.797 | -1.16 |
| EURUSD COMPOSITE oos | 2272 | -0.562 | -0.70 | -1.062 | -1.33 | -1.562 | -1.95 | -2.562 | -3.20 | -3.562 | -4.46 |
| GBPUSD COMPOSITE full | 5772 | +1.525 | +1.67 | +1.025 | +1.12 | +0.525 | +0.58 | -0.475 | -0.52 | -1.475 | -1.62 |
| GBPUSD COMPOSITE oos | 2189 | -0.305 | -0.26 | -0.805 | -0.69 | -1.305 | -1.12 | -2.305 | -1.97 | -3.305 | -2.83 |

## 2. The grid: break-even toll per cell

Break-even = mean(gross R − swap R) ÷ mean(1/stop in pips). Interval from the t on the gross mean. Full sample; the hold-out column is in the JSON.

### D1 column

| cfg | pair | trades | gross R | break-even pips/leg | 95% interval | break-even incl. swap |
|---|---|---|---|---|---|---|
| C2 | EURUSD | 109 | -0.0642 | -8.685 | ±35.448 | -16.014 |
| C3 | EURUSD | 353 | +0.0541 | +2.060 | ±6.541 | +0.876 |
| C4 | EURUSD | 28 | -0.0357 | -4.698 | ±69.526 | -10.059 |
| C5 | EURUSD | 14 | -0.4450 | -32.929 | ±34.280 | -35.233 |
| C6 | EURUSD | 60 | -0.0339 | -1.487 | ±7.738 | -1.964 |
| C7 | EURUSD | 27 | +0.3333 | +25.845 | ±44.429 | +22.177 |
| C9 | EURUSD | 89 | +0.0112 | +1.633 | ±43.068 | -5.769 |
| C10 | EURUSD | 107 | -0.0574 | -12.391 | ±33.560 | -17.670 |
| C11 | EURUSD | 116 | +0.0345 | +8.304 | ±62.765 | -9.292 |
| C12 | EURUSD | 175 | +0.0114 | +0.442 | ±8.152 | -0.561 |
| C2 | GBPUSD | 124 | +0.0324 | +5.782 | ±44.782 | -0.396 |
| C3 | GBPUSD | 361 | +0.0373 | +3.972 | ±12.625 | +1.946 |
| C4 | GBPUSD | 20 | +0.0500 | +8.844 | ±113.804 | +5.181 |
| C5 | GBPUSD | 20 | -0.3280 | -30.401 | ±47.444 | -31.982 |
| C6 | GBPUSD | 63 | -0.0360 | -1.535 | ±8.063 | -2.010 |
| C7 | GBPUSD | 32 | -0.0625 | -6.298 | ±49.323 | -8.939 |
| C9 | GBPUSD | 73 | -0.0137 | -2.507 | ±59.585 | -9.223 |
| C10 | GBPUSD | 117 | -0.0263 | -6.609 | ±40.023 | -11.282 |
| C11 | GBPUSD | 107 | +0.0139 | +4.162 | ±80.519 | -14.292 |
| C12 | GBPUSD | 177 | +0.0678 | +4.147 | ±12.982 | +2.912 |

### H4 column

| cfg | pair | trades | gross R | break-even pips/leg | 95% interval | break-even incl. swap |
|---|---|---|---|---|---|---|
| C1 | EURUSD | 1233 | +0.0429 | +2.961 | ±3.656 | +2.961 |
| C2 | EURUSD | 778 | +0.0604 | +3.101 | ±5.177 | +3.101 |
| C3 | EURUSD | 2316 | -0.0197 | -0.580 | ±1.546 | -0.580 |
| C4 | EURUSD | 217 | +0.0922 | +4.858 | ±10.146 | +4.858 |
| C5 | EURUSD | 140 | +0.2592 | +3.551 | ±3.899 | +3.551 |
| C6 | EURUSD | 451 | -0.0530 | -0.740 | ±1.134 | -0.740 |
| C7 | EURUSD | 321 | +0.1028 | +2.717 | ±4.188 | +2.717 |
| C8 | EURUSD | 1374 | -0.0044 | -0.221 | ±3.790 | -0.221 |
| C9 | EURUSD | 731 | -0.0602 | -3.124 | ±5.239 | -3.124 |
| C10 | EURUSD | 872 | +0.0006 | +0.043 | ±4.417 | +0.043 |
| C11 | EURUSD | 749 | -0.0215 | -1.799 | ±8.446 | -1.799 |
| C12 | EURUSD | 1030 | +0.0369 | +0.600 | ±1.418 | +0.600 |
| C1 | GBPUSD | 1203 | +0.0241 | +2.180 | ±4.968 | +2.180 |
| C2 | GBPUSD | 796 | -0.0050 | -0.338 | ±6.595 | -0.338 |
| C3 | GBPUSD | 2246 | +0.0169 | +0.592 | ±1.976 | +0.592 |
| C4 | GBPUSD | 171 | -0.0175 | -1.182 | ±14.254 | -1.182 |
| C5 | GBPUSD | 155 | -0.0841 | -1.466 | ±4.483 | -1.466 |
| C6 | GBPUSD | 444 | -0.0173 | -0.344 | ±1.607 | -0.344 |
| C7 | GBPUSD | 323 | +0.0217 | +0.807 | ±5.781 | +0.807 |
| C8 | GBPUSD | 1360 | -0.0096 | -0.624 | ±4.896 | -0.624 |
| C9 | GBPUSD | 695 | -0.0978 | -6.476 | ±6.774 | -6.476 |
| C10 | GBPUSD | 827 | +0.0643 | +6.002 | ±6.157 | +6.002 |
| C11 | GBPUSD | 692 | +0.0253 | +2.809 | ±11.776 | +2.809 |
| C12 | GBPUSD | 1029 | +0.0583 | +1.307 | ±1.964 | +1.307 |

## 3. The grid at his cost: net R and t on net, out of sample

| hz | pair | cfg | n OOS | net @0.5 | t | @0.75 | t | @1.0 | t | @1.5 | t | @2.0 | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | EURUSD | C2 | 43 | +0.111 | +0.50 | +0.109 | +0.49 | +0.107 | +0.48 | +0.102 | +0.46 | +0.097 | +0.44 |
| D1 | EURUSD | C3 | 154 | +0.048 | +0.31 | +0.037 | +0.23 | +0.025 | +0.16 | +0.002 | +0.01 | -0.021 | -0.12 |
| D1 | EURUSD | C4 | 11 | +0.017 | +0.04 | +0.015 | +0.03 | +0.012 | +0.03 | +0.007 | +0.02 | +0.002 | +0.01 |
| D1 | EURUSD | C5 | 8 | -0.292 | -0.76 | -0.295 | -0.77 | -0.299 | -0.78 | -0.306 | -0.80 | -0.313 | -0.81 |
| D1 | EURUSD | C6 | 21 | -0.045 | -0.30 | -0.054 | -0.36 | -0.062 | -0.41 | -0.079 | -0.52 | -0.095 | -0.64 |
| D1 | EURUSD | C7 | 12 | +0.680 | +1.50 | +0.676 | +1.49 | +0.672 | +1.48 | +0.663 | +1.46 | +0.655 | +1.44 |
| D1 | EURUSD | C9 | 29 | +0.259 | +0.91 | +0.256 | +0.90 | +0.254 | +0.89 | +0.250 | +0.88 | +0.246 | +0.86 |
| D1 | EURUSD | C10 | 51 | -0.024 | -0.20 | -0.026 | -0.21 | -0.027 | -0.22 | -0.030 | -0.24 | -0.033 | -0.27 |
| D1 | EURUSD | C11 | 43 | +0.149 | +0.66 | +0.148 | +0.66 | +0.147 | +0.65 | +0.144 | +0.64 | +0.142 | +0.63 |
| D1 | EURUSD | C12 | 73 | -0.190 | -1.19 | -0.199 | -1.24 | -0.209 | -1.30 | -0.227 | -1.41 | -0.246 | -1.53 |
| H4 | EURUSD | C1 | 491 | +0.008 | +0.19 | +0.004 | +0.08 | -0.001 | -0.02 | -0.010 | -0.24 | -0.019 | -0.45 |
| H4 | EURUSD | C2 | 326 | +0.028 | +0.35 | +0.022 | +0.27 | +0.016 | +0.20 | +0.004 | +0.04 | -0.009 | -0.11 |
| H4 | EURUSD | C3 | 895 | -0.034 | -0.76 | -0.045 | -1.01 | -0.056 | -1.26 | -0.078 | -1.75 | -0.100 | -2.25 |
| H4 | EURUSD | C4 | 89 | +0.033 | +0.22 | +0.027 | +0.18 | +0.022 | +0.14 | +0.010 | +0.07 | -0.002 | -0.01 |
| H4 | EURUSD | C5 | 43 | -0.265 | -1.50 | -0.288 | -1.62 | -0.310 | -1.73 | -0.355 | -1.95 | -0.400 | -2.16 |
| H4 | EURUSD | C6 | 203 | -0.127 | -2.18 | -0.150 | -2.55 | -0.172 | -2.92 | -0.217 | -3.65 | -0.262 | -4.35 |
| H4 | EURUSD | C7 | 135 | +0.199 | +1.56 | +0.187 | +1.47 | +0.176 | +1.38 | +0.152 | +1.19 | +0.129 | +1.01 |
| H4 | EURUSD | C8 | 547 | -0.053 | -0.88 | -0.059 | -0.98 | -0.065 | -1.08 | -0.077 | -1.29 | -0.089 | -1.49 |
| H4 | EURUSD | C9 | 284 | -0.125 | -1.53 | -0.131 | -1.61 | -0.137 | -1.68 | -0.149 | -1.83 | -0.161 | -1.98 |
| H4 | EURUSD | C10 | 365 | -0.072 | -1.51 | -0.076 | -1.60 | -0.081 | -1.69 | -0.089 | -1.87 | -0.098 | -2.05 |
| H4 | EURUSD | C11 | 301 | -0.087 | -1.10 | -0.091 | -1.14 | -0.095 | -1.19 | -0.102 | -1.28 | -0.110 | -1.37 |
| H4 | EURUSD | C12 | 425 | +0.013 | +0.19 | -0.006 | -0.08 | -0.025 | -0.36 | -0.063 | -0.90 | -0.102 | -1.43 |
| D1 | GBPUSD | C2 | 47 | -0.168 | -0.86 | -0.170 | -0.87 | -0.172 | -0.87 | -0.175 | -0.89 | -0.178 | -0.91 |
| D1 | GBPUSD | C3 | 146 | +0.078 | +0.74 | +0.075 | +0.71 | +0.072 | +0.68 | +0.066 | +0.62 | +0.060 | +0.57 |
| D1 | GBPUSD | C4 | 6 | +0.476 | +0.71 | +0.474 | +0.71 | +0.472 | +0.71 | +0.469 | +0.70 | +0.465 | +0.70 |
| D1 | GBPUSD | C5 | 8 | -0.192 | -0.45 | -0.196 | -0.45 | -0.199 | -0.46 | -0.206 | -0.48 | -0.213 | -0.49 |
| D1 | GBPUSD | C6 | 24 | +0.038 | +0.23 | +0.029 | +0.18 | +0.020 | +0.12 | +0.003 | +0.02 | -0.014 | -0.08 |
| D1 | GBPUSD | C7 | 18 | -0.034 | -0.10 | -0.037 | -0.11 | -0.040 | -0.12 | -0.046 | -0.14 | -0.053 | -0.15 |
| D1 | GBPUSD | C9 | 34 | +0.185 | +0.73 | +0.184 | +0.72 | +0.182 | +0.72 | +0.179 | +0.71 | +0.176 | +0.69 |
| D1 | GBPUSD | C10 | 48 | +0.071 | +0.59 | +0.070 | +0.58 | +0.069 | +0.57 | +0.067 | +0.55 | +0.064 | +0.53 |
| D1 | GBPUSD | C11 | 39 | +0.092 | +0.39 | +0.091 | +0.39 | +0.090 | +0.38 | +0.088 | +0.37 | +0.086 | +0.37 |
| D1 | GBPUSD | C12 | 76 | +0.031 | +0.19 | +0.026 | +0.16 | +0.022 | +0.13 | +0.013 | +0.08 | +0.003 | +0.02 |
| H4 | GBPUSD | C1 | 468 | +0.050 | +1.10 | +0.047 | +1.03 | +0.043 | +0.95 | +0.036 | +0.80 | +0.030 | +0.65 |
| H4 | GBPUSD | C2 | 319 | +0.026 | +0.32 | +0.021 | +0.26 | +0.017 | +0.21 | +0.008 | +0.10 | -0.001 | -0.01 |
| H4 | GBPUSD | C3 | 870 | +0.039 | +0.91 | +0.031 | +0.73 | +0.023 | +0.54 | +0.007 | +0.17 | -0.008 | -0.19 |
| H4 | GBPUSD | C4 | 69 | -0.009 | -0.05 | -0.013 | -0.08 | -0.018 | -0.10 | -0.027 | -0.16 | -0.035 | -0.21 |
| H4 | GBPUSD | C5 | 44 | -0.387 | -2.11 | -0.409 | -2.20 | -0.430 | -2.29 | -0.474 | -2.43 | -0.518 | -2.55 |
| H4 | GBPUSD | C6 | 173 | -0.036 | -0.61 | -0.052 | -0.88 | -0.068 | -1.15 | -0.100 | -1.68 | -0.132 | -2.21 |
| H4 | GBPUSD | C7 | 121 | +0.074 | +0.56 | +0.066 | +0.50 | +0.058 | +0.44 | +0.041 | +0.31 | +0.024 | +0.19 |
| H4 | GBPUSD | C8 | 542 | +0.015 | +0.24 | +0.010 | +0.17 | +0.006 | +0.10 | -0.003 | -0.05 | -0.012 | -0.20 |
| H4 | GBPUSD | C9 | 266 | -0.073 | -0.85 | -0.077 | -0.90 | -0.082 | -0.96 | -0.091 | -1.06 | -0.099 | -1.17 |
| H4 | GBPUSD | C10 | 326 | +0.047 | +0.88 | +0.044 | +0.82 | +0.041 | +0.76 | +0.034 | +0.64 | +0.028 | +0.52 |
| H4 | GBPUSD | C11 | 261 | +0.012 | +0.14 | +0.009 | +0.11 | +0.007 | +0.08 | +0.001 | +0.01 | -0.004 | -0.05 |
| H4 | GBPUSD | C12 | 421 | +0.007 | +0.10 | -0.006 | -0.09 | -0.020 | -0.28 | -0.046 | -0.66 | -0.072 | -1.04 |

## 4. Would anything become a candidate at a realistic toll?

* At **0.50 pips per leg**: 26 of 44 cells are positive out of sample; the best out-of-sample t is **1.56**; cells above t 2: **0**.
* At **0.75 pips per leg**: 24 of 44 cells are positive out of sample; the best out-of-sample t is **1.49**; cells above t 2: **0**.
* At **1.00 pips per leg**: 23 of 44 cells are positive out of sample; the best out-of-sample t is **1.48**; cells above t 2: **0**.
* At **1.50 pips per leg**: 22 of 44 cells are positive out of sample; the best out-of-sample t is **1.46**; cells above t 2: **0**.
* At **2.00 pips per leg**: 15 of 44 cells are positive out of sample; the best out-of-sample t is **1.44**; cells above t 2: **0**.

The multiple-testing threshold for this grid is |t| ≥ 3.37 (Šidák over 138 runs). Nothing reaches 2, let alone 3.37, at any cost. The best cell at the optimistic end is EURUSD H4 C7 with an out-of-sample net of +0.199R at t 1.56, and its two neighbours are not both positive, so it fails the stability rule as well as the significance rule.

**Answer to the question you asked.** If the toll were 1.5 pips instead of 3.5, the cells that turn positive are real in sign but not in evidence: 22 of 44 are positive out of sample, the median cell gains about 0.04R, and not one of them clears the significance bar or, in most cases, the stability rule. At 0.5 pips — the optimistic end of his panel — 26 of 44 turn positive and still none is distinguishable from zero. So the cost was a large part of why the numbers looked bad, and removing it does not produce a provable edge. It converts "clearly losing" into "indistinguishable from zero", which is the same place the horizon test left the programme.

Cells that pass the stability rule at 0.5 pips *and* are positive out of sample: GBPUSD H4 C1 (+0.050R, t 1.10) and GBPUSD D1 C3 (+0.078R, t 0.74). Two cells, both under t 1.2, both far inside the noise. They are not candidates; they are the two places where a low toll plus a stable neighbourhood happen to coincide.

## 5. What this does not change

No verdict. The pullback grid still has no passing cell; the H4 column is still closed; the narrow-window family passes the sign test and fails the out-of-sample economics at every realistic cost. The re-pricing changes the size of the losses and the reason for them, not the conclusions.
