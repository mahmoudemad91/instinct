# Pre-registration round 23: MSCI/FTSE quarterly index review, effective at the close
Written 2026-12-06 before the test was run.

Mechanism: the quarterly index reviews (MSCI in Feb/May/Aug/Nov, FTSE in Mar/Jun/Sep/Dec) take effect
at the close of the last business day of the review month. Trackers must trade the change in the
closing auction, which produces temporary price pressure and a partial reversal, the same mechanism
tested in round 18 on quad-witching days.

Events: the last US trading day of February, May, August and November, about 47 dates 2015-2026.
Instruments: US500, US30, NAS100 and Russell 2000, equal weight, net of measured spread plus 1 bp.
Grid, fixed, six specs: last hour long and short, last three hours long and short, next session long
and short. Both signs because the direction of net index demand is not observable in advance.
Prediction: if the mechanism is real and not specific to futures expiry, the same shape as round 18
appears here, one of the six clears the max-Sharpe null, and the next session gives back part of it.
Falsifier: nothing clears the null. Given round 18 came in at the 77th percentile on a structurally
identical test, a failure here is the more likely outcome and would say the close-of-day pressure in
this data is noise.
