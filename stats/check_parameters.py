"""Combined parameter and panel check. Every verdict is computed from files; nothing is written in.

For each family it answers three questions and prints PASS or FAIL for each:
  A. PANEL. Did every cell execute on the panel the pre-registration declares for that family
     (CLEAN_SWEEP_PREREG.md line 65: H4, except F6 and F7 which run M30)? Read from the gate file's tf column.
  B. DECLARED FACTORS EXECUTED. For every factor the family declares, does the gate file record which value
     ran, and do at least two distinct executed values appear across the cells that declare the factor?
     Read from the exec_* columns the runner writes.
  C. X2 SWEEP ROUTED. Within each X2 group (pair, mode, theta, b) are all three declared c values present in
     exec_c, and is the arm's unused parameter recorded as not executed?
Usage: check_parameters.py [--gate FAMILY=PATH ...] [--only FAMILY] [--json]
"""
import csv, sys, os, collections, json, argparse
sys.path.insert(0,'/workspace/rebuild/stage3/impl'); sys.path.insert(0,'/workspace/rebuild/stage5')

DECLARED={'F1':dict(panel='4h',factors=['theta','a','b','c','reading'],panel_col='tf'),
          'F2':dict(panel='4h',factors=['theta','a','b','c','mode'],panel_col='tf'),
          'F3':dict(panel='4h',factors=['theta','a','b','c','mode'],panel_col='tf'),
          'F4':dict(panel='4h',factors=['theta','a','b','c','mode'],panel_col='tf'),
          'F5':dict(panel='4h',factors=['theta','a','b','c','mode'],panel_col='tf'),
          'F6':dict(panel='30min',factors=['k','a','b'],panel_col='tf'),
          'F7':dict(panel='30min',factors=['theta','a','b','c','mode'],panel_col='tf')}
GRIDS={f:'/workspace/results/%s_grid.csv'%f.lower() for f in ('F1','F2','F3','F4','F5','F6','F7')}
GATES={'F1':'out/F1v3_GATE.csv','F2':'out/F2v3_GATE.csv','F3':'out/F3v3_GATE.csv',
       'F4':'out/F4v3_GATE.csv','F5':'out/F5v3_GATE.csv','F6':'out/F6_GATE.csv','F7':'out/F7v3_GATE.csv'}
# Families whose runner cannot support the full certification, with what its verdict line must say. The label is
# printed with the verdict, not in a footnote, so a reader can tell from the line which families had a call-level
# reproduction pass and which did not.
CAVEAT={'F6':('CERTIFICATION WEAKER THAN THE OTHER SIX: call-level reproduction pass UNAVAILABLE because run_f6.py '
              'writes no per-trade digest, so no F6 file can carry a count; the factor test reads the DECLARATION '
              'not the call, because out/F6_GATE.csv carries no exec_theta and no exec_k, so a factor never '
              'executed would still read as present; labelled rather than excluded')}
EXECCOL={'a':'exec_a','b':'exec_b','c':'exec_c','reading':'exec_reading','mode':'exec_reading',
         'theta':'exec_theta','k':'exec_k'}

def rows(p):
    with open(p) as f:
        return list(csv.DictReader([l for l in f if not l.startswith('#')]))

def check(fam,path):
    d=DECLARED[fam]; r=rows(path); out={}
    # Every verdict prints actual rows against the rows its grid declares, in the line itself, so a run cut
    # part-way through a family cannot wear a PASS whichever test is or is not run on it.
    try: exp=len(rows(GRIDS[fam]))
    except Exception: exp=None
    out['rows']=dict(actual=len(r), expected=exp, ok=(exp is not None and len(r)==exp))
    # A. panel
    if d['panel_col'] in (r[0] if r else {}):
        got=collections.Counter(x[d['panel_col']] for x in r)
        out['panel']=dict(ok=set(got)=={d['panel']}, detail=dict(got), declared=d['panel'])
    else:
        out['panel']=dict(ok=False, detail={'no %s column'%d['panel_col']:len(r)}, declared=d['panel'])
    # B. declared factors executed
    fb={}
    for fac in d['factors']:
        col=EXECCOL.get(fac)
        if col is None or (r and col not in r[0]):
            fb[fac]=dict(ok=False, why='no executed-value column for this factor')
            continue
        vals=[x[col] for x in r if x[col] not in ('','None')]
        distinct=sorted(set(vals))
        fb[fac]=dict(ok=len(distinct)>=2, distinct=distinct[:6], n_recorded=len(vals))
    out['factors']=fb
    # C. X2 c sweep
    # Not applicable is decided from the DECLARATION, and the line says so, because no grid in this programme has
    # a c column: the sweep levels live in the grid's p1 slot for X2 cells, and F6's grid carries three distinct
    # p1 values per X2 group just as the others do. So an exemption earned by the grid's shape is not available
    # here; the honest reading is that F6 declares no c factor, and the line states that rather than implying the
    # grid has no sweep. A grid that declares c while the family omits it stays a FAIL.
    if 'c' not in d['factors']:
        try: x2g=[x for x in csv.DictReader(open(GRIDS[fam])) if x.get('arm')=='X2']
        except Exception: x2g=[]
        kf=[k for k in ('pair','mode','theta','b','k') if x2g and k in x2g[0]]
        grp=collections.defaultdict(set)
        for x in x2g: grp[tuple(x[k] for k in kf)].add(x.get('p1'))
        lv=sorted(set(len(v) for v in grp.values()))
        out['x2']=dict(ok=None, applicable=False, decided_by='family declares no c factor',
                       grid_note='the grid carries %d X2 groups with %s distinct p1 per group, so the grid does '
                                 'have a sweep; the exemption is the declaration, not the grid'%(len(grp),lv),
                       why='not applicable: this family declares no c factor, so there is no c sweep to test')
    else:
        x2=[x for x in r if x.get('arm')=='X2']
        if not x2 or 'exec_c' not in x2[0]:
            out['x2']=dict(ok=False, why='no exec_c column in the X2 rows')
        else:
            g=collections.defaultdict(set)
            for x in x2: g[(x['pair'],x.get('mode',''),x['theta'],x['p2'])].add(x['exec_c'])
            # the number of levels comes from the grid, not from a literal
            # declared levels come from the GRID's own p1 column for X2 cells, not from the record being tested
            try: grid=list(csv.DictReader(open(GRIDS[fam])))
            except OSError as e:
                out['x2']=dict(ok=False, why='cannot read the grid to learn the declared levels: %s'%e); return out
            levels=len(set(g['p1'] for g in grid if g['arm']=='X2'))
            complete=sum(1 for v in g.values() if len(v)==levels and v!={''})
            unused=collections.Counter(str(x.get('exec_a')) for x in x2)
            out['x2']=dict(ok=(complete==len(g) and len(g)>0 and set(unused) <= {'None',''}),
                           groups=len(g), groups_with_all_three_c=complete, exec_a_values=dict(unused))
    # D. uniqueness: a gate file with duplicated rows must not pass anything
    # the key carries every factor column the file has, so a family whose grid varies k cannot collide
    fcols=[c for c in ('pair','mode','arm','theta','k','p1','p2','tf') if r and c in r[0]]
    keys=[tuple(x[c] for c in fcols) for x in r]
    dup=len(keys)-len(set(keys))
    out['unique']=dict(ok=dup==0, rows=len(r), distinct=len(set(keys)), duplicates=dup)
    return out

IMPL={'F1':'f1_a_v2','F2':'f2_a_v2','F3':'f3_a_v2','F4':'f4_a_v3','F5':'f5_a_v2','F6':'f6_a_v2','F7':'f7_a_v2'}
MODE_COL={'F1':'mode','F2':'mode','F3':'mode','F4':'mode','F5':'mode','F7':'mode'}

def deep(fam,path,n=2,require_digest=True,offset=0,chunk=None,all_cells=False):
    """Leave the record and reach the call. Two limits are stated rather than hidden:

    (a) The re-run takes its inputs from the row's own recorded exec_* values, so on its own it is circular
        for value-fidelity: a runner that routes wrongly and records the wrong route's values reproduces its
        own row. What it does catch is a row that cannot reproduce itself, which is the misroute-and-record-
        the-intent case, and that is the case that actually happened.
    (b) It compares the row's book_digest when the row has one. The digest is a hash over every trade's
        entry_ts, exit_ts, exit_reason and net_r plus the count, and the row's digest_version must equal the
        checker's, so a definition change is reported as a version difference and never as a book difference.
        It falls back to the trade count only when the row has no digest at all, saying which it used.
        A count-only comparison cannot see a change that moves exits without moving the count.
    Sampling is one row per (pair, mode, arm) stratum, so coverage is spread rather than the first rows of
    the file.
    """
    import pandas as pd
    from run_family_v2 import digest, DIGEST_VERSION
    A=__import__(IMPL[fam]); r=rows(path)
    if not r or 'exec_a' not in r[0]:
        return dict(ok=False, sampled=0, why='gate file records no executed values, so the call cannot be re-reached')
    strata=collections.OrderedDict()
    for x in r:
        k=(x['pair'],x.get('mode',''),x.get('arm',''))
        strata.setdefault(k,[]).append(x)
    picks=[]
    # A-80: this test used to sit inside the n>=len(r) branch, so its two conditions could never both be true and
    # the refusal never printed; the else branch sampled n strata and dropped the offset and the chunk silently.
    if chunk and n<len(r) and not all_cells:
        return dict(ok=False, sampled=0, why='a slice was asked for with --deep %d on a %d-row file: a slice is '
                    'a slice of the full pass, not of a sample'%(n,len(r)))
    if all_cells or n>=len(r):
        # A-81: --deep-all does not depend on arithmetic against the row count, so one extra row cannot turn a
        # requested full pass into a silent sample. The verdict says which switch produced the count.
        mode='all-cells via --deep-all' if all_cells else 'all-cells via --deep %d >= %d rows'%(n,len(r))
        picks=list(r)[offset:offset+chunk] if chunk else list(r)
        items=[]
    else:
        mode='sample: one row per stratum, %d strata'%min(n,len(strata))
        items=list(strata.items())
    for k,v in items[:n]:
        if k[2]=='X2' and 'exec_c' in v[0]:
            def dist(x):
                try: return abs(float(x['exec_c'])-0.25)
                except Exception: return -1.0
            picks.append(max(v,key=dist))
        else:
            picks.append(v[0])
    used='digest' if 'book_digest' in r[0] else 'count'
    if used=='count' and require_digest:
        return dict(ok=False, sampled=0, why='row carries no book_digest and the digest is required; a count-only '
                    'comparison cannot see a change that moves exits without moving the count')
    bad=[]
    for x in picks:
        book=[]; tf=x.get('tf','4h')
        # A-82: this used to rebind `mode`, which above holds the description of the switch that produced the
        # count, so pass_mode reported the last pick's mode letter (S for a full pass, L for a sample) instead.
        row_mode=x.get(MODE_COL.get(fam,'mode'),'') if fam!='F6' else ''
        a_val=float(x['exec_a']) if x['exec_a'] not in ('','None') else 1.0
        c_val=float(x['exec_c']) if x.get('exec_c','') not in ('','None') else 0.25
        theta=float(x['exec_theta']) if x.get('exec_theta') not in (None,'','None') else float(x['theta'])
        p2=float(x['exec_b']) if x.get('exec_b') not in (None,'','None') else float(x['p2'])
        if fam=='F6': A.run(x['pair'],theta,float(x['exec_k']),a_val,p2,arm=x['arm'],tf=tf,book=book)
        elif fam=='F1': A.run(x['pair'],theta,a_val,p2,arm=x['arm'],tf=tf,strict=(row_mode=='S'),cbuf=c_val,book=book)
        else: A.run(x['pair'],theta,a_val,p2,arm=x['arm'],tf=tf,mode=row_mode,cbuf=c_val,book=book)
        if used=='digest':
            if x.get('digest_version')!=DIGEST_VERSION:
                bad.append((x['pair'],x.get('mode',''),x['arm'],x['theta'],x['p1'],'digest version %s != %s'%(x.get('digest_version'),DIGEST_VERSION))); continue
            if digest(book)!=x['book_digest']: bad.append((x['pair'],x.get('mode',''),x['arm'],x['theta'],x['p1'],'digest mismatch'))
        else:
            if len(book)!=int(x['trades_a']): bad.append((x['pair'],x.get('mode',''),x['arm'],x['theta'],x['p1'],len(book),x['trades_a']))
    covered=len(set((x['pair'],x.get('mode',''),x.get('arm','')) for x in picks))
    return dict(ok=len(bad)==0, sampled=len(picks), strata=len(strata), strata_covered=covered,
                cells_total=len(r), evidence=used, pass_mode=mode, mismatches=bad[:4])

def selftest():
    """The negative control as a fixture. It writes both files it uses, so its verdict does not depend on
    tree state, and it requires the control to pass the record test and fail the deep test, so a claim that
    the record alone cannot convict a run cannot quietly become false."""
    import subprocess, os
    os.makedirs('/tmp/selftest',exist_ok=True)
    neg='/tmp/selftest/negctrl.csv'; pos='/tmp/selftest/posctrl.csv'
    for f in (neg,pos):
        if os.path.exists(f): os.remove(f)
    def run(cmd):
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode!=0:
            print('SELFTEST FAIL: %s exited %d\n%s'%(' '.join(cmd),r.returncode,r.stderr.strip()[-600:])); sys.exit(1)
    run([sys.executable,'broken_runner.py','--family','F3','--arm','','--grid','neg_grid.csv','--out',neg])
    run([sys.executable,'run_family_v2.py','--family','F3','--arm','','--grid','neg_grid.csv','--out',pos])
    negr=check('F3',neg); negd=deep('F3',neg,40)
    posr=check('F3',pos); posd=deep('F3',pos,40)
    ok = (negr['x2']['ok'] is True) and (negd['ok'] is False) and (posd['ok'] is True)
    print('SELFTEST %s: control record X2 %s (must be True), control deep %s (must be False), control deep evidence %s; fixture deep %s (must be True), evidence %s'%(
        'PASS' if ok else 'FAIL', negr['x2']['ok'], negd['ok'], negd.get('evidence'), posd['ok'], posd.get('evidence')))
    return 0 if ok else 1

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--gate',action='append',default=[]); ap.add_argument('--grid',action='append',default=[])
    ap.add_argument('--only',default=None); ap.add_argument('--json',action='store_true')
    ap.add_argument('--selftest',action='store_true'); ap.add_argument('--deep',type=int,default=0,help='cells to attempt: >= the file row count runs the full pass; '
                    'smaller samples one row per stratum, capped at this many strata (a sample, not a pass)')
    ap.add_argument('--deep-offset',type=int,default=0); ap.add_argument('--deep-chunk',type=int,default=0)
    ap.add_argument('--deep-all',action='store_true',help='full pass over every cell, independent of the row count')
    q=ap.parse_args()
    if q.selftest: sys.exit(selftest())
    if (q.deep_offset or q.deep_chunk) and not (q.deep or q.deep_all):
        sys.exit('refused: --deep-offset/--deep-chunk given without --deep. The slice would be ignored and the '
                 'whole family re-run, reporting a full pass for a slice that never happened')
    if q.deep_offset and not q.deep_chunk:
        sys.exit('refused: --deep-offset without --deep-chunk. The offset would be silently ignored')
    gates=dict(GATES)
    for spec in q.grid:
        k,v=spec.split('=',1); GRIDS[k]=v
    for spec in q.gate:
        k,v=spec.split('=',1); gates[k]=v
    fams=[q.only] if q.only else list(DECLARED)
    res={f:check(f,gates[f]) for f in fams}
    if q.deep or q.deep_all:
        for f in fams: res[f]['deep']=deep(f,gates[f],q.deep,offset=q.deep_offset,chunk=(q.deep_chunk or None),
                                          all_cells=q.deep_all)
    # A-83: one aggregate verdict, and a non-zero exit when any family fails. Without this a statistics pass that
    # reads exit status cannot tell a partial file from a certified one, and the --json path returned before any
    # verdict existed, so a caller saw none at all.
    failed=[]
    for f,v in res.items():
        bad=[]
        if not v.get('rows',{}).get('ok',False): bad.append('rows %s of %s'%(v.get('rows',{}).get('actual'),v.get('rows',{}).get('expected')))
        if not v['panel']['ok']: bad.append('panel')
        if not v['unique']['ok']: bad.append('unique')
        if not all(x['ok'] for x in v['factors'].values()): bad.append('factors')
        if v['x2']['ok'] is False: bad.append('x2')
        if v.get('deep') and not v['deep']['ok']: bad.append('deep')
        if bad: failed.append((f,bad))
    agg=dict(ok=len(failed)==0, families={f:('PASS' if f not in [x[0] for x in failed] else 'FAIL') for f in res},
             failed=[dict(family=f, tests=b) for f,b in failed])
    if q.json:
        print(json.dumps(dict(families=res, aggregate=agg), indent=1))
        sys.exit(0 if agg['ok'] else 1)
    for f,v in res.items():
        rw=v.get('rows',{'actual':0,'expected':None,'ok':False})
        p='PASS' if (v['panel']['ok'] and rw['ok']) else 'FAIL'
        b_all=all(x['ok'] for x in v['factors'].values())
        b=', '.join('%s:%s%s'%(k,'ok' if x['ok'] else 'FAIL',(' %d distinct'%len(x.get('distinct',[]))) if x.get('distinct') else '') for k,x in v['factors'].items())
        c=('N/A (%s)'%v['x2'].get('decided_by','no c sweep')) if v['x2']['ok'] is None else ('PASS' if v['x2']['ok'] else 'FAIL')
        d=v.get('deep')
        print('%s RECORD-LEVEL: rows %d of %s expected %s | panel %s (%s) | unique %s | factors %s [%s] | X2 %s (%s)%s%s'%(
              f, rw['actual'], rw['expected'],
              'PASS' if rw['ok'] else 'PARTIAL - a partial file cannot pass',
              p, v['panel']['detail'],
              'PASS' if v['unique']['ok'] else 'FAIL %d dup'%v['unique']['duplicates'],'PASS' if b_all else 'FAIL',b,c,
              {k:v['x2'][k] for k in v['x2'] if k!='ok'},
              (' | ' + CAVEAT[f]) if f in CAVEAT else '',
              (' | CALL-LEVEL deep %s (%s)'%('PASS' if d['ok'] else 'FAIL', ('%d of %d cells reproduce their own record, %d of %d strata covered, evidence %s, %s'%(d['sampled'],d.get('cells_total',0),d.get('strata_covered',0),d.get('strata',0),d.get('evidence','?'),d.get('pass_mode',''))) if d['sampled'] else d.get('why',''))) if d else ''))

    print('AGGREGATE: %s%s'%('PASS - every family certified at every test run' if agg['ok'] else
          'FAIL - ' + '; '.join('%s: %s'%(f,', '.join(b)) for f,b in failed),
          '' if agg['ok'] else ' (a partial or failing family is not certified and does not enter a ranking)'))
    sys.exit(0 if agg['ok'] else 1)

main()
