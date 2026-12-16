import sys, json, numpy as np
sys.path.insert(0,'/workspace/rebuild/stage3')
import entryexit
from trend import MEASURED
pairs=['EURUSD','GBPUSD','USDJPY','NSXUSD','XAUUSD']
out={}
for exp in ['A','B']:
    allr=[]
    for p in pairs:
        t=entryexit.run(p,exp)
        g=np.array([r['gross_r'] for r in t]); n=np.array([r['net_r'] for r in t])
        allr+= [r['net_r'] for r in t]
        print('%s exp %s %-7s trades %4d gross %+.4f net %+.4f'%(p,exp,p,len(t),g.mean() if len(g) else 0,n.mean() if len(n) else 0),flush=True)
        out['%s|%s'%(exp,p)]=dict(n=len(t),gross=float(g.mean()) if len(g) else 0.0,net=float(n.mean()) if len(n) else 0.0)
    a=np.array(allr); print('  exp %s TOTAL trades %d net mean %+.4f net sd %.4f t %.2f'%(exp,len(a),a.mean(),a.std(ddof=1),a.mean()/(a.std(ddof=1)/np.sqrt(len(a)))),flush=True)
    out['%s|ALL'%exp]=dict(n=len(a),net=float(a.mean()),sd=float(a.std(ddof=1)))
json.dump(out,open('/workspace/rebuild/stage3/out/ENTRYEXIT_FIRSTPASS.json','w'),indent=1)
