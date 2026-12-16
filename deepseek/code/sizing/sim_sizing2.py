"""Sizing study, prereg 25. Real trade order, circular paths with monotone day offsets."""
import json, numpy as np, statistics as st, datetime as dt
SEQ=json.load(open('/workspace/results/tokyo_usdjpy_seq.json'))
DATES=[dt.date.fromisoformat(s[0][:10]) for s in SEQ]; RS=[s[1] for s in SEQ]
N=len(RS)
CUM=[(d-DATES[0]).days for d in DATES]; SPAN=CUM[-1]
def gen(start,maxn=2500):
    for step in range(maxn):
        j=(start+step)%N
        yield j, CUM[j] + ((start+step)//N)*SPAN
def full(risk,conv,paths=1000,seed=7,maxn=2500):
    rng=np.random.default_rng(seed); starts=rng.integers(0,N,paths)
    passes=[]; breach=0; inc=0; pass60=0; breach60=0; pass120=0
    for s in starts:
        bal=5000.0; init=5000.0; floor=init*0.90; phase=1; p1t=init*1.08; p2t=None
        day0=None; days=set(); done=None
        for j,off in gen(int(s),maxn):
            d=off
            if day0 is None: day0=d
            days.add(d); bal*=(1.0+risk*RS[j])
            if bal<=floor: done=('breach',d); break
            nd=len(days)
            if phase==1 and bal>=p1t and nd>=3:
                phase=2; p2t=bal*1.05
                if conv=='B': floor=bal*0.90
                days={d}
            elif phase==2 and bal>=p2t and nd>=3:
                done=('pass',d); break
        if done is None: inc+=1
        elif done[0]=='pass':
            dd=done[1]-day0; passes.append(dd)
            if dd<=60: pass60+=1
            if dd<=120: pass120+=1
        else:
            breach+=1
            if done[1]-day0<=60: breach60+=1
    passes.sort()
    return dict(p=len(passes)/paths,p60=pass60/paths,p120=pass120/paths,b=breach/paths,b60=breach60/paths,
                inc=inc/paths,med=st.median(passes) if passes else None,
                med60=st.median([x for x in passes if x<=60]) if any(x<=60 for x in passes) else None)
if __name__=='__main__':
    print('%-5s %5s %7s %7s %7s %7s %9s %9s'%('conv','risk','pass','pass60','breach','breach60','med_days','med_60d'))
    out={}
    for conv in ['A','B']:
        for r in [0.005,0.01,0.02,0.03,0.05]:
            s=full(r,conv); out['%s_%s'%(conv,r)]=s
            print('%-5s %4.1f%% %6.1f%% %6.1f%% %6.1f%% %6.1f%% %9s %9s'%(conv,r*100,100*s['p'],100*s['p60'],100*s['b'],100*s['b60'],s['med'],s['med60']))
    json.dump(out,open('/workspace/results/sizing.json','w'),indent=1)
