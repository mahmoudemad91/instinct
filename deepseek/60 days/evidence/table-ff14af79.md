CELL TABLE (per trade, R = initial risk)
cell                             n   n/yr   win%       Rg       Rn    sd  t(Rn)      p
EURUSD base (no gate) FULL    1282   55.7  25.82  -0.0171  -0.0813 1.094  -2.66  0.008
EURUSD gate A (comp off) FULL   562   24.4  24.38  -0.0475  -0.1145 1.103  -2.46  0.014
EURUSD gate B (comp on) FULL   771   33.5  26.59  +0.0035  -0.0604 1.116  -1.50  0.133
EURUSD base (no gate) OOS      484   53.8  25.41  -0.0182  -0.1009 1.097  -2.02  0.044
EURUSD gate A (comp off) OOS    196   21.8  23.98  -0.0797  -0.1689 1.119  -2.11  0.036
EURUSD gate B (comp on) OOS    304   33.8  25.99  +0.0185  -0.0644 1.139  -0.98  0.325
GBPUSD base (no gate) FULL    1250   54.3  25.84  -0.0161  -0.0702 1.070  -2.32  0.020
GBPUSD gate A (comp off) FULL   490   21.3  22.86  -0.0875  -0.1444 1.044  -3.06  0.002
GBPUSD gate B (comp on) FULL   810   35.2  27.04  +0.0067  -0.0474 1.105  -1.22  0.222
GBPUSD base (no gate) OOS      517   57.4  26.31  -0.0117  -0.0750 1.071  -1.59  0.112
GBPUSD gate A (comp off) OOS    197   21.9  25.89  -0.0376  -0.1018 1.089  -1.31  0.191
GBPUSD gate B (comp on) OOS    342   38.0  26.02  -0.0061  -0.0724 1.112  -1.20  0.229

DIFFERENCES (gated minus ungated, same instrument and period)
comparison                             dNet      t      p   dGross     dn     d%
EURUSD gateA FULL                   -0.0333  -0.60  0.550  -0.0304   -720  -56.2
EURUSD gateB FULL                   +0.0208  +0.41  0.680  +0.0206   -511  -39.9
EURUSD gateA OOS                    -0.0680  -0.72  0.471  -0.0615   -288  -59.5
EURUSD gateB OOS                    +0.0366  +0.44  0.657  +0.0367   -180  -37.2
GBPUSD gateA FULL                   -0.0741  -1.32  0.186  -0.0713   -760  -60.8
GBPUSD gateB FULL                   +0.0228  +0.46  0.644  +0.0229   -440  -35.2
GBPUSD gateA OOS                    -0.0268  -0.30  0.768  -0.0259   -320  -61.9
GBPUSD gateB OOS                    +0.0026  +0.03  0.973  +0.0056   -175  -33.8

SECONDARY: post-hoc selection on the same base trades (kept vs excluded, disjoint)
comparison                           keptRn   exclRn     dNet      t      p kept n
EURUSD gateA FULL                   -0.1205  -0.0527  -0.0679  -1.10  0.272    540
EURUSD gateA OOS                    -0.1617  -0.0610  -0.1007  -0.99  0.322    192
EURUSD gateB FULL                   -0.0527  -0.1205  +0.0679  +1.10  0.272    742
EURUSD gateB OOS                    -0.0610  -0.1617  +0.1007  +0.99  0.322    292
GBPUSD gateA FULL                   -0.1474  -0.0236  -0.1238  -2.00  0.046    471
GBPUSD gateA OOS                    -0.0986  -0.0614  -0.0372  -0.38  0.707    189
GBPUSD gateB FULL                   -0.0236  -0.1474  +0.1238  +2.00  0.046    779
GBPUSD gateB OOS                    -0.0614  -0.0986  +0.0372  +0.38  0.707    328
