import os,io,zipfile,sys
import numpy as np,pandas as pd
from zoneinfo import ZoneInfo
HIST='/workspace/data/hist'; OUT='/workspace/data/bars'; os.makedirs(OUT,exist_ok=True)
NY=ZoneInfo('America/New_York'); LDN=ZoneInfo('Europe/London')
def year_df(pair,y):
    p=os.path.join(HIST,'%s_%d.zip'%(pair,y))
    if not os.path.exists(p): return None
    z=zipfile.ZipFile(p); csv=[n for n in z.namelist() if n.lower().endswith('.csv')][0]
    d=pd.read_csv(io.BytesIO(z.read(csv)),sep=';',header=None,names=['stamp','o','h','l','c','v'],dtype={'stamp':str})
    d['t']=pd.to_datetime(d.stamp,format='%Y%m%d %H%M%S').dt.tz_localize(NY).dt.tz_convert(LDN)
    return d.set_index('t')[['o','h','l','c']]
def build(pair):
    parts={'4h':[],'30min':[]}
    for y in range(2010,2026):
        d=year_df(pair,y)
        if d is None or len(d)==0: print(pair,y,'missing'); continue
        for tf in parts:
            parts[tf].append(d.resample(tf,label='left',closed='left').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna())
    for tf,fr in parts.items():
        x=pd.concat(fr).sort_index(); x=x[~x.index.duplicated()]
        x.to_pickle(os.path.join(OUT,'%s_%s.pkl'%(pair,tf)))
        print(pair,tf,len(x),str(x.index[0])[:16],str(x.index[-1])[:16],flush=True)
for p in sys.argv[1].split(','): build(p)
