# Session effects, rebuilt on instrument-specific intraday data

## The finding: a roll-spread widening, not a price move

The session-close effect on this panel is the bid falling away from a flat mid as the roll spread widens. It is not a price move, and a short that has to buy the ask keeps none of it. The sections below are the audit trail of how a clean-looking result was taken apart. The rule, the forty-cell screen, the bid/ask convention, the ledger, the stale-print diagnostic and the estimator correction all stand as method. The interpretation of the +0.0150R gross does not, and neither does any number built on it.

The mechanism, on minute bid and ask from Dukascopy, for 65 EURUSD days after 2024. The exit bar's bid falls 11 points, mean and median alike, from its open to its close. Across the same fifteen minutes the quoted spread goes from a median of 3 points at the first minute to a median of 32 at the last. The mid does not move: 0.0 points on both mean and median. So the bid fall is the widening, not a price move. A short sells the bid and must buy the ask, and the ask rises 21 points across the bar while the bid falls 11. The trade keeps the bid fall only if it can buy back at the bid, which it cannot. In R, the exit bar's bid gross is +0.0208R, made of a mid move of +0.0000R and a half-spread move of +0.0175R. Charged at the spread the trade would actually pay, the book is -0.0517R over those 69 days at a 19% hit rate.

The panel's spread column is a bar-open measure, and that is the defect. Its 2.0 points for EURUSD at the exit bar matches the first minute's median of 3.0, so it is right at the open. At the instant the trade pays, the last minute of the bar, the spread is 32. The column is not uniformly ten times too tight; it is right at the open and wrong at the execution instant, and the execution instant is the only one that costs anything.

The same internal inconsistency is in the panel's own numbers in every year, with no minute data needed. For the four majors, the exit bar's bid move against the spread the panel charged on that bar, means:

| year | rows | bid move, points | charged spread, points | booked / charged | widening implied by the panel's own spread, points | mid move implied, points |
|---|---|---|---|---|---|---|
| 2020 | 720 | 6.6 | 3.8 | 1.7 | 7.3 | -0.7 |
| 2021 | 779 | 16.2 | 4.9 | 3.3 | 7.9 | +8.3 |
| 2022 | 780 | 7.0 | 5.9 | 1.2 | 16.4 | -9.4 |
| 2023 | 777 | 13.1 | 5.1 | 2.6 | 15.1 | -2.0 |
| 2024 | 780 | 5.2 | 4.8 | 1.1 | 15.7 | -10.5 |
| 2025 | 777 | 14.1 | 4.6 | 3.0 | 25.8 | -11.7 |
| 2026 | 178 | 7.6 | 3.1 | 2.4 | 22.4 | -14.8 |
| pre-2024 | 3,056 | 10.8 | 4.9 | 2.2 | 11.7 | -0.9 |
| post-2024 | 1,735 | 9.4 | 4.5 | 2.1 | 20.9 | -11.5 |

What the table shows is the panel contradicting itself: it books a bid move of one to three and a third times the spread it charges on the same bar, in every year and on every instrument. That is a statement about the panel's internal consistency, not about execution cost, which is the 32-point spread at the last minute that the panel never sees. From 2022 on, the widening implied by the panel's own spread column is larger than the move the panel booked, and the implied mid move comes out negative in five of seven years, which is what a spread column sampled at the open does to a decomposition. The panel cannot separate the two parts at all. The minute data can, and it puts the mid at zero.

What stands: the rule as a pre-registered hypothesis, the forty-cell screen and its Bonferroni bar, the bid/ask convention, the ledger, the stale-first-print diagnostic, the estimator correction, and the resolution check.

What does not stand: the +0.0150R gross read as a price move, and every net, tail, funding and sizing figure built on it, which is 0.0074R, t 4.29, the 53.9% hit rate, the -2.17R and -2.68R worst days, the 1.39% and 1.12% size ceilings and the whole funding table. The funding table has not been re-run and does not need to be: it was a funding table for a book that does not exist.

What would revive it: a forward day on which the exit bar's mid move is materially non-zero, taken as 0.005R or more. The recorder now logs exactly that, split into mid move, half-spread move and bid move, with the spread at the first and last minute of the exit bar, and it flags any day that crosses the threshold.

## The answer


Forty cells tested: eight instruments, five session blocks, one pre-registered rule, two-sided, with the Bonferroni bar for forty tests at |t| = 3.02 printed beside every t. One block carries a drift that survives its own spread: the close. In the four dollar majors it pays a short 0.0074R a trade net of the full exit spread, and it does not survive in the crosses or in gold. It is about a quarter as strong after 2024 as before. The other four blocks carry nothing that survives cost.

On the tail question, which is the point of the run: this family of trades has a far tighter worst day than anything else in the record. The four-major close book's worst day is 2.17R marked at the close and 2.68R marked on the intraday path, which sets a size ceiling of 1.39% per R and 1.12% per R respectively, against book B's 0.30%. At 1% per R it breaches the 3% daily limit on none of the start dates; at 1.5% it breaches on 43% of them and at 2% on 50%.

On the clock question: nothing funds a two-step inside 60 days. The best configuration found, short the close on the four majors, reaches 60 days in 0.0% of start dates at 1.5% per R and 1.4% at 2% per R, with a median of 302 and 199 trading days. At 1% per R it is funded on 62% of start dates with no breach and a median of 479 days. It is the right shape and it is not fast enough.

## What was tested, and what was not

The panel is fifteen-minute bars, whole day, eight instruments: EURUSD, GBPUSD, USDJPY (2020-01 to 2026-03), XAUUSD (2020-01 to 2025-12), AUDUSD (2018-01 to 2026-04), AUDCAD, EURCHF and NZDCAD (2016-12 to 2026-06). The session test runs on fifteen-minute data because that is what exists over years; the one-minute gold file covers 2025-01 to 2026-11 and is used only for the boundary check below. Gold has six years here, not two: two years is the length of the one-minute file, not of the gold session sample.

Blocks, fixed before any result and anchored to each market's own clock: Asia 00:00-07:00 UTC (Tokyo hours, no DST there); London open 08:00-11:00 London; overlap 13:00-16:00 London, which is 08:00-11:00 New York; New York afternoon 11:00-15:00 New York; close 15:00-17:00 New York into the 17:00 roll. They do not overlap. The panel's own roll confirms the timestamps are true UTC and DST-aware: Friday's last bar is 20:45 UTC from March to October and 21:45 UTC from November to February, Sunday's first bar 21:00 and 22:00, which is 17:00 New York in both seasons.

Rule, fixed: one trade per instrument per block per day, entry at the open of the first bar inside the block, exit at the close of the last bar inside it, no carry. Stop at one daily ATR(20), taken from the prior completed day, checked from the entry bar, gap-aware fill at the bar open. 1R is that ATR distance.

The charge is the bid/ask charge: the panel's bars are bid prices, so a long buys the ask at the entry bar and sells the bid at the exit bar, which costs the entry bar's quoted spread, and a short sells the bid at entry and buys back the ask at exit, which costs the exit bar's quoted spread. Real spreads, not a modelled constant, and the asymmetry is the point: the spread at the 17:00 New York roll is 1.9 times the spread two hours earlier, on average and up to 21 times, so the close block's short pays the expensive end of the day. An earlier version of this report charged half the entry spread plus half the exit spread, which is the round trip on mid-priced bars; that version is superseded and every figure here is on the full exit spread for a short and the full entry spread for a long.

## The forty cells

Gross R is the session's own move before the spread. Spread R is what the round trip costs. Net R is what a trader keeps. t is Newey-West with five lags. "Clears 3.02" is the Bonferroni bar for forty two-sided tests at 5%. This table is the long side; the short side is the mirror of the gross move with the opposite spread charge, and it is reported in full in the close-book section below.

| instrument | block | n | tr/yr | gross R | spread R | net R | t (NW5) | clears 3.02 | hit | stop hit % | 2020-23 | 2024+ | t 2024+ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AUDCAD | ASIA | 2434 | 260 | +0.0934 | +0.1091 | -0.0157 | -2.14 |  | 48.8 | 1.4 | -0.0259 | +0.0133 | +0.84 |
| AUDUSD | ASIA | 2142 | 260 | +0.0036 | +0.0097 | -0.0060 | -0.84 |  | 50.7 | 1.6 | -0.0082 | -0.0006 | -0.04 |
| EURCHF | ASIA | 2434 | 260 | +0.1586 | +0.1587 | -0.0002 | -0.03 |  | 50.7 | 0.4 | +0.0003 | -0.0014 | -0.10 |
| EURUSD | ASIA | 1604 | 260 | -0.0068 | +0.0022 | -0.0090 | -1.52 |  | 48.6 | 0.4 | -0.0116 | -0.0046 | -0.45 |
| GBPUSD | ASIA | 1599 | 260 | -0.0071 | +0.0044 | -0.0116 | -1.90 |  | 48.5 | 0.5 | -0.0118 | -0.0112 | -0.99 |
| NZDCAD | ASIA | 2425 | 259 | +0.1080 | +0.1247 | -0.0167 | -2.08 |  | 47.9 | 1.6 | -0.0151 | -0.0213 | -1.23 |
| USDJPY | ASIA | 1604 | 260 | +0.0063 | +0.0021 | +0.0041 | +0.48 |  | 52.0 | 2.0 | +0.0085 | -0.0035 | -0.25 |
| XAUUSD | ASIA | 1529 | 258 | +0.0170 | +0.0825 | -0.0655 | -9.11 | yes | 38.8 | 0.8 | -0.0831 | -0.0311 | -2.15 |
| AUDCAD | LDN_OPEN | 2432 | 259 | +0.0042 | +0.0238 | -0.0197 | -3.94 | yes | 46.2 | 0.3 | -0.0252 | -0.0039 | -0.43 |
| AUDUSD | LDN_OPEN | 2135 | 259 | -0.0059 | +0.0089 | -0.0148 | -3.09 | yes | 47.1 | 0.1 | -0.0128 | -0.0198 | -2.40 |
| EURCHF | LDN_OPEN | 2432 | 259 | -0.0022 | +0.0188 | -0.0211 | -3.93 | yes | 44.7 | 0.5 | -0.0247 | -0.0108 | -0.98 |
| EURUSD | LDN_OPEN | 1598 | 260 | +0.0101 | +0.0014 | +0.0087 | +1.32 |  | 51.4 | 0.7 | +0.0111 | +0.0043 | +0.40 |
| GBPUSD | LDN_OPEN | 1594 | 260 | +0.0086 | +0.0023 | +0.0062 | +0.95 |  | 52.9 | 0.6 | +0.0037 | +0.0107 | +0.98 |
| NZDCAD | LDN_OPEN | 2430 | 259 | +0.0057 | +0.0267 | -0.0210 | -4.32 | yes | 44.8 | 0.2 | -0.0270 | -0.0039 | -0.43 |
| USDJPY | LDN_OPEN | 1596 | 259 | +0.0018 | +0.0016 | +0.0002 | +0.03 |  | 51.5 | 0.9 | -0.0056 | +0.0105 | +0.98 |
| XAUUSD | LDN_OPEN | 1527 | 258 | +0.0066 | +0.0710 | -0.0644 | -10.89 | yes | 36.1 | 0.7 | -0.0791 | -0.0357 | -3.52 |
| AUDCAD | OVERLAP | 2432 | 259 | +0.0041 | +0.0223 | -0.0182 | -3.59 | yes | 46.6 | 0.5 | -0.0210 | -0.0103 | -1.13 |
| AUDUSD | OVERLAP | 2133 | 259 | +0.0014 | +0.0092 | -0.0077 | -1.06 |  | 48.9 | 1.1 | -0.0129 | +0.0055 | +0.37 |
| EURCHF | OVERLAP | 2432 | 259 | -0.0030 | +0.0147 | -0.0177 | -2.71 |  | 47.4 | 0.6 | -0.0205 | -0.0096 | -0.94 |
| EURUSD | OVERLAP | 1598 | 260 | +0.0095 | +0.0014 | +0.0081 | +0.80 |  | 51.4 | 2.0 | +0.0018 | +0.0192 | +1.16 |
| GBPUSD | OVERLAP | 1594 | 260 | +0.0026 | +0.0024 | +0.0001 | +0.02 |  | 50.9 | 1.8 | -0.0074 | +0.0136 | +0.87 |
| NZDCAD | OVERLAP | 2429 | 259 | +0.0034 | +0.0259 | -0.0224 | -4.33 | yes | 46.3 | 0.3 | -0.0272 | -0.0088 | -0.98 |
| USDJPY | OVERLAP | 1599 | 260 | +0.0026 | +0.0017 | +0.0009 | +0.10 |  | 52.1 | 2.8 | +0.0028 | -0.0024 | -0.18 |
| XAUUSD | OVERLAP | 1528 | 258 | +0.0009 | +0.0691 | -0.0681 | -6.54 | yes | 41.0 | 3.8 | -0.0773 | -0.0501 | -3.02 |
| AUDCAD | NY_AFT | 2432 | 259 | -0.0105 | +0.0217 | -0.0322 | -3.96 | yes | 45.0 | 2.8 | -0.0387 | -0.0137 | -0.85 |
| AUDUSD | NY_AFT | 2136 | 260 | -0.0095 | +0.0088 | -0.0183 | -3.12 | yes | 47.9 | 0.7 | -0.0192 | -0.0160 | -1.50 |
| EURCHF | NY_AFT | 2432 | 259 | -0.0177 | +0.0145 | -0.0323 | -3.77 | yes | 46.6 | 2.8 | -0.0399 | -0.0104 | -0.69 |
| EURUSD | NY_AFT | 1599 | 260 | +0.0000 | +0.0014 | -0.0014 | -0.21 |  | 49.7 | 0.6 | +0.0018 | -0.0071 | -0.66 |
| GBPUSD | NY_AFT | 1594 | 260 | +0.0018 | +0.0024 | -0.0006 | -0.09 |  | 49.7 | 0.9 | -0.0010 | +0.0001 | +0.01 |
| NZDCAD | NY_AFT | 2429 | 259 | -0.0130 | +0.0249 | -0.0380 | -5.03 | yes | 45.4 | 1.6 | -0.0432 | -0.0232 | -1.53 |
| USDJPY | NY_AFT | 1599 | 260 | +0.0136 | +0.0016 | +0.0120 | +2.13 |  | 54.0 | 0.7 | +0.0085 | +0.0181 | +1.93 |
| XAUUSD | NY_AFT | 1527 | 258 | +0.0046 | +0.0689 | -0.0643 | -9.16 | yes | 39.4 | 0.8 | -0.0772 | -0.0390 | -3.72 |
| AUDCAD | CLOSE | 2432 | 259 | +0.0005 | +0.0223 | -0.0218 | -5.65 | yes | 44.1 | 0.1 | -0.0316 | +0.0060 | +0.88 |
| AUDUSD | CLOSE | 2134 | 259 | -0.0226 | +0.0102 | -0.0328 | -12.94 | yes | 34.8 | 0.0 | -0.0357 | -0.0255 | -4.87 |
| EURCHF | CLOSE | 2432 | 259 | +0.0040 | +0.0152 | -0.0111 | -2.98 |  | 48.1 | 0.2 | -0.0100 | -0.0143 | -2.22 |
| EURUSD | CLOSE | 1599 | 260 | -0.0118 | +0.0018 | -0.0136 | -4.53 | yes | 42.7 | 0.0 | -0.0165 | -0.0084 | -1.47 |
| GBPUSD | CLOSE | 1593 | 260 | -0.0140 | +0.0033 | -0.0173 | -6.11 | yes | 42.1 | 0.0 | -0.0189 | -0.0146 | -2.71 |
| NZDCAD | CLOSE | 2426 | 259 | +0.0022 | +0.0257 | -0.0235 | -6.48 | yes | 43.1 | 0.0 | -0.0307 | -0.0032 | -0.51 |
| USDJPY | CLOSE | 1599 | 260 | -0.0088 | +0.0025 | -0.0113 | -3.89 | yes | 43.6 | 0.1 | -0.0132 | -0.0079 | -1.50 |
| XAUUSD | CLOSE | 1477 | 250 | -0.0042 | +0.0766 | -0.0808 | -19.03 | yes | 19.8 | 0.2 | -0.0956 | -0.0516 | -6.98 |

## How to read that table

Three things explain almost all of it.

First, the negatives are the spread, not a market drift. Gold's gross move is within 0.02R of zero in every block, and it loses 0.07 to 0.08R a trade depending on the block, because its spread is 0.07 to 0.08R a round trip: that is what a 2 dollar spread on a 28 dollar daily range costs. The crosses are the same story with the row stated plainly: EURCHF's Asia row is gross +0.1586R, spread +0.1587R, net -0.0002R. That gross figure is not a drift; it is the wide quote the trade entered on, and that spread is sixteen to seventy-five times the majors' Asian spread of 0.0021 to 0.0097R. (The -0.0111R that belongs to EURCHF is its close-block net, a different row, and it should not be read into this one.) A session trade has to earn its spread, and a two-hour drift on a 0.002R spread can, while a seven-hour drift on a 0.16R spread cannot.

Second, the sum of the five block means is below each instrument's own gross drift by almost exactly the five round trips, in every instrument. That is the check that the negatives are cost and not a data artefact: EURUSD's five blocks sum to -0.007R against 0.008R of spread between them, so its gross sum is +0.001R, within rounding of zero. There is no downward bias in the series.

Third, only the close is left standing. The long side of the close is negative in all eight instruments, seven of them past the Bonferroni bar, t from -19.03 to -2.98; the sign is the same in the fixed-UTC variant of the same block (t -25.0 to -1.6 in the seven that go negative). After 2024 the effect is smaller everywhere and has disappeared in AUDCAD and NZDCAD, which is what a decayed microstructure effect looks like, and it is the reason the funding answer below is not better.

## The close book, on the corrected charge

Short each of the four dollar majors at the open of the 15:00 bar, buy back at the close of the 16:45 bar, stop at one ATR20 above the entry. 6,925 trades.

| instrument | trades | gross R | spread R | net R | t (NW5) | hit % |
| --- | --- | --- | --- | --- | --- | --- |
| EURUSD | 1,599 | +0.0118 | 0.0038 | +0.0079 | +2.67 | 54.3 |
| GBPUSD | 1,593 | +0.0138 | 0.0051 | +0.0087 | +3.06 | 54.5 |
| AUDUSD | 2,134 | +0.0224 | 0.0132 | +0.0092 | +3.65 | 55.2 |
| USDJPY | 1,599 | +0.0094 | 0.0063 | +0.0031 | +1.06 | 51.6 |
| book | 6,925 | +0.0150 | 0.0076 | +0.0074 | +4.29 | 53.9 |

Where the edge lives: the 16:45 bar. The exit bar's own open-to-close is -0.0123R (EURUSD), -0.0163R (GBPUSD), -0.0236R (USDJPY), -0.0218R (AUDUSD), each with a standard error near 0.001R. For a short that is +0.012R to +0.024R against a book gross of +0.0150R: the last fifteen minutes into the roll carry essentially the whole of it, and the first seven bars of the block together contribute between -0.015R and +0.000R depending on the instrument. This is not a two-hour effect. It is a fifteen-minute effect that the two-hour block exists to isolate, and it means the result rests on the exit-spread charge more than on anything else: the roll is where the spread is widest, 1.9 times the entry spread on average and up to 21 times, and that is the price the book pays for the move it captures. A reader who assumes the edge is spread across the two hours will misjudge both its capacity and its fragility.

Two of the four clear the Bonferroni bar individually, GBPUSD at 3.06 and AUDUSD at 3.65; EURUSD at 2.67 and USDJPY at 1.06 do not. The pooled book clears it at 4.29. Every t here is Newey-West with five lags, and the book's is computed on the daily portfolio series, 2,137 days at about 3.2 trades a day, because the four instruments' trades on a single day are correlated: on the 6,925 individual trades the same estimator reads 5.27, which treats those correlated trades as independent observations and overstates the book's significance by about a quarter. The decay is the honest part: +0.0098R a trade before 2024 (n 4,591, t 6.19, hit 54.2%) against +0.0027R after (n 2,334, t 0.97, hit 53.3%). That is a quarter of the old edge, not a third, and the post-2024 half is statistically indistinguishable from zero. AUDUSD, the instrument with the largest gross drift, is -0.0004R after 2024: the one instrument that carried the book has stopped carrying it.

## The tail screen

Portfolio of the same block traded short on every instrument in the book, daily portfolio R, from each set's first common day. "Close-marked" values each trade at its block exit. "Intraday-marked" walks every fifteen-minute bar from entry to exit and values each leg at that bar's worst bid for the position plus that bar's own quoted spread, floors a stopped leg at its realised stop R, and takes the day's worst concurrent sum, which is not the sum of individual worst points. Ceiling is 3% divided by the worst day.

| book | portfolio days | trades | mean/day R | worst day, close-marked | worst day, intraday-marked | ceiling close %/R | ceiling intraday %/R |
|---|---|---|---|---|---|---|---|
| all8 | 2434 | 15692 | -0.108 | -3.60 | -4.01 | 0.83 | 0.75 |
| fx7 | 2434 | 14215 | -0.050 | -3.23 | -3.62 | 0.93 | 0.83 |
| maj4 | 2137 | 6925 | +0.024 | -2.17 | -2.68 | 1.39 | 1.12 |

The worst days are not outliers, they are the shape. On 2026-01-27, the worst day in the four-major book, EURUSD and GBPUSD both stopped out and AUDUSD was 0.78R down while USDJPY was up 0.10R, a correlated stop-out across the dollar complex in one afternoon, not one position running. That is a different tail from book B's, which was a single day on which one position ran to ten times its stop. Adding gold or the crosses does not improve the tail: it makes the worst day half again as deep and the ceiling half as large, because their spread is charged every day whether the day is quiet or not.

## Funding, two-step, 3% daily, static 10% on marked equity

One path per start date, at a one-day step, breach marked on the floating path and the static floor on marked equity, phase by phase. 60 days means 60 trading days of the book.

| book | size %/R | funded ever % | funded inside 60d % | breached % | median days |
|---|---|---|---|---|---|
| all8 | 0.5 | 0.0 | 0.0 | 87.4 | - |
| all8 | 1.0 | 0.0 | 0.0 | 96.3 | - |
| all8 | 1.5 | 0.0 | 0.0 | 97.4 | - |
| all8 | 2.0 | 0.0 | 0.0 | 97.8 | - |
| fx7 | 0.5 | 0.0 | 0.0 | 53.0 | - |
| fx7 | 1.0 | 0.0 | 0.0 | 91.2 | - |
| fx7 | 1.5 | 0.0 | 0.0 | 97.4 | - |
| fx7 | 2.0 | 0.7 | 0.7 | 97.1 | 40 |
| maj4 | 0.5 | 29.9 | 0.0 | 0.0 | 629 |
| maj4 | 1.0 | 62.3 | 0.0 | 0.0 | 479 |
| maj4 | 1.5 | 54.7 | 0.0 | 42.6 | 302 |
| maj4 | 2.0 | 48.6 | 1.4 | 50.0 | 199 |

Nothing funds inside 60 trading days at any size. At 1% per R the four-major close book is funded on 62% of start dates with no breach at all and a median of 479 days. The ceiling is a cliff rather than a slope: the breach rate goes from 0% at 1% to 43% at 1.5% because one 2.68R day crosses the 3% line there, and that day sits ahead of a third of all start dates. The book's edge is 0.0074R a trade over 6,925 trades at about 1,040 trades a year, and at 1R of risk per trade a year of trading is 7.7R before the account is asked to survive its worst afternoon.

## The boundary check: does fifteen minutes hide the session edge

Gold, same rule, same five blocks, same 2025 window, one-minute against fifteen-minute. The one-minute file has no spread column, so both runs are charged the fifteen-minute median and the convention is identical on both sides, which makes resolution the only difference.

| block | n_m1 | M1 mean R | M1 t | n_m15 | M15 mean R | M15 t | M1 - M15 | gross_m1 | gross_m15 |
|---|---|---|---|---|---|---|---|---|---|
| ASIA | 474 | +0.0133 | +0.69 | 258 | -0.0105 | -0.48 | +0.0237 | +0.040318 | +0.043887 |
| LDN_OPEN | 476 | -0.0258 | -2.53 | 257 | -0.0254 | -1.74 | -0.0004 | +0.001301 | +0.020250 |
| OVERLAP | 476 | -0.0357 | -3.04 | 257 | -0.0320 | -1.40 | -0.0037 | -0.008669 | +0.011484 |
| NY_AFT | 476 | -0.0446 | -2.18 | 257 | -0.0373 | -2.44 | -0.0074 | -0.017570 | +0.007388 |
| CLOSE | 473 | -0.0403 | -4.73 | 248 | -0.0384 | -3.84 | -0.0018 | -0.013160 | +0.013321 |

Four of five blocks agree in sign and all five agree in size to within 0.03R. The close, which is the block that matters, agrees to 0.002R, with t -4.73 on the one-minute data against -3.84 on the fifteen-minute. Resolution is not driving the result. The one disagreement, Asia, is a sign flip between two statistically empty cells.

## Fixed-UTC robustness

The same five blocks as plain UTC windows, reported and not selected on. t-statistics:

| instrument | Asia 00-07 | 07-10 | 12-15 | 16-20 | 20-22 |
|---|---|---|---|---|---|
| AUDCAD | -2.14 | -4.13 | -4.39 | -4.66 | -3.93 |
| AUDUSD | -0.84 | -2.69 | -1.06 | -2.17 | -3.29 |
| EURCHF | -0.03 | -4.98 | -2.3 | -3.47 | -3.61 |
| EURUSD | -1.52 | 0.74 | 1.41 | 0.96 | -1.57 |
| GBPUSD | -1.9 | 0.39 | 0.07 | 0.18 | -1.96 |
| NZDCAD | -2.08 | -5.56 | -5.57 | -5.75 | -4.13 |
| USDJPY | 0.48 | -0.11 | 0.09 | 1.92 | 0.49 |
| XAUUSD | -9.11 | -11.21 | -6.88 | -9.68 | -24.96 |

The close is negative in seven of the eight instruments under both definitions. The exception is USDJPY, at +0.49 in the 20:00-22:00 UTC window, and it is the instrument whose own market sits inside that window: 20:00-22:00 UTC is 05:00-07:00 in Tokyo, ahead of the local open. It is also the one major whose close-block edge is positive but indistinguishable from zero on this sample, at +0.0031R (t 1.06) on the DST-aware definition and +0.0067R (t 0.49) on the fixed window. The two clocks agree with each other there; what they do not do is establish anything. The London-open and overlap positives in EURUSD and GBPUSD appear in both definitions. Nothing changes sign in a way that matters.

## What is post hoc, stated plainly

The five blocks and the rule were fixed before running, and the cell count and the Bonferroni bar were fixed with them. The charge convention was fixed after the first run, when the exit spread turned out to be 1.9 times the entry spread, and it was fixed before the close book's numbers were computed on it, so it is a correction and not a choice of convention that flatters the result: it makes the close book worse, from 0.0087R to 0.0074R. What is post hoc is this: the direction. The test is two-sided, so the sign of a significant mean is part of the estimate rather than a choice among forty cells, but the sentence "short the close" is written after seeing the sign and should be read that way. The instrument set is post hoc too: the four-major book is a cost argument, not a result argument, since gold's close spread is seven to forty times the majors' relative to its range and the crosses' Asian spread is sixteen to seventy-five times, but it was chosen after seeing the table. And the holdout is not an exclusion: the 2024-onward column is reported beside every cell, was fixed in advance, and is the reason the close should be treated as decayed rather than as a live edge.

## Limits

Fifteen-minute resolution means the stop-versus-target ordering inside a bar is ambiguous; the rule takes the stop first, which is conservative, and the stop binds on 0.0-3.8% of trades so the effect is small. The intraday mark uses each bar's worst bid plus that bar's quoted spread, which is the right mark for a position that could have been closed at that moment, and it is not the same as the broker's floating equity if the broker marks at mid. Spread is charged but commission, slippage beyond the spread and swap are not. The four-major window is six years and the cross window is nine, which is enough for a 3-sigma statement and not enough for a decay claim. Gold's six years contain one bull market. The funding engine uses one path per start date at a one-day step and does not model the broker's own slippage on a stop.

## Appendix: the stale first print, and why it does not touch this book

A parallel study of gold found a stale print in this same panel: the first bar of a trading session opens at its own low 20.9% of the time against 2.8% at its own high, with a mean open-to-close of +0.312R against +0.005R for every other bar, and it fakes an apparent long in gold that disappears when the entry moves one bar later. The same diagnostic on this book's instruments, R being the prior day's ATR20:

| instrument | first bar of the trading day, 17:00 NY: at low / at high / mean open-to-close | every other bar | entry bar, 15:00 | exit bar, 16:45 |
|---|---|---|---|---|
| EURUSD | 15.2% / 12.8% / +0.008R | 4.5% / 4.7% / 0.000R | 5.1% / 6.6% / +0.0005R | -0.0123R |
| GBPUSD | 13.1% / 15.9% / +0.004R | 3.9% / 4.2% / 0.000R | 4.1% / 6.3% / +0.0001R | -0.0163R |
| USDJPY | 12.7% / 19.3% / -0.001R | 4.2% / 4.1% / 0.000R | 5.3% / 7.1% / +0.0008R | -0.0236R |
| AUDUSD | 12.5% / 15.0% / +0.006R | 4.6% / 5.0% / 0.000R | 5.1% / 7.6% / -0.0011R | -0.0218R |
| XAUUSD | 20.2% / 2.6% / +0.023R | 2.8% / 2.9% / 0.000R | 2.2% / 4.0% / +0.0004R | -0.0040R |

The artefact is present in FX, but it is a different animal. FX first bars sit at an extreme about three times the unconditional rate at both ends and carry no directional drift, where gold sits at one end with an eight-to-one asymmetry and a drift. A stale print that lands at the low and never at the high can fake a long; one that lands at either end equally cannot.

The book never trades a first bar. Its entry is the 15:00 New York bar, twenty-two hours into a trading day that runs 17:00 to 17:00 and two hours before the roll; the first bar of the trading day is 17:00 and the book does not touch it. The entry bar's own open sits at its low 5.1% and at its high 6.6% against a 4.5/4.7 baseline, and its mean open-to-close is +0.0005R, inside one standard error of zero. The exit is the close of the last bar before the roll, which is the other end of the session, not the start of one.

Robustness, reported beside the rule and not as a change to it. Enter at the open of the 15:15 bar instead of 15:00, exit and stop unchanged:

| | published rule | one bar later |
|---|---|---|
| book net R | +0.0074 | +0.0075 |
| t (NW5, daily portfolio series) | 4.29 | 4.64 |
| hit rate | 53.9% | 54.5% |
| trades | 6,925 | 6,925 |

Per-instrument deltas: EURUSD +0.0005R, GBPUSD +0.0002R, USDJPY +0.0009R, AUDUSD -0.0008R. The pooled t rises rather than falls (4.29 to 4.64 on the daily-series estimator, 5.27 to 5.72 on the trade-level one), because the entry bar's noise is common across the four instruments and dropping it removes correlated noise rather than signal. The entry print contributes nothing to this book in either direction.

