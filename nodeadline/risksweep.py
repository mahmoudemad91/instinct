"""No-deadline risk sweep, edge decay, and the daily-loss rule.

(a) RISK SWEEP: four components at rho 0.2 and 0.4, per-component Sharpe 0.6 and 0.8, risk per trade from 0.25 to 2.00
    per cent in steps of 0.25, no deadline. Reports eventual pass, breach, median and 90th percentile days to pass.
(b) DECAY: the same cells with the edge halving after twelve months, and with it going to zero after twelve months.
(c) DAILY LOSS: the firm's daily limit (3 per cent of the higher of opening balance or opening equity) enforced inside
    the simulation, so a day that loses 3 per cent is a breach. The series is the same correlated portfolio.
Every cell averages 6 independent draws of 400 paths.
"""
import sys, os, json, math
sys.path.insert(0,'/workspace'); import sim_any
import numpy as np, datetime as dt
OUT='/workspace/rebuild/stage3/out'
def build(s,n,rho,shape='normal',vol=0.158,decay=None,n_per_year=250,years=6,seed=3):
    rng=np.random.default_rng(seed); L=n_per_year*years
    z=rng.normal(0,1,L); comps=[]
    for i in range(n):
        e=rng.normal(0,1,L); x=math.sqrt(rho)*z+math.sqrt(1-rho)*e
        comps.append((x-x.mean())/x.std(ddof=0))
    comb=np.mean(np.vstack(comps),axis=0)
    k=vol/(0.01*math.sqrt(n_per_year))
    mu=np.full(L, s/math.sqrt(n_per_year))
    if decay=='half': mu[n_per_year:]*=0.5
    if decay=='zero': mu[n_per_year:]=0.0
    series=mu+k*comb
    d0=dt.date(2020,1,1)
    p=os.path.join(OUT,'RS_%s_%.2f_%d_%.1f_%.2f_%s.json'%(shape,s,n,rho,vol,decay or 'none'))
    json.dump([[(d0+dt.timedelta(days=i)).isoformat(), float(x)] for i,x in enumerate(series)],open(p,'w'))
    return p
def study(path,risk,paths,seed,maxn=1830,daily=0.03):
    DATES,RS,CUM=sim_any.load(path); N=len(RS); SPAN=CUM[-1]
    rng=np.random.default_rng(seed); starts=rng.integers(0,N,paths)
    res=[]; dlim=0
    for s0 in starts:
        bal=5000.0; floor=4500.0; phase=1; p1t=5400.0; p2t=None; day0=None; days=set(); done=None
        for step in range(maxn):
            j=(int(s0)+step)%N; off=CUM[j]+((int(s0)+step)//N)*SPAN
            if day0 is None: day0=off
            days.add(off); op=bal; bal*=(1.0+risk*RS[j])
            if bal<=op*(1-daily): done=('d',off); dlim+=1; break
            if bal<=floor: done=('b',off); break
            if phase==1 and bal>=p1t and len(days)>=3: phase=2; p2t=bal*1.05; days={off}
            elif phase==2 and bal>=p2t and len(days)>=3: done=('p',off); break
        res.append((done[0],done[1]-day0) if done else ('u',maxn))
    return res,dlim/paths
def cell(s,n,rho,risk,decay=None,draws=6,paths=400):
    ps=[];bs=[];ds=[];meds=[];q90=[]
    for k in range(draws):
        p=build(s,n,rho,decay=decay,seed=100+k)
        r,dl=study(p,risk,paths,seed=300+k)
        pas=[d for t,d in r if t=='p']; br=[d for t,d in r if t=='b']; dd=[d for t,d in r if t=='d']
        ps.append(len(pas)/paths); bs.append((len(br)+len(dd))/paths); ds.append(len(dd)/paths)
        if pas:
            pas.sort(); meds.append(pas[len(pas)//2]); q90.append(pas[min(len(pas)-1,int(0.9*len(pas)))])
    return dict(pass_mean=float(np.mean(ps)),breach=float(np.mean(bs)),daily=float(np.mean(ds)),
                med=float(np.median(meds)) if meds else None,q90=float(np.median(q90)) if q90 else None)
if __name__=='__main__':
    what=sys.argv[1]
    if what=='sweep':
        out={}
        for s in [0.6,0.8]:
            for rho in [0.2,0.4]:
                for risk in [0.0025,0.005,0.0075,0.01,0.0125,0.015,0.0175,0.02]:
                    c=cell(s,4,rho,risk)
                    out['%.1f|%.1f|%.4f'%(s,rho,risk)]=c
                    print('s %.1f rho %.1f risk %.2f%% | pass %.1f%% breach %.1f%% (daily %.1f%%) | median %s d q90 %s'%(
                        s,rho,100*risk,100*c['pass_mean'],100*c['breach'],100*c['daily'],c['med'],c['q90']),flush=True)
        json.dump(out,open(OUT+'/RISKSWEEP.json','w'),indent=1)
    else:
        out={}
        for dec in ['half','zero']:
            for s in [0.6,0.8]:
                for rho in [0.2,0.4]:
                    c=cell(s,4,rho,0.01,decay=dec)
                    out['%s|%.1f|%.1f'%(dec,s,rho)]=c
                    print('decay %s s %.1f rho %.1f at 1%% risk | pass %.1f%% breach %.1f%% | median %s q90 %s'%(
                        dec,s,rho,100*c['pass_mean'],100*c['breach'],c['med'],c['q90']),flush=True)
        json.dump(out,open(OUT+'/DECAY.json','w'),indent=1)
