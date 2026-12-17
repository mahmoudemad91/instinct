from common import *
from datetime import date

d=read(); z,sources=align(d,.2); e,g=outcome(d,5); m=z.iloc[e].reset_index(drop=True); m['fwd']=g; m['exit']=d.index[e+5]; a=m[m.low.notna()].copy(); a['year']=a.entry.dt.year; a['sig']=a.signal.astype(int); a['fixed']=a.T10YIE<=float(sources.T10YIE.quantile(.2)); fixed=float(sources.T10YIE.quantile(.2)); assert int(a.sig.sum())==402

def fits(adj_y=False,adj_r=False):
 x=pd.DataFrame({'sig':a.sig.astype(float)}); cols=['sig'];
 if adj_r:
  x['DFII10']=a.DFII10; x['change5']=a.dfii5
 if adj_y:
  x=x.join(pd.get_dummies(a.year,prefix='y',drop_first=True,dtype=float));
 xx=np.column_stack([np.ones(len(a)),x.to_numpy()]); y=a.fwd.to_numpy(); assert np.isfinite(xx).all(); b,_,rank,_=np.linalg.lstsq(xx,y,rcond=None); assert rank==xx.shape[1]
 u=y-xx@b; z=xx*u[:,None]; inv=np.linalg.inv(xx.T@xx); mid=z.T@z
 for lag in range(1,21):
  t=z[lag:].T@z[:-lag]; mid+=(1-lag/21)*(t+t.T)
 cov=inv@mid@inv; se=float(np.sqrt(cov[1,1])); ind=float(b[1]); return {'obs':len(a),'indicator_bp':ind,'ci95_bp':[ind-1.95996398454*se,ind+1.95996398454*se],'r2':float(1-np.dot(u,u)/np.sum((y-y.mean())**2)), 'dfii10_per_pp':float(b[2]) if adj_r else None,'dfii10_chg_per_pp':float(b[3]) if adj_r else None}

def group(data,flag='signal'):
 y=data[data[flag]]; w=data[~data[flag]]; return {'eligible':len(data),'n':len(y),'gross_bp':float(y.fwd.mean()) if len(y) else None,'sum_bp':float(y.fwd.sum()),'other_bp':float(w.fwd.mean()) if len(w) else None,'spread_bp':float(y.fwd.mean()-w.fwd.mean()) if len(y) and len(w) else None,'yield_level_in':float(y.DFII10.mean()) if len(y) else None,'yield_level_out':float(w.DFII10.mean()) if len(w) else None,'yield_chg_in_pp':float(y.dfii5.mean()) if len(y) else None,'yield_chg_out_pp':float(w.dfii5.mean()) if len(w) else None}

years={int(y):{'rolling':group(r),'fixed':group(r,'fixed'),'rolling_without_year':group(a[a.year!=y])['gross_bp']} for y,r in a.groupby('year')};
q=a.copy(); q['episode']=q.signal.ne(q.signal.shift(fill_value=False)).cumsum(); episodes=q[q.signal].groupby('episode').agg(start=('entry','min'),end=('entry','max'),count=('entry','size'),gross_sum_bp=('fwd','sum'),gross_mean_bp=('fwd','mean')).reset_index(drop=True); episodes['start']=episodes.start.dt.strftime('%Y-%m-%d'); episodes['end']=episodes.end.dt.strftime('%Y-%m-%d'); ranked=episodes.sort_values(['gross_sum_bp','start'],ascending=[False,True]); excluded=ranked.head(3); y=a[a.signal]; total=float(y.fwd.sum()); e3={'episodes':len(episodes),'top_three':excluded.to_dict('records'),'share_of_signed_sum':float(excluded.gross_sum_bp.sum()/total),'weighted_mean_without_three_bp':float((total-excluded.gross_sum_bp.sum())/(len(y)-excluded['count'].sum())),'worst':ranked.tail(1).to_dict('records')[0]};

sens=[]
for k in [.1,.2,1/3]:
 sig,_=align(d,k)
 for h in [3,5,7,10]:
  ei,gg=outcome(d,h); sel=sig.signal.to_numpy()[ei]; sens.append({'quantile':k,'hold':h,**stats(sel,ei,gg,h)})

SPX,=(Path(__file__).resolve().parents[1] / 'data').glob('SPXUSD_D1*'); src=ds.dataset(str(SPX),format='parquet'); typ=src.schema.field('date').type; c=date(2023,1,1) if 'date' in str(typ) else datetime(2023,1,1); sp=src.to_table(columns=['date','open'],filter=ds.field('date')<c).to_pandas(); sp['date']=pd.to_datetime(sp.date); assert not sp.date.duplicated().any() and sp.date.is_monotonic_increasing and sp.date.dt.year.max()==2022; sp['spx_fwd']=1e4*(sp.open.astype(float).shift(-5)/sp.open.astype(float)-1); sp['exit']=sp.date.shift(-5); matched=a.merge(sp[['date','exit','spx_fwd']],left_on=['entry','exit'],right_on=['date','exit'],validate='one_to_one'); yes=matched[matched.signal]; no=matched[~matched.signal]; assert len(matched)==len(yes)+len(no) and matched.spx_fwd.notna().all();
spx={'n_matched':len(matched),'signals':len(yes),'gold_signal_bp':float(yes.fwd.mean()),'gold_nonsignal_bp':float(no.fwd.mean()),'spx_signal_bp':float(yes.spx_fwd.mean()),'spx_nonsignal_bp':float(no.spx_fwd.mean()),'gold_uplift_bp':float(yes.fwd.mean()-no.fwd.mean()),'spx_uplift_bp':float(yes.spx_fwd.mean()-no.spx_fwd.mean()), 'signal_return_corr':float(yes[['fwd','spx_fwd']].corr().iloc[0,1])}
output={'years':years,'fixed_cut_pct':fixed,'compare':{'rolling':group(a),'fixed':group(a,'fixed')},'episodes':e3,'ols':{'unadjusted':fits(),'real_yield':fits(adj_r=True),'year_fe':fits(adj_y=True),'year_fe_and_real_yield':fits(adj_y=True,adj_r=True)},'sensitivity':sens,'spx':spx,'hash':HASH}
(P/'support.json').write_text(json.dumps(output,indent=2)); print(json.dumps(output,indent=2))
