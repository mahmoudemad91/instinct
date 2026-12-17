from pathlib import Path
from hashlib import sha256
from datetime import date,datetime
import json,sys
import pyarrow.dataset as ds
import pandas as pd
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'frontier-m5'))
from geom import greedy
P=Path(__file__).resolve().parent; lock=P/'lock.json'; digest=sha256(lock.read_bytes()).hexdigest(); assert digest==sys.argv[1]
SRC,=(Path(__file__).resolve().parents[1] / 'data').glob('XAUUSD_D1*.parquet'); H=(1,2,3,5); Q=1.6448536269514722+.8416212335729143; kname=('dollar','modern'); cuts={'selection':False,'validation':True}

def geometry(s):
 out={}; n=len(s)
 for h in H:
  e=frame(n,h); dis=greedy(e,h); assert len(dis)==max(0,(n-3)//h); out[h]={'eligible':len(e),'disjoint':len(dis)}
 return {'days':n,'first':str(s[0].date()),'last':str(s[-1].date()),'holds':out}

def frame(n,h): return np.arange(2,n-h)

def features(d):
 o=[]; s=d.index
 def add(i,label,mask,sign):
  sig=np.asarray(np.where(mask,sign,0),np.int8); assert np.isin(sig,[-1,0,1]).all(); o.append((i,label,sig))
 for i,name in enumerate(['Monday','Tuesday','Wednesday','Thursday','Friday']): add(19+2*i,name,s.dayofweek==i,1)
 v=1e4*(d.close/d.open-1); ab=v.abs()
 for i,(label,mask) in enumerate([('10 to <30 bp from session open',(ab>=10)&(ab<30)),('At least 30 bp from session open',ab>=30)]):add(37+2*i,label,mask,np.sign(v))
 hi=d.high.shift(); lo=d.low.shift(); hb=1e4*(d.close/hi-1); lb=1e4*(d.close/lo-1); inside=(hb<0)&(lb>0)
 for i,(label,mask,v) in enumerate([('Inside, within 5 bp of prior high',inside&(hb>=-5),hb),('Inside, within 5 bp of prior low',inside&(lb<=5),lb),('At least 5 bp above prior high',hb>=5,hb),('At least 5 bp below prior low',lb<=-5,lb)]):add(41+2*i,label,mask,np.sign(v))
 for i,m in enumerate((10,25)):
  near=d.close-np.floor(d.close/m+.5)*m; add(49+2*i,f'Within $0.30 of nearest ${m}',(near.abs()<=.3)&(near!=0),np.sign(near))
 assert len(o)==13; return o

def subset(validation):
 fld=ds.field('date'); typ=ds.dataset(str(SRC),format='parquet').schema.field('date').type; datev=date(2023,1,1) if 'date' in str(typ) else ('2023-01-01' if 'string' in str(typ) else datetime(2023,1,1)); q=fld>=datev if validation else fld<datev
 d=ds.dataset(str(SRC),format='parquet').to_table(filter=q).to_pandas(); d.index=pd.to_datetime(d.pop('date')); d=d.astype('float64'); assert (d.index.year>=2023 if validation else d.index.year<=2022).all(); assert np.isfinite(d.to_numpy()).all() and (d.to_numpy()>0).all(); return d

def pval(x,a):return float((1+sum(a>=x))/(len(a)+1))
def quant(a):return dict(low=float(a.min()),p50=float(np.quantile(a,.5)),p95=float(np.quantile(a,.95)),high=float(a.max()))
def mde(x):return float(Q*np.std(x,ddof=1)/np.sqrt(len(x))) if len(x)>1 else None

def grid(d,hold,ref=None,only=None):
 o=d.open.to_numpy(); e=frame(len(d),hold); gg=1e4*(o[e+hold]/o[e]-1); aa=np.abs(gg); costs=(1e4*.66/o[e],np.full(len(e),1.95)); frame_power={'drift_bp':float(gg.mean()),'mde_bp':mde(gg[greedy(e,hold)]),'abs_bp':float(aa.mean()),'cost':{k:float(v.mean()) for k,v in zip(kname,costs)}}
 frame_power['reference']={k:v/frame_power['abs_bp'] for k,v in frame_power['cost'].items()}; ref=frame_power['reference'] if ref is None else ref; rows=[]; arrays={}
 for idx,label,sg in features(d):
  if only is not None and idx not in only and idx+1 not in only:continue
  sig=sg[e-1]; nz=np.flatnonzero(sig); n=len(nz); picks=greedy(e[nz],hold); active=len(picks)>=20; arrays[idx]=(sig,nz)
  for j,direction in enumerate(('Long','Short') if idx<37 else ('Away','Toward')):
   if only is not None and idx+j not in only:continue
   g=float((gg[nz]*sig[nz]*(-1)**j).mean()) if n else None; a=float(aa[nz].mean()) if n else None; capt=g/a if a else None
   cs={}
   for k,c in zip(kname,costs):
    if only is not None and k not in only[idx+j]:continue
    cb=float(c[nz].mean()) if n else None; cs[k]={'cost':cb,'net':g-cb if n else None,'cost_capture':cb/a if a else None,'margin':bool(n and g>=1.25*cb),'capture_pass':bool(a and capt>=ref[k])}
   rows.append({'id':idx+j,'condition':label,'side':direction,'hold':hold,'signals':n,'disjoint':len(picks),'active':active,'passes_original_frequency':n>=len(d),'gross':g,'abs_bp':a,'capture':capt,'mde_bp':mde((gg[nz]*sig[nz])[picks]),'costs':cs})
 return rows,arrays,frame_power,gg,aa

s=pd.DatetimeIndex(pd.to_datetime(pd.read_parquet(SRC,columns=['date']).date)); assert s.is_monotonic_increasing and not s.has_duplicates and len(s)==2836
geo={k:geometry(s[(s.year>=2023)==v]) for k,v in cuts.items()}; (P/'geometry.json').write_text(json.dumps(geo,indent=2)); print('POWER GEOMETRY',json.dumps(geo),flush=True)
a=subset(False); base=min(len(frame(len(a),h)) for h in H); dr=np.random.default_rng(20261217).choice(np.arange(5,base-4),999,replace=False); allnet={k:[] for k in kname}; allcap=[]; power={}; out=[]
for h in H:
 rows,arr,pw,gg,aa=grid(a,h); out+=rows; power[h]=pw; rmap={r['id']:r for r in rows}; offs=dr*len(gg)//base; assert len(set(offs))==999
 ns={k:np.full(999,-np.inf) for k in kname}; ca=np.full(999,-np.inf)
 for i,(sig,nz) in arr.items():
  if not rmap[i]['active']:continue
  ix=(nz[np.newaxis,:]+offs[:,np.newaxis])%len(gg); gross=(gg[ix]*sig[nz]).mean(axis=1); den=aa[ix].mean(axis=1); assert (den>0).all(); ca=np.maximum(ca,abs(gross)/den)
  for k in kname: ns[k]=np.maximum(ns[k],abs(gross)-rmap[i]['costs'][k]['cost'])
 for k in kname: allnet[k].append(ns[k]);
 allcap.append(ca)
 for r in rows:
  r['p_capture_within']=pval(r['capture'],ca) if r['active'] else None
  for k in kname:r['costs'][k]['p_net_within']=pval(r['costs'][k]['net'],ns[k]) if r['active'] else None
jointnet={k:np.max(v,axis=0) for k,v in allnet.items()}; jointcap=np.max(allcap,axis=0); maxcost=np.max(list(jointnet.values()),axis=0); frozen=[]
for r in out:
 r['p_capture']=pval(r['capture'],jointcap) if r['active'] else None
 for k,c in r['costs'].items():
  c['p_net']=pval(c['net'],jointnet[k]) if r['active'] else None; c['p_net_both_costs']=pval(c['net'],maxcost) if r['active'] else None; c['advances']=bool(r['active'] and c['margin'] and c['capture_pass'] and c['p_net']<=.05)
  if c['advances']:frozen.append([r['id'],r['hold'],k])
freeze=P/'frozen.json'; freeze.write_text(json.dumps({'lock':digest,'rules':frozen},indent=2)); check=json.loads(freeze.read_text()); assert check=={'lock':digest,'rules':frozen}
val=[]
if frozen:
 b=subset(True)
 for h in H:
  only={i:{k for ii,hh,k in frozen if ii==i and h==hh} for i,hh,_ in frozen if h==hh}
  if not only:continue
  rows,*_=grid(b,h,ref=power[h]['reference'],only=only)
  for r in rows:
   for k,c in r['costs'].items():c['validated']=r['active'] and c['margin'] and c['capture_pass']
  val+=rows
summ={}
for h in H:
 rr=[r for r in out if r['hold']==h and r['signals']]; eligible=[r for r in rr if r['active']]; summ[h]={'measured':len(rr),'in_null':len(eligible),'largest_capture':max(rr,key=lambda r:r['capture']),'best_eligible_capture':max(eligible,key=lambda r:r['capture']),'dollar_best_net':max(eligible,key=lambda r:r['costs']['dollar']['net']),'modern_best_net':max(eligible,key=lambda r:r['costs']['modern']['net']),'by_cost':{k:{a:sum((r['costs'][k][a]>0) for r in eligible) for a in ('net','margin','capture_pass','advances')} for k in kname}}
output={'geometry':geo,'power':power,'selection':frozen,'validation':val,'joint_net':{k:quant(v) for k,v in jointnet.items()},'joint_capture':quant(jointcap),'summary':summ,'rows':out,'null':{**{k:v.tolist() for k,v in jointnet.items()},'capture':jointcap.tolist()},'hash':digest}; (P/'results.json').write_text(json.dumps(output,indent=2)); print(json.dumps({k:output[k] for k in ['power','selection','validation','joint_net','joint_capture','summary']},indent=2))
