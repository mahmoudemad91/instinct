"""Dependence-aware inference for a cell's mean net R, and for the sweep's maximum.

Estimand unchanged: mean net R per trade. Only the variance estimator changes.

Design, fixed before running:
- Trades cluster within entry days, so the resampling unit is the DAY in calendar order, and a moving-block
  bootstrap over days preserves local temporal structure. Per cell we keep per-day (count, sum of net R, sum of
  squares), so a replicate's cell mean and t are computed from the selected days only.
- The block length comes from the data: lag-1 autocorrelation of the headline cell's daily mean net R gives
  L = ceil(1/(1-rho)) clamped to [2,60]; sensitivity is reported at 0.5, 1, 2 and 4 times it.
- Newey-West on the trade series at lags 5, 10 and 22 is the cross-check by a different variance route.
- Selection correction: the whole 540-cell search is repeated inside every replicate and each replicate's maximum t
  is kept. Bootstrapping only the winning cell would be conditional on having selected it and would not correct the
  winner's curse.

Usage:
  dependence.py FAM --build START --limit N     build the per-day aggregates in resumable chunks
  dependence.py FAM                             assemble, then run the bootstrap and Newey-West
"""
import sys, os, csv, math, json, collections, glob
sys.path.insert(0, '/workspace')
sys.path.insert(0, '/workspace/rebuild/stage3/impl')
sys.path.insert(0, '/workspace/rebuild/stage5')
import numpy as np

FAM = {'F1': ('f1_a_v2', '4h', 'entry'), 'F2': ('f2_a_v2', '4h', 'mode'), 'F3': ('f3_a_v2', '4h', 'mode'),
       'F4': ('f4_a_v3', '4h', 'mode'), 'F5': ('f5_a_v2', '4h', 'mode'), 'F7': ('f7_a_v2', '30min', 'mode')}
OUT = '/workspace/rebuild/stage3/out'


def rows(p):
    return list(csv.DictReader([l for l in open(p) if not l.startswith('#')]))


def run_cell(fam, key, book):
    impl, tf, mc = FAM[fam]
    A = __import__(impl)
    pair, mode, arm, theta, p1, p2 = key
    a_arg = p1 if arm == 'X1' else 1.0
    c_arg = p1 if arm == 'X2' else 0.25
    if fam == 'F1':
        A.run(pair, theta, a_arg, p2, arm=arm, tf=tf, strict=(mode == 'S'), cbuf=c_arg, book=book)
    else:
        A.run(pair, theta, a_arg, p2, arm=arm, tf=tf, mode=mode, cbuf=c_arg, book=book)
    return book


def build(fam, start, limit):
    pc = rows(os.path.join(OUT, 'PERCELL_%s.csv' % fam))
    chunk = []
    for i in range(start, min(len(pc), start + limit)):
        x = pc[i]
        key = (x['pair'], x['mode'], x['arm'], float(x['theta']), float(x['p1']), float(x['p2']))
        book = run_cell(fam, key, [])
        per = collections.defaultdict(lambda: [0, 0.0, 0.0])
        for t in book:
            k = str(t['entry_ts'])[:10]
            r = per[k]
            r[0] += 1
            r[1] += t['net_r']
            r[2] += t['net_r'] * t['net_r']
        chunk.append(dict(key=key, per={k: v for k, v in per.items()}))
    np.save(os.path.join(OUT, 'DEPCHUNK_%s_%06d.npy' % (fam, start)), np.array(chunk, dtype=object), allow_pickle=True)
    print('chunk written for cells %d..%d of %d' % (start, start + len(chunk) - 1, len(pc)))


def assemble(fam):
    npz = os.path.join(OUT, 'DEP_%s.npz' % fam)
    if os.path.exists(npz):
        d = np.load(npz, allow_pickle=True)
        return d['cells'], d['count'], d['sum'], d['sumsq'], d['days']
    files = sorted(glob.glob(os.path.join(OUT, 'DEPCHUNK_%s_*.npy' % fam)))
    if not files:
        return None
    cells, per_list, allday = [], [], {}
    for f in files:
        for rec in np.load(f, allow_pickle=True):
            cells.append(tuple(rec['key']))
            per_list.append(rec['per'])
            for k in rec['per']:
                allday[k] = 1
    pc = rows(os.path.join(OUT, 'PERCELL_%s.csv' % fam))
    if len(cells) != len(pc):
        print('chunks hold %d cells, the family has %d' % (len(cells), len(pc)))
        return None
    days = sorted(allday)
    idx = {d: i for i, d in enumerate(days)}
    n = len(days)
    cnt = np.zeros((len(cells), n), dtype=np.float32)
    sm = np.zeros((len(cells), n), dtype=np.float32)
    sq = np.zeros((len(cells), n), dtype=np.float32)
    for i, per in enumerate(per_list):
        for k, (c, s, q) in per.items():
            j = idx[k]
            cnt[i, j] = c
            sm[i, j] = s
            sq[i, j] = q
    np.savez_compressed(npz, cells=np.array(cells, dtype=object), count=cnt, sum=sm, sumsq=sq, days=np.array(days))
    return np.array(cells, dtype=object), cnt, sm, sq, np.array(days)


def tstat(cnt, sm, sq):
    n = cnt.sum(1)
    s = sm.sum(1)
    q = sq.sum(1)
    m = s / np.maximum(n, 1)
    var = (q - s * s / np.maximum(n, 1)) / np.maximum(n - 1, 1)
    sd = np.sqrt(np.maximum(var, 0))
    with np.errstate(divide='ignore', invalid='ignore'):
        t = m / (sd / np.sqrt(np.maximum(n, 1)))
    return m, np.nan_to_num(t), n


def nw(x, lags):
    x = np.asarray(x, float)
    n = len(x)
    m = x.mean()
    e = x - m
    v = (e * e).mean()
    for l in range(1, lags + 1):
        gl = (e[l:] * e[:-l]).mean()
        v += 2 * (1 - l / (lags + 1)) * gl
    return m, m / math.sqrt(max(v, 1e-18) / n)


def main():
    fam = sys.argv[1] if len(sys.argv) > 1 else 'F1'
    if '--build' in sys.argv:
        start = int(sys.argv[sys.argv.index('--build') + 1])
        limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else 10 ** 9
        build(fam, start, limit)
        return
    got = assemble(fam)
    if got is None:
        print('build incomplete')
        return
    cells, cnt, sm, sq, days = got
    m, t, n = tstat(cnt, sm, sq)
    best = int(np.nanargmax(t))
    print('%s: %d cells over %d calendar days' % (fam, len(cells), len(days)))
    print('  headline cell %s: %d trades, mean %.6f, naive t %.3f' % (cells[best], n[best], m[best], t[best]))
    per_day = np.where(cnt[best] > 0, sm[best] / np.maximum(cnt[best], 1), np.nan)
    v = per_day[~np.isnan(per_day)]
    rho = float(np.corrcoef(v[:-1], v[1:])[0, 1]) if len(v) > 3 else 0.0
    L = int(min(60, max(2, math.ceil(1 / (1 - rho))))) if rho > 0 else 2
    print('  lag-1 autocorrelation of its daily mean %.3f -> block length L=%d (clamped 2..60)' % (rho, L))
    rng = np.random.default_rng(20261216)

    def boot(Lb, B):
        N = len(days)
        nb = math.ceil(N / Lb)
        out = np.empty((B, len(cells)), dtype=np.float32)
        for b in range(B):
            starts = rng.integers(0, N, size=nb)
            sel = np.concatenate([(s + np.arange(Lb)) % N for s in starts])[:N]
            _, tt, _ = tstat(cnt[:, sel], sm[:, sel], sq[:, sel])
            out[b] = tt
        return out

    res = dict(family=fam, headline=[str(c) for c in cells[best]], trades=int(n[best]), mean=float(m[best]),
               naive_t=float(t[best]), rho=rho, L=L, blocks={})
    for mult in (0.5, 1, 2, 4):
        Lb = max(2, int(round(L * mult)))
        B = int(os.environ.get('BOOT_B','1000')) if mult == 1 else int(os.environ.get('BOOT_B','1000'))//3
        sims = boot(Lb, B)
        hc = sims[:, best]
        lo, hi = np.percentile(hc, [2.5, 97.5])
        implied = float(np.mean(hc) / np.std(hc, ddof=1)) if np.std(hc) > 0 else float('nan')
        mx = sims.max(1)
        p_ex = float((mx >= t[best]).mean())
        res['blocks']['%.1fx' % mult] = dict(L=Lb, B=B, lo=float(lo), hi=float(hi), implied_t=implied,
                                             max_median=float(np.median(mx)), max_p95=float(np.percentile(mx, 95)),
                                             p_max_ge_observed=p_ex)
        print('  L=%d (%.1fx), B=%d: headline t interval [%.2f, %.2f], implied t %.3f | replicated-search max t: median %.2f, 95th %.2f, P(max>=observed) %.3f'
              % (Lb, mult, B, lo, hi, implied, float(np.median(mx)), float(np.percentile(mx, 95)), p_ex))
    book = run_cell(fam, tuple(cells[best]), [])
    x = np.array([r['net_r'] for r in book])
    res['newey_west'] = {}
    for lags in (5, 10, 22):
        mm, tt = nw(x, lags)
        res['newey_west'][str(lags)] = dict(mean=float(mm), t=float(tt))
        print('  Newey-West lags %d: mean %.6f, t %.3f' % (lags, mm, tt))
    json.dump(res, open(os.path.join(OUT, 'DEP_%s.json' % fam), 'w'), indent=1)
    print('  written out/DEP_%s.json' % fam)


main()
