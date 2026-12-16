"""Declared spec for the fourteen support/resistance strategies (his list, items 33-46).
Written before any run. Parameters and grids fixed here; the cell is the median configuration."""
GRID={'EURUSD':0.0100,'GBPUSD':0.0100,'USDJPY':1.00,'XAUUSD':25.00,'NSXUSD':250.00,
      'AUDUSD':0.0100,'USDCAD':0.0100,'USDCHF':0.0100,'EURJPY':1.00,'GBPJPY':1.00,
      'SPXUSD':250.0,'GRXEUR':250.0,'UKXGBP':250.0}
THETA=[0.1,0.25,0.5]   # zone tolerance, in ATR
XBARS=[3,6,12]         # retest / departure window, in bars
NTOUCH=[2,3,4]         # touches
MED=dict(theta=0.25,X=6,N=3)
A_STOP=1.5; B_TGT=2.0; COST_BP=1.06; MAXHOLD=200; PIV_K=2; TOUCH_LOOKBACK=100
UNSEEN=['SPXUSD','GRXEUR','UKXGBP','AUDUSD','USDCAD','USDCHF','EURJPY','GBPJPY']
ORIG=['EURUSD','GBPUSD','USDJPY','XAUUSD','NSXUSD']
NAMES={33:'Support Bounce',34:'Resistance Rejection',35:'Support Breakout',36:'Resistance Breakout',
 37:'Break and Retest',38:'Role Reversal',39:'Multiple-Touch Support',40:'Multiple-Touch Resistance',
 41:'Previous Day High Breakout',42:'Previous Day Low Breakdown',43:'Previous Week High Breakout',
 44:'Previous Week Low Breakdown',45:'Round Number Rejection',46:'Supply/Demand Retest'}

import math
def lvl_below(x,g): return round(math.floor(x/g)*g,10)
def lvl_above(x,g): return round((math.floor(x/g)+1)*g,10)
NBAR=[10,20,40]; CONS_K=[2,3,4]; IMP=[1.5,2.0,3.0]; REG=[20,50,100]
MED2=dict(N=20,X=6,K=3,imp=2.0,reg=50)
NAMES2={47:'N-Bar Range Breakout',48:'Range Breakout',49:'Breakout and Retest',50:'Failed Breakout',
 51:'Bull Trap',52:'Bear Trap',53:'Compression Breakout',54:'Inside Bar Cluster',55:'Triangle Breakout',
 56:'Bull Flag',57:'Bear Flag',58:'Channel Breakout',59:'Wedge Breakout',60:'First Pullback After Breakout',
 61:'Consecutive Range Expansion',62:'Failed Range Breakout'}
EQUAL_TOL=[0.1,0.25,0.5]; DISP=[0.75,1.0,1.5]; PIN=[0.25,0.33,0.5]; DTOP=[5,10,20]
MED3=dict(tol=0.25,disp=1.0,pin=0.33,dt=10,X=6,N=20)
NAMES3={63:'Equal High Sweep',64:'Equal Low Sweep',65:'Previous High Sweep',66:'Previous Low Sweep',
 67:'Swing Failure Pattern',68:'Double Sweep',69:'Sweep + BOS',70:'Sweep + Engulfing',71:'Sweep + Displacement',
 72:'Internal Liquidity Sweep',73:'External Liquidity Sweep',75:'Bullish FVG',76:'Bearish FVG',
 77:'FVG 50% Retracement',78:'FVG Full Fill',79:'Inverse FVG',80:'FVG + BOS',81:'Sweep + FVG',
 82:'Consequent Encroachment',86:'Breaker Block',87:'Mitigation Block',88:'Displacement Retracement',
 89:'Balanced Price Range',91:'Asian High Sweep',92:'Asian Low Sweep',94:'London False Breakout',
 96:'Previous Session High Sweep',97:'Previous Session Low Sweep',98:'Daily Open Reclaim',
 99:'Opening Range Retest',100:'Session Reversal'}
PA={63:'PA-04',64:'PA-04',65:'PA-04',66:'PA-04',67:'PA-05',69:'PA-06',70:'PA-05',71:'PA-05',
 77:'PA-08',78:'PA-08',82:'PA-08',53:'PA-11',60:'PA-06',54:'PA-07'}
