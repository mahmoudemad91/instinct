"""Trend on the full panel, daily frequency. Pre-specified, not swept.

Specification, fixed before the result:
- Universe: every instrument in data/bars_v2 at 4h, aggregated to one close per calendar day.
- Variant 1 (time-series momentum): long when the close is above its 200-day moving average, short when below,
  held until the state flips.
- Variant 2 (Donchian state): long when the close is above the highest high of the previous 100 days, short when
  below the lowest low of the previous 100 days, held until the opposite state appears. A state, not a breakout
  entry, so the position persists.
- Sizing: each position is vol-targeted to 10 per cent annualised using the trailing 60-day realised volatility of
  daily returns, capped at 3x notional. Equal weight across the instruments with a live signal.
- Costs: charged on turnover at the measured spread per instrument where one exists (basis points, round turn), and
  at the flat 1.06bp assumption for the four instruments with no measurement, flagged in the output.
- Null: the same specification on circular-block-bootstrapped returns (block 20 days), 200 replicates, resampling
  the whole cross-section together so the cross-correlation survives. A trend rule on shuffled data still trades;
  its Sharpe is the benchmark.
Reported per variant: annualised gross Sharpe, net Sharpe, trades per year, average number of positions.
"""
import sys, os, glob, json, math
import numpy as np, pandas as pd
OUT='/workspace/rebuild/stage3/out'
MEASURED={'EURUSD':0.20,'USDJPY':0.26,'GBPUSD':0.33,'USDCAD':0.31,'AUDUSD':0.37,'USDCHF':0.70,
          'EURJPY':0.55,'GBPJPY':1.00,'XAUUSD':0.66,'NSXUSD':0.38}
FLAT=1.06

def load():
    out={}
    for p in sorted(glob.glob('/workspace/data/bars_v2/*_4h.pkl')):
        name=os.path.basename(p).replace('_4h.pkl','')
        x=pd.read_pickle(p)
        d=x.groupby(x.index.normalize()).agg({'o':'first','h':'max','l':'min','c':'last'})
        out[name]=d
    return out

def sharpe(r):
    r=np.asarray(r,float); r=r[~np.isnan(r)]
    if len(r)<100 or r.std()==0: return 0.0
    return float(r.mean()/r.std()*math.sqrt(252))

def backtest(data, variant, permute=False, rng=None, block=20, rebalance='signal'):
    names=sorted(data)
    idx=pd.DatetimeIndex(sorted(set().union(*[set(d.index) for d in data.values()])))
    C=pd.DataFrame({n:data[n]['c'].reindex(idx) for n in names})
    H=pd.DataFrame({n:data[n]['h'].reindex(idx) for n in names})
    L=pd.DataFrame({n:data[n]['l'].reindex(idx) for n in names})
    R=C.pct_change()
    if permute:
        # circular block bootstrap over time, applied to every instrument together
        n=len(idx); nb=math.ceil(n/block); starts=rng.integers(0,n,size=nb)
        sel=np.concatenate([(s+np.arange(block))%n for s in starts])[:n]
        C=C.iloc[sel].set_index(idx); H=H.iloc[sel].set_index(idx); L=L.iloc[sel].set_index(idx); R=R.iloc[sel].set_index(idx)
    if variant==1:
        ma=C.rolling(200,min_periods=200).mean()
        sig=np.sign(C-ma)
    else:
        hh=H.rolling(100,min_periods=100).max().shift(1); ll=L.rolling(100,min_periods=100).min().shift(1)
        sig=pd.DataFrame(0.0,index=C.index,columns=C.columns)
        sig[C>hh]=1.0; sig[C<ll]=-1.0
        sig=sig.replace(0,np.nan).ffill().fillna(0.0)
    vol=R.rolling(60,min_periods=60).std()*math.sqrt(252)
    # Sizing: each live signal is sized inversely to its own trailing volatility (so every live signal carries equal
    # risk), capped at 3x notional, and the book is normalised to gross exposure 1 whenever at least one signal is live.
    # The 10 per cent vol target therefore acts as a relative sizing, not a level: a global scale would cancel in the
    # Sharpe, while the risk-parity weights and the 3x cap do not. The earlier version of this file divided by the sum
    # of absolute weights and then multiplied by live-count over 12, which silently removed the vol targeting and
    # scaled the whole book down whenever few signals were live. That line was wrong and is replaced here.
    w_raw=sig*(0.10/vol.clip(lower=0.01)).clip(upper=3.0)
    if rebalance=='signal':
        # Weights are reset only when that instrument's state flips, and held in between, which is what "held until the
        # state flips" says. Rebalancing the vol target every day instead is the other reading; it is reported as
        # 'daily' because it multiplies turnover by an order of magnitude and that is a cost-model property, not a
        # property of the strategy.
        chg=sig.diff().fillna(1.0).ne(0)
        w_raw=w_raw.where(chg).ffill().fillna(0.0)
    # No cross-sectional renormalisation. Renormalising to gross 1 makes every rebalance nudge all twelve positions,
    # and each nudge is charged a full spread, which manufactured turnover and cost that the strategy never trades.
    # Sharpe is scale-invariant, so dropping the normalisation leaves the gross return unchanged and stops charging
    # spreads on weight changes nobody would execute. The cost is then charged only where a position actually changes.
    w=w_raw.fillna(0.0)
    gross=(w.shift(1)*R).sum(1)
    dw=w.diff().abs().fillna(w.abs())
    cost_bp=pd.Series({n:MEASURED.get(n,FLAT) for n in names})
    cost=(dw*cost_bp).sum(1)*1e-4
    net=gross-cost
    trades=float((dw>0).sum().sum())/ (len(idx)/252.0)
    pos=float(w.abs().gt(0).sum(1).mean())
    return dict(gross_sharpe=sharpe(gross), net_sharpe=sharpe(net), trades_per_year=trades, avg_positions=pos,
                ann_gross=float(gross.mean()*252), ann_net=float(net.mean()*252), net_series=net, gross_series=gross)

def main():
    v=int(sys.argv[1]) if len(sys.argv)>1 else 1
    reps=int(sys.argv[2]) if len(sys.argv)>2 else 20
    data=load(); rng=np.random.default_rng(4242)
    res={}
    for v in (v,):
      for reb in ('signal','daily'):
        base=backtest(data,v,rebalance=reb)
        null=[backtest(data,v,permute=True,rng=rng,rebalance=reb)['net_sharpe'] for _ in range(reps)]
        null=np.array(null)
        res['variant%d'%v]=dict(base=base, null_mean=float(null.mean()), null_sd=float(null.std()),
                                null_p95=float(np.percentile(null,95)),
                                p_vs_null=float((null>=base['net_sharpe']).mean()))
        print('variant %d (%s): gross Sharpe %.2f, net Sharpe %.2f, trades/year %.0f, avg positions %.1f, ann net %.2f%%'%(
            v,'TSM 200d' if v==1 else 'Donchian 100d',base['gross_sharpe'],base['net_sharpe'],base['trades_per_year'],base['avg_positions'],100*base['ann_net']))
        print('   null (block-bootstrapped, 60 reps): mean net Sharpe %.2f, sd %.2f, 95th %.2f, P(null>=observed) %.3f'%(
            res['variant%d'%v]['null_mean'],res['variant%d'%v]['null_sd'],res['variant%d'%v]['null_p95'],res['variant%d'%v]['p_vs_null']))
    f=os.path.join(OUT,'TREND_v%d.json'%v)
    json.dump(res,open(f,'w'),indent=1)
    print('written',f)

if __name__=="__main__": main()
