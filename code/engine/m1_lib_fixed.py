import os, io, zipfile, functools
import pandas as pd
from zoneinfo import ZoneInfo
HIST='/downloads/data/hist'
@functools.lru_cache(maxsize=4)
def _load(pair, years):
    fr=[]
    for y in years:
        p=os.path.join(HIST,'%s_%d.zip'%(pair,y))
        if not os.path.exists(p): continue
        z=zipfile.ZipFile(p); csv=[n for n in z.namelist() if n.lower().endswith('.csv')][0]
        d=pd.read_csv(io.BytesIO(z.read(csv)),sep=';',header=None,names=['stamp','o','h','l','c','v'],dtype={'stamp':str})
        d['t']=pd.to_datetime(d.stamp,format='%Y%m%d %H%M%S').dt.tz_localize(ZoneInfo('America/New_York')).dt.tz_convert(ZoneInfo('Europe/London'))
        fr.append(d[['t','o','h','l','c']])
    x=pd.concat(fr).sort_values('t').drop_duplicates('t').set_index('t')
    return x[['o','h','l','c']]
def load(pair, years):
    return _load(pair, tuple(years)).copy()
