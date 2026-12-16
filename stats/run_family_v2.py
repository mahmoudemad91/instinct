"""Re-run a family with every declared parameter wired to its own column and the executed values recorded.

Wiring, per CLEAN_SWEEP_PREREG.md section 5: X1 sweeps a (the ATR stop multiple) and uses cbuf at its
default; X2 sweeps c (the displacement beyond the structural level) and does not use a. The grid carries
one column, p1, which holds a in X1 cells and c in X2 cells; this runner routes it to the parameter the
arm actually reads, and records which parameter received it.
Every row records the executed panel, the executed reading or mode, and the executed a, b and c.
"""
import sys, os, csv, argparse, collections
sys.path.insert(0,'/workspace'); sys.path.insert(0,'/workspace/rebuild/stage3/impl'); sys.path.insert(0,'/workspace/rebuild/stage5')
import pandas as pd

FAM={
 'F1':dict(a='f1_a_v2',b='f1_b_v2',tf='4h',mode_col='entry'),
 'F2':dict(a='f2_a_v2',b='f2_b_v2',tf='4h',mode_col='mode'),
 'F3':dict(a='f3_a_v2',b='f3_b_v2',tf='4h',mode_col='mode'),
 'F4':dict(a='f4_a_v3',b='f4_b_v3',tf='4h',mode_col='mode'),
 'F5':dict(a='f5_a_v2',b='f5_b_v2',tf='4h',mode_col='mode'),
 'F7':dict(a='f7_a_v2',b='f7_b_v2',tf='30min',mode_col='mode'),
}
OUT='/workspace/rebuild/stage3/out'
FIELDS=['entry_ts','entry_px','exit_ts','exit_px','exit_reason','net_r']
COLS=['pair','mode','arm','theta','p1','p2','tf','exec_panel','exec_a','exec_b','exec_c','exec_reading',
      'trades_a','trades_b','diff_count']+['diff_'+f for f in FIELDS]+['max_abs_net_r_diff','gate_strict','gate_1e9','book_digest','digest_version',
      'exec_theta','exec_k']

def digest(book):
    """A hash over every trade's entry_ts, exit_ts, exit_reason and net_r plus the count, so two books that
    share a distribution and a sum cannot share the hash. Version-stamped: a row records which definition
    produced it, so a change of definition is visible rather than inferred as a run defect."""
    import hashlib
    h=hashlib.sha256()
    for t in book:
        h.update(('%s|%s|%s|%.6f;'%(t['entry_ts'],t['exit_ts'],t['exit_reason'],t['net_r'])).encode())
    h.update(('n=%d'%len(book)).encode())
    return h.hexdigest()[:32]

# A-75b: the version label is derived from the code it names, not declared beside it. Bumping the string while
# leaving digest() alone now requires changing this book or the function, so the label cannot lie on its own.
FIXED_TEST_BOOK=[{'entry_ts':'2020-01-01 00:00','exit_ts':'2020-01-01 04:00','exit_reason':'target','net_r':1.5},
                 {'entry_ts':'2020-01-02 08:00','exit_ts':'2020-01-02 09:00','exit_reason':'stop','net_r':-1.0}]
DIGEST_VERSION='v3-'+digest(FIXED_TEST_BOOK)[:8]

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--family',required=True); ap.add_argument('--arm',default='X2'); ap.add_argument('--grid',default=None); ap.add_argument('--out',default=None)
    q=ap.parse_args(); d=FAM[q.family]
    A=__import__(d['a']); B=__import__(d['b'])
    g=pd.read_csv(q.grid or '/workspace/results/%s_grid.csv'%q.family.lower())
    if q.arm: g=g[g['arm']==q.arm]
    out=q.out or os.path.join(OUT,'%sv4_GATE.csv'%q.family); new=(not os.path.exists(out)) or os.path.getsize(out)==0; done=set()
    if not new:
        for r in csv.DictReader([l for l in open(out) if not l.startswith('#')]):
            if r.get('pair'): done.add((r['pair'],r['mode'],r['arm'],r['theta'],r['p1'],r['p2'],r['tf']))
    f=open(out,'a',newline=''); w=csv.writer(f)
    if new:
        f.write('# %s re-run with every declared parameter wired to its own column (CLEAN_SWEEP_PREREG.md section 5).\n'%q.family)
        f.write('# X1 cells sweep a and use cbuf at its default; X2 cells sweep c and do not use a. exec_* columns record what actually ran.\n')
        f.write('# strict = exact on count and every event field AND exact on net R; gate_1e9 allows |net R diff| <= 1e-9.\n')
        w.writerow(COLS)
    n=0
    for _,r in g.iterrows():
        pair=r['pair']; arm=r['arm']; theta=float(r['theta']); p1=float(r['p1'])
        p2=float(r['p2'] if 'p2' in g.columns else r['b'])
        mode=r[d['mode_col']]; tf=d['tf']
        key=(pair,mode,arm,str(theta),str(p1),str(p2),tf)
        if key in done: continue
        if arm=='X2':
            a_arg=1.0; c_arg=p1; exec_a=None; exec_c=p1
        else:
            a_arg=p1; c_arg=0.25; exec_a=p1; exec_c=None
        kw=dict(arm=arm,tf=tf)
        if q.family=='F1':
            bA=[]; bB=[]
            A.run(pair,theta,a_arg,p2,strict=(mode=='S'),cbuf=c_arg,book=bA,**kw)
            B.run(pair,theta,a_arg,p2,strict=(mode=='S'),cbuf=c_arg,book=bB,**kw)
        else:
            bA=[]; bB=[]
            A.run(pair,theta,a_arg,p2,mode=mode,cbuf=c_arg,book=bA,**kw)
            B.run(pair,theta,a_arg,p2,mode=mode,cbuf=c_arg,book=bB,**kw)
        m=min(len(bA),len(bB)); dd={k:0 for k in FIELDS}
        for x,y in zip(bA[:m],bB[:m]):
            for k in FIELDS:
                if x[k]!=y[k]: dd[k]+=1
        mags=[abs(x['net_r']-y['net_r']) for x,y in zip(bA[:m],bB[:m])]
        row={'pair':pair,'mode':mode,'arm':arm,'theta':theta,'p1':p1,'p2':p2,'tf':tf,
             'exec_panel':tf,'exec_a':exec_a,'exec_b':p2,'exec_c':exec_c,'exec_reading':mode,
             'trades_a':len(bA),'trades_b':len(bB),'diff_count':len(bA)-len(bB),
             'max_abs_net_r_diff':max(mags) if mags else 0.0,
             'gate_strict':int(len(bA)==len(bB) and all(v==0 for v in dd.values())),
             'gate_1e9':int(len(bA)==len(bB) and all(v<=1e-9 for v in mags)),
             'book_digest':digest(bA),'digest_version':DIGEST_VERSION,
             'exec_theta':theta,'exec_k':(str(r['k']) if 'k' in g.columns else '')}
        row.update({'diff_'+k:v for k,v in dd.items()})
        w.writerow([row[c] for c in COLS]); f.flush(); done.add(key); n+=1
    f.close(); print(q.family,q.arm,'cells written',n,'->',out)

if __name__=='__main__': main()
