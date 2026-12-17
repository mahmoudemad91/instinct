from pathlib import Path
from hashlib import sha256
import json
import numpy as np
import pandas as pd
from scipy.fft import rfft, irfft, next_fast_len

P=Path(__file__).resolve().parent; lock=P/'preregister.json'; lock_hash=sha256(lock.read_bytes()).hexdigest(); assert lock_hash=='9bb478aef32b920cf56b7a4759f70450785072a8d1ac352cf35068ff4c729b91'
p,=(Path(__file__).resolve().parents[1] / 'data').glob('XAUUSD_M1_slim_2025_2026*.parquet'); raw=pd.read_parquet(p)
assert raw.time.is_monotonic_increasing
assert len(raw[raw.time.duplicated(False)].drop_duplicates())==raw[raw.time.duplicated(False)].time.nunique()
raw=raw.drop_duplicates('time').reset_index(drop=True); assert len(raw)==671632
raw['time']=raw['time'].dt.tz_localize(None)
BASE='Europe/Helsinki'; HOLDS=[30,15]

def get_year(year):
    d=raw[raw.time.dt.year.eq(year)].set_index('time').sort_index().astype('float64'); s=d.index; ns=s.asi8
    if s.tz_localize(BASE,ambiguous='NaT',nonexistent='NaT').isna().any(): raise ValueError('Check broker DST clock assumptions')
    dt=s.normalize(); tod=s+pd.Timedelta(minutes=1); localized=tod.tz_localize(BASE,ambiguous='NaT',nonexistent='NaT'); assert not localized.isna().any()
    days=s.normalize().nunique(); gap=np.r_[True,np.diff(ns)!=60_000_000_000]; block=np.cumsum(gap); block=pd.Series(block,index=s);
    prev=d.close.shift(); diff=d.close.diff(); follow=np.sign(diff).fillna(0).where(~gap,0).astype('int8')
    sign5=np.sign(d.close.diff(5)).fillna(0).where(block.eq(block.shift(5)),0).astype('int8')
    o=d.open.to_numpy(); e=np.arange(1,len(s)-30); sig=e-1; keep=(sig>0)&(block.to_numpy()[np.maximum(0,sig-1)]==block.to_numpy()[e+30]); sig=sig[keep]; e=e[keep]; n=len(e)
    assert (s[e]-s[sig]==pd.Timedelta(minutes=1)).all()
    assert (s[e+30]-s[e]==pd.Timedelta(minutes=30)).all()
    g={h:(o[e+h]/o[e]-1.)*1e4 for h in HOLDS}; cost=.66/o[e]*1e4
    out=[]; seen=set()
    def add(family,label,mask,direction,labels):
        if (family,label) in seen: raise ValueError(label)
        seen.add((family,label)); a=np.asarray(np.where(mask,direction,0),dtype=np.int8)[sig]; assert np.isin(a,[-1,0,1]).all()
        for multiplier,v in zip([1,-1],labels): out.append(dict(id=f'R{len(out)+1:02d}',family=family,condition=label,direction=v,signal=a*multiplier))
    for name,zone,hour,minu in [('Tokyo','Asia/Tokyo',9,0),('London','Europe/London',8,0),('New York','America/New_York',8,30)]:
        local=localized.tz_convert(zone); minutes=np.asarray(local.hour*60+local.minute)-(hour*60+minu)
        for lo,hi in [(-15,0),(0,15),(15,30)]: add('Session opens',f'{name} {hour:02d}:{minu:02d} local [{lo:+d},{hi:+d}) min',(minutes>=lo)&(minutes<hi),1,['Long','Short'])
    for dow,name in enumerate(['Monday','Tuesday','Wednesday','Thursday','Friday']): add('Day of week',name,tod.dayofweek==dow,1,['Long','Short'])
    tr=pd.concat([d.high-d.low,(d.high-prev).abs(),(d.low-prev).abs()],axis=1).max(axis=1).where(~gap)
    atr_rank=lambda v: v.dropna().rolling(1440,min_periods=1440).rank(method='average',pct=True).reindex(s)
    atr=tr.rolling(15,min_periods=15).mean(); ara=atr_rank(atr)
    add('ATR','ATR(15) bottom 20%',ara<=.2,sign5,['Follow 5-bar move','Fade 5-bar move']); add('ATR','ATR(15) top 20%',ara>=.8,sign5,['Follow 5-bar move','Fade 5-bar move']);
    ra=((d.high.rolling(15).max()-d.low.rolling(15).min())/d.close).where(block.eq(block.shift(14))); ranks=atr_rank(ra)
    for q in (.1,.2): add('Compression',f'15-bar range bottom {q:.0%}',ranks<=q,sign5,['Follow 5-bar move','Fade 5-bar move'])
    day_open=d.open.groupby(dt).transform('first'); v=1e4*(d.close/day_open-1); av=v.abs()
    for cond,mask in [('10 to <30 bp from broker day open',(av>=10)&(av<30)),('At least 30 bp from broker day open',av>=30)]: add('Day open distance',cond,mask,np.sign(v),['Away','Toward'])
    pr=d.groupby(dt).agg(hi=('high','max'),lo=('low','min')).shift(); high=pr.hi.reindex(dt).to_numpy(); low=pr.lo.reindex(dt).to_numpy()
    hb=1e4*(d.close.to_numpy()/high-1); lb=1e4*(d.close.to_numpy()/low-1); ins=(hb<0)&(lb>0)
    for cond,mask,leveldiff in [('Inside, within 5 bp of prior high',ins&(hb>=-5),hb),('Inside, within 5 bp of prior low',ins&(lb<=5),lb),('At least 5 bp above prior high',hb>=5,hb),('At least 5 bp below prior low',lb<=-5,lb)]: add('Prior day range',cond,mask,np.sign(leveldiff),['Away','Toward'])
    for level in (10,25):
        near=d.close-np.floor(d.close/level+.5)*level; add('Round level',f'Within $0.30 of nearest ${level}',(near.abs()<=.3)&(near!=0),np.sign(near),['Away','Toward'])
    prevsign=follow.shift(fill_value=0); st=follow.groupby(follow.ne(prevsign).cumsum()).cumcount()+1; st=st.where(follow.ne(0),0)
    for label,mask in [('3 to 4 close moves in a row',(st>=3)&(st<=4)),('At least 5 close moves in a row',st>=5)]: add('Streak',label,mask,follow,['Follow streak','Fade streak'])
    baseline=d.tick_volume.shift().rolling(60,min_periods=60).median().where(block.eq(block.shift(60))); spike=d.tick_volume/baseline; spike=spike.where(baseline>0)
    for label,mask in [('2 to <3 times trailing tick median',(spike>=2)&(spike<3)),('At least 3 times trailing tick median',spike>=3)]: add('Tick spike',label,mask,sign5,['Follow 5-bar move','Fade 5-bar move'])
    assert len(out)==60
    for i in range(0,len(out),2): assert np.array_equal(out[i]['signal'],-out[i+1]['signal'])
    context=dict(year=year,first=str(s[0]),last=str(s[-1]),bars=len(d),days=days,eligible=n,unconditional_abs_bps={h:float(np.abs(g[h]).mean()) for h in HOLDS},cost_bps=float(cost.mean()))
    return context,out,g,cost

def stats(rule,h,d,g,cost):
    sig=rule['signal']; mask=sig!=0; n=int(mask.sum()); assert n>0
    forward=g[h][mask]; values=forward*sig[mask]; c=cost[mask]
    gb=float(values.mean()); cb=float(c.mean()); absolute=float(np.abs(forward).mean()); frequency=n/d['days']
    return {k:v for k,v in rule.items() if k!='signal'} | dict(hold=h,signals=n,signals_day=frequency,gross_bps=gb,cost_bps=cb,net_bps=gb-cb,abs_bps=absolute,capture=gb/absolute,cost_capture=cb/absolute,gross_to_cost=gb/cb,frequent=frequency>=1,margin=gb/cb>=1.25,capture_pass=bool(h==15 or gb/absolute>=.124))

def pvalue(observed,dist): return float((1+np.sum(dist>=observed))/(len(dist)+1))

def distinfo(o):
    return dict(mean=float(np.mean(o)),p025=float(np.quantile(o,.025)),p50=float(np.quantile(o,.5)),p95=float(np.quantile(o,.95)),p975=float(np.quantile(o,.975)),low=float(np.min(o)),high=float(np.max(o)))

D,rules,g,cost=get_year(2025); n=D['eligible']; rng=np.random.default_rng(20261217); offsets=rng.choice(np.arange(1440,n-1439,dtype=np.int64),999,replace=False); assert len(np.unique(offsets))==999
rows=[stats(r,h,D,g,cost) for h in HOLDS for r in rules]
assert len(rows)==120 and len({(r['id'],r['hold']) for r in rows})==120
scale={h:rfft(g[h],workers=2) for h in HOLDS}; maxima={h:np.full(len(offsets),-np.inf) for h in HOLDS}; rmap={(s['id'],s['hold']):s for s in rows}
for i in range(0,len(rules),2):
    r=rules[i]; neg=rules[i+1]
    if not rmap[(r['id'],30)]['frequent']: continue
    sig=r['signal']; fft=np.conj(rfft(sig.astype(np.float64),workers=2)); nz=int(np.count_nonzero(sig))
    for h in HOLDS:
        corr=irfft(fft*scale[h],n=n,workers=2)/nz
        for off in [0,int(offsets[0]),int(offsets[len(offsets)//2]),int(offsets[-1])]:
            check_idx=np.flatnonzero(sig); brute=np.mean(sig[check_idx]*g[h][(check_idx+off)%n]); assert abs(brute-corr[off])<1e-10,(r['id'],h,off,brute,corr[off])
        cb=rmap[(r['id'],h)]['cost_bps']; maxima[h]=np.maximum(maxima[h],np.abs(corr[offsets])-cb)
joint=np.maximum(maxima[30],maxima[15]); summary={}
for h in HOLDS:
    hs=[r for r in rows if r['hold']==h and r['frequent']]; best=max(hs,key=lambda r:r['net_bps']); summary[h]=dict(frequency_eligible=len(hs),best=best,max_capture=max(hs,key=lambda r:r['capture']),null=distinfo(maxima[h]),p_within=pvalue(best['net_bps'],maxima[h]),p_joint=pvalue(best['net_bps'],joint),net_positive=sum(r['net_bps']>0 for r in hs),gross_margin=sum(r['margin'] for r in hs),capture_qualified=sum(r['capture_pass'] for r in hs))
qualified=[]
for r in rows:
    r['p_joint']=pvalue(r['net_bps'],joint) if r['frequent'] else None
    r['selected']=r['frequent'] and r['margin'] and r['capture_pass'] and r['p_joint']<=.05
    if r['selected']: qualified.append((r['id'],r['hold']))
(P/'frozen-selection.json').write_text(json.dumps({'prereg_sha256':lock_hash,'selected':qualified,'summary':summary},indent=2))
val=[]; D26=None
if qualified:
    D26,rules26,g26,cost26=get_year(2026); rules26={r['id']:r for r in rules26}
    for rule,h in qualified:
        r=stats(rules26[rule],h,D26,g26,cost26); r['validated']=r['frequent'] and r['margin'] and r['capture_pass']; val.append(r)
null_rows=[dict(replica=i+1,offset=int(off),best_30_bps=float(maxima[30][i]),best_15_bps=float(maxima[15][i]),best_joint_bps=float(joint[i])) for i,off in enumerate(offsets)]
an=dict(training=D,validation=D26,results=rows,summary=summary,joint=distinfo(joint),null=null_rows,validated=val,prereg_sha256=lock_hash)
(P/'results.json').write_text(json.dumps(an,indent=2)); print(json.dumps({key:an[key] for key in ['training','summary','validated','joint']},indent=2))
