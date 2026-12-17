import json
from pathlib import Path
import numpy as np
import pandas as pd
p=Path(__file__).resolve().parent; out=json.loads((p/'results.json').read_text()); src,=(Path(__file__).resolve().parents[1] / 'data').glob('gold_macro_daily*'); bars=pd.read_parquet(src,columns=['date','T10YIE']); sc=bars[bars.date<'2023-01-01'].reset_index(drop=True); target=out['summary']['5']['top_gross']; assert target['id']=='M25'; dates=[]
ob=sc[~sc.date.isin(pd.to_datetime(['2015-02-16','2015-02-17','2016-01-25','2016-01-26']))].reset_index(drop=True)
for j in range(2,len(sc)-5):
    t=sc.date.iloc[j]; i=ob.date.searchsorted(t-pd.Timedelta(days=2),side='right')-1
    if i<252:continue
    tq=float(np.quantile(ob.T10YIE.iloc[i-252:i],.2))
    if float(ob.T10YIE.iloc[i])<=tq:dates.append((ob.date.iloc[i],t,sc.date.iloc[j+5],i,j))
assert len(dates)==target['signals']==402
assert all(a<=b-pd.Timedelta(days=2) and b<c for a,b,c,_,_ in dates)
print('Manual candidate audit first/last 5D low breakeven',dates[0],dates[-1], 'at least two civil days source age, all exits inside training'); print('5D slices of raw opportunities by source year',pd.Series([a.year for a,*_ in dates]).value_counts().sort_index().to_dict()); print('corrected caught units',len(out['rows']),len(out['null']['capture']))
