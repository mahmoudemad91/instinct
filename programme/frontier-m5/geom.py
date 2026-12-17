from pathlib import Path
import pandas as pd
import numpy as np
from datetime import timezone,timedelta
P=Path(__file__).resolve().parent; GOLD,=(Path(__file__).resolve().parents[1] / 'data').glob('XAUUSD_M5*.parquet'); SPX,=(Path(__file__).resolve().parents[1] / 'data').glob('SPXUSD_M5*.parquet'); BASE=timezone(timedelta(hours=-5)); STEP=300_000_000_000; HOLDS=(24,48,144,288)
def index(p):
    s=pd.DatetimeIndex(pd.read_parquet(p,columns=['ts']).ts); assert s.is_monotonic_increasing and not s.has_duplicates and (s.asi8%STEP==0).all(); return s

def frames(s,holds=HOLDS):
    runs=np.diff(np.r_[0,np.flatnonzero(np.diff(s.asi8)!=STEP)+1,len(s)]); seg=np.cumsum(np.r_[True,np.diff(s.asi8)!=STEP]); out={}
    for h in holds:
        e=np.arange(2,len(s)-h); e=e[seg[e-2]==seg[e+h]]; assert len(e)==np.maximum(runs-h-2,0).sum()
        assert (s[e+h]-s[e]==pd.Timedelta(minutes=5*h)).all(); out[h]=e
    return out,runs

def greedy(e,h):
    q=[]; end=-1
    for i,k in enumerate(e):
        if k>=end: q.append(i); end=k+h
    return np.asarray(q,dtype=np.int64)

def geometry(s):
    d,r=frames(s); result={}
    for h,e in d.items():
        n=len(greedy(e,h)); assert n==np.maximum(0,(r-3)//h).sum(); result[5*h]={'eligible':len(e),'disjoint':n}
    return dict(first=str(s[0]),last=str(s[-1]),bars=len(s),days=s.normalize().nunique(),longest_continuous_min=5*(int(r.max())-1),holds=result)

if __name__=='__main__':
    import json
    s=index(GOLD); o={'selection':geometry(s[s.year<=2022]),'validation':geometry(s[s.year>=2023]),'by_year':{y:geometry(s[s.year==y]) for y in range(2015,2026)}}; (P/'geometry.json').write_text(json.dumps(o,indent=2)); print(json.dumps({k:o[k] for k in ('selection','validation')},indent=2))
