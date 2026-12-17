from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd
from scipy.fft import rfft,irfft
from scipy.signal import lfilter
from scipy.stats import norm
from datetime import datetime
W=Path(__file__).parent; M=(Path(__file__).resolve().parents[1] / 'frontier-macro'); S=(M/'run.py').read_text(); m={'__file__':str(M/'run.py')}; exec(compile(S.split('\na=read();')[0],str(M/'run.py'),'exec'),m)
D=m['D']; cut=m['ds'].field('date'); cutoff=datetime(2023,1,1); hset=(1,2,3,5); costs=np.array([1.95,4.66]); iH=3; iM=12
tr=m['read'](); cols=['date',*m['SERIES'],'oi','nc_net_pct_oi']; va=D.to_table(columns=cols,filter=cut>=cutoff).to_pandas().set_index('date'); assert len(va)==774 and 'open' not in va and 'close' not in va
actual=np.log(tr.open.to_numpy(dtype=np.float64)); noise=np.diff(actual); base=[tr,va]; lens=[len(d) for d in base]; e=[[m['frame'](n,h) for h in hset] for n in lens]; nb=len(e[0][-1]); shifts=np.random.default_rng(20261217).choice(np.arange(5,nb-4),999,replace=False); offsets=[shifts*len(x)//nb for x in e[0]]
rem=pd.to_datetime(['2015-02-16','2015-02-17','2016-01-25','2016-01-26']); ref=tr.T10YIE[~tr.index.isin(rem)].to_numpy(); rho=float(np.corrcoef(ref[1:],ref[:-1])[0,1]); assert 0<rho<1
ks=[0,.25,.4,.5,.65,1,2,4,6,8,10,12,16,20,25,32,40,55,75,100,160,250]; reps=500; block=60; root=481725061; bs=[np.arange(block),len(noise)]; amods=np.array([1.25,1.0]); sets=[]; smaps=[]
P=json.loads((M/'results.json').read_text()); orig=[m['features'](d)[0] for d in base]; assert orig[0][iM]['id']==25 and orig[0][iM]['family']=='T10YIE'
for d,pp in zip(base,orig):
    dts=d.index[~d.index.isin(rem)]; ix=(dts+pd.Timedelta(days=2)).searchsorted(d.index,side='right')-1; smaps.append((len(dts),ix)); sets.append(np.vstack([r['mask'] for r in pp]));

def synthetic(maskbase,ss,rng):
    n,idx=ss; ini=rng.normal(); x,_=lfilter([np.sqrt(1-rho*rho)],[1,-rho],rng.normal(size=n),zi=[rho*ini]); s=pd.Series(x); z=s.shift().rolling(252,min_periods=252); low=z.quantile(.2).to_numpy(); high=z.quantile(.8).to_numpy(); d1=s.diff().to_numpy(); d5=s.diff(5).to_numpy(); b=np.asarray([x<=low,x>=high,d1>0,d1<0,d5>0,d5<0]); v=maskbase.copy(); v[iM:iM+6]=b[:,idx]&(idx>=0); return v

def setup(mask,entries):
    mat=[mask[:,x] for x in entries]; count=np.stack([p.sum(axis=1) for p in mat]); elig=np.asarray([[len(m['greedy'](x[r],h))>=20 for r in p] for h,x,p in zip(hset,entries,mat)]); ft=[rfft(b,axis=1).conj()/np.maximum(1,u[:,None]) for b,u in zip(mat,count)]; return mat,count,elig,ft

def calc(g,setup,calcnull):
    mat,count,elig,ft=setup; un=np.asarray([np.mean(abs(v)) for v in g]); gross=np.stack([(b@v)/np.maximum(1,u) for b,v,u in zip(mat,g,count)]); a=np.stack([(b@abs(v))/np.maximum(1,u) for b,v,u in zip(mat,g,count)]); cap=np.divide(gross,a,out=np.zeros_like(gross),where=a>0)
    if not calcnull: return gross,cap,un
    n=np.stack([np.max(np.abs(irfft(f[ok]*rfft(v),n=len(v),axis=1)[:,o]),axis=0) for v,f,o,ok in zip(g,ft,offsets,elig)]).max(axis=0); p=(1+np.sum(n[None,None,:]>=abs(gross[:,:,None]),axis=-1))/1000; return gross,cap,un, p,n

def paths(logpx,entries):
    op=np.exp(logpx); return [10000*(op[x+h]/op[x]-1) for h,x in zip(hset,entries)]
orig_test=setup(sets[0],e[0]); old=calc(paths(actual,e[0]),orig_test,True); print(old[0][iH,iM], np.max(np.abs(np.asarray(P["null"]["net"]["modern"])+1.95-old[-1])), old[-1][:5], np.asarray(P["null"]["net"]["modern"])[:5]+1.95); assert np.max(np.abs(np.asarray(P['null']['net']['modern'])+1.95-old[-1]))<1e-9; assert abs(old[0][iH,iM]-51.975940256156505)<1e-9
meta={'input_train':str(m['F'].name),'price_splits':'Independent circular moving-block draws from 2015–22 open-to-open gold log returns; actual 2023–25 prices unread. Preserve original date grid and original non-T10YIE predictor masks.','rho':rho,'seed':root,'reps':reps,'block':block,'k_daily_log_bp':ks,'macro_lock':m['L'],'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'actual_training_verified':'All 999 joint maxima match stored values at <1e-9 bp, as does original M25 5D gross','additive_log_drift':'k/10000 to each open-to-next-open log return when released synthetic low-quintile mask is on (from session index 2); compound the synthetic opens before scoring. Pair draws for all k and both cushions.','cost_bp':costs.tolist(),'gross_multiplier':amods.tolist(),'stages':'Selection original economic + 999 joint-circular-shift gates. Original validation frozen eligibility and economics only. Later solo timing variant also reported for M25 using all admissible 758 shifts, one-sided.'}
(W/'lock.json').write_text(json.dumps(meta,indent=2)+'\n'); mh=hashlib.sha256((W/'lock.json').read_bytes()).hexdigest(); print('LOCK',mh,meta,flush=True)
labels=['family_stat','target_stat','any_advance','target_advance','any_validates','target_validates','target_validates_timing']; hits=np.zeros((len(ks),len(costs),len(amods),len(labels),reps),bool); delta=np.zeros((len(ks),reps,4)); eligibility=np.zeros((reps,2),bool); signalcounts=np.zeros((reps,2)); thresh=np.zeros((len(ks),reps)); tim=np.arange(5,len(e[1][-1])-4)
for rr,rseed in enumerate(np.random.SeedSequence(root).spawn(reps)):
    rng=np.random.default_rng(rseed); conf=[]; no=[]; ds=[]; incr=[]
    for si,(n,maskbase,ss,entries) in enumerate(zip(lens,sets,smaps,e)):
        noiseidx=(rng.integers(len(noise),size=(n+block-2)//block)[:,None]+bs[0])%bs[1]; paths0=np.r_[0,np.cumsum(noise[noiseidx.ravel()[:n-1]])]; mask=synthetic(maskbase,ss,rng); setup_=setup(mask,entries); on=mask[iM].copy(); on[:2]=False; inc=np.r_[0,np.cumsum(on[:-1])]/1e4; conf.append(setup_); ds.append(paths0); incr.append(inc); no.append(paths(paths0,entries)); eligibility[rr,si]=setup_[2][iH,iM]; signalcounts[rr,si]=setup_[1][iH,iM]
    valmask=conf[1][0][iH][iM]; trmask=conf[0][0][iH][iM]; vix=np.flatnonzero(valmask); null_ix=(vix[None,:]+tim[:,None])%len(valmask)
    for ii,k in enumerate(ks):
        g=[paths(x+k*s,ent) for x,s,ent in zip(ds,incr,e)]; gross,cap,un,p,j=calc(g[0],conf[0],True); gv,cv,_=calc(g[1],conf[1],False); th=np.partition(j,-50)[-50]; thresh[ii,rr]=th
        x=g[0][-1]-no[0][-1]; y=g[1][-1]-no[1][-1]; a=x[trmask].mean(); b=y[valmask].mean(); delta[ii,rr]=[a,b,a-x.mean(),b-y.mean()];
        eligible=conf[0][2]; stat=eligible&(p<=.05); target_stat=stat[iH,iM] and gross[iH,iM]>0
        for ci,c in enumerate(costs):
            ref_=c/un[:,None]
            for mi,mult in enumerate(amods):
                acc=stat&(abs(gross)>=mult*c)&(abs(cap)>=ref_); av=acc&conf[1][2]&(np.sign(gross)*gv>=mult*c)&(np.sign(cap)*cv>=ref_); tgt=bool(acc[iH,iM] and gross[iH,iM]>0); tv=bool(tgt and av[iH,iM]); late=bool(tv and (1+(g[1][-1][null_ix].mean(axis=1)>=gv[iH,iM]).sum())/(1+len(tim))<=.05)
                hits[ii,ci,mi,:,rr]=[stat.any(),target_stat,acc.any(),tgt,av.any(),tv,late]
    if (rr+1)%50==0: print(rr+1,flush=True)
    if (rr+1)%100==0: np.savez_compressed(W/'checkpoint.npz',hits=hits[...,:rr+1],delta=delta[:,:rr+1],eligibility=eligibility[:rr+1],signalcounts=signalcounts[:rr+1],thresh=thresh[:,:rr+1],labels=labels)
assert np.isfinite(delta[:, :, [0,2]]).all()
assert np.array_equal(np.isnan(delta[:, :, 1]).all(axis=0), signalcounts[:,1]==0)
np.savez_compressed(W/'audit.npz',hits=hits,delta=delta,eligibility=eligibility,signalcounts=signalcounts,thresh=thresh,labels=labels)
print('DONE',flush=True)
