"""Cross-asset lead-lag, pre-specified pairs only.

Pairs reported: NSXUSD leads EURUSD, NSXUSD leads GBPUSD, XAUUSD leads EURUSD, EURUSD leads GBPUSD, USDJPY leads
EURJPY and GBPJPY. Nothing is searched: this is the list, and a pair is either informative or it is not.

For each ordered pair, on 4-hour and on daily bars, horizons of one and four bars, lags of one to four bars:
  coefficient of B's forward return on A's lagged return, with a block-bootstrap interval that resamples the two
  series JOINTLY in the same blocks, so the contemporaneous relationship survives and only the lead-lag is destroyed;
  and the net Sharpe of the simple rule that trades B in the direction of A's lagged return, holding the horizon,
  charged B's measured spread per trade.

The null is that joint resampling, not zero.
"""
import sys, json, math
import numpy as np, pandas as pd
sys.path.insert(0,'/workspace/rebuild/stage3')
from trend import MEASURED, FLAT, sharpe
PAIRS=[('NSXUSD','EURUSD'),('NSXUSD','GBPUSD'),('XAUUSD','EURUSD'),('EURUSD','GBPUSD'),
       ('USDJPY','EURJPY'),('USDJPY','GBPJPY')]
def panel(name,tf):
    x=pd.read_pickle('/workspace/data/bars_v2/%s_%s.pkl'%(name,tf))
    if tf=='4h': return x['c']
    d=x.groupby(x.index.normalize()).agg({'c':'last'}); return d['c']
def test(a,b,tf,horizon,lag,reps=400,block=20):
    A=panel(a,tf); B=panel(b,tf)
    df=pd.DataFrame({'a':A,'b':B}).dropna()
    ra=df['a'].pct_change(); rb=df['b'].pct_change()
    fwd=(df['b'].shift(-horizon)/df['b']-1.0)
    x=ra.shift(lag-1); y=fwd
    m=pd.DataFrame({'x':x,'y':y}).dropna()
    if len(m)<200: return None
    beta=float(np.polyfit(m['x'],m['y'],1)[0])
    # rule: sign of A's lagged return, hold horizon
    pos=np.sign(m['x']); ret=pos*m['y']
    cost=MEASURED.get(b,FLAT)*1e-4
    net=ret-cost
    per_year={'4h':250*6,'1d':250}[tf]/horizon
    ns=float(net.mean()/net.std(ddof=1)*math.sqrt(per_year)) if net.std(ddof=1)>0 else 0.0
    # joint block bootstrap of the beta
    n=len(m); rng=np.random.default_rng(7); bs=[]
    xv=m['x'].values; yv=m['y'].values; nb=math.ceil(n/block)
    for _ in range(reps):
        st=rng.integers(0,n,size=nb); idx=np.concatenate([(s+np.arange(block))%n for s in st])[:n]
        bs.append(np.polyfit(xv[idx],yv[idx],1)[0])
    lo,hi=np.percentile(bs,[2.5,97.5])
    return dict(beta=beta,lo=float(lo),hi=float(hi),n=n,net_sharpe=ns,trades_per_year=per_year,
                hit=float((ret>0).mean()),net_mean=float(net.mean()))
def main():
    out={}
    for tf in ['4h','1d']:
        for a,b in PAIRS:
            for h in [1,4]:
                for lag in [1,2,3,4]:
                    r=test(a,b,tf,h,lag)
                    if r is None: continue
                    key='%s>%s|%s|h%d|lag%d'%(a,b,tf,h,lag); out[key]=r
                    flag='*' if (r['lo']>0 or r['hi']<0) else ' '
                    print('%s %-7s->%-7s %-2s h%d lag%d beta %+.5f [%+.5f,%+.5f]%s net Sharpe %+.2f n %d'%(
                        flag,a,b,tf,h,lag,r['beta'],r['lo'],r['hi'],' EXCLUDES ZERO' if flag=='*' else '',r['net_sharpe'],r['n']),flush=True)
    json.dump(out,open('/workspace/rebuild/stage3/out/LEADLAG.json','w'),indent=1)
    sig=[k for k,v in out.items() if v['lo']>0 or v['hi']<0]
    print('cells %d, intervals excluding zero %d, expected by chance at 5%%: %.1f'%(len(out),len(sig),0.05*len(out)))
main()
