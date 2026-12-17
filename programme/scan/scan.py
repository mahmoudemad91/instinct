from pathlib import Path
from datetime import datetime
import json
import numpy as np
import pandas as pd

root=(Path(__file__).resolve().parents[1] / 'data')
settings=[('XAUUSD','time',1,0.66,'$0.66'),('EURUSD','ts',15,.00007,'0.7 pip'),('GBPUSD','ts',15,.0001,'1.0 pip')]
rule_sets={'Momentum':[1,3,5,15,60],'Mean reversion':[1,3,5,15,60],'Breakout':[5,15,60]}
holds=[1,3,5,15,30]; records=[]; splits=[]; sources=[]
for sym,tcol,bar,cost,cost_str in settings:
    p,=root.glob(('XAUUSD_M1_slim_2025_2026*.parquet' if sym=='XAUUSD' else sym+'*.parquet')); d=pd.read_parquet(p)
    rows=len(d); assert d[tcol].is_monotonic_increasing and d[tcol].notna().all()
    dupe=d.loc[d[tcol].duplicated(keep=False)]
    assert len(dupe.drop_duplicates())==dupe[tcol].nunique(), 'Conflicting duplicated bars'
    d=d.drop_duplicates(tcol,keep='first').reset_index(drop=True)
    t=pd.to_datetime(d[tcol]).dt.tz_localize(None)
    dates=t.to_numpy(dtype='datetime64[D]'); step=bar*60*10**9; tns=t.to_numpy(dtype='datetime64[ns]').astype(np.int64)
    assert (np.diff(tns)>0).all() and (tns%step==0).all()
    is_break=np.r_[False,np.diff(tns)!=step]; session=np.cumsum(is_break)
    i_split=len(d)//2; totaldays=int(np.unique(dates).size)
    days1=int(np.unique(dates[:i_split]).size); days2=int(np.unique(dates[i_split:]).size)
    assert (d[['open','high','low','close']]>0).all().all()
    o, hi, lo, c=(d[col].to_numpy(dtype='float64') for col in ('open','high','low','close'))
    assert ((hi>=np.maximum(o,c))&(lo<=np.minimum(o,c))).all()
    sources.append(dict(instrument=sym,file=p.name,raw_bars=rows,duplicate_rows=rows-len(d),bars=len(d),bar_minutes=bar,first=str(t.iloc[0]),last=str(t.iloc[-1]),recorded_days=totaldays,split=str(t.iloc[i_split]),half1_days=days1,half2_days=days2,clock='Broker EET/EEST (UTC label ignored)' if sym=='XAUUSD' else 'UTC',round_trip=cost_str,gaps=int(is_break.sum())))
    sig=np.arange(len(d))
    for family,lookbacks in rule_sets.items():
        for k in lookbacks:
            direction=np.zeros(len(d), dtype=np.int8)
            if family=='Breakout':
                past_high=pd.Series(hi).shift().rolling(k).max().to_numpy()
                past_low=pd.Series(lo).shift().rolling(k).min().to_numpy()
                up=hi>past_high; down=lo<past_low
                direction=up.astype('int8')-down.astype('int8')
            else:
                direction[k:]=np.sign(c[k:]-c[:-k]).astype('int8')
                if family=='Mean reversion': direction*=-1
            for hold in holds:
                row=dict(instrument=sym,family=family,k_bars=k,lookback_min=k*bar,hold_min=hold,trades=None,trades_day=None,gross_bps=None,cost_bps=None,gross_to_cost=None,screen='Not measurable',net_bps=None)
                records.append(row)
                if hold%bar: continue
                h=hold//bar
                j=sig[k:len(d)-h-1]; e=j+1; x=e+h
                eligible=(session[j-k]==session[x])&(direction[j]!=0)
                j,e,x=j[eligible],e[eligible],x[eligible]
                move=(o[x]-o[e])*direction[j]
                gross=10000*move/o[e]; cost_bps=10000*cost/o[e]
                N=len(gross); G=float(gross.mean()); C=float(cost_bps.mean()); ratio=G/C
                clears=bool(ratio>=2)
                row.update(trades=N,trades_day=N/totaldays,gross_bps=G,cost_bps=C,gross_to_cost=ratio,screen='Clears' if clears else 'Cost-screened out')
                # Independent algebraic check on threshold (round trip quoted in price units).
                assert clears == bool(((move-2*cost)/o[e]).mean()>=0)
                if not clears: continue
                row.update(net_bps=float((gross-cost_bps).mean()))
                passes=[]
                for label,cond,days in [('First',x<i_split,days1),('Second',j-k>=i_split,days2)]:
                    g=gross[cond]; co=cost_bps[cond]; n=len(g)
                    if n:
                        gb=float(g.mean()); cb=float(co.mean()); half_ratio=gb/cb; net=float((g-co).mean()); half_clear=(half_ratio>=2 and n/days>=1)
                    else:
                        gb=cb=half_ratio=net=None; half_clear=False
                    splits.append({key:row[key] for key in ['instrument','family','k_bars','lookback_min','hold_min']} | dict(half=label,trades=n,trades_day=n/days,gross_bps=gb,cost_bps=cb,gross_to_cost=half_ratio,net_bps=net,screen='Clears' if half_clear else 'Fails'))
                    passes.append(half_clear)
                row.update(half_split='Pass' if all(passes) else 'Fail')
    del d
assert len(records)==195 and len([r for r in records if r['trades'] is not None])==117
assert len({(r['instrument'],r['family'],r['k_bars'],r['hold_min']) for r in records})==195
assert len(splits)==2*sum(r['screen']=='Clears' for r in records)
for sym,*_ in settings:
    c=[r for r in records if r['instrument']==sym and r['trades'] is not None]
    assert len(c)==(65 if sym=='XAUUSD' else 26)
    print(sym,'count',len(c),'trades/day range',min(r['trades_day'] for r in c),max(r['trades_day'] for r in c),'top ratio',max(c,key=lambda x:x['gross_to_cost']),'clears',sum(r['screen']=='Clears' for r in c))
print(sources); print('splits',splits)
(Path(__file__).resolve().parents[1] / 'scan' / 'results.json').write_text(json.dumps(dict(sources=sources,records=records,splits=splits),indent=2))
