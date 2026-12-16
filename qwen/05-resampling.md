# 5. The resampling logic: 1-minute HistData into H4 and M30 bars

**Question answered:** what turns the one-minute vendor files into H4 and M30 bars, and does the timezone conversion move a bar's close into the next day.

Files quoted:

- `build_bars.py`, sha256 `bfac40b972dc7cb34d62fa64ff489483541e6044ac598b9e880e4f9b2da345c8`, the script that produced `data/bars/*.pkl`
- `lib.py` lines 4 to 21, sha256 `2165f1358d8f236f4925835247f998ac0faf1459b9bfa9acc8a7b75e42a72b06`, the loader and the resampler used by the family scripts

The downloader is `fetch_hist.py` (sha256 `73829682af263052f707b9b4e5e5b97a42e69b0e154ff9382b7f4fe659b309cb`). It only fetches the vendor zips into `data/hist/` and does no conversion; the conversion is entirely `build_bars.py`.

## 5.1 `build_bars.py`, verbatim

```python
import os,io,zipfile,sys
import numpy as np,pandas as pd
from zoneinfo import ZoneInfo
HIST='/workspace/data/hist'; OUT='/workspace/data/bars'; os.makedirs(OUT,exist_ok=True)
NY=ZoneInfo('America/New_York'); LDN=ZoneInfo('Europe/London')
def year_df(pair,y):
    p=os.path.join(HIST,'%s_%d.zip'%(pair,y))
    if not os.path.exists(p): return None
    z=zipfile.ZipFile(p); csv=[n for n in z.namelist() if n.lower().endswith('.csv')][0]
    d=pd.read_csv(io.BytesIO(z.read(csv)),sep=';',header=None,names=['stamp','o','h','l','c','v'],dtype={'stamp':str})
    d['t']=pd.to_datetime(d.stamp,format='%Y%m%d %H%M%S').dt.tz_localize(NY).dt.tz_convert(LDN)
    return d.set_index('t')[['o','h','l','c']]
def build(pair):
    parts={'4h':[],'30min':[]}
    for y in range(2010,2026):
        d=year_df(pair,y)
        if d is None or len(d)==0: print(pair,y,'missing'); continue
        for tf in parts:
            parts[tf].append(d.resample(tf,label='left',closed='left').agg({'o':'first','h':'max','l':'min','c':'last'}).dropna())
    for tf,fr in parts.items():
        x=pd.concat(fr).sort_index(); x=x[~x.index.duplicated()]
        x.to_pickle(os.path.join(OUT,'%s_%s.pkl'%(pair,tf)))
        print(pair,tf,len(x),str(x.index[0])[:16],str(x.index[-1])[:16],flush=True)
for p in sys.argv[1].split(','): build(p)
```

## 5.2 The loader and resampler in `lib.py`, lines 4 to 21

```python
HIST='/workspace/data/hist'
NY=ZoneInfo('America/New_York'); LDN=ZoneInfo('Europe/London')
@functools.lru_cache(maxsize=6)
def load_m1(pair,years):
    fr=[]
    for y in years:
        p=os.path.join(HIST,'%s_%d.zip'%(pair,y))
        if not os.path.exists(p) or not zipfile.is_zipfile(p): continue
        z=zipfile.ZipFile(p); csv=[n for n in z.namelist() if n.lower().endswith('.csv')][0]
        d=pd.read_csv(io.BytesIO(z.read(csv)),sep=';',header=None,names=['stamp','o','h','l','c','v'],dtype={'stamp':str})
        d['t']=pd.to_datetime(d.stamp,format='%Y%m%d %H%M%S').dt.tz_localize(NY).dt.tz_convert(LDN)
        fr.append(d[['t','o','h','l','c']])
    if not fr: return pd.DataFrame(columns=['o','h','l','c'])
    x=pd.concat(fr).sort_values('t').drop_duplicates('t').set_index('t')
    return x[['o','h','l','c']]
def to_bars(m1,tf):
    r={'o':'first','h':'max','l':'min','c':'last'}
    return m1.resample(tf,label='left',closed='left').agg(r).dropna()
```

## 5.3 The three checks, answered from the code

**Open is the first minute's open.** Line 19 of `build_bars.py` aggregates `{'o':'first'}` over the minutes that fall in each bin, and the minute frame it aggregates is sorted by timestamp and de-duplicated (line 17 of `lib.py`, `sort_values('t').drop_duplicates('t')`). `first` therefore means the earliest minute in the bin, not the first row as the vendor happened to order it.

**Close is the last minute's close.** Same line, `'c':'last'`: the latest minute inside the bin. No smoothing, no settling, no use of the next bin's first minute.

**The conversion happens before resampling, not after.** Line 11 of `build_bars.py` and line 14 of `lib.py`: the vendor stamp is parsed as naive, localised to `America/New_York`, then converted to `Europe/London`. Only then does `resample` run. So the bins are built on the converted index, and a bar's label is a London timestamp.

**No bar's close is taken from a later bar.** The aggregation is within-bin, `label='left'` puts the label at the start of the bin, and `closed='left'` makes the bin half-open on the right, so a bar labelled 00:00 contains minutes from 00:00 up to but not including 04:00. Nothing reads forward.

## 5.4 What the grid actually is, which is the one thing a reviewer should know here

The bins are aligned to absolute time, not to London wall-clock midnight, and the label is London local. Those are two different statements and the data shows the difference.

From `data/bars/XAUUSD_4h.pkl`:

- 25 March 2010, before the London change: bars labelled `00:00+0000`, `04:00+0000`, `08:00+0000`, `12:00+0000`, `16:00+0000`, `20:00+0000`.
- 29 March 2010, after it: bars labelled `01:00+0100`, `05:00+0100`, `09:00+0100`, `13:00+0100`, `17:00+0100`, `21:00+0100`.
- 15 December 2010, back on winter time: `00:00+0000` through `20:00+0000` again.

The six bars a day are the same six absolute four-hour blocks all year. What changes at the daylight-saving change is the local label, by exactly one hour. The bins are aligned to 00:00 UTC, and the label reports that instant in London time.

Three consequences, stated rather than glossed:

1. **The close is never shifted into the next day.** A summer bar labelled `21:00+0100` covers 21:00 to 23:59 London and closes at 23:59 London on that date. Its label date is also its London date.
2. **The London day and the labelled day are offset by an hour in summer.** The bar labelled `2010-06-15 01:00+0100` is 00:00 UTC on 15 June. A rule that groups bars by the date part of the label is grouping by the UTC day, which in summer is one hour behind the London day.
3. **Section 6 of the package says H4 bars are built in Europe/London time.** That is true of the labels and of the minute conversion. It is not true of the bin boundaries, which are UTC-aligned. For a rule that only needs a four-hour bar this changes nothing; for a session rule that depends on where the London day starts, it does. Whether the package should say "UTC-aligned bins, London labels" is a documentary question for the owner and is not changed here.

I have not verified what happens to bin lengths at the transition itself, and I am not asserting it. The rows to check are the last bars of 26 March and the first bar of 28 March 2010 in `data/bars/XAUUSD_4h.pkl`; the Sunday open appears as a single bar labelled `2010-03-28 21:00+0100`.

## 5.5 M30

The same script builds `30min` in the same loop, with the same aggregation and the same conversion, into `data/bars/<pair>_30min.pkl`. The 30-minute bars used by H2 and H5 therefore share the alignment described above.

