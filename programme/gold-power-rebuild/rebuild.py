from pathlib import Path
import numpy as np,pandas as pd,hashlib,json,sys
import pyarrow.dataset as ds
from scipy.signal import lfilter
from scipy.fft import rfft,irfft
from scipy.stats import norm
from datetime import datetime
P=Path(__file__).parent; pre=P.parent/'gold-calibration'; Q=json.loads((pre/'lock.json').read_text()); old=np.load(pre/'audit.npz'); rho=Q['rho']; ks=np.asarray(Q['k_daily_log_bp']); B=Q['block']; nrep=Q['reps']; cost=1.95; cut=.05; start=datetime(2023,1,1); H=5; rnames=['Split: single selection','Split: single end to end','Full: gold native','Full matched: gold alone','Full matched: gold and SPX','JPY block: AUDJPY alone','JPY block: equal-weight five crosses']; ks0=ks
isjpy='--jpy' in sys.argv; HUSH=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(); tag='jpy' if isjpy else 'xau-spx'; meta={'code_sha256':HUSH,'prior_config_sha256':hashlib.sha256((pre/'lock.json').read_bytes()).hexdigest(),'source_prior_monte_carlo':Q,'variant':tag,'n_rep':nrep,'still_no_real_gold_holdout_prices':True,'gold_slices':'Original split one-sided signed selection p, same economic validation as before. Full uses one-sided signed test on every date, no binding separate validation. Native full vs equally-weighted matched assets; show matched gold alone to isolate pooling. Read real XAU/SPX price columns only through 2022. No equal-instrument independence assumption.','JPY':'If sourced, use the common original HistData wall-clock-date daily opens of AUDJPY/CADJPY/CHFJPY/EURJPY/GBPJPY, 2010–17. Single tests, AUDJPY baseline vs equal-notional matched pool, jointly sampled 60-session blocks from its own data. No connection to Gold/SPX inference.','shifts':'Matched one-sided positive effect. Default fixed 999 normalized offsets within each frame, exclude ±4. When validation is retained, original only tests frequency and economics, with capture hurdle held from its training split.','cushion':1.25,'k':ks.tolist(),'end_to_end':'>=20 disjoint, p<=.05, gross >=1.25*cost, gross / mean(abs(signal returns)) >= headline cost / hold-wide mean abs return. Report significance-only alongside full gates.','times':'Unit basis points of paired incremental gross per five-session trade (not daily injection k). Bootstrapped crossing interval estimates Monte Carlo variability, not generalization.'}; (P/f'{tag}-lock.json').write_text(json.dumps(meta,indent=2)+'\n'); print('LOCK',tag,hashlib.sha256((P/f'{tag}-lock.json').read_bytes()).hexdigest(),flush=True)

def frame(d): return np.arange(2,len(d)-5)
def subdt(s): return s[~s.isin(pd.to_datetime(['2015-02-16','2015-02-17','2016-01-25','2016-01-26']))]
def source(s,calendar=None):
  dt=subdt(s if calendar is None else calendar); ix=(dt+pd.Timedelta(days=2)).searchsorted(s,side='right')-1; return len(dt),ix

def sig(raw,meta):
    n,idx=meta; assert n<=len(raw); x=raw[:n]; lo=pd.Series(x).shift().rolling(252,min_periods=252).quantile(.2).to_numpy(); b=(x<=lo)[idx]&(idx>=0); b[:2]=False; return b

def gen(rng,n):
 ini=rng.normal(); return lfilter([np.sqrt(1-rho*rho)],[1,-rho],rng.normal(size=n),zi=[rho*ini])[0]

def boot_ix(rng,n,length): return ((rng.integers(length,size=(n+B-2)//B)[:,None]+np.arange(B))%length).ravel()[:n-1]

def disjoint(es):
 last=-5; n=0
 for i in es:
  if i>=last+5: n+=1; last=i
 return n

def prep(e,mask,returnnoise,si):
 ix=e[mask[e]]; x0=np.r_[0,np.cumsum(mask[:-1])]/1e4; x=np.cumsum(np.vstack((np.zeros((1,returnnoise.shape[1])),returnnoise)),axis=0); m=mask[e]; mcount=int(m.sum()); ft=rfft(m).conj()/max(mcount,1); offs=None
 if len(e)>1008:
  offs=np.random.default_rng(20261217).choice(np.arange(5,len(e)-4),999,replace=False)
 return (e,x,x0,m,mcount,ft,offs,disjoint(ix)>=20,si,returns(x,e))

def returns(logprices,e):
 op=np.exp(logprices); return 1e4*(op[e+5]/op[e]-1)

def score(fr,k):
 e,x,cum,m,mcount,ft,off,ok,psix,base=fr; g=returns(x+k*cum[:,None],e); vg=g[:,psix].mean(axis=1); inc=(g-base)[:,psix].mean(axis=1); effect=float(inc[m].mean()) if mcount else np.nan; timing=effect-inc.mean(); obs=float(vg[m].mean()) if mcount else 0.; mean_abs_signal=abs(vg[m]).mean() if mcount else 1.; un=abs(vg).mean(); cap=obs/mean_abs_signal if mean_abs_signal else 0.; p=1.
 if off is not None and mcount:
  shifted=irfft(ft*rfft(vg),n=len(e))[off]; p=(1+(shifted>=obs).sum())/1000
 return bool(ok and p<=cut), bool(ok and obs>=1.25*cost and cap>=cost/un), (effect,timing), cap,obs,un,ok,mcount

if not isjpy:
 raw=lambda key: next((Path(__file__).resolve().parents[1] / 'data').glob(f'{key}USD_D1_histdata*.parquet')); dsets=[ds.dataset(str(raw(key)),format='parquet') for key in ('XAU','SPX')]; calendar=lambda d: pd.DatetimeIndex(d.to_table(columns=['date']).to_pandas().date); gdate,sdate=map(calendar,dsets); common=gdate.intersection(sdate); train_dates=gdate[gdate<start]; val_dates=gdate[gdate>=start];
 def opens(d):
  z=d.to_table(columns=['date','open'],filter=ds.field('date')<start).to_pandas(); z['date']=pd.to_datetime(z.date); return z.set_index('date').open.astype('float64')
 go,so=map(opens,dsets); assert go.index.equals(train_dates) and go.index.max()<start and so.index.max()<start
 M=ds.dataset(str(next((Path(__file__).resolve().parents[1] / 'data').glob('gold_macro_daily*.parquet'))),format='parquet'); md=M.to_table(columns=['date','open'],filter=ds.field('date')<start).to_pandas().set_index('date'); assert md.index.equals(go.index); assert np.array_equal(md.open.to_numpy(),go.to_numpy());
 rawg=np.diff(np.log(go.to_numpy()))[:,None]; realmatched=pd.concat([go,so],axis=1,join='inner').to_numpy(); gn=np.diff(np.log(realmatched),axis=0); sync=float(np.corrcoef(gn.T)[0,1]); order=[0,1,2,3,4]; geom={'native_train_dates':len(train_dates),'native_val_dates':len(val_dates),'native_full_dates':len(gdate),'common_full_dates':len(common),'common_noise_dates':len(realmatched),'noise_daily_pearson':sync}
else:
 fn=P/'jpy-common.parquet'; A=pd.read_parquet(fn).set_index('date'); common=pd.DatetimeIndex(A.index); gn=np.diff(np.log(A.to_numpy()),axis=0); order=[5,6]; geom={'pairs':list(A.columns),'common_observed_dates':len(A),'min':str(common.min()),'max':str(common.max()),'noise_daily_pearson':np.corrcoef(gn.T).tolist()}

hits=np.zeros((len(order),3,len(ks),nrep),bool); delta=np.zeros((len(order),len(ks),nrep,2)); geo=np.zeros((len(order),nrep,2));
for i,seed in enumerate(np.random.SeedSequence(Q['seed']).spawn(nrep)):
 rng=np.random.default_rng(seed); rr=np.random.default_rng(np.random.SeedSequence([Q['seed'],i,119095]))
 if not isjpy:
  # Reproduce exact previous draw order on the original divided calendars.
  ss=[source(d) for d in (train_dates,val_dates)]; en=[frame(d) for d in (train_dates,val_dates)]; prev=[]
  for d,s,e in zip((train_dates,val_dates),ss,en):
   nn=rawg[boot_ix(rng,len(d),len(rawg))]; sig_=sig(gen(rng,s[0]),s); prev.append(prep(e,sig_,nn,[0]));
  assert prev[1][4]==old['signalcounts'][i,1] and prev[0][4]==old['signalcounts'][i,0]
  w1=source(gdate); w2=source(common,gdate); mac=gen(rr,w1[0]); m1=sig(mac,w1); m2=sig(mac,w2);
  boot0=rawg[boot_ix(rr,len(gdate),len(rawg))]; boot=gn[boot_ix(rr,len(common),len(gn))]; P1=prep(frame(gdate),m1,boot0,[0]); P2=prep(frame(common),m2,boot,[0]); P3=prep(frame(common),m2,boot,[0,1]);
  setup=[prev[0],prev[0],P1,P2,P3]
 else:
  ss=source(common); mask=sig(gen(rr,ss[0]),ss); boot=gn[boot_ix(rr,len(common),len(gn))]; setup=[prep(frame(common),mask,boot,[0]),prep(frame(common),mask,boot,list(range(gn.shape[1])))];
 for j,C in enumerate(setup): geo[j,i]=[C[4],C[7]]
 for ki,k in enumerate(ks):
  if not isjpy:
   one=score(prev[0],k); ov=score(prev[1],k); validate=bool(ov[6] and ov[4]>=1.25*cost and ov[3]>=cost/one[5]); rows=[one,one,*(score(x,k) for x in setup[2:])]; assert abs(one[2][0]-old['delta'][ki,i,0])<1e-6
  else: rows=[score(x,k) for x in setup]
  for j,res in enumerate(rows):
   stat,economy,effect,*_=res; hits[j,:,ki,i]=[stat, stat and economy,stat and economy and (validate if order[j]==1 else True)]; delta[j,ki,i,:]=effect
 if (i+1)%100==0: print(i+1,flush=True)

def cross(p,x):
 ii=np.flatnonzero(p>=.8);
 if not len(ii):return None
 j=ii[0]; i=j-1; assert i>=0; v=(.8-p[i])/(p[j]-p[i]); return {'effect_bp':float(x[i]+v*(x[j]-x[i])),'k_daily':float(ks[i]+v*(ks[j]-ks[i])),'bracket_bp':x[i:j+1].tolist(),'bracket_rate':p[i:j+1].tolist()}
summ=[]; a=np.random.default_rng(138992).integers(nrep,size=(2000,nrep));
for jj,j in enumerate(order):
 p=hits[jj].mean(axis=-1); f=np.nanmean(delta[jj],axis=1); ft=cross(p[2],f[:,0]); diag=cross(p[0],f[:,0]); ci=[]
 for r in a:
  v=cross(hits[jj,2][:,r].mean(axis=-1),f[:,0]); ci.append(np.nan if v is None else v['effect_bp']);
 summ.append(dict(variant=rnames[j],threshold=ft,statistical_only=diag,powers=p.tolist(),effects=f.tolist(),k=ks.tolist(),ci80floor=None if not ft else np.nanquantile(ci,[.025,.975]).tolist(),fraction_no_cross_in_montecarlo_bootstrap=float(np.isnan(ci).mean()),eligible=float(geo[jj,:,1].mean()),median_signals=float(np.median(geo[jj,:,0])),observed_peak_power=float(p[2].max())))
out={'protocol':meta,'geometry':geom,'results':summ}; (P/f'{tag}-results.json').write_text(json.dumps(out,indent=2)); np.savez_compressed(P/f'{tag}-results.npz',hits=hits,delta=delta,geometry=geo)
print(geom); print([(r['variant'],r['threshold'],r['statistical_only'],r['ci80floor'],r['observed_peak_power'],r['powers'][2][0]) for r in summ]);
