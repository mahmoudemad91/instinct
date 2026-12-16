"""Per-cell statistics for the seven families, from books produced by re-running each cell.

Every declared factor is wired the way the gate runner wires it: X1 receives p1 as `a` with cbuf at its
default, X2 receives p1 as `cbuf` with `a` at its default, and the executed values are written into the
table so the row says what ran. F7 runs on M30 as the pre-registration declares.
The resume key carries every field written, so a row cannot be silently reused after a change of panel
or wiring.
Plain one-sample t, as the programme uses; criterion 3.1 records that it is not cluster-aware.
"""
import sys, os, csv, math, argparse
sys.path.insert(0,'/workspace'); sys.path.insert(0,'/workspace/rebuild/stage3/impl'); sys.path.insert(0,'/workspace/rebuild/stage5')
import pandas as pd
OUT='/workspace/rebuild/stage3/out'
FAM={'F1':dict(impl='f1_a_v2',tf='4h',mode_col='entry'),
     'F2':dict(impl='f2_a_v2',tf='4h',mode_col='mode'),
     'F3':dict(impl='f3_a_v2',tf='4h',mode_col='mode'),
     'F4':dict(impl='f4_a_v3',tf='4h',mode_col='mode'),
     'F5':dict(impl='f5_a_v2',tf='4h',mode_col='mode'),
     'F6':dict(impl='f6_a_v2',tf='30min',mode_col=None),
     'F7':dict(impl='f7_a_v2',tf='30min',mode_col='mode')}
COLS=['pair','mode','arm','theta','p1','p2','tf','exec_a','exec_b','exec_c','entered','mean_net_r','sd_net_r','t','k','clusters','cluster_t','mean_gross_r','mean_cost_r']

def stats(v):
    n=len(v)
    if n==0: return None,None,0
    s=sum(v); m=s/n
    if n<2: return m,0.0,n
    var=(sum(x*x for x in v)-s*s/n)/(n-1)
    sd=math.sqrt(var) if var>0 else 0.0
    return m,(m/(sd/math.sqrt(n)) if sd>0 else 0.0),n

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--family',required=True)
    q=ap.parse_args(); d=FAM[q.family]; A=__import__(d['impl'])
    g=pd.read_csv('/workspace/results/%s_grid.csv'%q.family.lower())
    out=os.path.join(OUT,'PERCELL_%s.csv'%q.family); new=not os.path.exists(out); done=set()
    if not new:
        for r in csv.DictReader([l for l in open(out) if not l.startswith('#')]):
            done.add((r['pair'],r['mode'],r['arm'],r['theta'],r['p1'],r['p2'],r['tf'],r['exec_a'],r['exec_b'],r['exec_c'],r['k']))
    f=open(out,'a',newline=''); w=csv.writer(f)
    if new:
        f.write('# Per-cell statistics for %s, implementation A, every declared factor wired as the gate runner wires it.\n'%q.family)
        f.write('# exec_* record what actually ran. Plain one-sample t (criterion 3.1: not cluster-aware).\n')
        w.writerow(COLS)
    n=0
    for _,r in g.iterrows():
        pair=r['pair']; arm=r['arm']; theta=float(r['theta']); p1=float(r['p1'])
        p2=float(r['p2']) if 'p2' in g.columns else float(r['b'])
        mode=r[d['mode_col']] if d['mode_col'] else ''
        tf=d['tf']; kk=str(r['k']) if 'k' in g.columns else ''
        if arm=='X2': a_arg=1.0; c_arg=p1; exec_a=''; exec_c=p1
        else: a_arg=p1; c_arg=0.25; exec_a=p1; exec_c=''
        key=(pair,mode,arm,str(theta),str(p1),str(p2),tf,str(exec_a),str(p2),str(exec_c),kk)
        if key in done: continue
        book=[]
        if q.family=='F6': A.run(pair,theta,float(r['k']),a_arg,p2,arm=arm,tf=tf,book=book)
        elif q.family=='F1': A.run(pair,theta,a_arg,p2,arm=arm,tf=tf,strict=(mode=='S'),cbuf=c_arg,book=book)
        else: A.run(pair,theta,a_arg,p2,arm=arm,tf=tf,mode=mode,cbuf=c_arg,book=book)
        m,t,nn=stats([x['net_r'] for x in book])
        sd=''
        if nn>1:
            s=sum(x['net_r'] for x in book); var=(sum(x['net_r']**2 for x in book)-s*s/nn)/(nn-1)
            sd=math.sqrt(var) if var>0 else 0.0
        # Cluster-aware t beside the plain one. The trades in a cell are not independent: they overlap in time
        # within a pair, so the plain one-sample t overstates precision. Clusters are entry days; the figure is
        # the t of the per-cluster mean net R, which is the conservative reading and is reported, not substituted.
        cl={}
        for x in book: cl.setdefault(str(x['entry_ts'])[:10],[]).append(x['net_r'])
        cm=[sum(v)/len(v) for v in cl.values()]
        cm_,ct_,cn_=stats(cm)
        # Gross and cost means read off the book, so the cost/price decomposition is a measurement rather than an
        # inference from a two-point difference across the risk multiplier.
        mg=sum(x['gross_r'] for x in book)/nn if nn else ''
        mc=sum(x['cost_r'] for x in book)/nn if nn else ''
        w.writerow([pair,mode,arm,theta,p1,p2,tf,exec_a,p2,exec_c,nn,m,sd,t,kk,cn_,ct_,mg,mc]); f.flush(); done.add(key); n+=1
    f.close(); print(q.family,'cells written',n,'->',out)

if __name__=='__main__': main()
