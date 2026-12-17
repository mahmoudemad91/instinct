from geom import P, GOLD, SPX, frames
import pandas as pd
import numpy as np
import json
holds=(6,24,144,288)
def data(path):
    d=pd.read_parquet(path,columns=['ts','open']).set_index('ts').astype('float64'); o=d.open.to_numpy(); assert np.isfinite(o).all() and (o>0).all()
    return {h:pd.DataFrame({'abs':1e4*np.abs(o[e+h]/o[e]-1),'unit':1e4/o[e]},index=d.index[e]) for h,e in frames(d.index,holds)[0].items()}

def measure(d,cost=None):
    n=len(d); return {'n':n,'mean_abs_bp':float(d['abs'].mean()) if n else None,'cost_per_point_bp':float(d.unit.mean()) if n else None,'assumed_cost_bp':float((cost*d.unit).mean()) if n and cost is not None else None,'ratio':float(d['abs'].mean()/(cost*d.unit).mean()) if n and cost is not None else None}
def comparison(g,x):
    G=measure(g,.66); X=measure(x); a=X['mean_abs_bp']; u=X['cost_per_point_bp']; r=G['ratio'];
    return {'gold':G,'spx':X,'parity_cost_bp':a/r if r and a else None,'parity_cost_points':a/(r*u) if r and a else None,'double_ratio_spread_points':a/(2*r*u) if r and a else None,'relative_bp_scenarios':{z:a/z for z in [0.5,1,2,3,5,10]} if a else {},'fixed_point_scenarios':{z:a/(u*z) for z in [.25,.5,1,2,3,5]} if a else {}}
g=data(GOLD); x=data(SPX); result={}
for h in holds:
    same=g[h].index.intersection(x[h].index); result[h*5]={'own_frame':comparison(g[h],x[h]),'matched_time':comparison(g[h].loc[same],x[h].loc[same])}
(P/'ratio.json').write_text(json.dumps(result,indent=2)); print(json.dumps(result,indent=2))
