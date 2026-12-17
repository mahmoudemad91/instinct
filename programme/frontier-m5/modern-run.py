from pathlib import Path
from hashlib import sha256
import json
import numpy as np
import pandas as pd
from scipy.fft import rfft, irfft, next_fast_len

from geom import P,GOLD,BASE,index,frames,greedy
import pyarrow.dataset as ds
from datetime import datetime
lock=P/'preregister.json'; lock_hash=sha256(lock.read_bytes()).hexdigest(); assert lock_hash=='8ed66f1843172345c3239f5ffdf92e2bbc4aec6192d5cdc8c4b81cfe3e99469c'
assert sha256((Path(__file__).resolve().parents[1] / 'frontier' / 'preregister.json').read_bytes()).hexdigest()==json.loads(lock.read_text())['parent_sha256']
assert sha256((P/'modern-lock.json').read_bytes()).hexdigest()=='10ea5d725cc574598a81453441e253e7c0e18f39f706db02aade40d8a4fbb8a8'
HOLDS=(120,240,720,1440)

def get_split(training,keep=None):
    cut=datetime(2023,1,1); field=ds.field('ts'); predicates=(field<cut) if training else (field>=cut)
    d=ds.dataset(str(GOLD),format='parquet').to_table(filter=predicates).to_pandas().set_index('ts').astype('float64'); s=d.index
    assert (s.year<=2022 if training else s.year>=2023).all()
    dt=s.normalize(); tod=s+pd.Timedelta(minutes=5); localized=tod.tz_localize(BASE)
    days=dt.nunique(); spans={5*h:e for h,e in frames(s)[0].items()}; o=d.open.to_numpy()
    g={h:(o[e+h//5]/o[e]-1.)*1e4 for h,e in spans.items() if keep is None or h in {h for hs in keep.values() for h in hs}}; cost={h:np.full(len(spans[h]),1.95) for h in g}
    out=[]; seen=set(); rid=0
    def add(family,label,mask,direction,labels):
        nonlocal rid
        if (family,label) in seen: raise ValueError(label)
        seen.add((family,label)); a=np.asarray(np.where(mask,direction,0),dtype=np.int8); assert np.isin(a,[-1,0,1]).all()
        for multiplier,v in zip([1,-1],labels):
            rid+=1; ident=f'R{rid:02d}'
            if keep is None or ident in keep: out.append(dict(id=ident,family=family,condition=label.replace('broker day','source day'),direction=v,signal=a*multiplier))
    for name,zone,hour,minu in [('Tokyo','Asia/Tokyo',9,0),('London','Europe/London',8,0),('New York','America/New_York',8,30)]:
        local=localized.tz_convert(zone); minutes=np.asarray(local.hour*60+local.minute)-(hour*60+minu)
        for lo,hi in [(-15,0),(0,15),(15,30)]: add('Session opens',f'{name} {hour:02d}:{minu:02d} local [{lo:+d},{hi:+d}) min',(minutes>=lo)&(minutes<hi),1,['Long','Short'])
    for dow,name in enumerate(['Monday','Tuesday','Wednesday','Thursday','Friday']): add('Day of week',name,tod.dayofweek==dow,1,['Long','Short'])
    rid+=8
    day_open=d.open.groupby(dt).transform('first'); v=1e4*(d.close/day_open-1); av=v.abs()
    for cond,mask in [('10 to <30 bp from broker day open',(av>=10)&(av<30)),('At least 30 bp from broker day open',av>=30)]: add('Day open distance',cond,mask,np.sign(v),['Away','Toward'])
    pr=d.groupby(dt).agg(hi=('high','max'),lo=('low','min')).shift(); high=pr.hi.reindex(dt).to_numpy(); low=pr.lo.reindex(dt).to_numpy()
    hb=1e4*(d.close.to_numpy()/high-1); lb=1e4*(d.close.to_numpy()/low-1); ins=(hb<0)&(lb>0)
    for cond,mask,leveldiff in [('Inside, within 5 bp of prior high',ins&(hb>=-5),hb),('Inside, within 5 bp of prior low',ins&(lb<=5),lb),('At least 5 bp above prior high',hb>=5,hb),('At least 5 bp below prior low',lb<=-5,lb)]: add('Prior day range',cond,mask,np.sign(leveldiff),['Away','Toward'])
    for level in (10,25):
        near=d.close-np.floor(d.close/level+.5)*level; add('Round level',f'Within $0.30 of nearest ${level}',(near.abs()<=.3)&(near!=0),np.sign(near),['Away','Toward'])
    assert rid==52
    if training:
        assert len(out)==44
        for i in range(0,len(out),2): assert np.array_equal(out[i]['signal'],-out[i+1]['signal'])
    context=dict(split='2015-2022' if training else '2023-2025',first=str(s[0]),last=str(s[-1]),bars=len(s),days=days)
    return s,context,out,spans,g,cost


def stats(rule,h,spans,g,cost,context,ref):
    e=spans[h]; sig=rule['signal'][e-1]; mask=sig!=0; n=int(mask.sum()); freq=n/context['days']; meta={k:v for k,v in rule.items() if k!='signal'} | dict(hold=h,signals=n,signals_day=freq,frequent=freq>=1)
    if not n:
        return meta | dict(status='Not measurable' if len(e)==0 else 'No signals',disjoint=0,gross_bps=None,cost_bps=None,net_bps=None,abs_bps=None,capture=None,cost_capture=None,gross_to_cost=None,margin=False,capture_pass=False)
    forward=g[h][mask]; values=forward*sig[mask]; c=cost[h][mask]; gb=float(values.mean()); cb=float(c.mean()); ab=float(np.abs(forward).mean())
    pick=greedy(e[mask],h//5); qmde=float(q*np.std(values[pick],ddof=1)/np.sqrt(len(pick))) if len(pick)>1 else None
    return meta | dict(status='Measured',disjoint=len(pick),conditional_mde_bps=qmde,gross_bps=gb,cost_bps=cb,net_bps=gb-cb,abs_bps=ab,capture=gb/ab,cost_capture=cb/ab,gross_to_cost=gb/cb,margin=gb/cb>=1.25,capture_pass=gb/ab>=ref)

def pvalue(observed,dist): return float((1+np.sum(dist>=observed))/(len(dist)+1))

def distinfo(o): return dict(mean=float(np.mean(o)),p025=float(np.quantile(o,.025)),p50=float(np.quantile(o,.5)),p95=float(np.quantile(o,.95)),p975=float(np.quantile(o,.975)),low=float(np.min(o)),high=float(np.max(o)))

geo=json.loads((P/'geometry.json').read_text()); ge25=geo['selection']; ge26=geo['validation']; print('TIMESTAMP GEOMETRY',json.dumps([ge25,ge26],indent=2),flush=True)
s,D,rules,span,g,cost=get_split(True)
q=1.6448536269514722+.8416212335729143
power={}; reference={}
for h in HOLDS:
    pick=greedy(span[h],h//5); n=len(pick)
    if n<2:
        power[h]=dict(status='Not measurable',sd_bps=None,mde_bps=None,mde_capture=None,margin_bps=None); reference[h]=None
        continue
    abs_bps=float(np.abs(g[h]).mean()); cost_bps=float(cost[h].mean()); ref=cost_bps/abs_bps
    sd=float(np.std(g[h][pick],ddof=1)); mde=q*sd/np.sqrt(n)
    reference[h]=ref
    power[h]=dict(status='Underpowered at cost' if mde>cost_bps else 'Best-case MDE below cost',sd_bps=sd,mde_bps=float(mde),mde_capture=float(mde/abs_bps),margin_bps=1.25*cost_bps,average_abs_bps=abs_bps,cost_bps=cost_bps,reference_capture=ref,below_margin=bool(mde<=1.25*cost_bps))
rows=[stats(r,h,span,g,cost,D,reference[h]) for h in HOLDS for r in rules]
assert len(rows)==176
rmap={(r['id'],r['hold']):r for r in rows}; active=[h for h in HOLDS if any(r['hold']==h and r['frequent'] for r in rows)]
assert active
base=min(len(span[h]) for h in active); draw=np.random.default_rng(20261217).choice(np.arange(1440,base-1439,dtype=np.int64),999,replace=False)
offsets={h:(draw*len(span[h]))//base for h in active}; assert all(len(np.unique(v))==999 and min(v)>=1440 and max(v)<=len(span[h])-1440 for h,v in offsets.items())
max_net={h:np.full(len(draw),-np.inf) for h in active}; max_cap={h:np.full(len(draw),-np.inf) for h in active}
for h in active:
    e=span[h]; n=len(e); gg=g[h]; aa=np.abs(gg); g_fft=rfft(gg,workers=2); a_fft=rfft(aa,workers=2)
    for i in range(0,len(rules),2):
        rule=rules[i]; net_row=rmap[(rule['id'],h)]; neg_row=rmap[(rules[i+1]['id'],h)]
        assert net_row['frequent']==neg_row['frequent']
        if not net_row['frequent']: continue
        sig=rule['signal'][e-1]; nz_idx=np.flatnonzero(sig); nz=len(nz_idx); assert net_row['signals']==nz
        num=irfft(np.conj(rfft(sig.astype('float64'),workers=2))*g_fft,n=n,workers=2)/nz
        den=irfft(np.conj(rfft(np.abs(sig).astype('float64'),workers=2))*a_fft,n=n,workers=2)/nz
        for off in [0,*[int(offsets[h][i]) for i in [0,499,998]]]:
            ii=(nz_idx+off)%n
            assert np.isclose(np.mean(sig[nz_idx]*gg[ii]),num[off],rtol=1e-9,atol=1e-10)
            assert np.isclose(np.mean(aa[ii]),den[off],rtol=1e-9,atol=1e-10)
        assert (den>0).all()
        off=offsets[h]; max_net[h]=np.maximum(max_net[h],np.abs(num[off])-net_row['cost_bps']); max_cap[h]=np.maximum(max_cap[h],np.abs(num[off])/den[off]);
joint_net=np.max(np.vstack([max_net[h] for h in active]),axis=0); joint_cap=np.max(np.vstack([max_cap[h] for h in active]),axis=0)
qualified=[]
for r in rows:
    r['p_joint_net']=pvalue(r['net_bps'],joint_net) if r['frequent'] else None
    r['p_joint_capture']=pvalue(r['capture'],joint_cap) if r['frequent'] else None
    r['selected']=bool(r['frequent'] and r['margin'] and r['capture_pass'] and r['p_joint_net']<=.05)
    if r['selected']: qualified.append((r['id'],r['hold']))
(P/'modern-frozen-selection.json').write_text(json.dumps({'prereg_sha256':lock_hash,'selected':qualified},indent=2))
val=[]
if qualified:
    frozen=json.loads((P/'modern-frozen-selection.json').read_text()); assert frozen['prereg_sha256']==lock_hash and frozen['selected']==[list(x) for x in qualified]
    keep={}
    for key,h in qualified: keep.setdefault(key,set()).add(h)
    ss,D26,rules26,sp26,g26,cost26=get_split(False,keep); rules26={r['id']:r for r in rules26}
    for key,h in qualified:
        r=stats(rules26[key],h,sp26,g26,cost26,D26,reference[h]); r['validated']=r['frequent'] and r['margin'] and r['capture_pass']; val.append(r)
summary={}
for h in HOLDS:
    cells=[r for r in rows if r['hold']==h and r['status']=='Measured']; frequent=[r for r in cells if r['frequent']]; bestcap=max(cells,key=lambda r:r['capture'],default=None); bestnet=max(frequent,key=lambda r:r['net_bps'],default=None)
    summary[h]=dict(measured=len(cells),frequency_eligible=len(frequent),best_capture=bestcap,best_net=bestnet,net_positive=sum(r['net_bps']>0 for r in frequent),gross_margin=sum(r['margin'] for r in frequent),capture_eligible=sum(r['capture_pass'] for r in frequent),null_net=distinfo(max_net[h]) if h in active else None,null_capture=distinfo(max_cap[h]) if h in active else None)
    if bestcap and bestcap['frequent']: summary[h]['best_pcap_within']=pvalue(bestcap['capture'],max_cap[h])
null_rows=[dict(replica=i+1,normalized_offset=float(draw[i]/base),best_joint_net=float(joint_net[i]),best_joint_capture=float(joint_cap[i]))|{str(h):dict(offset=int(offsets[h][i]),net=float(max_net[h][i]),capture=float(max_cap[h][i])) for h in active} for i in range(len(draw))]
output=dict(geometry_selection=ge25,geometry_validation=ge26,geometry_by_year=geo['by_year'],power=power,reference=reference,results=rows,summary=summary,joint_net=distinfo(joint_net),joint_capture=distinfo(joint_cap),null=null_rows,validated=val,prereg_sha256=lock_hash)
(P/'modern-results.json').write_text(json.dumps(output,indent=2)); print(json.dumps({k:output[k] for k in ('power','summary','joint_net','joint_capture','validated')},indent=2))
