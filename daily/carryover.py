"""The two pre-specified F1 carry-overs, run at daily and weekly. Carried over, not selected."""
import sys, math, json
import numpy as np, pandas as pd
sys.path.insert(0,'/workspace/rebuild/stage3/impl')
import f1_a_v2 as mod
CELLS=[('top',   dict(pair='NSXUSD',mode='L',arm='X1',theta=1.5,a=1.5,b=1.0,cbuf=0.25)),
       ('second',dict(pair='NSXUSD',mode='L',arm='X2',theta=1.5,a=1.0,b=1.0,cbuf=0.5))]
def boot(a,block=20,reps=2000,seed=3):
    n=len(a); rng=np.random.default_rng(seed); nb=math.ceil(n/block); out=np.empty(reps)
    for r in range(reps):
        st=rng.integers(0,n,size=nb); idx=np.concatenate([(s+np.arange(block))%n for s in st])[:n]
        out[r]=a[idx].mean()
    return float(np.percentile(out,2.5)),float(np.percentile(out,97.5))
def go(tf):
    for name,c in CELLS:
        book=[]
        mod.run(c['pair'],c['theta'],c['a'],c['b'],strict=(c['mode']=='S'),arm=c['arm'],tf=tf,cbuf=c['cbuf'],book=book)
        if not book: print('%s %s: no trades'%(name,tf)); continue
        g=np.array([t['gross_r'] for t in book]); co=np.array([t['cost_r'] for t in book]); ne=np.array([t['net_r'] for t in book])
        ts=[str(t['entry_ts'])[:10] for t in book]
        span=(np.datetime64(ts[-1])-np.datetime64(ts[0])).astype('timedelta64[D]').astype(float)/365.25
        lo,hi=boot(ne)
        tpy=len(ne)/span
        print('%s %-6s trades %4d  %.1f/yr  gross %+.4f  cost %+.4f  net %+.4f [%+.4f,%+.4f]  sd %.3f  net Sharpe %+.2f'%(
            name,tf,len(ne),tpy,g.mean(),co.mean(),ne.mean(),lo,hi,ne.std(ddof=1),ne.mean()/ne.std(ddof=1)*math.sqrt(tpy)),flush=True)
go('1d'); go('1w') if False else None
