from common import *
from collections import Counter
assert not (P/'primary.json').exists()
tr=read(); zz,_=align(tr,.2); tx,tg=outcome(tr,5); pre=stats(zz.signal.to_numpy()[tx],tx,tg,5); assert pre['signals']==402 and pre['disjoint']==89 and abs(pre['gross_bp']-51.975940256156505)<1e-10; print('Exact locked training rule reproduced before accessing validation.',flush=True)
with (P/'primary-accessed').open('x') as f:f.write(HASH)
d=read(True); z,_=align(d,.2); e,g=outcome(d,5); mask=z.signal.to_numpy()[e]; ix=np.flatnonzero(mask); oo=np.arange(5,len(g)-4); a=stats(mask,e,g,5); a['batches']=int(z.obs.iloc[e[mask]].nunique()); a['signals_by_entry_year']={str(y):int(sum(z.entry.iloc[e[mask]].dt.year==y)) for y in (2023,2024,2025)}; a['classifiable_entries']=int(z.low.iloc[e].notna().sum()); a['first_classifiable_entry']=str(z.entry.iloc[e][z.low.iloc[e].notna()].min().date()) if a['classifiable_entries'] else None
if len(ix):
    vals=g[(ix[None,:]+oo[:,None])%len(g)].mean(axis=1); count=int(sum(vals>=a['gross_bp'])); a['p_joint_not_needed_single_one_sided']=(1+count)/(1+len(vals)); a['shift_ge_observed']=count; a['n_shifts']=len(vals); a['null_gross_bp']={k:float(np.quantile(vals,v)) for k,v in [('p05',.05),('median',.5),('p95',.95)]}; a['pass_by_cost']={k:bool(a['disjoint']>=20 and a['gross_bp']>=1.25*c and a['capture']>=REF[k] and a['p_joint_not_needed_single_one_sided']<=.05) for k,c in COST.items()}; a['below_cushion_bp']={k:float(a['gross_bp']-1.25*c) for k,c in COST.items()}
else:a['p_joint_not_needed_single_one_sided']=None; a['pass_by_cost']={k:False for k in COST}
a['frame_n']=len(e);a['frame_disjoint']=len(greedy(e,5));a['hash']=HASH; a['lookback']=252; a['hold']=5; a['classification_pct']=.2
(P/'primary.json').write_text(json.dumps(a,indent=2)); print(json.dumps(a,indent=2))
