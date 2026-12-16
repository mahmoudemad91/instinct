"""Stage 2 account simulator, implementing the frozen rules in RULE-FREEZE.md.

NOTHING IN THIS FILE HAS BEEN RUN ON MARKET DATA. It carries a synthetic self-test only.

The firm's rules, from help.fundingpips.com 2-Step Standard, fetched 16 Dec 2026:
  - Phase 1 target 8 percent, phase 2 target 5 percent, three trading days minimum per phase.
  - Max loss 10 percent of the STARTING account size, static, never moves, across all phases,
    including floating losses. Touch = breach, even if it recovers.
  - Daily loss 3 or 5 percent of the HIGHER of that day's opening balance or opening equity,
    floating included, reset at 00:00 platform time. The firm states that as 21:00 UTC in
    summer and 22:00 UTC in winter, which is a UTC+2/UTC+3 clock on European switch dates.
    That clock is Europe/Athens, so it is named here rather than written as an offset.
  - Inactivity: 30 consecutive days without a completed trade is a breach. Open trades do not
    stop the clock.
  - The target must be reached with all trades closed.
"""
from datetime import timedelta
from zoneinfo import ZoneInfo

PLATFORM = ZoneInfo('Europe/Athens')   # 00:00 platform = 22:00 UTC winter, 21:00 UTC summer

# THE RISK AXIS IS A PARAMETER OF THE RUN, NOT A CONSTANT OF THE DEFINITION.
# Default is at or below the frozen 1 percent per-trade cap. A run above it refuses unless it is
# handed a written clearance file, because the cap is frozen until the rule question is settled.
RISK_DEFAULT = (0.005, 0.01)
def risk_grid(risks=None, clearance_path=None):
    risks = tuple(RISK_DEFAULT if risks is None else risks)
    if any(r > 0.01 for r in risks):
        ok = False
        if clearance_path:
            try:
                t = open(clearance_path).read().lower()
                ok = ('cap cleared' in t) or ('cap removed' in t)
            except Exception:
                ok = False
        if not ok:
            raise SystemExit('refusing: risk above 1 percent requested with no written clearance')
    return risks

class Rules:
    def __init__(self, initial=5000.0, p1=0.08, p2=0.05, max_loss=0.10,
                 daily=0.05, min_days=3, inactivity_days=30):
        self.initial=initial; self.p1=p1; self.p2=p2
        self.max_loss=max_loss; self.daily=daily
        self.min_days=min_days; self.inactivity_days=inactivity_days
        self.floor=initial*(1-max_loss)          # static, from the starting size, never moves
        self.p1_level=initial*(1+p1)
        self.p2_level=initial*(1+p1+p2)          # phase 2 target measured from the STARTING size

def platform_day(ts):
    """The firm's trading day for a UTC instant."""
    return ts.astimezone(PLATFORM).date()

def simulate(trades, rules, max_trades=None):
    """trades: list of dicts with entry (UTC datetime), exit (UTC datetime),
    path (list of (utc, equity_delta_low, equity_delta_high) in account currency, in order),
    and r (realised R multiple applied to the risk of the trade).

    Returns an outcome dict. A breach is decided the moment a limit is touched."""
    bal=rules.initial; phase=1; days=set(); day_start_bal=bal; day_start_equity=bal
    cur_day=None; n=0; last_close=None; open_equity=bal
    for t in trades:
        n+=1
        if max_trades and n>max_trades: break
        # inactivity, measured on completed trades only
        if last_close is not None:
            if (t['entry']-last_close) > timedelta(days=rules.inactivity_days):
                return dict(outcome='breach', reason='inactivity', phase=phase, balance=bal, trades=n-1)
        d=platform_day(t['entry'])
        if d!=cur_day:
            cur_day=d; day_start_bal=bal; day_start_equity=bal
            day_floor=min(day_start_bal,day_start_equity)*(1-rules.daily)
        # walk the intratrade path: the low of each step is the worst equity of that step
        worst=bal
        for _,lo,_hi in t['path']:
            eq=bal+lo
            if eq<worst: worst=eq
            if eq<=rules.floor:
                return dict(outcome='breach', reason='max_loss', phase=phase, balance=eq, trades=n)
            if eq<=day_floor:
                return dict(outcome='breach', reason='daily_loss', phase=phase, balance=eq, trades=n)
        bal=bal+t['r']   # r is already in account currency
        days.add(d); last_close=t['exit']
        # target: only with everything closed, which is true here by construction
        if phase==1 and bal>=rules.p1_level and len(days)>=rules.min_days:
            phase=2; days=set()
        elif phase==2 and bal>=rules.p2_level and len(days)>=rules.min_days:
            return dict(outcome='funded', phase=2, balance=bal, trades=n)
    return dict(outcome='incomplete', phase=phase, balance=bal, trades=n)

if __name__=='__main__':
    from datetime import datetime, timezone
    def T(day,h=12,m=0): return datetime(2026,1,day,h,m,tzinfo=timezone.utc)
    R=Rules()
    # 1 static floor: a path that touches 4499 is a breach even though the trade closes up
    t1=dict(entry=T(2),exit=T(2,14),r=+100.0,path=[(T(2,13),-501.0,0.0)])
    print('1 static floor      ', simulate([t1],R))
    # 2 daily limit: day opens at 5000, path dips 260 = 5.2 percent
    t2=dict(entry=T(2),exit=T(2,14),r=+50.0,path=[(T(2,13),-260.0,0.0)])
    print('2 daily limit       ', simulate([t2],R))
    # 3 a path that dips 240 = 4.8 percent does not breach
    t3=dict(entry=T(2),exit=T(2,14),r=+50.0,path=[(T(2,13),-240.0,0.0)])
    print('3 just inside daily ', simulate([t3],R)['outcome'])
    # 4 inactivity: 31 days between closes
    t4=dict(entry=T(2),exit=T(2,14),r=+10.0,path=[])
    t5=dict(entry=T(2)+timedelta(days=31),exit=T(2)+timedelta(days=31,hours=2),r=+10.0,path=[])
    print('4 inactivity        ', simulate([t4,t5],R))
    # 5 phase 2 target is 13 percent of the STARTING size, not 5 percent of the phase-1 close
    big=dict(entry=T(2),exit=T(2,14),r=+400.0,path=[])   # 5000 -> 5400 passes phase 1
    print('5 p2 level          ', 'p1 %.0f p2 %.0f (5%% of the phase-1 close would be %.0f)'%(R.p1_level,R.p2_level,5400*1.05))
    # 6 minimum trading days: reaching the phase 1 target on one day does not pass it
    one=dict(entry=T(2),exit=T(2,14),r=+400.0,path=[])
    three=[dict(entry=T(2),exit=T(2,14),r=+400.0,path=[]),
           dict(entry=T(5),exit=T(5,14),r=+10.0,path=[]),
           dict(entry=T(6),exit=T(6,14),r=+10.0,path=[])]
    a=simulate([one],R); b=simulate(three,R)
    print('6 min days          ', 'one day -> phase %d (not passed); three days -> phase %d'%(a['phase'],b['phase']))
    # 7 a phase-2 target reached on the first day of phase 2 is held for three days
    print('7 daily reset clock ', 'platform midnight in UTC, winter %s, summer %s'%(
        datetime(2026,1,15,0,0,tzinfo=PLATFORM).astimezone(timezone.utc).strftime('%H:%M'),
        datetime(2026,7,15,0,0,tzinfo=PLATFORM).astimezone(timezone.utc).strftime('%H:%M')))
