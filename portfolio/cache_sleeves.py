"""Cache each family's daily sleeve: the family's 540 cells averaged into one daily net R series."""
import sys, pandas as pd
sys.path.insert(0,'/workspace/rebuild/stage3/impl')
FAM={'F1':'f1_a_v2','F2':'f2_a_v2','F3':'f3_a_v2','F4':'f4_a_v2','F5':'f5_a_v2','F7':'f7_a_v2'}
for fam in sys.argv[1:]:
    mod=__import__(FAM[fam]); g=pd.read_csv('/workspace/results/%s_grid.csv'%fam.lower())
    col='entry' if fam=='F1' else 'mode'; acc={}; ncell=0
    for _,r in g.iterrows():
        arm=r['arm']; theta=float(r['theta']); p1=float(r['p1']); b=float(r['p2'] if 'p2' in g.columns else r['b'])
        mode=r[col]; a_arg=1.0 if arm=='X2' else p1; cbuf=p1 if arm=='X2' else 0.25
        book=[]; kw=dict(arm=arm,tf='1d',cbuf=cbuf,book=book)
        try:
            if mod.__name__=='f1_a_v2': mod.run(r['pair'],theta,a_arg,b,strict=(mode=='S'),**kw)
            else: mod.run(r['pair'],theta,a_arg,b,mode=mode,**kw)
        except Exception: continue
        if not book: continue
        ncell+=1
        for t in book: 
            d=str(t['entry_ts'])[:10]; acc[d]=acc.get(d,0.0)+t['net_r']
    s=pd.Series(acc).sort_index()/max(1,ncell)
    s.to_csv('/workspace/rebuild/stage3/out/SLEEVE_%s.csv'%fam)
    print(fam,'cells',ncell,'days',len(s),'mean %+.5f'%s.mean(),flush=True)
