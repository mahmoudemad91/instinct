"""No deadline, the full grid: eventual pass, breach, and the time distribution.

The firm's terms carry no time limit on either phase, so this run has none. Mechanics are the frozen ones: 8 per cent
then 5 per cent of the phase-2 starting balance, static floor at 10 per cent below the initial balance, three trading
days per phase, 1 per cent risk per trade. A path runs until it resolves or until five years (1250 trading days) pass.

Series: per-component annual net Sharpe s and annual volatility v. The series is scaled so that its annual volatility
is v; risk is a fixed 1 per cent of balance per trade, so the account's annual volatility is 1 per cent times v.

Every cell averages 8 independent draws of the series, because the eventual answer depends on the realised drift of a
finite sample, which at a true Sharpe of 0.6 over six years has a standard error near 0.4.

Reported: pass within five years, breach at any point, unresolved at five years, median and 90th percentile calendar
days to pass, and the fraction of paths still unresolved at one, two and five years.
"""
import sys, os, json, math
sys.path.insert(0,'/workspace'); import sim_any
import numpy as np
OUT='/workspace/rebuild/stage3/out'
def build(s,n,rho,shape,vol,n_per_year=250,years=6,seed=3):
    rng=np.random.default_rng(seed)
    L=n_per_year*years
    z=rng.normal(0,1,L) if shape=='normal' else rng.standard_t(3,L)/math.sqrt(3.0)
    comps=[]
    for i in range(n):
        e=rng.normal(0,1,L) if shape=='normal' else rng.standard_t(3,L)/math.sqrt(3.0)
        x=math.sqrt(rho)*z+math.sqrt(1-rho)*e
        x=(x-x.mean())/x.std(ddof=0)
        comps.append(x)
    comb=np.mean(np.vstack(comps),axis=0)
    # k scales the standardised per-trade series so that the ACCOUNT's annual volatility at 1 per cent risk per trade
    # equals vol: account annual vol = risk * k * sqrt(250). k=1 gives 15.8 per cent, the original construction.
    k=vol/(0.01*math.sqrt(n_per_year))
    series=(s/math.sqrt(n_per_year))+k*comb
    import datetime as dt
    d0=dt.date(2020,1,1)
    p=os.path.join(OUT,'ND_%s_%.2f_%d_%.1f_%.2f.json'%(shape,s,n,rho,vol))
    json.dump([[(d0+dt.timedelta(days=i)).isoformat(), float(x)] for i,x in enumerate(series)],open(p,'w'))
    return p
def study(path,risk,paths,seed,maxn=1830):
    DATES,RS,CUM=sim_any.load(path); N=len(RS); SPAN=CUM[-1]
    rng=np.random.default_rng(seed); starts=rng.integers(0,N,paths)
    res=[]
    for s0 in starts:
        bal=5000.0; floor=4500.0; phase=1; p1t=5400.0; p2t=None; day0=None; days=set(); done=None
        for step in range(maxn):
            j=(int(s0)+step)%N; off=CUM[j]+((int(s0)+step)//N)*SPAN
            if day0 is None: day0=off
            days.add(off); bal*=(1.0+risk*RS[j])
            if bal<=floor: done=('b',off); break
            if phase==1 and bal>=p1t and len(days)>=3: phase=2; p2t=bal*1.05; days={off}
            elif phase==2 and bal>=p2t and len(days)>=3: done=('p',off); break
        res.append((done[0],done[1]-day0) if done else ('u',maxn))
    return res
def cell(s,n,rho,shape,vol,draws=8,paths=400):
    ps=[];bs=[];us=[];meds=[];q90=[];u1=[];u2=[]
    for k in range(draws):
        p=build(s,n,rho,shape,vol,seed=100+k)
        r=study(p,0.01,paths,seed=300+k)
        pas=[d for t,d in r if t=='p']; br=[d for t,d in r if t=='b']
        ps.append(len(pas)/paths); bs.append(len(br)/paths); us.append(1-(len(pas)+len(br))/paths)
        alld=[d for t,d in r]
        u1.append(sum(1 for d in alld if d>365)/paths); u2.append(sum(1 for d in alld if d>730)/paths)
        if pas:
            pas.sort(); meds.append(pas[len(pas)//2]); q90.append(pas[min(len(pas)-1,int(0.9*len(pas)))])
    return dict(pass_mean=float(np.mean(ps)),pass_sd=float(np.std(ps)),breach_mean=float(np.mean(bs)),
                unres_mean=float(np.mean(us)),unres_1y=float(np.mean(u1)),unres_2y=float(np.mean(u2)),med=float(np.median(meds)) if meds else None,
                q90=float(np.median(q90)) if q90 else None,
                pass_min=float(min(ps)),pass_max=float(max(ps)))
def main():
    part=int(sys.argv[1]); vol=float(sys.argv[2]) if len(sys.argv)>2 else 0.158
    S=[0.4,0.6,0.8,1.0,1.2,1.4,1.6,1.8,2.0,2.2,2.4,2.5]
    cells=[(s,n,r) for r in [0.0,0.2,0.4] for n in [1,2,3,4] for s in S]
    mine=cells[part*18:(part+1)*18]
    out={}
    for s,n,r in mine:
        c=cell(s,n,r,'normal',vol)
        out['%.2f|%d|%.1f'%(s,n,r)]=c
        print('s %.1f n %d rho %.1f | pass5y %.1f%% (sd %.1f) breach %.1f%% unres %.1f%% | median %s d q90 %s'%(
            s,n,r,100*c['pass_mean'],100*c['pass_sd'],100*c['breach_mean'],100*c['unres_mean'],c['med'],c['q90']),flush=True)
    json.dump(out,open(OUT+'/ND3_v%.2f_part%d.json'%(vol,part),'w'),indent=1)
if __name__=="__main__": main()
