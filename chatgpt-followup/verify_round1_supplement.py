#!/usr/bin/env python3
"""Exact certificates for the Fourier-Gauss supplement and combined bounds."""
from fractions import Fraction as F
from math import factorial, log
from functools import lru_cache
from verify_round1 import atan_bounds, normalize
import json

def ruelle_1000():
    a,b=atan_bounds(5); c,d=atan_bounds(239)
    lo,hi=16*a-4*d,16*b-4*c
    pi0=F(314159265358979323846,10**20)
    assert pi0<=lo<=hi<=pi0+F(1,10**20)
    S=10**9; N=1000; den=20*N
    assert F(22,7)**26/factorial(26)<F(1,S)
    facts=[factorial(2*j) for j in range(13)]
    @lru_cache(None)
    def cos_int(idx):
        idx%=den; idx=min(idx,den-idx)
        x=2*pi0*idx*S//den
        return sum((-1)**j*(x**(2*j)*S//(S**(2*j)*f)) for j,f in enumerate(facts))
    # Each cos approximation has error <16/S as in verify_round1.
    # For w=abs(1+2 sum cos)/10, use the conservative error 20/S.
    assert 4*hi<13
    def ceildiv(a,b): return -(-a//b)
    rows=[]
    for i in range(N):
        row=[]
        for j in range(10):
            m=i+j*N
            u=ceildiv(abs(S+2*sum(cos_int(h*(2*m+1)) for h in range(1,5))),10)+20+ceildiv(13*S,20*N)
            row.append((m//10,u))
        rows.append(row)
    w=[10**10]*N
    for _ in range(100): w=normalize([sum(c*w[j] for j,c in row) for row in rows])
    ratio=max(F(sum(c*w[j] for j,c in row),S*w[i]) for i,row in enumerate(rows))
    assert ratio==F(6149099842707137299,3335438304000000000)
    assert ratio<F(461,250) and F(max(w),min(w))<F(10,9)
    return {'lambda_w':str(F(461,250)), 'lambda_phi':str(F(461,225)), 'max_ratio':str(ratio), 'weight_ratio':str(F(max(w),min(w)))}

def lower_2adic():
    K=8;Q=2**K;inv=pow(5,-1,Q)
    rows=[[[((a+l*Q-d)//2*inv)%Q for d in range(1,10) if (a-d)%2==0] for l in range(2)] for a in range(Q)]
    w=[10**10]*Q
    for _ in range(100): w=normalize([min(sum(w[j] for j in lift) for lift in ls) for ls in rows])
    ratio=min(F(2*sum(w[j] for j in lift),9*w[a]) for a,ls in enumerate(rows) for lift in ls)
    assert ratio==F(22587528142,22587587721)
    assert ratio>=F(999997,1000000)
    return {'rho_lower':str(F(999997,1000000)), 'min_ratio':str(ratio), 'min_weight':min(w), 'max_weight':max(w)}

def check_combined():
    rho_u=F(1000003,1000000);rho_l=F(999997,1000000)
    B2=F(461,50);g_u=F(10)/(9*rho_u);g_l=F(10)/(9*rho_l)
    p=F(91337,100000);c=F(132349,100000)
    assert B2**(p.denominator-p.numerator)<g_u**(2*p.numerator)
    assert (g_l**2*B2)**c.numerator<5**(2*c.denominator)
    gamma=log(float(B2),5)/2
    au=log(float(g_u),5);al=log(float(g_l),5)
    return {'beta':gamma/(au+gamma),'strict_upper_exponent':str(p),
            'window_threshold_lower':1/(al+gamma),'strict_window_coefficient':str(c),
            'window_coefficient_upper_method':1/(au+gamma)}
if __name__=='__main__':
    print(json.dumps({'ruelle':ruelle_1000(),'lower_2adic':lower_2adic(),'combined':check_combined()},indent=2))
