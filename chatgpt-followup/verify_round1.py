#!/usr/bin/env python3
"""Round 1 independent exact certificates; Python standard library only."""
from fractions import Fraction as F
from math import factorial, log
from functools import lru_cache
import json

def atan_bounds(q,n=32):
    s=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0))
    t=F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(s,s+t),max(s,s+t)

def normalize(z,scale=10**10):
    mn=min(z)
    assert mn>0
    return [x*scale//mn for x in z]

def ruelle():
    # Machin formula, alternating-series rational enclosure of pi.
    a,b=atan_bounds(5); c,d=atan_bounds(239)
    lo,hi=16*a-4*d,16*b-4*c
    pi0=F(314159265358979323846,10**20)
    assert pi0<=lo<=hi<=pi0+F(1,10**20)
    S=10**9; N=100; sub=32; den=2*10*N*sub
    assert F(22,7)**26/factorial(26)<F(1,S)
    facts=[factorial(2*j) for j in range(13)]
    @lru_cache(None)
    def cos_int(idx):
        idx%=den; idx=min(idx,den-idx)
        x=2*pi0*idx*S//den
        return sum((-1)**j*(x**(2*j)*S//(S**(2*j)*f)) for j,f in enumerate(facts))
    # cos_int/S error <16/S: 13 rounding errors, remainder <1/S,
    # rounded angle error <2/S. Thus g=(1+2 sum cos)/9 error <20/S.
    # abs(g) is 14-Lipschitz since |g'|<=40*pi/9<14.
    assert 40*hi/9<14
    def ceildiv(a,b): return -(-a//b)
    rows=[]
    for i in range(N):
        row={}
        for a in range(10):
            j=(a*N+i)//10; k=(a*N+i)*sub
            maxg=max(abs(S+2*sum(cos_int(h*(2*(k+t)+1)) for h in range(1,5))) for t in range(sub))
            upper=ceildiv(maxg,9)+20+ceildiv(14*S,20*N*sub)
            row[j]=row.get(j,0)+upper
        rows.append(list(row.items()))
    w=[10**10]*N
    for _ in range(100): w=normalize([sum(c*w[j] for j,c in row) for row in rows])
    ratio=max(F(sum(c*w[j] for j,c in row),S*w[i]) for i,row in enumerate(rows))
    assert ratio<=F(258,125)
    assert ratio==F(20953002936412855441,10158140876000000000)
    return {'lambda':str(F(258,125)),'max_ratio':str(ratio),'display':float(ratio),'weights':w}

def two_adic():
    K=8; Q=2**K; inv=pow(5,-1,Q)
    rows=[[[((a+l*Q-d)//2*inv)%Q for d in range(1,10) if (a-d)%2==0] for l in range(2)] for a in range(Q)]
    w=[10**10]*Q
    for _ in range(100):
        w=normalize([max(sum(w[j] for j in lift) for lift in ls) for ls in rows])
    ratio=max(F(2*sum(w[j] for j in lift),9*w[a]) for a,ls in enumerate(rows) for lift in ls)
    assert ratio<=F(1000003,1000000)
    assert ratio==F(45030817622,45030687165)
    return {'rho':str(F(1000003,1000000)),'max_ratio':str(ratio),'display':float(ratio),'weights':w}

def exponent_check(rho,lam,p):
    # alpha=log_5(gain), gamma=(1/2)log_5(base)
    # gamma/(alpha+gamma)<p iff base^(q-pnum)<gain^(2*pnum).
    base=F(9,2)*lam; gain=F(10)/(9*rho)
    assert gain>1
    assert base>F(81,50)*rho # B>0.9 sqrt(2 rho)
    assert base**(p.denominator-p.numerator)<gain**(2*p.numerator)
    a=log(float(gain),5); g=log(float(base),5)/2
    return {'rho':str(rho),'lambda':str(lam),'strict_decimal_exponent':str(p),'beta_display':g/(a+g),'window_coefficient':1/(a+g)}

if __name__=='__main__':
    print(json.dumps({'ruelle':ruelle(),'two_adic':two_adic(),
        'bounds':[exponent_check(F(225351,225000),F(10,3),F(9288,10000)),
                  exponent_check(F(1000003,1000000),F(258,125),F(91363,100000))]},indent=2))
