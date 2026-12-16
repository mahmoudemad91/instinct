"""The three premia combined as one portfolio, which is the calculation that matters if each is small on its own.

Each sleeve is the pre-specified variant already run, net of measured spreads: trend TSM 200-day with weights held
between state flips, Donchian 100-day the same way, and cross-sectional momentum 12-1 rebalanced monthly. Carry is not
in the combination because it cannot be computed from a price-only panel.

Combination rule fixed before the result: each sleeve scaled to equal realised volatility on the whole sample, then
summed with equal weight. That is the simplest rule that does not fit anything to the outcome. Reported: each sleeve's
net Sharpe, the pairwise correlation of their net returns, and the combined net Sharpe.
"""
import sys, json, math
import numpy as np, pandas as pd
sys.path.insert(0,'/workspace/rebuild/stage3')
from trend import load, sharpe
import trend, xsmom
data=load()
v1=trend.backtest(data,1,rebalance='signal')
v2=trend.backtest(data,2,rebalance='signal')
xs=xsmom.backtest(data)
S=pd.DataFrame({'trend_tsm':v1['net_series'],'trend_donchian':v2['net_series'],'xsmom':xs['net_series']}).dropna()
print('common sample:',S.index[0].date(),'to',S.index[-1].date(),len(S),'days')
for c in S:
    print('  %-16s net Sharpe %+.2f  ann %.2f%%  vol %.2f%%'%(c,sharpe(S[c]),100*S[c].mean()*252,100*S[c].std()*math.sqrt(252)))
print('correlation of net returns:')
print(S.corr().round(2).to_string())
Z=S/S.std()
comb=Z.mean(1)
print('COMBINED (equal risk, equal weight): NET SHARPE %+.2f over %d days, ann %.2f%%'%(sharpe(comb),len(comb),100*comb.mean()*252))
# also the naive sum without risk normalisation, to show the rule does not drive the answer
print('COMBINED unnormalised (equal notional): NET SHARPE %+.2f'%sharpe(S.mean(1)))
json.dump(dict(corr=S.corr().round(4).to_dict(),combined=sharpe(comb),combined_unnorm=sharpe(S.mean(1)),
               sleeves={c:sharpe(S[c]) for c in S}),open('/workspace/rebuild/stage3/out/COMBINED.json','w'),indent=1)
