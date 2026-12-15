import pandas as pd, numpy as np, glob
def era(y): return 3.0 if y<=2010 else (2.0 if y<=2015 else (1.4 if y<=2020 else 1.15))
C=pd.read_csv('cost_table.csv').set_index('pair')
RT={'XAUUSD':0.70,'NSXUSD':1.1,'JPXJPY':2.2}
out='/downloads/audit_pack/'
def fxcell(fam):
    fr=[]
    for t in ('A','B','C'):
        D=pd.read_csv('sim_%s.csv'%t); D=D[D.family==fam].copy()
        D['entry']=pd.to_datetime(D.entry_ts,utc=True).dt.tz_convert('Europe/London').dt.tz_localize(None)
        D['exit']=pd.to_datetime(D.exit_ts,utc=True).dt.tz_convert('Europe/London').dt.tz_localize(None)
        y=D.entry.dt.year
        D['cost_bp']=(0.50+C.loc[D.pair,'spread_component_bp'].values*np.array([era(v) for v in y]))
        D['net_R']=D.gross_R-D.cost_bp/D.risk_bp
        fr.append(D[['date','pair','family','side','entry','exit','risk_bp','cost_bp','gross_R','net_R']])
    return pd.concat(fr,ignore_index=True)
def idxcell(inst,fam,ek):
    D=pd.read_csv('vx_'+inst+'.csv'); D=D[(D.family==fam)&(D.exit_kind==ek)].copy()
    D['year']=pd.to_datetime(D.date).dt.year
    D['cost_bp']=RT[inst]*np.array([era(y) for y in D.year])
    D['swap_bp']=0.1*D.nights
    D['net_R']=D.gross_R-(D.cost_bp+D.swap_bp)/D.risk_bp
    D['entry']=pd.to_datetime(D.date); D['exit']=pd.NaT
    return D[['date','pair','family','exit_kind','side','entry','exit','risk_bp','cost_bp','swap_bp','gross_R','net_R','nights']]
cells={'A1_FX_LondonOpenRange':fxcell('A1'),'A2_FX_AsianRange':fxcell('A2'),
       'NSXUSD_A3_trailed':idxcell('NSXUSD','A3','trailed'),
       'XAUUSD_A2_trailed':idxcell('XAUUSD','A2','trailed'),
       'XAUUSD_A3_trailed':idxcell('XAUUSD','A3','trailed'),
       'XAUUSD_B1_trailed':idxcell('XAUUSD','B1','trailed'),
       'JPXJPY_A2_trailed_REMOVED':idxcell('JPXJPY','A2','trailed')}
ser={}
for k,v in cells.items():
    v.to_csv(out+k+'.csv',index=False); ser[k]=v.groupby('entry').net_R.sum()
    print('%-28s n %6d  mean net %+.4f  medbp %.1f'%(k,len(v),v.net_R.mean(),v.risk_bp.median()))
SIX=[k for k in cells if 'JPX' not in k]
j=pd.concat({k:ser[k] for k in SIX},axis=1).fillna(0.0)
def blocks(s,y0,days=60):
    ii=pd.to_datetime(s.index); m=ii>=pd.Timestamp(str(y0)+'-01-01'); s=s[m]; ii=ii[m]
    t0=ii.min().normalize(); t1=ii.max().normalize(); out=[]; t=t0
    while t+pd.Timedelta(days=days)<=t1+pd.Timedelta(days=1):
        out.append(s[(ii>=t)&(ii<t+pd.Timedelta(days=days))].sum()); t+=pd.Timedelta(days=days)
    return np.array(out)
for y0 in (2016,2021):
    b=blocks(j.sum(axis=1),y0)
    print('SIX cells from %d: 60-day IR %+.3f  mean %+.2fR  %d blocks'%(y0,b.mean()/b.std(ddof=1),b.mean(),len(b)))
b7=blocks(pd.concat(ser,axis=1).fillna(0.0).sum(axis=1),2021)
print('SEVEN incl Nikkei from 2021: IR %+.3f mean %+.2fR %d blocks'%(b7.mean()/b7.std(ddof=1),b7.mean(),len(b7)))