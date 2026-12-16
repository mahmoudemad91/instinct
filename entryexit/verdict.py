"""Full verdict for the preregistered entry and exit experiments, per Main's decomposition requirements."""
import sys, json, math
import numpy as np
sys.path.insert(0,'/workspace/rebuild/stage3')
import entryexit
PAIRS=['EURUSD','GBPUSD','USDJPY','NSXUSD','XAUUSD']
SEARCHES=3064
def stats(rs):
    a=np.array(rs); n=len(a)
    if n==0: return None
    return dict(n=n,mean=float(a.mean()),median=float(np.median(a)),sd=float(a.std(ddof=1)))
def boot(rs,block=20,reps=2000,seed=11):
    a=np.array(rs); n=len(a); rng=np.random.default_rng(seed)
    nb=math.ceil(n/block); out=np.empty(reps)
    for r in range(reps):
        st=rng.integers(0,n,size=nb)
        idx=np.concatenate([(s+np.arange(block))%n for s in st])[:n]
        out[r]=a[idx].mean()
    return float(np.percentile(out,2.5)),float(np.percentile(out,97.5))
def two_sided_p(t,df):
    # normal approximation is adequate at these sizes and stated as such
    return math.erfc(abs(t)/math.sqrt(2))
res={}
for exp in ['A','B']:
    per={}; allg=[]; allc=[]; alln=[]; years=[]
    for p in PAIRS:
        t=entryexit.run(p,exp)
        if not t: continue
        g=np.array([r['gross_r'] for r in t]); c=np.array([r['cost_r'] for r in t]); n_=np.array([r['net_r'] for r in t])
        ts=[r['entry_ts'] for r in t]
        span=(np.datetime64(ts[-1][:10])-np.datetime64(ts[0][:10])).astype('timedelta64[D]').astype(float)/365.25
        per[p]=dict(n=len(t),gross=float(g.mean()),cost=float(c.mean()),net=float(n_.mean()),
                    tpy=len(t)/span,cost_per_year=float(c.sum()/span),span=span,
                    ts_first=ts[0][:10],ts_last=ts[-1][:10])
        allg+=list(g); allc+=list(c); alln+=list(n_); years.append(span)
    per['ALL']=dict(n=len(allg),gross=float(np.mean(allg)),cost=float(np.mean(allc)),net=float(np.mean(alln)),
                    tpy=len(allg)/np.mean(years),cost_per_year=float(np.sum(allc)/np.mean(years)))
    lo,hi=boot(allg)
    s=stats(allg); snet=stats(alln)
    tstat=s['mean']/(s['sd']/math.sqrt(s['n']))
    p_nom=two_sided_p(tstat,s['n']-1); p_corr=min(1.0,p_nom*SEARCHES)
    a=np.array(alln)
    res[exp]=dict(per=per,gross_mean=s['mean'],gross_lo=lo,gross_hi=hi,gross_median=s['median'],gross_sd=s['sd'],
                  net_mean=snet['mean'],net_median=snet['median'],net_sd=snet['sd'],n=s['n'],
                  t=tstat,p_nom=p_nom,p_corr=p_corr,tpy=per['ALL']['tpy'],
                  net_sharpe=float(a.mean()/a.std(ddof=1)*math.sqrt(per['ALL']['tpy'])),
                  trimmed=float(np.sort(a)[:int(0.95*len(a))].mean()),
                  top1_share=float(np.sort(a)[-max(1,int(0.01*len(a))):].sum()/a.sum()) if a.sum()!=0 else None,
                  no_usdjpy_net=float(np.mean([x for p in PAIRS if p!='USDJPY' for x in []])) if False else None)
    # drop USDJPY
    keep=[]
    for p in PAIRS:
        if p=='USDJPY': continue
        t=entryexit.run(p,exp); keep+=[r['net_r'] for r in t]
    res[exp]['no_usdjpy_net']=float(np.mean(keep))
    print('=== experiment %s (%s)'%(exp,'new entry, baseline exit' if exp=='A' else 'baseline entry, trailing exit'))
    print('  trades %d, %.0f per year, gross %+.4f R [%.4f, %.4f] median %+.4f sd %.3f, net %+.4f median %+.4f'%(
        s['n'],per['ALL']['tpy'],s['mean'],lo,hi,s['median'],s['sd'],snet['mean'],snet['median']))
    print('  mean cost %.4f R, cost per instrument-year %.2f R, net Sharpe %.2f, t %.2f, nominal p %.3g, corrected x%d p %.3g'%(
        per['ALL']['cost'],per['ALL']['cost_per_year'],res[exp]['net_sharpe'],tstat,p_nom,SEARCHES,p_corr))
    print('  net mean with top 5%% removed %+.4f, top 1%% of trades carry %.1f%% of total net'%(
        res[exp]['trimmed'],100*res[exp]['top1_share'] if res[exp]['top1_share'] is not None else float('nan')))
    print('  net mean without USDJPY %+.4f'%res[exp]['no_usdjpy_net'])
    for p in PAIRS+['ALL']:
        d=per[p]; print('    %-7s n %4d gross %+.4f cost %+.4f net %+.4f  %.0f trades/yr  %.1f R cost/yr  %s to %s'%(
            p,d['n'],d['gross'],d['cost'],d['net'],d['tpy'],d['cost_per_year'],d.get('ts_first',''),d.get('ts_last','')))
json.dump(res,open('/workspace/rebuild/stage3/out/ENTRYEXIT_VERDICT.json','w'),indent=1)
