"""Portfolio arithmetic: what net Sharpe and how many independent components does 70 per cent require?

The pass probability depends on the daily R distribution, not on the strategy's name. So this takes the account
mechanics from sim_any.py (FundingPips two-phase, static 10 per cent floor, three trading days per phase, 60-day
window) and drives it with synthetic per-trade R series of a specified net Sharpe, for a specified number of
independent components combined at equal risk.

Sharpe here is annualised and net of the measured cost. With n trades a year and per-trade mean mu and sd sigma,
the annual Sharpe is mu*sqrt(n)/sigma, so mu/sigma = Sharpe/sqrt(n).

Two return shapes are run: normal, and Student-t with 3 degrees of freedom scaled to the same sd, because a strategy
whose edge comes from a few large wins behaves differently through a static floor.
"""
import sys, os, json, math, numpy as np
sys.path.insert(0,'/workspace')
import sim_any

OUT='/workspace/rebuild/stage3/out'

def seq_file(mu, sigma, n, seed, shape='normal'):
    rng=np.random.default_rng(seed)
    if shape=='normal': x=rng.normal(mu,sigma,n)
    else:
        t=rng.standard_t(3,n); x=mu+sigma*t/math.sqrt(3.0)
    # force the sample to the intended moments so the sweep measures the intended Sharpe, not sampling noise
    x=(x-x.mean())/x.std(ddof=0)*sigma+mu
    # one trade per calendar day: the 60-day window is measured in calendar days, so the sequence must advance in
    # days rather than cycling within a month, or every path passes inside the window.
    import datetime as dt
    d0=dt.date(2020,1,1)
    p=os.path.join(OUT,'SYN_%s_%d.json'%(shape,seed))
    json.dump([[(d0+dt.timedelta(days=i)).isoformat(), float(v)] for i,v in enumerate(x)], open(p,'w'))
    return p

def run(sharpe, n_per_year, n_comp, risk, shape='normal', paths=800, seed=11):
    """One cell of the table: combine n_comp independent components at equal risk."""
    mu_sd=sharpe/math.sqrt(n_per_year)          # mu/sigma for a single component
    sigma=1.0; mu=mu_sd*sigma
    p60s=[]; b60s=[]
    for k in range(n_comp):
        p=seq_file(mu,sigma,n_per_year*6,seed+k,shape)
        s=sim_any.study(p,risk,'A',paths=paths,seed=seed+k)
        p60s.append(s['p60']); b60s.append(s['b60'])
    # equal-risk combination of independent components: the average of their R series
    arrs=[np.array([v for _,v in json.load(open(seq_file(mu,sigma,n_per_year*6,seed+k,shape)))]) for k in range(n_comp)]
    comb=np.mean(np.vstack(arrs),axis=0)
    import datetime as dt
    d0=dt.date(2020,1,1)
    p=os.path.join(OUT,'SYN_comb_%s_%d_%d.json'%(shape,seed,n_comp))
    json.dump([[(d0+dt.timedelta(days=i)).isoformat(), float(v)] for i,v in enumerate(comb)],open(p,'w'))
    s=sim_any.study(p,risk,'A',paths=paths,seed=seed+99)
    return s['p60'], s['b60'], s['p']

def main():
    rows=[]
    print('%-7s %-6s %-4s %-6s %8s %8s %8s'%('sharpe','shape','risk','comps','pass60','breach60','pass_all'))
    for shape in ('normal','t3'):
        for sharpe in (0.5,1.0,1.5,2.0,3.0):
            for risk in (0.005,0.01):
                for comps in (1,2,4,8):
                    p60,b60,pall=run(sharpe,250,comps,risk,shape)
                    rows.append(dict(shape=shape,sharpe=sharpe,risk=risk,comps=comps,p60=p60,b60=b60,pall=pall))
                    print('%-7.1f %-6s %-4.1f%% %-6d %7.1f%% %7.1f%% %7.1f%%'%(sharpe,shape,risk*100,comps,100*p60,100*b60,100*pall))
    json.dump(rows,open(os.path.join(OUT,'PORTFOLIO_ARITH.json'),'w'),indent=1)
    # what would have to be true
    need=[r for r in rows if r['p60']>=0.70 and r['b60']<=0.10]
    print('\ncells reaching 70 per cent within 60 days with breach within 10 per cent:',len(need))
    for r in sorted(need,key=lambda x:(x['sharpe'],x['comps']))[:12]:
        print('  sharpe %.1f, %s, risk %.1f%%, %d components -> pass60 %.1f%%, breach60 %.1f%%'%(
            r['sharpe'],r['shape'],r['risk']*100,r['comps'],100*r['p60'],100*r['b60']))

main()
