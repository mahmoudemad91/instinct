import sys, numpy as np, pandas as pd
sys.path.insert(0,'/downloads/systems')
from m1_lib_fixed import load
INST=['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','EURJPY','GBPJPY','NSXUSD','SPXUSD','GRXEUR','UKXGBP','XAUUSD']
CLS={i:'FX' for i in INST[:8]}; CLS.update({'NSXUSD':'index','SPXUSD':'index','GRXEUR':'index','UKXGBP':'index','XAUUSD':'gold'})
FAM={'A1_mom5':'momentum','A2_mom20':'momentum','A3_mom60':'momentum','B1_rev1':'reversion','B2_rev5':'reversion',
     'B3_rev20':'reversion','C1_mom20_lowvol':'vol-conditioned','C2_rev5_highvol':'vol-conditioned',
     'D1_on_long':'session','D2_on_mom5':'session','D3_intra_long':'session','D4_intra_mom5':'session','E1_prior_break':'breakout'}
RULES=list(FAM)
PER=[('2010-01-01','2014-12-31'),('2015-01-01','2019-12-31'),('2020-01-01','2025-12-31')]
def lag(a):
    b=np.empty_like(a); b[0]=np.nan; b[1:]=a[:-1]; return b
def series(inst):
    m=load(inst,list(range(2010,2026)))
    g=m.groupby(m.index.date)
    d=pd.DataFrame({'o':g.o.first().values,'h':g.h.max().values,'l':g.l.min().values,'c':g.c.last().values},
                   index=pd.to_datetime(g.o.first().index))
    stop=(d.h-d.l).shift(1).rolling(5,min_periods=4).mean()
    ok=stop.notna()&(stop>0); d=d[ok]; stop=stop[ok]
    o,h,l,c=d.o.values,d.h.values,d.l.values,d.c.values; s=stop.values
    ret=pd.Series(c).pct_change()
    vol=ret.rolling(20).std().values; volmed=pd.Series(vol).rolling(20).median().values
    mom=lambda k: np.concatenate([np.full(k,np.nan), c[k:]-c[:-k]])
    m1,m5,m20,m60=mom(1),mom(5),mom(20),mom(60)
    rl=np.where(l<=o-s,-1.0,(c-o)/s); rs=np.where(h>=o+s,-1.0,(o-c)/s)
    on=np.full(len(c),np.nan); on[:-1]=(o[1:]-c[:-1])/s[:-1]
    onl=np.where(on<-1,-1.0,on); ons=np.where(on>1,-1.0,-on)
    prevh=np.concatenate([[np.nan],h[:-1]]); prevl=np.concatenate([[np.nan],l[:-1]])
    def pick(sig,longr,shortr):
        sig=lag(sig); return np.where(sig>0,longr,np.where(sig<0,shortr,np.nan))
    out={}
    out['A1_mom5']=pick(np.sign(m5),rl,rs); out['A2_mom20']=pick(np.sign(m20),rl,rs); out['A3_mom60']=pick(np.sign(m60),rl,rs)
    out['B1_rev1']=pick(-np.sign(m1),rl,rs); out['B2_rev5']=pick(-np.sign(m5),rl,rs); out['B3_rev20']=pick(-np.sign(m20),rl,rs)
    a=out['A2_mom20'].copy(); a[~lag(vol<volmed)]=np.nan; out['C1_mom20_lowvol']=a
    b=out['B2_rev5'].copy(); b[~lag(vol>volmed)]=np.nan; out['C2_rev5_highvol']=b
    out['D1_on_long']=onl; out['D2_on_mom5']=pick(np.sign(m5),onl,ons)
    out['D3_intra_long']=rl; out['D4_intra_mom5']=pick(np.sign(m5),rl,rs)
    sig=np.where(o>prevh,1.0,np.where(o<prevl,-1.0,0.0))
    out['E1_prior_break']=pick(sig,rl,rs)
    return d.index,out
rows=[]
for i in INST:
    idx,S=series(i)
    for r in RULES:
        x=pd.Series(S[r],index=idx).dropna()
        for pi,(a,b) in enumerate(PER):
            w=x[(x.index>=a)&(x.index<=b)]
            if len(w)<200: rows.append((i,CLS[i],FAM[r],r,pi,np.nan)); continue
            s=w.groupby(pd.Grouper(freq='60D')).sum()
            if len(s)<10 or s.std(ddof=1)==0: rows.append((i,CLS[i],FAM[r],r,pi,np.nan)); continue
            rows.append((i,CLS[i],FAM[r],r,pi,s.mean()/s.std(ddof=1)))
T=pd.DataFrame(rows,columns=['inst','cls','fam','rule','period','ratio'])
T.to_csv('/downloads/excursions/ceiling_grid.csv',index=False)
P=T.pivot_table(index=['inst','cls','fam','rule'],columns='period',values='ratio')
print('series %d of %d'%(len(P),len(INST)*len(RULES)))
print('POOLED DISTRIBUTION BY PERIOD')
print('%-6s %8s %8s %8s %8s %8s %8s %6s'%('period','median','q25','q75','max','min','pct>0.73','n'))
for pi in range(3):
    v=P[pi].dropna()
    print('%-6d %8.3f %8.3f %8.3f %8.3f %8.3f %7.1f%% %6d'%(pi,v.median(),v.quantile(.25),v.quantile(.75),v.max(),v.min(),100*(v>0.73).mean(),len(v)))
allc=P.dropna()
print('SURVIVORS: all three %d | at least two %d | 0.60 all three %d | positive all three %d'%(
 (allc>0.73).all(axis=1).sum(),((allc>0.73).sum(axis=1)>=2).sum(),(allc>0.60).all(axis=1).sum(),(allc>0).all(axis=1).sum()))
surv=allc[(allc>0.73).all(axis=1)]
if len(surv):
    r=surv.reset_index()
    print('survivors by rule:'); print(r.groupby('rule').inst.apply(list).to_string())
    print('distinct instruments among survivors: %d'%r.inst.nunique())
mm=allc.median(axis=1)
m2=mm.reset_index(); m2.columns=['inst','cls','fam','rule','med']
print('BY FAMILY (median of series medians, max)'); print(m2.groupby('fam').med.agg(['count','median','max']).round(3).to_string())
print('BY CLASS'); print(m2.groupby('cls').med.agg(['count','median','max']).round(3).to_string())
print('TOP 6 BY MEDIAN')
t=mm.sort_values(ascending=False).head(6)
print(pd.concat([t.rename('median'),allc.loc[t.index]],axis=1).round(3).to_string())
