import json, sys
from hashlib import sha256
from pathlib import Path
from datetime import datetime
import numpy as np
import pandas as pd
import pyarrow.dataset as ds
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'frontier-m5'))
from geom import greedy
P=Path(__file__).resolve().parent; HASH=sha256((P/'lock.json').read_bytes()).hexdigest(); assert HASH=='2f8252fc7f8fce3ee7cd2bdbe68bde9e371f995014640d907a41c925035319eb'; prior=json.loads((P/'lock.json').read_text())['source_grid_lock_sha256']; assert prior==sha256((Path(__file__).resolve().parents[1] / 'frontier-macro' / 'lock.json').read_bytes()).hexdigest()
SRC,=(Path(__file__).resolve().parents[1] / 'data').glob('gold_macro_daily*.parquet'); cut=ds.field('date'); sep=datetime(2023,1,1)
COST={'historical':4.66,'modern':1.95}; REF={k:c/146.20684545189374 for k,c in COST.items()}; Q=1.6448536269514722+.8416212335729143
REMOVED=pd.to_datetime(['2015-02-16','2015-02-17','2016-01-25','2016-01-26'])

def read(val=False):
  d=ds.dataset(str(SRC),format='parquet').to_table(columns=['date','open','T10YIE','DFII10','DGS10'],filter=cut>=sep if val else cut<sep).to_pandas().set_index('date'); assert len(d)==(774 if val else 2062) and d.index.is_monotonic_increasing and not d.index.has_duplicates; assert (d.open>0).all() and np.isfinite(d.to_numpy()).all(); return d

def align(d,q):
  ds0=d[~d.index.isin(REMOVED)][['T10YIE','DFII10','DGS10']].copy(); ds0['obs']=ds0.index; ds0['ready']=ds0.index+pd.Timedelta(days=2); ds0['low']=ds0.T10YIE.shift().rolling(252,min_periods=252).quantile(q); ds0['dfii5']=ds0.DFII10.diff(5); z=pd.merge_asof(pd.DataFrame({'entry':d.index}),ds0.reset_index(drop=True),left_on='entry',right_on='ready',direction='backward'); z['signal']=z.T10YIE<=z.low; assert ((z.entry-z.obs).dt.days[z.signal]>=2).all(); assert (z.ready[z.signal]<=z.entry[z.signal]).all(); return z,ds0

def outcome(d,h):
  ix=np.arange(2,len(d)-h); o=d.open.to_numpy(dtype=np.float64); return ix,(o[ix+h]/o[ix]-1)*1e4

def stats(signal,e,g,h):
  v=g[signal]; n=len(v); dd=greedy(e[signal],h); gross=float(v.mean()) if n else None; ab=float(abs(v).mean()) if n else None; MDE=float(Q*np.std(v[dd],ddof=1)/len(dd)**.5) if len(dd)>1 else None
  return {'signals':n,'disjoint':len(dd),'gross_bp':gross,'mean_abs_bp':ab,'capture':gross/ab if ab else None,'net_bp':{k:gross-c if n else None for k,c in COST.items()},'conditional_mde_bp':MDE,'range_bp':[float(v.min()),float(v.max())] if n else None}
