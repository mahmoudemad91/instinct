"""Engine v5: one code path, both exits, stop enforced."""
import numpy as np, pandas as pd, sys
sys.path.insert(0,'/downloads/systems')
from m1_lib_fixed import load
PAIRS=['USDJPY','EURUSD','GBPUSD','AUDUSD','USDCAD','USDCHF','EURJPY','GBPJPY']
TRAIL=1.0; MAXSESS=5
def brk(H,L,rh,rl):
    a=np.flatnonzero(H>rh); b=np.flatnonzero(L<rl)
    iu=a[0] if a.size else 10**9; idn=b[0] if b.size else 10**9
    if iu==10**9 and idn==10**9: return None,None
    return (int(iu),'up') if iu<=idn else (int(idn),'dn')
def run_pair(pair,years):
    m=load(pair,years); grp=list(m.groupby(m.index.date)); n=len(grp)
    H=m.h.values; L=m.l.values; O=m.o.values; C=m.c.values
    start=np.zeros(n,dtype=int); rng=np.full(n,np.nan); clo=np.full(n,np.nan); opn=np.full(n,np.nan)
    sh=np.full(n,np.nan); sl_=np.full(n,np.nan); rng4=np.full(n,np.nan); fdr=np.full(n,np.nan)
    send=np.zeros(n,dtype=int); pos=0
    for i,(d,g) in enumerate(grp):
        start[i]=pos; pos+=len(g); send[i]=start[i]+len(g)-1
        mod=g.index.hour.values*60+g.index.minute.values
        msk=(mod>=480)&(mod<=959)
        if msk.sum()>=300:
            rng[i]=g.h.values[msk].max()-g.l.values[msk].min()
            clo[i]=g.c.values[msk][-1]; opn[i]=g.o.values[msk][0]
            sh[i]=g.h.values[msk].max(); sl_[i]=g.l.values[msk].min()
        fdr[i]=g.h.values.max()-g.l.values.min()
        m4=(mod>=480)&(mod<=719)
        if m4.sum()>=90: rng4[i]=g.h.values[m4].max()-g.l.values[m4].min()
    S=pd.Series(rng)
    med=S.rolling(20,min_periods=12).median().values
    med4=pd.Series(rng4).rolling(20,min_periods=12).median().values
    cmean=pd.Series(clo).rolling(20,min_periods=12).mean().values
    sd20=S.rolling(20,min_periods=12).std().values
    rank=np.full(n,np.nan)
    for i in range(n):
        w=sd20[max(0,i-59):i+1]; w=w[np.isfinite(w)]
        if len(w)>=40 and np.isfinite(sd20[i]): rank[i]=float((w<=sd20[i]).mean())
    sid=np.repeat(np.arange(n),np.diff(np.append(start,pos)))
    out=[]
    def emit(fam,i,side,entry,stop,gpos,gi):
        risk=abs(entry-stop)
        if not np.isfinite(risk) or risk<=0: return
        gidx=start[i]+gpos[gi]
        fill=None
        for q in range(gi,len(gpos)):
            G=start[i]+gpos[q]
            if side=='up' and L[G]<=stop: fill=min(stop,O[G]); break
            if side=='dn' and H[G]>=stop: fill=max(stop,O[G]); break
        if fill is None: fill=C[start[i]+gpos[-1]]
        out.append((pair,str(grp[i][0]),fam,'intraday',side,risk/entry*1e4,((fill-entry) if side=='up' else (entry-fill))/risk,0))
        trail=TRAIL*(sh[i-1]-sl_[i-1]) if i>=1 else np.nan
        if not np.isfinite(trail) or trail<=0: return
        kend=min(i+MAXSESS-1,n-1); end=send[kend]
        if end<=gidx: return
        sH=H[gidx:end+1]; sL=L[gidx:end+1]; sC=C[gidx:end+1]; sO=O[gidx:end+1]
        if side=='up':
            rm=np.maximum.accumulate(sH); ts=np.empty_like(rm); ts[0]=stop
            if len(rm)>1: ts[1:]=rm[:-1]-trail
            line=np.maximum(ts,stop); hit=np.flatnonzero(sL<=line)
            if hit.size: h0=hit[0]; f=min(line[h0],sO[h0]); R=(f-entry)/risk
            else: h0=len(sC)-1; R=(sC[-1]-entry)/risk
        else:
            rn=np.minimum.accumulate(sL); ts=np.empty_like(rn); ts[0]=stop
            if len(rn)>1: ts[1:]=rn[:-1]+trail
            line=np.minimum(ts,stop); hit=np.flatnonzero(sH>=line)
            if hit.size: h0=hit[0]; f=max(line[h0],sO[h0]); R=(entry-f)/risk
            else: h0=len(sC)-1; R=(entry-sC[-1])/risk
        nights=int(sid[gidx+h0]-sid[gidx])
        out.append((pair,str(grp[i][0]),fam,'trailed',side,risk/entry*1e4,R,nights))
    for i,(d,g) in enumerate(grp):
        if i<21 or not np.isfinite(med[i-1]) or med[i-1]<=0 or not np.isfinite(rng[i]): continue
        mod=g.index.hour.values*60+g.index.minute.values
        o=g.o.values; h=g.h.values; l=g.l.values; c=g.c.values
        def sl(a,b):
            msk=np.flatnonzero((mod>=a)&(mod<=b)); return o[msk],h[msk],l[msk],c[msk],msk
        o1,h1,l1,c1,p1=sl(480,569); o2,h2,l2,c2,p2=sl(570,959)
        if len(h1)>=90 and len(h2)>=10:
            rh,rl=h1.max(),l1.min(); j,side=brk(h2,l2,rh,rl)
            if j is not None:
                e=max(o2[j],rh) if side=='up' else min(o2[j],rl)
                emit('A1',i,side,e,(rl if side=='up' else rh),p2,j)
        o0,h0,l0,c0,p0=sl(0,479); oa,ha,la,ca,pa=sl(480,959)
        if len(h0)>=200 and len(ha)>=10:
            ah,al=h0.max(),l0.min(); j,side=brk(ha,la,ah,al)
            if j is not None: emit('A2',i,side,(ah if side=='up' else al),(al if side=='up' else ah),pa,j)
        o1,h1,l1,c1,p1=sl(780,869); o2,h2,l2,c2,p2=sl(870,1259)
        if len(h1)>=90 and len(h2)>=10:
            nh,nl=h1.max(),l1.min(); j,side=brk(h2,l2,nh,nl)
            if j is not None:
                e=max(o2[j],nh) if side=='up' else min(o2[j],nl)
                emit('A3',i,side,e,(nl if side=='up' else nh),p2,j)
        o1,h1,l1,c1,p1=sl(480,869); o2,h2,l2,c2,p2=sl(870,1259)
        if len(h1)>=90 and len(h2)>=10:
            side='up' if c1[-1]>o1[0] else 'dn'
            emit('A4',i,side,float(o2[0]),(l1.min() if side=='up' else h1.max()),p2,0)
        o5,h5,l5,c5,p5=sl(480,1259)
        if np.isfinite(sh[i-1]) and len(h5)>=10:
            atr=np.nanmean(fdr[max(0,i-20):i])
            if np.isfinite(atr) and atr>0:
                j,side=brk(h5,l5,sh[i-1],sl_[i-1])
                if j is not None:
                    e=max(o5[j],sh[i-1]) if side=='up' else min(o5[j],sl_[i-1])
                    emit('B1',i,side,e,(e-atr if side=='up' else e+atr),p5,j)
        o2,h2,l2,c2,p2=sl(480,959)
        if np.isfinite(cmean[i-1]) and len(h2)>=10:
            trend='up' if clo[i-1]>cmean[i-1] else 'dn'
            bnd=sh[i-1] if trend=='up' else sl_[i-1]; opp=sl_[i-1] if trend=='up' else sh[i-1]
            mods=mod[p2]; j=None
            for k in range(len(h2)):
                if mods[k]>899: break
                if (trend=='up' and h2[k]>bnd) or (trend=='dn' and l2[k]<bnd): j=k; break
            if j is not None:
                for k in range(j+1,len(h2)):
                    if (trend=='up' and l2[k]<=bnd) or (trend=='dn' and h2[k]>=bnd):
                        emit('B2',i,trend,bnd,opp,p2,k); break
        o1,h1,l1,c1,p1=sl(480,719); o2,h2,l2,c2,p2=sl(720,1259)
        if len(h1)>=90 and len(h2)>=10 and np.isfinite(med4[i-1]) and med4[i-1]>0:
            if (h1.max()-l1.min())>2.0*med4[i-1]:
                c12=float(c1[-1]); mid=(h1.max()+l1.min())/2
                side='dn' if c12>mid else 'up'
                emit('C1',i,side,c12,(l1.min() if side=='up' else h1.max()),p2,0)
        o2,h2,l2,c2,p2=sl(480,959); o8=float(opn[i]); mr=med[i-1]; mods=mod[p2]
        j=None
        for k in range(len(h2)):
            if mods[k]<570: continue
            if mods[k]>840: break
            if abs(c2[k]-o8)>2*mr: j=k; break
        if j is not None:
            side='dn' if c2[j]>o8 else 'up'; e=float(c2[j])
            emit('C2',i,side,e,(e+mr if side=='dn' else e-mr),p2,j)
        j=None
        for k in range(len(h2)):
            if mods[k]>540: break
            if abs(c2[k]-o8)>2*mr: j=k; break
        if j is not None:
            side='dn' if c2[j]>o8 else 'up'; e=float(c2[j])
            emit('D3',i,side,e,(e+mr if side=='dn' else e-mr),p2,j)
        if np.isfinite(rank[i]) and rank[i]<=0.25 and len(h2)>=10:
            j,side=brk(h2,l2,sh[i-1],sl_[i-1])
            if j is not None:
                e=max(o2[j],sh[i-1]) if side=='up' else min(o2[j],sl_[i-1])
                emit('D1',i,side,e,(sl_[i-1] if side=='up' else sh[i-1]),p2,j)
        o1,h1,l1,c1,p1=sl(480,569); o2,h2,l2,c2,p2=sl(570,959)
        if len(h1)>=90 and len(h2)>=10:
            rh,rl=h1.max(),l1.min(); j,side=brk(h2,l2,rh,rl)
            if j is not None:
                ext=h2[j] if side=='up' else l2[j]; ret=None
                for k in range(j,min(j+4,len(h2))):
                    if side=='up':
                        ext=max(ext,h2[k])
                        if c2[k]<rh: ret=k; break
                    else:
                        ext=min(ext,l2[k])
                        if c2[k]>rl: ret=k; break
                if ret is not None:
                    e=rh if side=='up' else rl
                    if abs(ext-e)>0: emit('D2',i,side,e,ext,p2,ret)
    return pd.DataFrame(out,columns=['pair','date','family','exit_kind','side','risk_bp','gross_R','nights']),int(np.isfinite(rng).sum())
    return pd.DataFrame(out, columns=['pair','date','family','exit_kind','side','risk_bp','gross_R','nights'])
if __name__=='__main__':
    import time
    for pair in sys.argv[1:]:
        t0=time.time(); d,nok=run_pair(pair, list(range(2010,2026)))
        d.to_csv('/downloads/audit_pack/vx_%s.csv'%pair, index=False)
        print('%-7s %5d rows  %5.1fs  %s'%(pair,len(d),time.time()-t0, d.groupby('family').size().to_dict()), flush=True)
