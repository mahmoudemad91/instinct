from hashlib import sha256
from pathlib import Path
from datetime import datetime
import json,sys
import numpy as np
import pandas as pd
import pyarrow.dataset as ds
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'frontier-m5'))
from geom import greedy
P=Path(__file__).resolve().parent; F,=(Path(__file__).resolve().parents[1] / 'data').glob('gold_macro_daily*.parquet'); locked=P/'lock.json'; L=sha256(locked.read_bytes()).hexdigest(); assert L=='28dc93c939c4d9cce1c3ef92a79658ceb8d82b41b1795bb8afec85200aaaf873'
H=(1,2,3,5); SERIES=('DFII10','DGS10','T10YIE','DTWEXBGS','VIXCLS'); COSTS={'historical':4.66,'modern':1.95}; Q=1.6448536269514722+.8416212335729143

def frame(n,h):return np.arange(2,n-h,dtype=np.int64)
def mde(v):return float(Q*np.std(v,ddof=1)/len(v)**.5) if len(v)>1 else None
def pval(x,v):return float((1+(v>=x).sum())/(len(v)+1))
def quant(x):return {k:float(np.quantile(x,q)) for k,q in [('min',0),('p2.5',.025),('median',.5),('p95',.95),('p97.5',.975),('max',1)]}
CFTC=pd.read_json(P/'cftc-values.json'); CFTC['meas']=pd.to_datetime(CFTC.report_date_as_yyyy_mm_dd); CFTC['pct']=100*(CFTC.noncomm_positions_long_all-CFTC.noncomm_positions_short_all)/CFTC.open_interest_all; CFTC['pctkey']=CFTC.pct.round(8); CFTC.rename(columns={'open_interest_all':'oi'},inplace=True); assert not CFTC[['oi','pctkey']].duplicated().any()
D=ds.dataset(str(F),format='parquet'); s_all=pd.DatetimeIndex(D.to_table(columns=['date']).to_pandas().date); assert len(s_all)==2836 and not s_all.has_duplicates and s_all.is_monotonic_increasing
by={'2015-2022':s_all[s_all.year<=2022],'2023-2025':s_all[s_all.year>=2023]}; ge={k:{'bars':len(s),'first':str(s[0].date()),'last':str(s[-1].date()),'holds':{h:{'eligible':len(frame(len(s),h)),'disjoint':len(greedy(frame(len(s),h),h))} for h in H}} for k,s in by.items()}; print(json.dumps(ge),flush=True)

def features(d,extra=0):
 s=d.index; entry=pd.DataFrame({'entry':s}); pairs=[]; evidence={}
 def reg(f,key,sig,batch,src):
  i=2*len(pairs)+1; mask=np.asarray(sig,dtype=bool); assert len(mask)==len(s) and (src[mask]<s[mask]).all(); assert not pd.isna(batch[mask]).any(); pairs.append({'id':i,'family':f,'condition':key,'mask':mask,'batch':np.asarray(batch)})
 for f in SERIES:
  vals=d[f].copy(); assert vals.notna().all()
  if f in ('DFII10','DGS10','T10YIE'):
   vals=vals[~vals.index.isin(pd.to_datetime(['2015-02-16','2015-02-17','2016-01-25','2016-01-26']))]; dates=vals.index; ready=dates+pd.Timedelta(days=2)
  elif f=='DTWEXBGS':
   dates=vals.index; ready=dates+pd.to_timedelta(10-dates.dayofweek,unit='D'); assert (ready.weekday==3).all()
  else:dates=vals.index; ready=dates+pd.Timedelta(days=1)
  lo=vals.shift().rolling(252,min_periods=252).quantile(.2); hi=vals.shift().rolling(252,min_periods=252).quantile(.8)
  t=pd.DataFrame({'obs':dates,'ready':ready,'level':vals.to_numpy(),'lo':lo.to_numpy(),'hi':hi.to_numpy(),'d1':vals.diff(1).to_numpy(),'d5':vals.diff(5).to_numpy()}); assert t.ready.is_monotonic_increasing
  merged=pd.merge_asof(entry,t,left_on='entry',right_on='ready',direction='backward'); assert (merged.dropna(subset=['ready']).ready<=merged.dropna(subset=['ready']).entry).all()
  if extra: merged.loc[:,['obs','ready','level','lo','hi','d1','d5']]=merged[['obs','ready','level','lo','hi','d1','d5']].shift(extra)
  batch=merged.ready if f=='DTWEXBGS' else merged.obs
  for label,mask in [('Low level (bottom quintile)',merged.level<=merged.lo),('High level (top quintile)',merged.level>=merged.hi),('1-session measurement rose',merged.d1>0),('1-session measurement fell',merged.d1<0),('5-session measurement rose',merged.d5>0),('5-session measurement fell',merged.d5<0)]:reg(f,label,mask,batch,merged.obs)
  good=merged.dropna(subset=['ready']); lag=(good.entry-good.obs).dt.days; evidence[f]={'coverage':len(good),'min_obs_age_days':int(lag.min()),'median_obs_age_days':float(lag.median()),'max_obs_age_days':int(lag.max()),'distinct_batches':int(batch.nunique())}
 p=d[['oi','nc_net_pct_oi']].copy(); p['pctkey']=p.nc_net_pct_oi.round(8); p['date']=p.index
 p=p.merge(CFTC[['pctkey','oi','meas','pct']],on=['pctkey','oi'],how='left',validate='many_to_one'); assert not (p.oi.notna()&p.meas.isna()).any()
 distinct=p.dropna(subset=['meas']).sort_values('date').drop_duplicates('meas').sort_values('meas').copy(); assert (distinct.date>=distinct.meas).all()
 quarantine=np.logical_or.reduce([distinct.meas.between(a,b) for a,b in [('2018-12-24','2019-03-12'),('2023-01-31','2023-03-21'),('2025-09-30','2025-12-31')]])
 cc=distinct[~quarantine & (distinct.meas>=s[0])].copy(); cc['ready']=cc.meas+pd.Timedelta(days=7); cc['d1']=cc.pct.diff().where(cc.meas.diff().dt.days.le(10)); assert cc.ready.is_monotonic_increasing
 ix=s.searchsorted(pd.DatetimeIndex(cc.ready),side='left')+extra; good=(ix<len(s)); assert len(set(ix[good]))==int(good.sum()); before=cc.copy()
 for feat,name in [('pct','Level'),('d1','Change')]:
  # Windows count 52 defined prior reporting observations, not forward-filled days or future updates.
  qq=cc[feat].dropna(); low=qq.shift().rolling(52,min_periods=52).quantile(.2).reindex(cc.index); high=qq.shift().rolling(52,min_periods=52).quantile(.8).reindex(cc.index)
  for label,v in [('bottom quintile',cc[feat]<=low),('top quintile',cc[feat]>=high)]:
   take=v.to_numpy()&good; idx=ix[take]; mask=np.zeros(len(s),bool);mask[idx]=True; source=pd.Series(pd.NaT,index=range(len(s)),dtype='datetime64[ns]'); source.iloc[idx]=cc.meas.to_numpy()[take]; assert (s[idx]>=pd.DatetimeIndex(cc.ready[take])).all(); reg('CFTC positioning',f'{name} ({label})',mask,source,source)
 evidence['CFTC positioning']={'packet_distinct':len(distinct),'quarantined':int(quarantine.sum()),'safe_measured_reports':len(cc),'mapped_inside_split':int(good.sum()),'short_gap_report_changes':int(cc.d1.count()),'min_obs_age_days':int((s[ix[good]]-pd.DatetimeIndex(cc.meas[good])).days.min())}
 assert len(pairs)==34
 return pairs,evidence

def read(validation=False):
 c=ds.field('date'); sel=c>=datetime(2023,1,1) if validation else c<datetime(2023,1,1); d=D.to_table(filter=sel).to_pandas().set_index('date'); assert d.index.equals(by['2023-2025' if validation else '2015-2022']);
 assert (d.open>0).all() and np.isfinite(d.open).all() and ((d.DGS10-d.DFII10-d.T10YIE).abs()<=.005).all(); return d

def metric(pair, e, h, g, refs, js=(1,-1)):
 idx=np.flatnonzero(pair['mask'][e]); idxd=greedy(e[idx],h); n=len(idx); dd=len(idxd); runs=g[idx]; a=float(np.abs(runs).mean()) if n else None
 for j in js:
  gross=float((runs*j).mean()) if n else None; cap=gross/a if a else None
  row={'id':f'M{pair["id"]+int(j<0):02d}','series':pair['family'],'condition':pair['condition'],'side':'Long' if j>0 else 'Short','hold':h,'signals':n,'disjoint':dd,'batches':int(len(np.unique(pair['batch'][e[idx]]))),'active':dd>=20,'meets_daily_freq':n>=len(pair['mask']),'mde_bp':mde(runs[idxd]),'gross':gross,'capture':cap,'abs_bp':a,'models':{k:{'net':gross-c if n else None,'round_trip_bp':c,'break_even':c/a if a else None,'margin':bool(n and gross>=1.25*c),'capture_pass':bool(a and cap>=refs[k])} for k,c in COSTS.items()}}
  yield row

a=read(); pairs,evidence=features(a); base=len(frame(len(a),max(H))); shift=np.random.default_rng(20261217).choice(np.arange(5,base-4),999,replace=False); out=[]; pc={}; raw_null={}; power={}; opens=a.open.to_numpy(dtype=np.float64)
for h in H:
 e=frame(len(a),h); g=1e4*(opens[e+h]/opens[e]-1); abs_g=np.abs(g); qmax=np.full(999,-np.inf); capmax=qmax.copy(); offsets=(shift*len(g))//base; assert len(set(offsets))==999
 pwr={'mde_bp':mde(g[greedy(e,h)]),'average_abs_bp':float(abs_g.mean()),'unconditional_gross':float(g.mean()),'refs':{k:c/float(abs_g.mean()) for k,c in COSTS.items()}}; power[h]=pwr
 for pair in pairs:
  rows=list(metric(pair,e,h,g,pwr['refs'])); out.extend(rows)
  if not rows[0]['active']:continue
  ix=np.flatnonzero(pair['mask'][e]); idx=(ix[None,:]+offsets[:,None])%len(g); val=g[idx]; ng=np.abs(np.mean(val,axis=1)); nc=ng/np.mean(np.abs(val),axis=1); assert np.isfinite(nc).all(); qmax=np.maximum(qmax,ng); capmax=np.maximum(capmax,nc)
 raw_null[h]=qmax; pc[h]=capmax
jnet=np.max(np.stack(list(raw_null.values())),axis=0); jcap=np.max(np.stack(list(pc.values())),axis=0); winners=[]
for r in out:
 r['p_capture_joint']=pval(r['capture'],jcap) if r['active'] else None; r['p_capture_within']=pval(r['capture'],pc[r['hold']]) if r['active'] else None
 for k,c in r['models'].items():
  cost=COSTS[k]; c['p_net_joint']=pval(c['net'],jnet-cost) if r['active'] else None; c['p_net_within']=pval(c['net'],raw_null[r['hold']]-cost) if r['active'] else None; c['selected']=bool(r['active'] and c['margin'] and c['capture_pass'] and c['p_net_joint']<=.05)
  if c['selected']:winners.append([r['id'],r['hold'],k])
 assert r['models']['historical']['p_net_joint']==r['models']['modern']['p_net_joint']
fz=P/'selection.json'; fz.write_text(json.dumps({'hash':L,'frozen':winners},indent=2)); assert json.loads(fz.read_text())=={'hash':L,'frozen':winners}
val=[]; sensitivity=[]
if winners:
 for test,d,lag in [(val,read(True),0),(sensitivity,a,1)]:
  pset,_=features(d,lag); op=d.open.to_numpy(dtype=np.float64)
  for rid,h,k in winners:
   x=int(rid[1:]); pair=pset[(x-1)//2]; i=1 if x%2 else -1; e=frame(len(d),h); g=1e4*(op[e+h]/op[e]-1)
   r,=metric(pair,e,h,g,power[h]['refs'],(i,)); r['models']={k:r['models'][k]}; c=r['models'][k]; c['economic_reproduced']=bool(r['active'] and c['margin'] and c['capture_pass']); test.append(r)
summary={}
for h in H:
 rows=[r for r in out if r['hold']==h]; active=[r for r in rows if r['active']]; allcap=[r for r in rows if r['capture'] is not None]; summary[h]={'grid':len(rows),'active':len(active),'top_capture':max(allcap,key=lambda r:r['capture']),'top_capture_eligible':max(active,key=lambda r:r['capture']),'top_gross':max(active,key=lambda r:r['gross']),'by_cost':{k:{q:sum(r['models'][k][q]>0 for r in active) for q in ('net','margin','capture_pass','selected')} for k in COSTS}}
family_summary={}
for f in (*SERIES,'CFTC positioning'):
 active=[r for r in out if r['series']==f and r['active']]; family_summary[f]={'active':len(active),'top_gross':max(active,key=lambda r:r['gross']),'top_capture':max(active,key=lambda r:r['capture'])}
result={'lock':L,'geometry':ge,'power':power,'rows':out,'frozen':winners,'validation':val,'validated_sensitivity':sensitivity,'summary':summary,'by_family':family_summary,'timing':evidence,'joint_net':{k:quant(jnet-c) for k,c in COSTS.items()},'joint_capture':quant(jcap),'null':{'net':{k:(jnet-c).tolist() for k,c in COSTS.items()},'capture':jcap.tolist()}}
(P/'results.json').write_text(json.dumps(result,indent=2)); print(json.dumps({k:result[k] for k in ('power','summary','timing','frozen','validation','joint_net')},indent=2))
