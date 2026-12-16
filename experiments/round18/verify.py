"""Exact logarithm brackets certify Round 18 split bounds; digit diagnostics only."""
from fractions import Fraction as Q
def log_bounds(x, terms=100):
    z=Q(x-1,x+1)
    lo=2*sum((z**(2*j+1)/(2*j+1) for j in range(terms)), Q(0))
    hi=lo+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return lo,hi
l2,u2=log_bounds(2); l5,u5=log_bounds(5); l10,u10=log_bounds(10); l12,u12=log_bounds(12)
a=Q(12500,5027)
left=l12-Q(1,2)*(u2+a*u5)
right=Q(3,4)*(a*l10-u2)-(a-1)*u12
assert left>0 and right>0
assert 600*left>65*u2 and 600*right>65*u2
print('Exact n>=600: 3-full normalized split requires n/2 < k < 3n/4')
print('Rational-log margin lower bounds:',float(600*left-65*u2),float(600*right-65*u2))
assert Q(14,10)*30**6*3**4*2*27*2 < 10**13
print('Matveev coefficient < 10^13; use K=10^14 log(e*n)')
for n in (1,2,3,5,26,33,100,300):
    N=12**n; d=list(map(int,str(N)[::-1])); L=len(d)
    for h in range(1,min(L,10)+1):
        A=N//10**(L-h); B=N%10**h
        terms=[(i,d[i-h]-d[i]) for i in range(L-1,h-1,-1) if d[i-h]!=d[i]]
        QN=(10**h-1)*N
        assert A*10**L+sum(c*10**i for i,c in terms)-B==QN
        S=A*10**L
        for i,c in terms:
            assert S>0 and S!=QN
            S+=c*10**i
        assert S-QN==B>0
print('Block identities and non-cancellation sample checks PASS')
