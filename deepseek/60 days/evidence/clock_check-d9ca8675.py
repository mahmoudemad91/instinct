"""Clock validation for the HistData stamp: weekend gap boundaries and the 08:30 ET release minute.
Run after the freeze; no acceptance gate. FX-HORIZON-COST-2026-12-17."""
import numpy as np, pandas as pd, datetime as dt
exec(open('engine.py').read().split("def bars_for")[0])   # reuse is_dst / dst tables

for pair in ['EURUSD','GBPUSD']:
    d=np.load(f"{pair}_m1.npz"); ts=d['ts']; h=d['h']; l=d['l']
    dst=is_dst(ts//86400)
    loc=ts-np.where(dst,4*3600,5*3600)          # stamped local wall clock as seconds
    ldt=pd.DatetimeIndex(pd.to_datetime(loc,unit='s'))
    gaps=np.flatnonzero(np.diff(ts)>20*3600)
    fr=pd.Series([(ldt[i].hour, ldt[i].minute) for i in gaps]).value_counts().head(3)
    su=pd.Series([(ldt[i+1].hour, ldt[i+1].minute) for i in gaps]).value_counts().head(3)
    print(pair,"gaps>20h:",len(gaps),"| Friday last stamps:",dict(fr),"| Sunday open stamps:",dict(su))
    sel=(ts%86400>=12*3600)&(ts%86400<15*3600)   # 08:00-11:00 ET window
    t2=ts[sel]; rng=(h[sel]-l[sel]); l2=loc[sel]; d2=t2//86400
    starts=np.r_[0,np.flatnonzero(np.diff(d2))+1]; counts=np.diff(np.r_[starts,len(d2)])
    idxmax=np.array([s0+int(np.argmax(rng[s0:s0+cn])) for s0,cn in zip(starts,counts)])
    locmax=l2[idxmax]
    dates=pd.DatetimeIndex(pd.to_datetime(t2[starts],unit='s'))
    keep=(dates.dayofweek==4)&(dates.day<=7)      # first Friday of the month
    mins=(locmax[keep]%86400)//60; hh=mins//60; mm=mins%60
    within=((mins>=8*60+29)&(mins<=8*60+31)).mean(); exact=((hh==8)&(mm==30)).mean()
    summer=((hh==8)&(mm==30))[dates[keep].month.isin([5,6,7,8,9])].mean()
    print(f"   NFP months={len(mins)} within 08:29-08:31={within*100:.1f}% exact 08:30={exact*100:.1f}% "
          f"modal={pd.Series(list(zip(hh,mm))).mode().iat[0]} summer exact={summer*100:.1f}%")
