# REGISTER — wave six: S&P 500 primary, Nasdaq 100 replication

Frozen 2026-12-11 07:37, before the first return on either panel was computed.
Author: task agent (index discovery programme). Parent: Main. Approval: 07:36:11.

## 1. Universe and why it is two venues

S&P 500, primary, from the validated fresh tape. Nasdaq 100, replication only.
Gold and Yahoo EURUSD are excluded on validation, recorded in VALIDATION_fresh_tapes_11dec.md:
gold fails its own internal OHLC check on 6.5% of rows and has no trusted series to validate against;
Yahoo EURUSD has a daily-return correlation of 0.395 against FRED and a 1,503bp worst day. Padding the
universe with either would be worse than a smaller universe.

## 2. Panels

SPX: ^GSPC price index joined to ^SP500TR total return, 1988-01-04 to 2026-12-10, 9,809 sessions.
Search 1988-01-04 to 2013-12-09 (6,539). Holdout 2013-12-10 to 2026-12-10 (3,270). Virgin: no part of
this programme has read S&P 500 daily history.
NDX: ^NDX, 1986-01-02 to 2026-12-09, 10,194 sessions after the exclusion rule in section 4.
Search to 2013-06-06 (6,796). Holdout 2013-06-07 to 2026-12-09 (3,398). Spent: read many times.

## 3. Dividends, SPX

Daily implied yield = daily total return minus daily price return, from the same vendor and timestamp
convention, so the subtraction is clean by construction. Winsorised at plus or minus 20bp per day, which
touches 11 of 9,808 days (0.11%). Charged per night on the long side and credited on the short.
Validation, all four tests passed: non-negative on 92.65% of days; annualised mean 2.08%; per-year
implied yield between 1.10% and 3.65% with no year outside 0.8-6.0% and the 2000 trough at 1.14 and the
1990 peak at 3.65 matching the published history; median absolute daily change 0.60bp, p99 5.72bp.
Pre-1988 price history is excluded rather than run with zero dividends: eighteen high-yield years with a
systematic hole is the worst place to put one, and a separate price-only panel is not run.

## 4. NDX exclusion rule

Alignment tested before the rule was adopted: the source shifted one session either way gives a mean
absolute return difference of 161bp against FRED and 5,558 days above 100bp, against 3.71bp and 119 days
at zero shift. The misalignment hypothesis is refuted, so the disagreements are bad prints. Rule: drop
any session whose daily return differs from FRED by more than 100bp. 119 sessions dropped, 1.15%.
Surviving 10,193 sessions have a mean absolute difference of 2.13bp. NDX carries no dividend: Yahoo has
no Nasdaq-100 total-return series (^XNDX returns one row, ^NDXT is the technology sector index), so the
tape is price-only and a long-only NDX cell is understated by roughly 7-10bp over a 21-session hold.
That defect is named on a spent tape, not on the fresh one.

## 5. Families, pruned by mechanism

F1 trend: long above SMA(n), short below. n = 50, 200.
F2 reversion: long at z <= -1.5, short at z >= +1.5, z over n. n = 10, 21.
F3 range compression, conditional form, true daily range: true range on day t = high - low; compression
ratio = n-session mean true range / 252-session mean true range; long when the ratio < 0.5 and close is
above its n-session mean, short when the ratio < 0.5 and close is below its n-session mean, flat
otherwise. n = 21, 63. Threshold fixed at 0.5 and not searched.
F4b breakout: long above the prior n-session high times (1+0.5%), short below the prior low times
(1-0.5%). n = 21, 63.
Dropped: F5 seasonality (a date search, not a mechanism), F6 cross-sectional (two correlated instruments
are not a cross-section).
Mechanism line for F3: a market absorbing information without moving is coiling; realised range that
contracts relative to its own year precedes expansion, and expansion more often continues the side the
price already sits on than reverses it. It is conditional trend, not breakout, because the trigger is
contraction plus position rather than a new extreme.

## 6. Grid

8 definitions x holds 5, 21, 63 x sides long, short, both = 72 per venue, 144 cells total.

## 7. Cost

Three spreads per venue in index points per fill: 0.5, 1.0, 2.0, middle used for the grid, charged on the
price of the day on both fills, no commission. NDX's middle is his broker's actual 1.00 index point from
the meta file. SPX's is an assumption stated as such: his US500 meta has not been supplied, and at the
index levels in this panel one point is 1.4bp at 7,000 and 5bp at 2,000, so the three levels span roughly
0.7bp to 10bp per fill.

## 8. Bar

7,950 + 90 + 54 = 8,094 trials before this wave; 144 added; 8,238 total. z at 5% family-wise two-sided
= 4.53. That is the bar.

## 9. Qualification

Net excess Welch t >= 4.53 in sample; own holdout same sign, >= 4.53, at least half the excess carried;
and SPX/NDX sign agreement, which is weak confirmation and is labelled as such. For any qualifier, the
long-side share of trades is printed, because contraction plus position in an index that rose many-fold
is a long-bias generator and that must be visible in the row rather than inferred from it.

## 10. Independence caveat, recorded before the numbers

SPX and NDX are two views of nearly the same market, daily correlation well above 0.9 over this window.
NDX agreeing with SPX is not independent replication in the way five currency pairs were. A pass on both
is one fact seen twice, not two facts. The genuinely independent confirmation has to come from a tape
neither touches, and there is none tonight.

## 11. Statistics

net = side x price return + side x daily implied yield x calendar nights - cost, in bp per trade.
Non-overlapping windows of h sessions, entry at the close of the decision session, exit h sessions later,
decision using data through the decision close only. Control: unconditional, same hold, same side, every
window in the same segment, paying the same dividend and the same cost. excess = cell net - control net,
Welch t. Plain net t printed beside it and never decides.

## 12. Walls

wall.py with --carry-tape carrying the SPX implied yield (NDX carries zero), both sides, three spreads,
horizons 1,5,21,63,252, printed with window counts and the weak-claim flag for fewer than 200 windows.

## 13. Process rules in force, both broken once tonight and neither announced itself

The register artefact goes on disk and is hashed before the first number is computed.
The in-sample table is closed, hashed and printed before the holdout opens.
Every number in this file and in the report is read from a file or a command output, not from expectation.

## 14. Holdout-read counts for the carry wave, supplied for its register

Modern FX panel holdout: 3 reads. A_carry_holdout.csv (the restatement), B_carry_holdout.csv (the carry
block), and the walls-with-carry measurement, which was run on the full panel rather than the search
window and therefore included the holdout period.
Old FX panel holdout: 2 reads. O_B_carry_holdout.csv and the old-panel walls measurement on the full
tape. The old panel has no Block A.
Counting basis: a read is any evaluation whose output I looked at, including a wall measurement over the
full tape. The wave-three reads of the four majors are not counted here because they belong to wave
three's register.

## 15. Forbidden

No re-fitting, no window choice, no cell selection after the fact, no second look at either holdout,
nothing deployed, no orders, no money.
