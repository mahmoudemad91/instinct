# Look-ahead and correctness audit: defect register

Static documentary review of the code in `github.com/mahmoudemad91/instinct`, at the commit cloned on 16 December 2026. No engine was run, no strategy was executed, no statistic was computed, and no file in the repository was modified. Everything below is read off the source and off the programme documents that ship with it.

## What was reviewed

| Codebase | Files | Produces |
|---|---|---|
| `code/engine/` (engine5 and friends) | `engine5.py` 165 lines, `m1_lib_fixed.py` 18, `rebuild.py` 24, `mkcells.py` 46, `blocks3.py` 50, `ceiling.py` 75 | the trade book, `book4_rebuilt_full.csv` (11,490 rows, four cells), the ceiling grid, the block tables |
| `deepseek/code/engine/` | `lib.py` 36, `build_bars.py` 24, `fetch_hist.py` 36, `plainbreak_b.py` 46, `control_plainbreak.py` 41 | the bar files every sweep reads, and the Donchian baseline |
| `deepseek/code/families/` | 19 modules, `f1_a` to `f7_b` | the seven-family sweep (F1 to F7, 160 cells) |
| `deepseek/code/shapes/` | 10 modules, `spec.py`, `run_sr*`, `sr_a` to `sr_b3` | the 56-shape sweep (items 33 to 101) |
| `deepseek/code/sizing/` | `sim_sizing.py` 72, `sim_sizing2.py` 48, `sim_any.py` 43 | the sizing study behind the "1 percent" finding |

Two specifications were used to judge the code, not the code's own behaviour: `docs/programme/ROUND-SEVEN-PACKAGE-5fed890a.md` for what the rules are supposed to be, and `docs/preregistration/SIMULATION-SPECIFICATION-v1.0.md` for what the account simulation is supposed to test.

The two defects named in the brief are verified below and are entries D-03 and D-12. They are not claimed as discoveries.

## Summary

Twenty-six entries: six critical, five high, eleven medium, four low.

By direction of bias: five flattering, three punishing, one mixed, eleven indeterminate from the code alone, one documentary, and five that do not move a result.

The five flattering defects are D-05, D-06, D-08, D-09 and D-10. Two of them sit on the book itself or on the machinery that certifies it. D-05 is inside `XAUUSD_A2`, which is 3,153 of the book's 11,490 rows. D-08 and D-09 concern the two-implementation gate, which is the programme's only stated defence against a coding error.

The three punishing defects are D-03 (the known same-bar entry in `engine5.py`), D-17 (phase 2 priced off the phase 1 closing balance) and D-18 (adverse excursion floored at one R for every trade, winners included).

The single most serious finding is D-01, a look-ahead that is present in all seven F6 modules and therefore in every opening-range result the programme reports. It survives the two-implementation gate because both implementations share it. D-02 is next: the data pipeline treats the vendor's fixed-EST timestamps as New York local time, which moves every bar by an hour for about seven and a half months of the year.

None of this says what the corrected numbers are. Establishing the size and sign of any correction requires a re-run, which the freeze forbids.

---

## Critical

### D-01. The Crabel stretch includes the day it is used to trade. Look-ahead in all seven F6 modules.

Files and lines: `families/f6_a.py` 20-27 and 31-35; `f6_a2.py` 20-27 and 45-55; `f6_b.py` 26-30 and 34; `f6_b2.py` 41; `f6_c.py` 29-35 and 40-45; `f6_d.py` 38-45 and 49; `f6_sess.py` 33.

`f6_a.py`, lines 20 to 27:

```python
def stretch_series(x,day_bounds):
    """10-day average of min(high-open, open-low) from completed London days."""
    vals=[]; out={}
    for d,s,e in day_bounds:
        o=x['o'].values[s]; h=x['h'].values[s:e].max(); l=x['l'].values[s:e].min()
        vals.append(min(h-o,o-l))
        if len(vals)>=10: out[d]=sum(vals[-10:])/10
    return out
```

`f6_d.py`, lines 38 to 45, is the same construction written independently:

```python
    for di,(d,s,e) in enumerate(sess):
        hi=max(h[s:e]); lo=min(l[s:e]); op=o[s]
        dmin.append(min(hi-op,op-lo))
        ...
        if len(dmin)>=10: stretch[d]=sum(dmin[-10:])/10.0
```

What it does wrong. The value for day `d` is appended to the history and then immediately enters the average that is stored under the same key `d`. The average therefore contains the completed high and low of the day it is about to be used on. `run()` then reads `S=st[d]` for that same day and sets the trigger levels `up=orh+k*S` and `dn=orl-k*S`. The entry decision, and the entry price, are functions of a range that is only known at the session close. The docstring in `f6_a.py` and `f6_a2.py` says "from completed London days", which the code contradicts.

How often. Every F6 trade. There is no parameter setting at which the current day drops out, because the append and the read use the same dictionary key.

Direction. Indeterminate from the code alone. Two things are determinate: the rule that was run is not the rule that is specified, because the trigger threshold is partly a function of the day's own outcome; and the correction cannot be recovered by inspection. The effective threshold is a self-normalising one, roughly the prior nine-day mean rescaled, rather than the fixed prior-ten-day mean the rule declares. Whether that helps or hurts depends on the joint distribution of the stretch and the day's range, which is a run, not a read.

What it contaminates. Register rows 90, 93, 95 and 101 in `docs/register.md`, and the line "F6, opening range, declared rule: 40 cells, pooled median t -0.60, best cell GBPUSD touch X2 k=0.0 at t +1.81". The gate did not catch it because `f6_a` and `f6_b` are both wrong in the same way, and so are `f6_c` and `f6_d`, which are the pair that was written to be conformant.

### D-02. The loader treats fixed-EST vendor timestamps as New York local time, so every bar is an hour out for most of the year.

Files and lines: `code/engine/m1_lib_fixed.py` 13; `deepseek/code/engine/lib.py` 14; `deepseek/code/engine/build_bars.py` 11.

`lib.py`, line 14:

```python
        d['t']=pd.to_datetime(d.stamp,format='%Y%m%d %H%M%S').dt.tz_localize(NY).dt.tz_convert(LDN)
```

with `NY=ZoneInfo('America/New_York')` on line 5. `m1_lib_fixed.py` line 13 is the same statement written inline.

What it does wrong. The vendor states its own convention. HistData's FAQ, at https://www.histdata.com/f-a-q/, answers "What is the timeZone of the dates in the .csv files?" with "The timezone of all data is: Eastern Standard Time (EST) time-zone WITHOUT Day Light Savings adjustments." The detailed data specification page, at https://www.histdata.com/f-a-q/data-files-detailed-specification/, repeats the same sentence under every one of the six file formats. The timestamps are therefore a fixed UTC-5 offset, all year. Localising them with `America/New_York` applies United States daylight saving to a series that does not observe it, so from the second Sunday in March to the first Sunday in November the computed UTC instant is one hour earlier than the true one. The true conversion is a fixed offset, `Etc/GMT+5`.

Two consequences, and the second is worse than the first.

First, every bar is placed an hour early in London time for about seven and a half months of the year. A rule that selects bars by London hour, which is every session rule in the programme, is therefore operating on a window shifted an hour earlier in real time. The "08:00 to 09:29 London opening range" in `f6_c.py` line 47 is 09:00 to 10:29 London real time in summer.

Second, the four-hour bar grid itself moves. Pandas anchors resample bins to absolute time, so with the shifted index the bins sit at 01:00, 05:00, 09:00 UTC in summer and 00:00, 04:00, 08:00 UTC in winter. `qwen/05-resampling.md` section 5.4 states that the six bars a day are "the same six absolute four-hour blocks all year". That is true of the code's own timestamps and not of real time. The grid changes phase by an hour twice a year, and every daily aggregate built on the label date moves with it.

How often. Every bar in every result. The defect is in the pipeline, upstream of all five codebases.

Direction. Indeterminate. It is not a directional bias, it is a misalignment: the rules that were tested are not the rules that were declared, and the mismatch is seasonal, so the winter half of the sample is tested under a different session definition from the summer half. No sign can be attached to that without a re-run.

What it contaminates. Everything. Specifically it makes the reproducibility parameter recorded in `docs/programme/NEXT_STAGE_PROGRAMME.md` line 146, "the session timezone (Europe/London)", untrue: the session timezone that was actually applied is London-offset-from-a-New-York-clock. It also means `qwen/05-resampling.md` section 5.4 point 1, that a bar's close is never shifted into the next day, needs rechecking: with bins at 01:00, 05:00, 09:00, 13:00, 17:00 and 21:00 UTC in summer, the last bin of the UTC day is 21:00 to 01:00 UTC, which is 22:00 to 02:00 London, so that bar does close in the next London day.

Note on provenance. `code/PROVENANCE.md` states that `m1_lib_fixed.py` is not the original loader and that the original "died with the volume". The rebuilt book ran through this file, so the 11,490 rows are definitely affected. The original results may have used a different conversion that is now unrecoverable, which is a second reason no figure from before the wipe can be treated as reproduced.

### D-03. `engine5.py` C2 and D3 enter at the close of the bar whose range is then tested. Known defect, verified.

File and lines: `code/engine/engine5.py` 122-130 (C2) and 131-137 (D3); the exit loop is lines 40-49.

Lines 128 to 130:

```python
        if j is not None:
            side='dn' if c2[j]>o8 else 'up'; e=float(c2[j])
            emit('C2',i,side,e,(e+mr if side=='dn' else e-mr),p2,j)
```

Lines 135 to 137 are the same three lines for D3. `emit` then does:

```python
        gidx=start[i]+gpos[gi]
        fill=None
        for q in range(gi,len(gpos)):
            G=start[i]+gpos[q]
            if side=='up' and L[G]<=stop: fill=min(stop,O[G]); break
```

`gi` is `j`, the same bar the entry price came from, so the loop tests that bar's low (for a long) against a stop set relative to that bar's close. The bar's low may have printed before the close.

Verification. Confirmed against the source. `e` is `c2[j]`, `gi` is `j`, and the range is `range(gi, ...)`.

How often. Every C2 and D3 trade. The scan windows are lines 124-127 (C2, minutes 570 to 840) and 132-134 (D3, minutes 480 to 540), and a signal fires whenever the close is more than two median session ranges from the session open, so the population is large but the count is not knowable without a run.

Direction. Punishing, and this can be stated positively rather than guessed. `engine5.py` has one exit and no target anywhere in the file, so a same-bar test can only produce stop-outs. For a long, `fill=min(stop,O[G])`: if the bar's open is above the stop the fill is the stop and the trade records exactly minus one R; if the bar's open is below the stop the fill is the open and the trade records worse than minus one R. There is no path in this engine by which the same-bar test manufactures a win. The bias runs against the strategy.

### D-04. `engine5.py` D2 places the stop on the wrong side of the entry and prices the entry at a bar that is not the bar it fills on.

File and lines: `code/engine/engine5.py` 143-157.

```python
                ext=h2[j] if side=='up' else l2[j]; ret=None
                for k in range(j,min(j+4,len(h2))):
                    if side=='up':
                        ext=max(ext,h2[k])
                        if c2[k]<rh: ret=k; break
                    ...
                if ret is not None:
                    e=rh if side=='up' else rl
                    if abs(ext-e)>0: emit('D2',i,side,e,ext,p2,ret)
```

What it does wrong, in three layers.

For `side=='up'` the entry is `e=rh`, the level broken at bar `j`, and `ext` is the maximum high from bar `j` up to the return bar. Since `brk` only fires when `H>rh` at bar `j`, `ext` is strictly greater than `rh`. The stop passed to `emit` is therefore above the entry for a long. For `side=='dn'` the mirror holds: `ext` is the minimum low, below the entry for a short. `emit` computes `risk=abs(entry-stop)` and then tests `L[G]<=stop` for a long, which is true on the very first bar, so the trade exits at the next bar's open.

The R that results is `(O[ret]-rh)/(ext-rh)`, whose sign depends on whether the return bar opened above or below the breakout level. That is not a trading outcome.

Second layer: the entry price comes from bar `j` and the fill index is `ret`, so the price and the bar disagree.

Third layer: the return condition is `c2[ret]<rh` for a long, which proves the price is below `rh` at the moment the code says it bought at `rh`. The entry price is not achievable.

How often. Every D2 signal. D2 is not one of the four book cells, so the book is not affected, but any figure from `vx_*.csv` that includes D2 is.

Direction. Indeterminate, because the quantity being produced is not an R. It is not a bias, it is a malformed record.

### D-05. `engine5.py` A2 does not adjust the entry for a gap through the level, while every other breakout variant does.

File and lines: `code/engine/engine5.py` 82-85, against 79-81, 87-91, 96-103 and 138-142.

A2, lines 82 to 85:

```python
        o0,h0,l0,c0,p0=sl(0,479); oa,ha,la,ca,pa=sl(480,959)
        if len(h0)>=200 and len(ha)>=10:
            ah,al=h0.max(),l0.min(); j,side=brk(ha,la,ah,al)
            if j is not None: emit('A2',i,side,(ah if side=='up' else al),(al if side=='up' else ah),pa,j)
```

A1, line 80, A3 line 90, B1 line 102 and D1 line 141 all use the same form:

```python
                e=max(o2[j],rh) if side=='up' else min(o2[j],rl)
```

A2 is the only breakout variant in the file that passes the level itself as the entry with no reference to the break bar's open.

What it does wrong. `brk` finds the first bar whose high exceeds `ah` (for a long). If that bar opened above `ah`, the first available fill is its open, which is worse than `ah`. Recording `ah` credits the trade with a price that was not on offer. For a short the same asymmetry applies in the other direction: the code records `al` when the bar may have opened below it.

How often. Every A2 trade whose break bar gaps through the prior session extreme. From the code alone the rate is not knowable, but the population is large: `XAUUSD_A2` is 3,153 of the book's 11,490 rows, 27.4 percent, and `XAUUSD` opens through the Asian range often.

Direction. Flattering. The recorded entry is better than the achievable one, which shrinks `risk` and raises `gross_R` on every affected trade. This is the one flattering defect that lands directly on the book.

### D-06. `engine5.py` D1 gates on a range that includes the session the trade is taken inside.

File and lines: `code/engine/engine5.py` 34-37, 138-142, and 22-28 for the inputs.

```python
    rank=np.full(n,np.nan)
    for i in range(n):
        w=sd20[max(0,i-59):i+1]; w=w[np.isfinite(w)]
        if len(w)>=40 and np.isfinite(sd20[i]): rank[i]=float((w<=sd20[i]).mean())
```

with `S=pd.Series(rng)` and `sd20=S.rolling(20,min_periods=12).std()` on lines 29 and 33, and `rng[i]=g.h.values[msk].max()-g.l.values[msk].min()` over minutes 480 to 959 on line 23. The gate is line 138:

```python
        if np.isfinite(rank[i]) and rank[i]<=0.25 and len(h2)>=10:
```

What it does wrong. `sd20[i]` is a rolling standard deviation of the session range that ends at day `i`, so it contains day `i`'s own completed range. `rank[i]` compares that value against its own 60-day window, which also ends at `i`. D1's entry is a breakout inside day `i`'s session, minutes 480 to 959, so the gate that decides whether to trade knows the range of the session it is trading in. Every other lagged quantity in the file is lagged correctly: `med[i-1]` line 71, `sh[i-1]` and `sl_[i-1]` lines 97 and 100, `cmean[i-1]` line 105, `clo[i-1]` line 106, `med4[i-1]` line 117, `med[i-1]` line 122, `fdr[max(0,i-20):i]` line 98. `rank[i]` is the only unlagged signal input in the engine.

How often. Every D1 signal is gated by it, so the gate acts on every D1 trade, and it excludes roughly three quarters of the days it is applied to.

Direction. Likely flattering, with the mechanism stated rather than asserted. The gate keeps days whose realised session range is in the lowest quarter of the last 60 days. D1's stop is the prior session's opposite extreme, `sl_[i-1]` for a long (line 142), and its entry is a break of `sh[i-1]`, so the stop distance is the whole prior session range. A day that turns out to have an unusually small range is mechanically less likely to travel from the prior high to the prior low, so the stop-out rate is lowered by the selection itself rather than by the rule. The magnitude requires a run.

---

## High

### D-07. The 56-shape sweep allows overlapping positions on the same instrument and then computes t as if the trades were independent.

Files and lines: `shapes/sr_a.py` 111, `sr_a2.py` 111, `sr_a3.py` 199, `sr_b.py` 120, `sr_b2.py` 135, `sr_b3.py` 194, and `shapes/run_sr.py` 8-15.

Every one of the six shape modules scans every bar and never advances past an open trade:

```python
    for t in range(300,Nbar-1):
        d=sig(C,t,st,theta,X,N)
        if not d: continue
        e=t+1; entry=o[e]; ...
```

Compare the family modules, which do advance: `f1_a.py` line 96 `i=exit_i+1`, `f2_a.py` line 97 `i=j+1`, and so on. So the two sweeps are not comparable, and the shapes' own t-statistic is not valid.

`run_sr.py`, lines 10 to 15:

```python
    r=[x[7] for x in tr]; m=sum(r)/n; sd=(sum((v-m)**2 for v in r)/(n-1))**0.5
    t=m/(sd/math.sqrt(n)) if sd>0 else None
    ...
    R60=round(m*(n/(11.0*365.25/60)),4))
```

What it does wrong. With concurrent positions on one instrument the R values overlap in time and are positively correlated. `sd/sqrt(n)` is the standard error of independent draws. The true standard error is larger, so `|t|` is overstated. `R60` has the same problem twice over: it multiplies the mean by a trade count that is inflated by the overlapping entries.

How often. Every cell in the 56-shape sweep, which is every row of `docs/register.md` that carries a t value.

Direction. Mixed in sign, but for this programme it is punishing: almost every mean is negative, so inflating `|t|` makes the failures look more certain than they are. The two rows labelled "zero within noise" (+0.0015 at t 0.22, and +0.0046 at t 0.41) keep their verdict, since an overstated t of 0.22 is an even smaller true t. The direction that matters here is that the register's t column cannot be read as a precision statement in either direction.

### D-08. The two-implementation gate never compares an exit price or an R, and the two implementations' tuples are different shapes.

Files and lines: `shapes/run_sr.py` 21-23; the same two comparisons appear in `shapes/run_sr3.py` inside `job()`.

```python
        ed=sum(1 for x,y in zip(A,B) if abs(x[2]-y[2])>1e-9)
        td=sum(1 for x,y in zip(A,B) if x[4]!=y[3])
        g=dict(agree=(ed==0 and td==0),nA=len(A),ed=ed,td=td)
```

Implementation A appends `(t, e, entry, j, et, px, d, R)`, eight fields. Implementation B appends `(t, e, entry, et, px, d, R)`, seven. The gate compares `x[2]` with `y[2]`, which is the entry price in both, and `x[4]` with `y[3]`, which is the exit type in both. Nothing compares `x[5]` (A's exit price) with `y[4]` (B's exit price), and nothing compares `x[7]` with `y[6]`, the R.

What it does wrong. The gate certifies that two implementations agreed on how many trades there were, at what price they entered, and whether they called the exit a stop, a target or a time exit. It says nothing about the price the trade got out at, which is the entire P&L. Two implementations that agreed on entry and exit type while disagreeing on every exit price would pass.

That is not hypothetical. `sr_a.py` line 132 and `sr_b.py` line 139 price the time exit one bar apart:

```python
            px,et=c[j],'time'          # sr_a.py line 132, j has already advanced past the tested window
            px,et=c[e+MAXHOLD],'time'  # sr_b.py line 139
```

`sr_a.py`'s loop condition is `while j<Nbar and j<=e+MAXHOLD`, so on exit `j` is `e+MAXHOLD+1`. The two implementations therefore close the same time-exit trade one bar apart, and the gate reports agreement.

How often. Every trade whose exit is a time exit, in every shape.

Direction. Flattering. It converts a partial check into a statement of agreement that the check does not support, and the programme relies on that statement as its principal defence.

### D-09. A defect shared by both implementations of a rule is invisible to the gate by construction.

Files and lines: the F6 pair `f6_a.py` and `f6_b.py`, the conformant pair `f6_c.py` and `f6_d.py`, and the sweep pair `sr_a3.py` line 175 against `sr_b3.py` line 185.

`sr_a3.py`, line 175, and `sr_b3.py`, line 185, for shape 98, Daily Open Reclaim:

```python
        idx=[i for i in range(max(0,t-6),t) if C['hour'][i]==0]
        idx=[i for i in range(max(0,t-6),t) if hr[i]==0]
```

What it does wrong. Both implementations find "the daily open" by looking for a bar whose London label hour is zero. Because the four-hour bins are anchored to absolute time with London labels (D-02), in summer the labels are 01:00, 05:00, 09:00, 13:00, 17:00 and 21:00, and no bar has hour zero. The shape therefore cannot fire between the spring and autumn clock changes, roughly seven months of every year, and the code reports no error when it does not.

The general point. `f6_a` and `f6_b` are two independently written implementations of the same written specification, and both contain D-01. `f6_c` and `f6_d` are the pair written to fix the session definition, and both contain D-01 as well. A shared specification error, which is the most likely error in a research programme, passes the gate cleanly.

How often. Shape 98 is winter-only. D-01 is every F6 trade.

Direction. Flattering, in the sense that it makes the gate's "agree" verdict worth less than the documents treat it as being.

### D-10. The sizing study tests neither the daily loss limit, nor the floor intrabar, nor inactivity.

Files and lines: `sizing/sim_sizing.py` 15-30 and 44-61; `sizing/sim_sizing2.py` 15-25; `sizing/sim_any.py` 13-33.

`sim_sizing.py`, lines 19 to 21:

```python
            bal*= (1.0+risk*RS[i])
            # breach
            if bal<=floor: return ('breach',phase,(d-phase_start_day).days)
```

What it does wrong. The floor is tested only against the balance after the trade resolves. `SIMULATION-SPECIFICATION-v1.0.md` section 4.5 requires the floor and the daily limit to be tested "at every trade's worst point", because both are breached on touch with floating P&L, and section 2.3 quotes the firm: "Equity cannot fall by more than Daily Loss Limit of that baseline at any point during the day, including floating losses from open trades." The word "daily" does not appear in `sim_sizing.py` at all: there is no daily baseline, no daily limit test and no intraday worst-point test. There is also no inactivity rule, and no minimum-trading-days rule in the pass condition beyond `nd>=min_days`.

How often. Every path in every row of the sizing study, which is the table behind the finding that nothing passes in 60 days at one percent.

Direction. Flattering, and unambiguously so. A path that dips below the floor intrabar and recovers is recorded as a pass. A path that loses five percent in one day and recovers is recorded as neither. Both omissions can only reduce the measured breach rate.

### D-11. The one percent ceiling is not enforced anywhere, so the findings that describe it as a constraint are unsupported. Verified.

Files and lines: `sizing/sim_sizing.py` 69-72, `sim_any.py` 41-42.

```python
        for risk in [0.005,0.01,0.02,0.03,0.05]:
            s=summarise(risk,conv,1000)
```

`risk` is a swept input. There is no branch anywhere in the sizing modules that rejects or caps a trade at one percent, and no place where the contract's ceiling is represented. The rows at two, three and five percent are the same model run at a higher input, not an account that would be permitted to exist.

Direction. Documentary, not a bias. The arithmetic in the specification section 0, that one R is one percent so 13R is 13 percent, is correct and is unaffected. What is unsupported is any sentence that presents the ceiling as something the simulation tested and the strategy failed. `FINDINGS.md` line 111 reads "at 1 percent risk per trade, nothing in this programme finishes inside 60 days"; what the code supports is "a model run at a one percent input does not reach 60 days". The two are different claims, and the first is the one a reader would act on.

---

## Medium

### D-12. The book is the trailed rows only, and signals that produce no trailed leg disappear from it entirely. Known defect, verified and extended.

Files and lines: `code/engine/engine5.py` 50, 51-54, 69; `code/engine/rebuild.py` 8; `results/book/book4_rebuilt_full.csv` (last column).

`emit` writes an intraday row unconditionally at line 50, then writes a trailed row at line 69 only if a trail could be formed:

```python
        out.append((pair,str(grp[i][0]),fam,'intraday',side,risk/entry*1e4,...))
        trail=TRAIL*(sh[i-1]-sl_[i-1]) if i>=1 else np.nan
        if not np.isfinite(trail) or trail<=0: return
        ...
        kend=min(i+MAXSESS-1,n-1); end=send[kend]
        if end<=gidx: return
```

`rebuild.py`, line 8:

```python
    D=D[D.exit_kind=='trailed'].copy()
```

Verification. The engine writes both kinds. The book has 11,490 data rows, and every one of them carries `trailed` in the last column. The four cell counts are 2,374 NSXUSD_A3, 3,153 XAUUSD_A2, 2,951 XAUUSD_A3 and 3,012 XAUUSD_B1, which are exactly the four expected counts `rebuild.py` prints. So the book is the trailed subset of the engine's output and nothing else.

What it does wrong, in two parts.

First, the exclusion is not uniform. A signal is dropped from the book entirely, not merely switched to its intraday exit, when `trail` is not finite or when the five-session window ends at the entry bar. `sh[i-1]` and `sl_[i-1]` are NaN on any day whose previous day did not have at least 300 minutes between 08:00 and 15:59, which covers holidays and short sessions. Those signals exist in the engine and vanish from the book.

Second, the choice between the two exits is made after both have been computed, and no criterion for the choice is recorded anywhere in the repository. `SIMULATION-SPECIFICATION-v1.0.md` section 7 says the trade files "do not record exit type" and that `exit_kind` "is the constant string trailed on every row", which is true of the book but attributes it to the data rather than to the filter at `rebuild.py` line 8. A reader who checks will find a decision, not an absence.

One further point that the code makes plain and the documents do not: the row labelled `intraday` is not an intraday exit rule. `engine5.py` has no target anywhere, so that row exits at the stop or at the close of the last bar of its scan window. There is no alternative exit strategy in the engine to choose between; there is a stop-or-hold exit and a stop-or-trail exit.

How often. Every row of the book, plus an unknown number of dropped signals.

Direction. Indeterminate. Dropping the shorter exit changes the shape of the R distribution in a direction that depends on the strategy's edge, and the non-random exclusion of signals on days after short sessions has no sign that can be attached without a run. What can be said is that the book measures one exit rule chosen ex post, not the rule the programme describes.

### D-13. Session shapes are evaluated on four-hour bars, so the declared session windows are four hours wide and move by an hour twice a year.

Files and lines: `shapes/sr_a3.py` 33-45 (shapes 91, 92, 96, 97), 174-190 (98), 191-200 (99, 100); `sr_b3.py` equivalents.

```python
            if st==91: ref=max([h[i] for i in range(max(0,t-8),t) if C['hour'][i]<7] or [np.nan])
            if st==96:
                idx=[i for i in range(max(0,t-12),t) if 8<=C['hour'][i]<16]
                ref=max([h[i] for i in idx] or [np.nan])
```

What it does wrong. These rules are declared in hours. The bar file is `_4h.pkl`, so `hour<7` selects the bars labelled 00:00 and 04:00, which is eight hours, and `8<=hour<16` selects the bars labelled 08:00 and 12:00. The "session" is therefore two four-hour blocks, and because the bins are anchored to absolute time (D-02) the wall-clock hours they cover change at each clock change. Separately, shape 96 and 97 are named "Previous Session High Sweep" but `range(t-12,t)` filtered to 08:00 to 15:59 includes the current session's own earlier bars, so the reference is a running session extreme rather than a previous-session one. A bar that makes a new session high and closes back below the running high is not the rule that was declared.

How often. Every trade in shapes 91, 92, 94, 96, 97, 98, 99 and 100.

Direction. Indeterminate.

### D-14. Day and week grouping is by the label date, which is the UTC day, not the London day.

Files and lines: `families/f2_a.py` 18-20 and 22-27; `f2_b.py` 25-41; `shapes/sr_a.py` 16-25; `sr_b.py` 19-31.

```python
    day=x.index.normalize(); wk=x.index.to_period('W')
    dh=pd.Series(h,index=day).groupby(level=0).max(); dl=pd.Series(l,index=day).groupby(level=0).min()
```

What it does wrong. Because the bins are UTC-anchored with London labels, the label date is the UTC date, and a UTC day in summer runs from 01:00 to 01:00 London. "Previous day high" is therefore the previous UTC day's high. `qwen/05-resampling.md` section 5.4 point 2 states this and calls it a documentary question for the owner. It is more than documentary: the F2 family and shapes 41 to 44 are built on that level, and the code's own docstring does not say which day it means.

How often. Every trade in F2 and in shapes 41, 42, 43 and 44, plus every rule that uses a pivot built from these arrays.

Direction. Indeterminate.

### D-15. The order-block scan gives each block one bar to be touched, and has no bound on how old a block may be.

Files and lines: `families/f4_a.py` 33-43; `f4_b.py` 34-43.

```python
        while bi<len(bl) and bl[bi][4]<i:
            j,d,zl,zh,conf=bl[bi]
            if conf<i and ((d>0 and l[i]<=zh and c[i]>=zl) or (d<0 and h[i]>=zl and c[i]<=zh)):
                cand=(j,d,zl,zh); break
            bi+=1
```

What it does wrong. `bi` only ever increases. A block whose zone is not touched on the single bar at which the pointer reaches it is discarded permanently, so the "return to the zone" is tested on one bar rather than over a window. The set of trades is therefore determined by the order in which blocks happen to sit in the list, not by the rule. Separately, the back-walk at `f4_a.py` line 22 (`while j>0 and c[j]>o[j]: j-=1`) has no limit, so a block can be years old by the time it is traded.

How often. Every F4 trade. The block count is large and the discard rate is not knowable without a run.

Direction. Indeterminate, but the selection is non-random: the blocks that survive are those whose first evaluation bar happens to touch the zone.

### D-16. Round-number levels are computed from the bar being tested, so the "support" is partly definitional.

Files and lines: `families/f2_a.py` 38; `f2_b.py` 61; `shapes/sr_a.py` 40 and 46; `sr_b.py` 50 and 55.

```python
    rb=np.floor(l/g+1e-9)*g; ra=np.floor(h/g+1e-9)*g+g
```

```python
    g=C['g']; out.append(lvl_below(C['l'][t],g))
```

What it does wrong. The round-number level is the multiple of the grid immediately at or below the current bar's low. The level therefore depends on the bar that is being tested against it, which makes the test in shape 33, `abs(l[t]-s)<=th and c[t]>s`, reduce to "the bar's low sat within one tolerance of a multiple of the grid, and the bar closed above it". No prior price is involved. The grid level sits within one grid step of the bar's low by construction, so the condition is satisfied whenever that distance happens to fall inside the tolerance, and the size of the tolerance relative to the grid sets how often that is. The level set is contaminated rather than entirely wrong, since the day, week and pivot levels in the same list are genuine prior levels, and the sort order usually prefers them, but the grid level is always present as a candidate.

How often. Every bar evaluated in shapes 33, 34, 35, 36 and 45, and in F2.

Direction. Flattering to the number of trades and indeterminate to the mean, since a signal that fires without a level is not evidence about levels.

### D-17. The sizing study prices phase 2 off the phase 1 closing balance, not the initial size.

Files and lines: `sizing/sim_sizing.py` 24; `sim_sizing2.py` 22; `sim_any.py` 22.

```python
            phase=2; phase_start_bal=bal; p2_target=bal*1.05
```

What it does wrong. `SIMULATION-SPECIFICATION-v1.0.md` section 2.5 states that phase 2 is a new account at the initial size, with its target at five percent of the initial size and its floor at ten percent below it. Here the target is five percent of whatever the balance happened to be when phase 1 closed. Since phase 1 closes at or above 108 percent of the initial balance, the phase 2 dollar target is at least 5.4 percent of the initial size and typically more. `blocks3.py` gets this right (`P2=5250.0` against `SIZE=5000.0`), so the two account models in the programme disagree.

How often. Every path in every row of the sizing study.

Direction. Punishing. The target is larger than the specification says, so the pass rate is understated.

### D-18. The block simulation assumes every trade, including every winner, first went one full R against.

Files and lines: `code/engine/blocks3.py` 26.

```python
    blocks[int(b)]=[(o,float(r),max(1.0,-float(r)),pd.Timestamp(d)) for o,r,d in zip(off,g.net_R,g.dt)]
```

What it does wrong. The third element is the maximum adverse excursion used to test the floor and the daily limit at the trade's worst point. `max(1.0, -r)` floors it at one R for every trade. A winner that never went against by more than a tenth of an R is modelled as having gone a full R against; a trade that lost 0.4R is modelled as having touched minus one R. Section 4.3 of the specification says to record "the worst point of the trade as the stop", and section 3.5 concedes that the trade data carries one adverse excursion per trade rather than a path. The code resolves that gap in the conservative direction without saying so in the output.

How often. Every trade in every block.

Direction. Punishing. It raises the modelled drawdown and the breach rate, so the pass probability is understated.

### D-19. A single unresolved trade ends the scan, so the trade population depends on where the file stops.

Files and lines: `f1_a.py` 92, `f1_b.py` 92, `f2_a.py` 98, `f2_b.py` 101, `f3_a.py` 66, `f3_b.py` 75, `f4_a.py` 72, `f4_b.py` 67, `f5_a.py` 84, `f5_b.py` 72, `f7_a.py` 61, `f7_b.py` 54, `plainbreak_b.py` 38, `control_plainbreak.py` 32.

```python
        if exit_i is None: break
```

What it does wrong. The `break` leaves the outer `while`, not the inner `for`. When a trade's exit is not found before the end of the file, the trade is dropped and every later signal in that instrument is never scanned. A trade that opens 300 bars before the end therefore removes up to 300 bars of signals as well as itself.

How often. Once per instrument per configuration, at the end of the sample.

Direction. Indeterminate, and small in volume, but it is a dependence on how much data remains in the file, which is one of the classes the brief asked about.

### D-20. The two sweeps use different risk bases and neither is a one percent run of the book.

Files and lines: `code/engine/blocks3.py` 2; `sizing/sim_sizing.py` 69.

```python
SIZE=5000.0; FLOOR=4500.0; P1=5400.0; P2=5250.0; DAILY=0.03; RISK=0.0055
```

The block simulation of the actual book runs at 0.55 percent of the initial size per trade with a floor-aware multiplier. The sizing study runs the Tokyo USDJPY sequence at 0.5 to 5 percent. So the two headline computations are different experiments: one is the book at 0.55 percent, the other is a single instrument's trade sequence at a swept risk. Neither is the book at the one percent ceiling. Both are within the ceiling, so neither models a prohibited account, but a reader comparing them is comparing two things.

Direction. Not a bias. A comparability defect.

### D-21. `sr_a.py` prices the time exit one bar beyond the window it tested.

File and lines: `shapes/sr_a.py` 117-132.

```python
        while j<Nbar and j<=e+MAXHOLD:
            ...
            j+=1
        if px is None:
            if j>=Nbar: continue
            px,et=c[j],'time'
```

What it does wrong. On normal loop exit `j` is `e+MAXHOLD+1`, one past the last bar tested. `sr_b.py` line 139 uses `c[e+MAXHOLD]`. The two implementations disagree on the price of every time exit.

How often. Every time exit in the 56-shape sweep.

Direction. Indeterminate, small, and covered by D-08.

### D-22. The retest shapes fill at the next bar's open rather than at the level they retested.

Files and lines: `shapes/sr_a.py` 76-84, 99-107; `sr_b.py` 78-88, 109-116.

```python
                if st==37:
                    touch=(l[t]<=v+th) if d>0 else (h[t]>=v-th)
                    if touch: return d
```

```python
        e=t+1; entry=o[e]
```

What it does wrong. Shapes 37, 38, 46, 49 and 60 are declared as entries at a level after a retest. The code detects the retest at bar `t` and enters at the open of bar `t+1`, so the fill is not the level and the stop distance is not the distance the rule assumes. The breakout shapes are otherwise sound: the level is a prior level and the break is judged on a close.

How often. Every trade in shapes 37, 38, 46, 49, 60, 99 and 100.

Direction. Indeterminate. The fill is systematically later than the declared one, which on a retest that runs away is worse and on one that reverses is better.

---

## Low

### D-23. `control_plainbreak.py` cannot run as written.

File and lines: `deepseek/code/engine/control_plainbreak.py` 39-41.

```python
                r=run(pair,k,a,b,d)
                n=len(r); m=sum(r)/n; sd=(sum((v-m)**2 for v in r)/(n-1))**0.5
```

`run` returns a list of nine-element tuples, so `sum(r)` raises `TypeError` and the subsequent `(v-m)**2` would fail on a tuple anyway. The `__main__` block of the plain-break control has never produced a line of output. Any figure attributed to running this file as a script cannot have come from this file as it stands.

Direction. None on a result. A provenance defect: it means the control's numbers came from a different driver that is not in the repository.

### D-24. `engine5.py` has a dead duplicate return in the reconstructed tail.

File and lines: `code/engine/engine5.py` 158-159.

```python
    return pd.DataFrame(out,columns=[...]),int(np.isfinite(rng).sum())
    return pd.DataFrame(out, columns=[...])
```

The second return is unreachable. `code/PROVENANCE.md` says lines 1 to 155 are the recovered original and the final ten lines were written by the recovering agent, so this is consistent with a reconstruction that appended rather than replaced. Behaviourally inert, which is exactly why it should be recorded: it shows the file as served cannot be byte-identical to what ran, even though the difference happens not to matter.

Direction. None.

### D-25. Dead code in three modules.

`shapes/sr_b.py` lines 32-43 compute `ch` and `cl` in the first block, overwrite the arrays in the second, and then execute the no-op `ch,cl=ch,cl`. `families/f1_a.py` line 62 calls `swing_ok(h,l,atr,theta,strict)` with three arguments the function does not use. `shapes/sr_a3.py` line 88 uses `A=atr[t]` to threshold a past bar's displacement rather than `atr[b]`. None of these changes a result; the third slightly changes which bars qualify.

Direction. None, except D-25's third item, which is indeterminate and small.

### D-26. `blocks3.py` silently drops the first year and the final block.

File and lines: `code/engine/blocks3.py` 22-27.

```python
A=pd.Timestamp('2011-01-01'); k=((B.dt-A).dt.days//60).astype(int); blocks={}
for b,g in B.groupby(k):
    if b<0: continue
```

The engine ran 2010 to 2025, so every 2010 trade is discarded, and `ks=sorted(blocks)[:-1]` discards the last, incomplete block. Both are defensible and neither is stated in the output.

Direction. None.

---

## Checked and found sound

The brief named six classes of defect. Five of the six produced no finding in the family and shape exit loops, and the negative result is worth recording so that a reader does not repeat the search.

Intrabar stop and target testing. Correct in all 19 family modules and all 6 shape modules. `f1_a.py` lines 81-91 test the bar's open against the stop, then the open against the target, then the low against the stop, then the high against the target, for a long, and the mirror for a short. The stop is resolved before the target within a bar, which is the conservative order, and it is documented as such in `qwen/01-intrabar-execution.md` section 1.2.

Gaps. Handled before the range, and the fill is the open rather than the stop, which is why a stopped trade can lose more than one R. Correct in every family and shape module. The exception is D-05 in `engine5.py`.

The entry-bar stop test. Sound wherever the entry is the bar's open, which is every family and shape module: the fill is the bar's first price, so a low at or below the stop proves the stop was reached after the entry. Unsound only where the entry price comes from inside the bar, which is `engine5.py` C2, D3, A2 and D2, and the milder B2 case where the entry is a level inside the bar and the order of level and stop is not recoverable from OHLC.

Costs and slippage. Applied once, after the exit is decided, in R space, with the correct sign. `f1_a.py` lines 93-94, `f1_b.py` line 88, and every other family and shape module use `gross=(exit-entry)*s/risk` then `cost=cost_bp*1e-4*entry/risk`, and record `gross-cost`. `rebuild.py` line 12 and `mkcells.py` lines 14 and 22 apply the same construction to `gross_R` to get `net_R`. Nothing applies a cost before the decision, nothing applies it twice, and nothing applies it to a price. The dimension is consistent: `cost_bp` is a fraction of price, `risk_bp` is the same fraction of price, and their ratio is a fraction of R.

Trailing and lookback windows. `engine5.py` lines 56-59 build the trailing line as `rm=np.maximum.accumulate(sH)` with `ts[1:]=rm[:-1]-trail`, so the stop for a bar uses the maximum high through the previous bar. Correct, no forward read. `ceiling.py` lags every signal input: `stop=(d.h-d.l).shift(1)`, `lag(vol<volmed)`, `lag(sig)` in `pick`. Correct. `f1_a.py`'s pivot confirmation writes a pivot at `i` into the array at `i+2`, which is the earliest bar at which the pivot is knowable. Correct in F1, F2, F3, F5 and in all six shape modules.

Resample boundaries. `build_bars.py` and `lib.py` aggregate within the bin with `label='left'` and `closed='left'`, so no bar's close is taken from a later bar and no bin reads forward. The defect in this area is D-02, which is a timezone conversion, not a resample.

Signals depending on how much data remains. One instance, D-19. Nothing else reads the end of the file.

---

## What this changes in the documents that ship with the code

The following statements cannot stand as written. Each is named with the entry that undermines it. None of them can be corrected by editing the text alone, because each requires a re-run to replace the number.

1. `docs/register.md`, every F6 row (90, 93, 95, 101) and the F6 line in the seven-family summary. D-01. These are not measurements of the declared rule.
2. `docs/register.md`, the `t` column throughout. D-07. The column is not a valid precision statement. The verdicts are unlikely to reverse, since almost all of them are already at or below zero, but the numbers should not be quoted as they stand.
3. `docs/register.md`, shapes 41 to 44 and 96, 97 and 98. D-14 and D-13. The day and session references are not the ones named.
4. `docs/register.md`, shapes 33, 34 and 45. D-16. Part of the signal is definitional.
5. `FINDINGS.md` line 111 and the same sentence in the register's closing section. D-11. The ceiling was never modelled as a constraint.
6. `docs/preregistration/SIMULATION-SPECIFICATION-v1.0.md` section 7, "the exit_kind column is the constant string trailed on every row of every cell, so a port cannot be reconciled against them by exit type". D-12. The constant comes from `rebuild.py` line 8, not from the engine, and the engine does record an exit type.
7. `docs/preregistration/SIMULATION-SPECIFICATION-v1.0.md` section 4.5, as a description of what was simulated. D-10. The sizing study does not implement the worst-point test.
8. `qwen/05-resampling.md` section 5.4, "the six bars a day are the same six absolute four-hour blocks all year". D-02. True of the code's timestamps, not of real time. The same section's point 1, that a summer bar closes at 23:59 London on its own date, does not hold once the grid is corrected.
9. `docs/programme/NEXT_STAGE_PROGRAMME.md` line 146, "the session timezone (Europe/London)", as a reproducibility parameter. D-02. The timezone actually applied is London offset from a New York clock, which is a third thing.

## What this does not establish

No corrected figure. Every direction marked indeterminate needs a re-run to resolve, and the freeze forbids one. What the register establishes is narrower and sufficient for the order of work: the engines are not yet clean, the specific places where they are not clean are named with line numbers, and two of the defects that matter most are in the pipeline and in the gate rather than in any strategy.

One of the four book cells is affected by a defect with a known direction: `XAUUSD_A2` carries D-05, which is flattering. The book as a whole carries D-12, the exit selection, whose direction is indeterminate. `XAUUSD_A3`, `NSXUSD_A3` and `XAUUSD_B1` enter with `max(o2[j], level)` and are clean on that point. So the next round has a concrete first task: rebuild A2 with the gap adjustment, and rerun the book with a declared exit rule fixed before either exit is computed.
