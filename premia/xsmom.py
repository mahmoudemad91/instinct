"""Cross-sectional momentum, pre-specified, run once.

Specification, fixed before the result:
- Universe: every instrument in data/bars_v2 at 4h, one close per calendar day.
- Signal: 12-1 momentum, the cumulative close-to-close return from 252 trading days ago to 21 trading days ago.
- Cross-section: rank the instruments with a live signal at each month end; long the top third, short the bottom third,
  equal weight inside each leg, 50 per cent of gross on each side. Held until the next month end.
- Costs: measured spread per instrument on the turnover at each rebalance, flat 1.06bp where no measurement exists.
- Null: the same specification on circular-block-bootstrapped returns (block 20 days), 20 replicates, resampling the
  whole cross-section together so the cross-correlation survives.
Reported: gross Sharpe, NET SHARPE, trades per year, average positions.
"""
import sys, os, json, math
import numpy as np, pandas as pd
sys.path.insert(0,'/workspace/rebuild/stage3')
from trend import load, sharpe, MEASURED, FLAT
OUT='/workspace/rebuild/stage3/out'
def backtest(data, permute=False, rng=None, block=20, look=252, skip=21):
    names=sorted(data)
    idx=pd.DatetimeIndex(sorted(set().union(*[set(d.index) for d in data.values()])))
    C=pd.DataFrame({n:data[n]['c'].reindex(idx) for n in names})
    if permute:
        n=len(idx); nb=math.ceil(n/block); starts=rng.integers(0,n,size=nb)
        sel=np.concatenate([(s+np.arange(block))%n for s in starts])[:n]
        C=C.iloc[sel].set_index(idx)
    R=C.pct_change()
    mom=(C.shift(skip)/C.shift(look)-1.0)
    ser=C.index.to_series()
    is_reb=ser.groupby([C.index.year,C.index.month]).transform('max').eq(ser)
    reb=C.index[is_reb.values]
    Wr=pd.DataFrame(np.nan,index=C.index,columns=names)
    for d in reb:
        m=mom.loc[d].dropna()
        if len(m)<6: continue
        k=max(1,int(len(m)//3))
        top=m.nlargest(k).index; bot=m.nsmallest(k).index
        row=pd.Series(0.0,index=names); row[top]=0.5/k; row[bot]=-0.5/k
        Wr.loc[d]=row
    W=Wr.ffill().fillna(0.0)  # the full vector is replaced at each rebalance, so an exit is an actual trade
    gross=(W.shift(1)*R).sum(1)
    dw=W.diff().abs().fillna(W.abs())
    cost_bp=pd.Series({n:MEASURED.get(n,FLAT) for n in names})
    cost=(dw*cost_bp).sum(1)*1e-4
    net=gross-cost
    trades=float((dw>1e-9).sum().sum())/(len(idx)/252.0)
    pos=float(W.abs().gt(0).sum(1).mean())
    return dict(gross_sharpe=sharpe(gross),net_sharpe=sharpe(net),trades_per_year=trades,avg_positions=pos,
                ann_net=float(net.mean()*252),rebalances=len(reb),net_series=net)
def main():
    reps=int(sys.argv[1]) if len(sys.argv)>1 else 20
    data=load(); rng=np.random.default_rng(77)
    base=backtest(data)
    print('XSMOM 12-1, monthly rebalance: gross Sharpe %.2f, NET SHARPE %.2f, trades/year %.0f, avg positions %.1f, ann net %.2f%%, rebalances %d'%(
        base['gross_sharpe'],base['net_sharpe'],base['trades_per_year'],base['avg_positions'],100*base['ann_net'],base['rebalances']))
    null=np.array([backtest(data,permute=True,rng=rng)['net_sharpe'] for _ in range(reps)])
    print('   null (%d reps): mean %.2f, sd %.2f, 95th %.2f, P(null>=observed) %.3f'%(reps,null.mean(),null.std(),np.percentile(null,95),(null>=base['net_sharpe']).mean()))
    json.dump(dict(base=base,null_mean=float(null.mean()),null_sd=float(null.std()),null_p95=float(np.percentile(null,95)),
                   p_vs_null=float((null>=base['net_sharpe']).mean()),reps=reps),open(OUT+'/XSMOM.json','w'),indent=1)
if __name__=='__main__': main()
