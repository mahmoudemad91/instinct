import numpy as np, pandas as pd, glob, sys, datetime as dt
from zoneinfo import ZoneInfo
NY = ZoneInfo("America/New_York")

def build(pair):
    files = sorted(glob.glob(f"csv/DAT_ASCII_{pair}_M1_*.csv"))
    ts_l, o_l, h_l, l_l, c_l = [], [], [], [], []
    for f in files:
        df = pd.read_csv(f, sep=';', header=None, names=['t','o','h','l','c','v'],
                         dtype={'t':str,'o':float,'h':float,'l':float,'c':float,'v':float})
        t = pd.to_datetime(df['t'], format='%Y%m%d %H%M%S')
        idx = pd.DatetimeIndex(t).tz_localize('America/New_York', ambiguous='NaT', nonexistent='shift_forward')
        bad = idx.isna()
        if bad.any():
            print(f, "ambiguous/nonexistent stamps dropped:", int(bad.sum()), flush=True)
        idx = idx[~bad]
        o = df['o'].values[~bad]; h = df['h'].values[~bad]; l = df['l'].values[~bad]; c = df['c'].values[~bad]
        ts_l.append(idx.view('int64')//10**9)
        o_l.append(o); h_l.append(h); l_l.append(l); c_l.append(c)
    ts = np.concatenate(ts_l); o=np.concatenate(o_l); h=np.concatenate(h_l); l=np.concatenate(l_l); c=np.concatenate(c_l)
    order = np.argsort(ts, kind='stable')
    ts,o,h,l,c = ts[order],o[order],h[order],l[order],c[order]
    keep = np.ones(len(ts), bool); keep[1:] = ts[1:] != ts[:-1]           # drop duplicate stamps, keep first
    good = keep & (o>0)&(h>0)&(l>0)&(c>0) & (h>=l)
    ts,o,h,l,c = ts[good],o[good],h[good],l[good],c[good]
    print(f"{pair}: rows={len(ts)} first={dt.datetime.utcfromtimestamp(ts[0])} last={dt.datetime.utcfromtimestamp(ts[-1])}", flush=True)
    np.savez_compressed(f"{pair}_m1.npz", ts=ts, o=o.astype('float64'), h=h.astype('float64'), l=l.astype('float64'), c=c.astype('float64'))

for p in ["EURUSD","GBPUSD"]:
    build(p)
