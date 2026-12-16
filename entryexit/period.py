"""Criterion 3, the half I had not run: does the edge survive splitting the sample by period?"""
import sys, numpy as np, json
sys.path.insert(0,'/workspace/rebuild/stage3')
import entryexit
PAIRS=['EURUSD','GBPUSD','USDJPY','NSXUSD','XAUUSD']
out={}
for exp in ['A','B']:
    rows=[]
    for p in PAIRS:
        for r in entryexit.run(p,exp): rows.append((r['entry_ts'][:4],r['net_r'],r['gross_r'],p))
    print('=== experiment',exp)
    yr={}
    for y,n,g,p in rows: yr.setdefault(y,[]).append(n)
    for y in sorted(yr):
        a=np.array(yr[y]); print('   %s n %4d net mean %+.4f'%(y,len(a),a.mean()))
    for lo,hi in [('2011','2017'),('2018','2025')]:
        a=np.array([n for y,n,g,p in rows if lo<=y<=hi]); print('   %s-%s n %4d net mean %+.4f'%(lo,hi,len(a),a.mean()))
    # per-instrument by half
    for p in PAIRS:
        for lo,hi in [('2011','2017'),('2018','2025')]:
            a=np.array([n for y,n,g,pp in rows if pp==p and lo<=y<=hi])
            if len(a): print('     %-7s %s-%s n %3d net %+.4f'%(p,lo,hi,len(a),a.mean()))
    out[exp]={y:float(np.mean(v)) for y,v in yr.items()}
json.dump(out,open('/workspace/rebuild/stage3/out/ENTRYEXIT_PERIODS.json','w'),indent=1)
