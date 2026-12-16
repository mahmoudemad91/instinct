"""The realistic band, with correlation, at the breach limit.

Sharpe convention, stated once and used everywhere: the Sharpe column is the PER-COMPONENT annualised net Sharpe.
For N components with average pairwise correlation rho, the combined portfolio Sharpe is
    s * sqrt(N) / sqrt(1 + (N-1)*rho).
So four components at 1.5 with rho = 0 combine to 3.0; at rho = 0.4 they combine to 1.5*sqrt(4)/sqrt(1+3*0.4) = 1.94.

Series construction: a common factor and an idiosyncratic part, x_i = sqrt(rho)*z + sqrt(1-rho)*e_i, each rescaled to
the per-component Sharpe s. The combined equal-risk portfolio is the mean of the components.

Risk is swept and the reported point is the one with the highest pass probability subject to breach within 60 days at
or below 10 per cent, which is the breach-limited point rather than the pass peak.
"""
import sys, os, json, math, datetime as dt
sys.path.insert(0,'/workspace'); import sim_any
import numpy as np
OUT='/workspace/rebuild/stage3/out'
SHARPES=[0.6,0.7,0.8,0.9,1.0]
NS=[3,4,5,6]
RHOS=[0.0,0.2,0.4,0.6]
RISKS=[0.01,0.02,0.03,0.04,0.05,0.075]

def build(s, n, rho, shape, n_per_year=250, years=6, seed=3):
    rng=np.random.default_rng(seed)
    mu_sd=s/math.sqrt(n_per_year)
    L=n_per_year*years
    z=rng.normal(0,1,L) if shape=='normal' else rng.standard_t(3,L)/math.sqrt(3.0)
    comps=[]
    for i in range(n):
        e=rng.normal(0,1,L) if shape=='normal' else rng.standard_t(3,L)/math.sqrt(3.0)
        x=math.sqrt(rho)*z+math.sqrt(1-rho)*e
        x=(x-x.mean())/x.std(ddof=0)
        comps.append(mu_sd+x)
    comb=np.mean(np.vstack(comps),axis=0)
    d0=dt.date(2020,1,1)
    p=os.path.join(OUT,'BAND_%s_%.1f_%d_%.1f.json'%(shape,s,n,rho))
    json.dump([[(d0+dt.timedelta(days=i)).isoformat(), float(v)] for i,v in enumerate(comb)],open(p,'w'))
    return p

def main():
    shape=sys.argv[1] if len(sys.argv)>1 else 'normal'
    part=int(sys.argv[2]) if len(sys.argv)>2 else 0
    combos=[(s,n,rho) for s in SHARPES for n in NS for rho in RHOS]
    mine=combos[part*12:(part+1)*12]
    out={}
    for s,n,rho in mine:
        p=build(s,n,rho,shape)
        rows=[]
        for r in RISKS:
            st=sim_any.study(p,r,'A',paths=1200,seed=9)
            rows.append(dict(risk=r,p60=st['p60'],b60=st['b60']))
        ok=[x for x in rows if x['b60']<=0.10]
        best=max(ok,key=lambda x:x['p60']) if ok else None
        port=s*math.sqrt(n)/math.sqrt(1+(n-1)*rho)
        out['%.1f|%d|%.1f'%(s,n,rho)]=dict(port_sharpe=port,rows=rows,best=best)
        print('s %.1f n %d rho %.1f | portfolio Sharpe %.2f | best r=%.3f pass %.1f%% breach %.1f%%'%(
            s,n,rho,port,best['risk'] if best else 0,100*best['p60'] if best else 0,100*best['b60'] if best else 0))
    json.dump(out,open(os.path.join(OUT,'BAND_%s_part%d.json'%(shape,part)),'w'),indent=1)

if __name__=="__main__": main()
