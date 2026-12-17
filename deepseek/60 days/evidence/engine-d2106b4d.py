"""Gross edge versus cost by horizon. Pre-registered design only (FX-HORIZON-COST-2026-12-17)."""
import numpy as np, pandas as pd, json, sys, datetime as dt

PIP = {'EURUSD':0.0001,'GBPUSD':0.0001}
COST_PIPS = {'EURUSD':3.5,'GBPUSD':4.0}      # spread + 2x slip + commission(0.5)
SWAP_PIPS_NIGHT = 0.4
HORIZONS = {'M15':15,'H1':60,'H4':240,'D1':1440}

# ---------- DST transitions for America/New_York, 2000-2030 ----------
def nth_sunday(year, month, n):
    d = dt.date(year, month, 1)
    # weekday(): Mon=0 ... Sun=6
    first_sun = d + dt.timedelta(days=(6 - d.weekday()) % 7)
    return first_sun + dt.timedelta(days=7*(n-1))
def last_sunday(year, month):
    d = dt.date(year, month+1, 1) - dt.timedelta(days=1)
    return d - dt.timedelta(days=(d.weekday()+1) % 7)

def dst_dates(y):
    if y >= 2007:
        return nth_sunday(y,3,2), nth_sunday(y,11,1)
    return nth_sunday(y,4,1), last_sunday(y,10)

EPOCH = dt.date(1970,1,1)
D0 = {y: (dst_dates(y)[0]-EPOCH).days for y in range(1999,2032)}
D1_ = {y: (dst_dates(y)[1]-EPOCH).days for y in range(1999,2032)}

def is_dst(day_ord):
    """day_ord = days since epoch of the LOCAL date. DST if local date in [start,end)."""
    yrs = pd.DatetimeIndex(pd.to_datetime(day_ord, unit='D', origin='unix')).year.values
    s = np.array([D0[y] for y in yrs]); e = np.array([D1_[y] for y in yrs])
    return (day_ord >= s) & (day_ord < e)

def bars_for(ts, o, h, l, c, bar_min):
    """Bars on the FX-day grid anchored at 17:00 New York local."""
    # local wall-clock seconds: offset depends on the instant's DST state
    # approximate local date first: use UTC date +-1; resolve by iteration on the anchor instead
    utc_day = (ts // 86400)
    # local date candidate: the FX day is determined by local time; compute local secs using
    # offset from the UTC-date DST state, then refine the day boundary below.
    dst_utc = is_dst(utc_day)
    loc = ts - np.where(dst_utc, 4*3600, 5*3600)          # local wall clock secs
    day_ord = (loc - 17*3600) // 86400
    # anchor in UTC: local 17:00 of that FX day, offset from that local date
    dst_day = is_dst(day_ord)
    anchor = day_ord*86400 + 17*3600 + np.where(dst_day, 4*3600, 5*3600)
    minute = (ts - anchor) // 60
    assert (minute >= 0).all() and (minute < 1560).all(), (minute.min(), minute.max())
    slot = minute // bar_min
    key = day_ord.astype('int64')*100 + slot
    assert (np.diff(key) >= 0).all(), "keys not monotone"
    # group
    starts = np.r_[0, np.flatnonzero(np.diff(key)) + 1]
    counts = np.diff(np.r_[starts, len(key)])
    bo = o[starts]; bc = c[starts + counts - 1]
    bh = np.maximum.reduceat(h, starts); bl = np.minimum.reduceat(l, starts)
    b_start = anchor[starts] + slot[starts]*bar_min*60
    b_end   = anchor[starts] + (slot[starts]+1)*bar_min*60
    return dict(start=starts, count=counts, first=starts, last=starts+counts-1,
                o=bo, h=bh, l=bl, c=bc, t=b_start, t_end=b_end, day=day_ord[starts])

def wilder_atr(h, l, c, span=14):
    n = len(c); tr = np.empty(n)
    tr[0] = h[0]-l[0]
    hh, ll, cc = h[1:], l[1:], c[:-1]
    tr[1:] = np.maximum(hh-ll, np.maximum(np.abs(hh-cc), np.abs(cc-ll)))
    atr = np.full(n, np.nan)
    if n <= span: return atr
    atr[span-1] = tr[:span].mean()
    k = (span-1)/span
    for i in range(span, n):
        atr[i] = atr[i-1]*k + tr[i]/span
    return atr

def run(pair, hz):
    bar_min = HORIZONS[hz]
    d = np.load(f"{pair}_m1.npz")
    ts, o, h, l, c = d['ts'], d['o'], d['h'], d['l'], d['c']
    B = bars_for(ts, o, h, l, c, bar_min)
    nb = len(B['c'])
    atr = wilder_atr(B['h'], B['l'], B['c'])
    cost_price = COST_PIPS[pair]*PIP[pair]
    swap_price = (SWAP_PIPS_NIGHT*PIP[pair]) if hz == 'D1' else 0.0
    # contiguous next-bar check
    cont = np.zeros(nb, bool); cont[:-1] = (B['t'][1:] == B['t_end'][:-1])
    prevc = np.r_[np.nan, B['c'][:-1]]
    ret = B['c'] - prevc
    valid = np.zeros(nb, bool)
    valid[1:-1] = cont[:-2] & np.isfinite(atr[1:-1]) & (ret[1:-1] != 0)
    idx = np.flatnonzero(valid)
    first = B['first']; last = B['last']
    hl, ll, ol, cl = h.tolist(), l.tolist(), o.tolist(), c.tolist()
    n = len(idx)
    gR = np.empty(n); netR = np.empty(n); costR = np.empty(n); atrs = np.empty(n)
    etype = np.zeros(n, dtype='int8')   # 0 time, 1 stop, 2 target
    years = np.empty(n, dtype='int32'); mons = np.empty(n, dtype='int32')
    tstamps = np.empty(n, dtype='int64')
    for k, i in enumerate(idx):
        a = atr[i]; e = B['c'][i]; dirn = 1.0 if ret[i] > 0 else -1.0
        if dirn > 0:
            stop = e - a; tgt = e + 2*a
        else:
            stop = e + a; tgt = e - 2*a
        j0 = first[i+1]; j1 = last[i+1]
        r = None; et = 0
        for j in range(j0, j1+1):
            hj = hl[j]; lj = ll[j]; oj = ol[j]
            if dirn > 0:
                if lj <= stop:
                    r = (min(oj, stop) - e)/a; et = 1; break
                if hj >= tgt:
                    r = (max(oj, tgt) - e)/a; et = 2; break
            else:
                if hj >= stop:
                    r = (e - max(oj, stop))/a; et = 1; break
                if lj <= tgt:
                    r = (e - min(oj, tgt))/a; et = 2; break
        if r is None:
            r = dirn*(cl[j1] - e)/a
        gR[k] = r; atrs[k] = a; etype[k] = et
        costR[k] = cost_price/a + swap_price/a
        tstamps[k] = B['t'][i]
    # timestamps -> year
    yrs = pd.DatetimeIndex(pd.to_datetime(tstamps, unit='s', utc=True)).year.values
    return dict(pair=pair, horizon=hz, n=n, gR=gR, costR=costR, atr=atrs, years=yrs, nb=nb, etype=etype,
                m1=len(ts), bar_start=B['t'][0], bar_end=B['t'][-1])

def stats(gR, costR, mask, lag=1):
    g = gR[mask]; c = costR[mask]
    n = len(g)
    if n < 2: return None
    m = g.mean(); sd = g.std(ddof=1); se = sd/np.sqrt(n)
    t = m/se
    # Newey-West with Bartlett kernel, lag bars
    x = g - m
    s0 = (x*x).sum()/n
    for L in range(1, lag+1):
        w = 1 - L/(lag+1)
        s0 += 2*w*(x[L:]*x[:-L]).sum()/n
    nw_se = np.sqrt(max(s0,1e-12)/n)
    net = g - c
    return dict(n=int(n), win=float((g>0).mean()), gross=float(m), sd=float(sd), t=float(t),
                t_nw=float(m/nw_se), cost=float(c.mean()), cost_med=float(np.median(c)),
                net=float(net.mean()), t_net=float(net.mean()/(net.std(ddof=1)/np.sqrt(n))))

out = {}
for pair in ['EURUSD','GBPUSD']:
    for hz in ['M15','H1','H4','D1']:
        R = run(pair, hz)
        full = np.ones(R['n'], bool); hold = R['years'] >= 2017; ins = R['years'] <= 2016
        rec = dict(pair=pair, horizon=hz, trades=int(R['n']), bars=int(R['nb']), m1=int(R['m1']),
                   atr_pips_med=float(np.median(R['atr'])/PIP[pair]),
                   atr_pips_mean=float(np.mean(R['atr'])/PIP[pair]),
                   exit_time=float((R['etype']==0).mean()), exit_stop=float((R['etype']==1).mean()),
                   exit_target=float((R['etype']==2).mean()),
                   first_bar=str(dt.datetime.utcfromtimestamp(int(R['bar_start']))),
                   last_bar=str(dt.datetime.utcfromtimestamp(int(R['bar_end']))))
        for tag, msk in [('full',full),('is',ins),('oos',hold)]:
            s = stats(R['gR'], R['costR'], msk, lag=1)
            rec[tag] = s
        out[f"{pair}_{hz}"] = rec
        print(pair, hz, rec['trades'], "gross %.4f cost %.4f net %.4f t %.2f t_nw %.2f" % (
            rec['full']['gross'], rec['full']['cost'], rec['full']['net'], rec['full']['t'], rec['full']['t_nw']), flush=True)
json.dump(out, open("out/results.json","w"), indent=1)
