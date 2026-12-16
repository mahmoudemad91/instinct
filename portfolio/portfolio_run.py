"""Portfolio-contribution test: incremental pass probability, leave one sleeve out at a time."""
import sys, json, math
import numpy as np, pandas as pd
sys.path.insert(0,'/workspace'); sys.path.insert(0,'/workspace/rebuild/stage3')
import sim_any, trend, xsmom, entryexit
OUT='/workspace/rebuild/stage3/out'
S={}
for fam in ['F1','F2','F3','F4','F5','F7']:
    s=pd.read_csv(OUT+'/SLEEVE_%s.csv'%fam,index_col=0).iloc[:,0]; s.index=pd.to_datetime(s.index); S[fam]=s
data=trend.load()
S['trend_tsm']=trend.backtest(data,1,rebalance='signal')['net_series']
S['trend_don']=trend.backtest(data,2,rebalance='signal')['net_series']
S['xsmom']=xsmom.backtest(data)['net_series']
rows={}
for p in ['EURUSD','GBPUSD','USDJPY','NSXUSD','XAUUSD']:
    for r in entryexit.run(p,'A'): rows[r['entry_ts'][:10]]=rows.get(r['entry_ts'][:10],0.0)+r['net_r']
s=pd.Series(rows); s.index=pd.to_datetime(s.index); S['entryA']=s.sort_index()
# all sleeves are put on a tz-naive daily index so the calendar is one calendar
S={k:(v.copy().tz_localize(None) if getattr(v.index,'tz',None) is not None else v.copy()) for k,v in S.items()}
S={k:pd.Series(v.values,index=pd.DatetimeIndex(v.index).normalize()) for k,v in S.items()}
DF=pd.DataFrame(S).sort_index()
Z=DF/DF.std().replace(0,np.nan); Z=Z.fillna(0.0)
def pas(series,paths=4000,seed=17):
    d=pd.date_range(series.index[0],series.index[-1],freq='D')
    x=series.reindex(d).fillna(0.0)
    p=OUT+'/PT_tmp.json'; json.dump([[dd.date().isoformat(),float(v)] for dd,v in x.items()],open(p,'w'))
    return sim_any.study(p,0.01,'A',paths=paths,seed=seed)
base=pas(Z.mean(1))
print('FULL portfolio: pass %.1f%% breach %.1f%% median %s d'%(100*base['p60'],100*base['b60'],base['med']),flush=True)
res={'full':base,'drop':{}}
for c in Z.columns:
    r=pas(Z.drop(columns=[c]).mean(1))
    res['drop'][c]=r
    print('  without %-11s pass %.1f%% breach %.1f%%  incremental %+0.1f points'%(c,100*r['p60'],100*r['b60'],100*(base['p60']-r['p60'])),flush=True)
# standalone net Sharpe of each sleeve per year
print('standalone sleeve statistics (daily mean/sd, annualised):')
for c in DF.columns:
    x=DF[c].dropna()
    if x.std()>0: print('  %-11s days %4d mean %+.5f sd %.5f ann Sharpe %+.2f'%(c,len(x),x.mean(),x.std(),x.mean()/x.std()*math.sqrt(252)))
json.dump({k:(v if k=='full' else v) for k,v in res.items()},open(OUT+'/PORTFOLIO_CONTRIB.json','w'),indent=1,default=float)
