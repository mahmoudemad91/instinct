import os,io,zipfile,functools
import numpy as np, pandas as pd
from zoneinfo import ZoneInfo
HIST='/workspace/data/hist'
NY=ZoneInfo('America/New_York'); LDN=ZoneInfo('Europe/London')
@functools.lru_cache(maxsize=6)
def load_m1(pair,years):
    fr=[]
    for y in years:
        p=os.path.join(HIST,'%s_%d.zip'%(pair,y))
        if not os.path.exists(p) or not zipfile.is_zipfile(p): continue
        z=zipfile.ZipFile(p); csv=[n for n in z.namelist() if n.lower().endswith('.csv')][0]
        d=pd.read_csv(io.BytesIO(z.read(csv)),sep=';',header=None,names=['stamp','o','h','l','c','v'],dtype={'stamp':str})
        d['t']=pd.to_datetime(d.stamp,format='%Y%m%d %H%M%S').dt.tz_localize(NY).dt.tz_convert(LDN)
        fr.append(d[['t','o','h','l','c']])
    if not fr: return pd.DataFrame(columns=['o','h','l','c'])
    x=pd.concat(fr).sort_values('t').drop_duplicates('t').set_index('t')
    return x[['o','h','l','c']]
def to_bars(m1,tf):
    r={'o':'first','h':'max','l':'min','c':'last'}
    return m1.resample(tf,label='left',closed='left').agg(r).dropna()
def wilder_atr(h,l,c,n=14):
    pc=np.roll(c,1); pc[0]=c[0]
    tr=np.maximum(h-l,np.maximum(np.abs(h-pc),np.abs(l-pc)))
    atr=np.full(len(tr),np.nan); 
    if len(tr)<n+1: return atr
    atr[n]=tr[1:n+1].mean()
    for i in range(n+1,len(tr)): atr[i]=(atr[i-1]*(n-1)+tr[i])/n
    return atr
def pivots(h,l,k=2):
    """confirmed pivot high/low; True at index i means i is a pivot of the k bars either side."""
    n=len(h); ph=np.zeros(n,bool); pl=np.zeros(n,bool)
    for i in range(k,n-k):
        if h[i]==max(h[i-k:i+k+1]) and h[i]>max(h[i-k:i]) and h[i]>=max(h[i+1:i+k+1]): ph[i]=True
        if l[i]==min(l[i-k:i+k+1]) and l[i]<min(l[i-k:i]) and l[i]<=min(l[i+1:i+k+1]): pl[i]=True
    return ph,pl
