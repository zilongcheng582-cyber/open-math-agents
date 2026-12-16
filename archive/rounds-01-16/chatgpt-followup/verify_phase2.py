#!/usr/bin/env python3
"""Phase 2 exact arithmetic certificate; no Lean or external dependencies."""
from fractions import Fraction as F
from math import log
import json
from verify import block_dp

def main():
    q=F(225351,25000)
    v=[F(1),q-8,q*(q-8)-8]
    B=[[8,1,0],[8,0,1],[8,0,2]]
    slack=[q*v[i]-sum(B[i][j]*v[j] for j in range(3)) for i in range(3)]
    assert min(v)>=1 and min(slack)>=0
    assert slack == [0,0,F(3028668551,15625000000000)]
    # Exact strict comparison: log_5(225351/50000) < 0.935505.
    assert 225351**200000 < 50000**200000 * 5**187101
    rows=block_dp(18)
    for r in rows:
        r['ratio_exact']=str(F(r['C']*2**r['b'],9**r['b']))
        r['ratio']=float(F(r['ratio_exact']))
    assert all(F(x['ratio_exact'])<=F(y['ratio_exact']) for x,y in zip(rows,rows[1:]))
    assert rows[15]['C']==32271381608
    assert rows[16]['C']==145221217346
    assert rows[17]['C']==653495478075
    print(json.dumps({'blocks':rows,'rational_certificate':{'q':str(q),'v':list(map(str,v)),'slack':list(map(str,slack)),'growth_rate':str(q/2),'alpha':log(float(q/2),5),'alpha_lt_0_935505':True}},indent=2))
if __name__=='__main__': main()
