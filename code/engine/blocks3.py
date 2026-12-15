import pandas as pd, numpy as np
SIZE=5000.0; FLOOR=4500.0; P1=5400.0; P2=5250.0; DAILY=0.03; RISK=0.0055
def mul(e): return min(1.0,max(0.0,(e-FLOOR)/500.0))
def sim(tr,start,target):
    bal=start; cur=None; dayopen=bal
    for day,rr,mae in tr:
        if day!=cur: cur=day; dayopen=bal
        ru=RISK*start*mul(bal); w=bal-mae*ru
        if w<=FLOOR: return 'breach',day
        if w<=dayopen-DAILY*dayopen: return 'breach',day
        bal=bal+rr*ru
        if bal>=target: return 'pass',day
        if bal<=FLOOR: return 'breach',day
    return 'open',(tr[-1][0] if tr else 0)
def onepath(tr):
    o1,d1=sim(tr,SIZE,P1)
    if o1!='pass': return o1,d1
    later=[t for t in tr if t[0]>d1]
    if not later: return 'open',d1
    return sim(later,SIZE,P2)
B=pd.read_csv('/downloads/audit_pack/book4_rebuilt.csv'); B['dt']=pd.to_datetime(B.dt)
A=pd.Timestamp('2011-01-01'); k=((B.dt-A).dt.days//60).astype(int); blocks={}
for b,g in B.groupby(k):
    if b<0: continue
    off=((g.dt-A).dt.days.values-60*b).astype(int).tolist()
    blocks[int(b)]=[(o,float(r),max(1.0,-float(r)),pd.Timestamp(d)) for o,r,d in zip(off,g.net_R,g.dt)]
ks=sorted(blocks)[:-1]
def outcome(b,drop=None):
    tr=[t for t in blocks[b] if drop is None or t[3].month not in drop]
    if not tr: return 'empty',0
    return onepath([(t[0],t[1],t[2]) for t in tr])
rows=[]
for b in ks:
    st=A+pd.Timedelta(days=60*b); o,d=outcome(b)
    rows.append((b,st.year,st.month,o,d,len(blocks[b])))
T=pd.DataFrame(rows,columns=['block','year','month','outcome','day','n']); T['is2023']=T.year==2023
def summ(x,lab):
    n=len(x); p=(x.outcome=='pass').sum(); br=(x.outcome=='breach').sum()
    print('%-40s blocks %3d  pass %2d (%4.1f%%)  breach %d  open %d'%(lab,n,p,100*p/n,br,(x.outcome=='open').sum()))
print('V1 all blocks, 2023 flagged:'); summ(T,'2011-2025 all')
print(T[T.is2023][['block','year','month','n','outcome','day']].to_string(index=False))
print(); print('V2 2023 excluded:'); summ(T[~T.is2023],'2011-2025 without 2023')
r3=[]
for b in T[T.is2023].block:
    o,d=outcome(b,drop={2,3,4,5,6,7}); n=len([t for t in blocks[b] if t[3].month not in {2,3,4,5,6,7}])
    r3.append((b,o,d,n))
R3=pd.DataFrame(r3,columns=['block','outcome','day','trades_kept'])
print(); print('V3 2023 blocks with Feb-Jul trades dropped:'); print(R3.to_string(index=False))
print('pass %d of %d'%((R3.outcome=='pass').sum(),len(R3)))
T.to_csv('/downloads/audit_pack/blocks3.csv',index=False)
