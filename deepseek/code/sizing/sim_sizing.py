"""Sizing study, prereg section 25. Real trade order, circular paths, both drawdown conventions."""
import json, numpy as np, datetime as dt, statistics as st
SEQ=json.load(open('/workspace/results/tokyo_usdjpy_seq.json'))
DATES=[dt.date.fromisoformat(s[0][:10]) for s in SEQ]; RS=[s[1] for s in SEQ]
N=len(RS)
def path(start,n=2500):
    idx=[(start+i)%N for i in range(n)]
    return idx
def run_one(start,risk,conv,maxn=2500,min_days=3):
    bal=5000.0; init=5000.0
    p1_target=init*1.08; p2_target=None
    floor=init*0.90
    phase=1; phase_start_bal=init; phase_start_day=None; days=set()
    idx=path(start,maxn)
    for step,i in enumerate(idx):
        d=DATES[i]
        if phase_start_day is None: phase_start_day=d
        days.add(d)
        bal*= (1.0+risk*RS[i])
        # breach
        if bal<=floor: return ('breach',phase,(d-phase_start_day).days)
        nd=len(days)
        if phase==1 and bal>=p1_target and nd>=min_days:
            phase=2; phase_start_bal=bal; p2_target=bal*1.05
            if conv=='B': floor=bal*0.90
            phase_start_day=d; days={d}
            continue
        if phase==2 and bal>=p2_target and nd>=min_days:
            return ('pass',2,(d-phase_start_day).days)
    return ('incomplete',phase,(DATES[idx[-1]]-phase_start_day).days if phase_start_day else 0)
def study(risk,conv,paths=1000,seed=7):
    rng=np.random.default_rng(seed)
    starts=rng.integers(0,N,paths)
    res=[run_one(int(s),risk,conv) for s in starts]
    # days to funded measured over the whole run: need total days from start
    out=[]
    for s,r in zip(starts,res): out.append((r[0],r[1],r[2]))
    return out
def summarise(risk,conv,paths=1000):
    rng=np.random.default_rng(7)
    starts=rng.integers(0,N,paths)
    passes=0; breaches=0; inc=0; dlist=[]
    for s in starts:
        bal=5000.0; init=5000.0; floor=init*0.90
        phase=1; p1t=init*1.08; p2t=None
        start_day=DATES[int(s)]; phase_start_day=start_day; days=set()
        done=None
        for step,i in enumerate(path(int(s))):
            d=DATES[i]; days.add(d)
            bal*=(1.0+risk*RS[i])
            if bal<=floor: done=('breach',d); break
            nd=len(days)
            if phase==1 and bal>=p1t and nd>=3:
                phase=2; p2t=bal*1.05
                if conv=='B': floor=bal*0.90
                phase_start_day=d; days={d}
            elif phase==2 and bal>=p2t and nd>=3:
                done=('pass',d); break
        if done is None: inc+=1
        elif done[0]=='pass': passes+=1; dlist.append((done[1]-start_day).days)
        else: breaches+=1
    dlist.sort()
    med=st.median(dlist) if dlist else None
    within60=sum(1 for x in dlist if x<=60)/paths
    return dict(passp=passes/paths,breachp=breaches/paths,incp=inc/paths,med=med,within60=within60)
if __name__=='__main__':
    for conv in ['A','B']:
        print('convention',conv)
        for risk in [0.005,0.01,0.02,0.03,0.05]:
            s=summarise(risk,conv,1000)
            print('  risk %4.1f%%  pass %5.1f%%  breach %5.1f%%  incomplete %4.1f%%  median days %s  pass within 60d %5.1f%%'%(
                risk*100,100*s['passp'],100*s['breachp'],100*s['incp'],s['med'],100*s['within60']))
