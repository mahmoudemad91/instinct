import pandas as pd, numpy as np
EXP={('NSXUSD','A3'):2374,('XAUUSD','A2'):3153,('XAUUSD','A3'):2951,('XAUUSD','B1'):3012}
def era(y): return 3.0 if y<=2010 else (2.0 if y<=2015 else (1.4 if y<=2020 else 1.15))
RT={'XAUUSD':0.70,'NSXUSD':1.1}
fr=[]
for inst in ('XAUUSD','NSXUSD'):
    D=pd.read_csv('/downloads/audit_pack/vx_%s.csv'%inst)
    D=D[D.exit_kind=='trailed'].copy()
    D['year']=pd.to_datetime(D.date).dt.year
    D['cost_bp']=RT[inst]*np.array([era(y) for y in D.year])
    D['swap_bp']=0.1*D.nights
    D['net_R']=D.gross_R-(D.cost_bp+D.swap_bp)/D.risk_bp
    fr.append(D)
B=pd.concat(fr,ignore_index=True)
print('VALIDATION against the destroyed audit pack')
for (i,f),n in EXP.items():
    g=B[(B.pair==i)&(B.family==f)]
    print('  %-7s %s  rebuilt %5d  expected %5d  diff %+d   mean gross %+.4f  mean net %+.4f'%(
        i,f,len(g),n,len(g)-n,g.gross_R.mean(),g.net_R.mean()))
print('  expected mean net_R from the record: XAUUSD A2 +0.0795, A3 +0.0334, B1 +0.0384, NSXUSD A3 +0.2140')
BOOK=B[((B.pair=='XAUUSD')&(B.family.isin(['A2','A3','B1'])))|((B.pair=='NSXUSD')&(B.family=='A3'))].copy()
BOOK['dt']=pd.to_datetime(BOOK.date); BOOK=BOOK.sort_values('dt').reset_index(drop=True)
print('\nbook rows',len(BOOK),'span',BOOK.dt.min().date(),BOOK.dt.max().date(),'mean net %+.4f'%BOOK.net_R.mean())
BOOK[['dt','pair','family','net_R']].to_csv('/downloads/audit_pack/book4_rebuilt.csv',index=False)
