"""Multiple-attempt arithmetic. Arithmetic only, not a recommendation.

Definitions
  p = probability one challenge attempt clears both phases inside 60 days
  q = probability one attempt breaches inside 60 days (the rest are still open at day 60)
  F = fee paid per attempt

Independent attempts, run until the first pass or until n are used:
  n for a 70 per cent chance of at least one pass: n = ceil(ln(0.3)/ln(1-p))
  expected fee actually spent until the first pass (capped at n attempts): F*(1-(1-p)^n)/p
  expected accounts lost to breach among n attempts: n*q

Correlated attempts (equicorrelation rho_A, Gaussian copula): attempt i passes when
  z_i = sqrt(rho_A)*u + sqrt(1-rho_A)*e_i < Phi^-1(p).
  P(at least one pass) = 1 - E_u[ (1 - Phi((Phi^-1(p) - sqrt(rho_A) u)/sqrt(1-rho_A)))^n ],
integrated over u on a fine grid. This is the arithmetic of attempts that share a market regime.
"""
import math, json
FEE=39.0
FEE_DISC=31.20
def n_needed(p,target=0.70):
    if p<=0: return None
    return math.ceil(math.log(1-target)/math.log(1-p))
def phi(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def prob_at_least_one(p,n,rho):
    if rho<=0: return 1-(1-p)**n
    a=math.sqrt(rho); b=math.sqrt(1-rho); c=inv_norm(p)
    # integrate over u with a fine trapezoid on [-8,8]
    N=4000; lo,hi=-8.0,8.0; h=(hi-lo)/N; s=0.0
    for i in range(N+1):
        u=lo+i*h; w=1.0 if i in (0,N) else (4.0 if i%2 else 2.0)
        q=phi((c-a*u)/b)
        s+=w*(1-(1-q)**n)*math.exp(-0.5*u*u)
    s*=h/3.0/math.sqrt(2*math.pi)
    return s
def inv_norm(p):
    lo,hi=-8.0,8.0
    for _ in range(200):
        mid=(lo+hi)/2
        if phi(mid)<p: lo=mid
        else: hi=mid
    return (lo+hi)/2
rows=[]
for p in [0.15,0.20,0.25,0.30,0.35,0.40,0.45]:
    q=0.10
    n=n_needed(p)
    spent=FEE*(1-(1-p)**n)/p
    rows.append(dict(p=p,n70=n,fee_all=n*FEE,fee_until_pass=spent,accts_lost=n*q,
                     p_one_in_n=1-(1-p)**n,
                     p_at_n_rho30=prob_at_least_one(p,n,0.30),
                     p_at_n_rho60=prob_at_least_one(p,n,0.60),
                     n70_rho30=next((k for k in range(1,200) if prob_at_least_one(p,k,0.30)>=0.70),None),
                     n70_rho60=next((k for k in range(1,400) if prob_at_least_one(p,k,0.60)>=0.70),None)))
for r in rows:
    print('p %.2f | n(70%%) %2d | fee all $%.0f | fee to first pass $%.0f | accts lost %.1f | P>=1 at n (rho .3) %.0f%% (n needed %d) | rho .6 %.0f%% (n needed %d)'%(
        r['p'],r['n70'],r['fee_all'],r['fee_until_pass'],r['accts_lost'],100*r['p_at_n_rho30'],r['n70_rho30'],100*r['p_at_n_rho60'],r['n70_rho60']))
json.dump(dict(fee=FEE,fee_discounted=FEE_DISC,rows=rows),open('rebuild/stage3/out/ATTEMPTS.json','w'),indent=1)
