"""Risk frontier: pass probability against breach probability as risk per trade rises.

Exploratory. The programme's position stays at the owner's 1 per cent cap; this maps what the mechanics would allow
and reports the risk at which breach reaches the 10 per cent firm limit, so the trade-off can be put to him rather
than decided here.

Per (shape, Sharpe, components) the combined per-trade R series is built once and the risk is swept over it, so each
row is the same strategy at a different size rather than a different strategy.
"""
import sys, os, json, math, datetime as dt
sys.path.insert(0,'/workspace'); import sim_any
import numpy as np
OUT='/workspace/rebuild/stage3/out'
RISKS=[0.005,0.01,0.02,0.03,0.05,0.075,0.10,0.15]
SHARPES=[0.5,1.0,1.5,2.0,3.0,4.0]
COMPS=[1,2,4]

def series(sharpe, comps, shape, n=250, years=6, seed=41):
    musd=sharpe/math.sqrt(n); arrs=[]
    rng=np.random.default_rng(seed)
    for k in range(comps):
        if shape=='normal': x=rng.normal(musd,1.0,n*years)
        else: x=musd+rng.standard_t(3,n*years)/math.sqrt(3.0)
        x=(x-x.mean())/x.std(ddof=0)*1.0+musd
        arrs.append(x)
    comb=np.mean(np.vstack(arrs),axis=0)
    d0=dt.date(2020,1,1)
    p=os.path.join(OUT,'FR_%s_%.1f_%d.json'%(shape,sharpe,comps))
    json.dump([[(d0+dt.timedelta(days=i)).isoformat(), float(v)] for i,v in enumerate(comb)],open(p,'w'))
    return p

def main():
    part=int(sys.argv[1]) if len(sys.argv)>1 else 0
    combos=[(sh,cp,shp) for shp in ('normal','t3') for sh in SHARPES for cp in COMPS]
    chunk=combos[part*4:(part+1)*4]
    res={}
    for sh,cp,shape in chunk:
        p=series(sh,cp,shape)
        row=[]
        for r in RISKS:
            s=sim_any.study(p,r,'A',paths=600,seed=5)
            row.append(dict(risk=r,p60=s['p60'],b60=s['b60'],pall=s['p']))
        ok=[x for x in row if x['b60']<=0.10]
        best=max(ok,key=lambda x:x['p60']) if ok else None
        res['%s|%.1f|%d'%(shape,sh,cp)]=dict(row=row,best=best)
        print('%-6s sharpe %.1f comps %d | '%(shape,sh,cp)+' '.join('r%.3f p%.0f%% b%.0f%%'%(x['risk'],100*x['p60'],100*x['b60']) for x in row)
              +(' | best at breach<=10%%: r=%.3f pass %.1f%%'%(best['risk'],100*best['p60']) if best else ' | none within breach limit'))
    fp=os.path.join(OUT,'FRONTIER_part%d.json'%part)
    json.dump(res,open(fp,'w'),indent=1)
    print('written',fp)

main()
