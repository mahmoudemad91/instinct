"""The six families on daily bars, same declared grid and the same parameter wiring.

Only the A implementation of each family is run: the question here is the statistics of the grid, not the A/B
reproduction, which was certified at 4h and 30min already. Bars are aggregated from the 4-hour panels to one close per
calendar day; the 30-minute family F7 is aggregated from the same daily panels.

Window choice, recorded because it changes what the experiment is: every window in the grid stays expressed in BARS of
the new frequency (ATR 14 daily bars, swing windows i-2:i+3 daily bars), it is NOT stretched to preserve the calendar
span. That is the standard reading of "same specification at a different frequency" and it is the one recorded here.
The alternative, keeping 14 four-hour bars as 3.5 daily bars, would be a different experiment and is not run.
"""
import sys, os, csv, math
sys.path.insert(0,'/workspace'); sys.path.insert(0,'/workspace/rebuild/stage3/impl')
import numpy as np, pandas as pd
FAM={'F1':dict(a='f1_a_v2',col='entry'),'F2':dict(a='f2_a_v2',col='mode'),'F3':dict(a='f3_a_v2',col='mode'),
     'F4':dict(a='f4_a_v2',col='mode'),'F5':dict(a='f5_a_v2',col='mode'),'F7':dict(a='f7_a_v2',col='mode')}
def cell(mod,pair,theta,a_arg,b_arg,arm,mode,cbuf):
    book=[]
    kw=dict(arm=arm,tf='1d',cbuf=cbuf,book=book)
    if mod.__name__=='f1_a_v2': mod.run(pair,theta,a_arg,b_arg,strict=(mode=='S'),**kw)
    else: mod.run(pair,theta,a_arg,b_arg,mode=mode,**kw)
    return book
def main():
    fam=sys.argv[1]; nlim=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
    d=FAM[fam]; mod=__import__(d['a'])
    g=pd.read_csv('/workspace/results/%s_grid.csv'%fam.lower())
    rows=[]; done=0
    for _,r in g.iterrows():
        if done>=nlim: break
        pair=r['pair']; arm=r['arm']; theta=float(r['theta']); p1=float(r['p1'])
        b_arg=float(r['p2'] if 'p2' in g.columns else r['b'])
        mode=r[d['col']]
        a_arg=1.0 if arm=='X2' else p1
        cbuf=p1 if arm=='X2' else 0.25
        book=cell(mod,pair,theta,a_arg,b_arg,arm,mode,cbuf)
        if not book: continue
        gr=np.array([t['gross_r'] for t in book]); co=np.array([t['cost_r'] for t in book]); ne=np.array([t['net_r'] for t in book])
        ts=[t['entry_ts'] for t in book]
        span=max(1e-9,(np.datetime64(str(ts[-1])[:10])-np.datetime64(str(ts[0])[:10])).astype('timedelta64[D]').astype(float)/365.25)
        rows.append(dict(pair=pair,mode=mode,arm=arm,theta=theta,p1=p1,b=b_arg,n=len(book),
                         gross=float(gr.mean()),cost=float(co.mean()),net=float(ne.mean()),
                         t=float(ne.mean()/(ne.std(ddof=1)/math.sqrt(len(ne)))) if len(ne)>2 and ne.std(ddof=1)>0 else 0.0,
                         tpy=len(book)/span))
        done+=1
    out='/workspace/rebuild/stage3/out/%s_DAILY.csv'%fam
    pd.DataFrame(rows).to_csv(out,index=False)
    R=pd.DataFrame(rows)
    print('%s daily: cells %d | mean gross %+.4f | mean cost %+.4f | mean net %+.4f | frac gross>0 %.3f | trades/yr %.0f | |t|>=2 %d, >=2.5 %d, >=3 %d'%(
        fam,len(R),R.gross.mean(),R.cost.mean(),R.net.mean(),(R.gross>0).mean(),R.tpy.mean(),
        (R.t.abs()>=2).sum(),(R.t.abs()>=2.5).sum(),(R.t.abs()>=3).sum()))
if __name__=='__main__': main()
