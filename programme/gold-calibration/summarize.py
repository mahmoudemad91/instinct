import numpy as np,json
from scipy.stats import norm
from pathlib import Path
w=Path(__file__).parent; a=np.load(w/'checkpoint.npz'); lock=json.loads((w/'lock.json').read_text()); ks=np.array(lock['k_daily_log_bp']); h=a['hits']; delta=np.nanmean(a['delta'],axis=1); n=h.shape[-1]; assert n==lock['reps']==500; p=h.mean(axis=-1)
z=norm.ppf(.975)
def wi(p,n=n):
 r=(p+z*z/(2*n))/(1+z*z/n); d=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n); return [float(max(0,r-d)),float(min(1,r+d))]
def crossing(y,xx):
 ii=np.flatnonzero(y>=.8)
 if not len(ii):return None
 i=ii[0]; assert i>0
 return { 'estimate':float(xx[i-1]+(.8-y[i-1])/(y[i]-y[i-1])*(xx[i]-xx[i-1])), 'bracket':xx[i-1:i+1].tolist(),'p':y[i-1:i+1].tolist() }
q=np.random.default_rng(9401752).integers(n,size=(2000,n)); ar=[]
for ci in range(2):
 for stat in (3,5,6):
  cs={}; boot=[]
  for mi in range(2):
   v=p[:,ci,mi,stat]; bs=h[:,ci,mi,stat,q].mean(axis=-1); b=[]
   for rr,vv in enumerate(bs.T):
    e=crossing(vv,delta[:,1]); b.append(e['estimate'] if e else np.nan)
   boot.append(np.asarray(b)); cs[str(mi)]={'k':crossing(v,ks),'trgross':crossing(v,delta[:,0]),'valgross':crossing(v,delta[:,1]),'valtiming':crossing(v,delta[:,3]),'boot_valgross_ci':np.nanquantile(b,[.025,.975]).tolist() if np.isfinite(b).any() else None}
  ef=boot[0]-boot[1]; cs['paired_diff_valgross_ci']=np.nanquantile(ef,[.025,.975]).tolist() if np.isfinite(ef).any() else None
  cs['same_draws_on_ladder']=int((h[:,ci,0,stat]==h[:,ci,1,stat]).all(axis=0).sum()); ar.append([ci,stat,cs]);
r={'n':n,'eligibility':a['eligibility'].mean(axis=0).tolist(),'signalcount_quantiles':np.quantile(a['signalcounts'],[.05,.5,.95],axis=0).tolist(),'no_signal_val':int((a['signalcounts'][:,1]==0).sum()),'thresh_at_k0_quantiles':np.quantile(a['thresh'][0],[.05,.5,.95]).tolist(),'stages':a['labels'].tolist(),'thresholds':ar,'null':[{'rates':p[0,ci,mi].tolist(),'ci':[wi(x) for x in p[0,ci,mi]]} for ci in range(2) for mi in range(2)],'ladder':[[float(k),delta[i].tolist(),p[i].tolist()] for i,k in enumerate(ks)],'cushion_changed_mask_counts_by_rung_stage':np.sum(h[:,:,0]!=h[:,:,1],axis=-1).tolist()}
(w/'summary.json').write_text(json.dumps(r,indent=2)); print('Null: ',p[0]); print('Eligibility',r['eligibility'],'signal quantiles',r['signalcount_quantiles'],'no signal',r['no_signal_val'],'joint critical',r['thresh_at_k0_quantiles']); print('k, implied validation gross effect, plant train, orig end-to-end, strict end-to-end, cushion deltas bps');
for i,k in enumerate(ks): print(k, np.round(delta[i],2), p[i,0,0,[3,5,6]], (p[i,0,1]-p[i,0,0])[[3,5,6]])
for ci,stat,cs in ar:print(ci,stat,{i:cs[str(i)]['valgross'] for i in range(2)},'paired',cs['paired_diff_valgross_ci']);
