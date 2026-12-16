"""Integer-only verifier; stored positive weight proposals are not trusted."""
import math, json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
M=1000; K=10**12; P=3141592653590; RNUM=2047; RDEN=500
ROOT=Path(__file__).parent
def atan_bounds(q,N):
    s=sum((Fraction((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(N)), Fraction(0))
    u=s+Fraction((-1)**N,(2*N+1)*q**(2*N+1))
    return min(s,u),max(s,u)
lo5,hi5=atan_bounds(5,24);lo239,hi239=atan_bounds(239,8)
assert Fraction(P-1,K)<16*lo5-4*hi239
assert 16*hi5-4*lo239<Fraction(P,K)
assert Fraction(22,7)**26/math.factorial(26)<Fraction(1,K)
assert Fraction(40,9)*Fraction(P,K)<14
@lru_cache(None)
def cos_scaled(r,D):
    r%=D;r=min(r,D-r)
    A=(2*P*r)//D
    A2=A*A; p=1; den=1; out=K
    for j in range(1,13):
        p*=A2;den*=K*K*(2*j-1)*(2*j)
        out+=(-1)**j*((K*p)//den)
    return out
def ceildiv(a,b):return -(-a//b)
def g_upper(r,D,lipden):
    s=K+2*sum(cos_scaled(min((j*r)%D,(-j*r)%D),D) for j in range(1,5))
    return min(K,ceildiv(abs(s)+120,9)+ceildiv(7*K,lipden))
def verify(w):
    assert len(w)==M and all(isinstance(x,int) and x>0 for x in w)
    maxratio=Fraction(0); maxi=None
    for i in range(M):
        G=[0]*25
        A=[g_upper(2*i+1+2*M*a,20*M,10*M) for a in range(10)]
        for j in range(100):
            B=g_upper(2*i+1+2*M*j,200*M,100*M)
            cell=(i+M*j)//100
            G[j%25]+=A[j%10]*B*w[cell]
        mins=sorted(min(G[z] for z in range(a,25,5)) for a in range(5))
        upper=sum(G)-mins[0]-mins[1]
        assert RDEN*upper<=RNUM*K*K*w[i]
        r=Fraction(upper,K*K*w[i])
        if r>maxratio:maxratio=r;maxi=i
    print('two-layer exact row maximum:',maxratio,'~',float(maxratio),'at',maxi,'<',RNUM/RDEN)
def verify_decimal(w):
    m=5000
    assert len(w)==m and all(isinstance(x,int) and x>0 for x in w)
    assert max(w)<2*min(w)
    maxratio=Fraction(0)
    for i in range(m):
        u=sum(9*g_upper(2*i+1+2*m*a,20*m,10*m)*w[(i+m*a)//10] for a in range(10))
        assert 1000*u<=1840*10*K*w[i]
        maxratio=max(maxratio,Fraction(u,10*K*w[i]))
    print('full decimal transfer exact row maximum:',maxratio,'~',float(maxratio),'< 1.840')
def verify_dyadic():
    prev=[1]
    for k in range(1,14):
        mod=2**(k-1);inv=pow(5,-1,mod) if mod>1 else 0
        a=[sum(prev[((x-d)//2*inv)%mod] for d in range(1,10) if (x-d)%2==0) for x in range(2**k)]
        if k==12:
            ratios=[Fraction(v,prev[i%mod]) for i,v in enumerate(a)]
            print('dyadic min/max:',min(ratios),max(ratios))
            assert min(ratios)>Fraction(4499998,1000000)
            assert max(ratios)<Fraction(4500002,1000000)
        if k==13:
            ratios=[Fraction(v,prev[i%mod]) for i,v in enumerate(a)]
            print('8192-state min/max:',min(ratios),max(ratios))
            assert min(ratios)>Fraction(44999995,10000000)
            assert max(ratios)<Fraction(45000005,10000000)
        prev=a
    B4=Fraction(81,4)*Fraction(RNUM,RDEN);U=Fraction(4500002,1000000)
    q=Fraction(22823,25000);a=q.denominator-q.numerator;b=4*q.numerator
    X=Fraction(5,1)/U
    assert pow(B4.numerator,a)*pow(X.denominator,b)<pow(B4.denominator,a)*pow(X.numerator,b)
    print('exact exponent comparison: rho <',float(q))
if __name__=='__main__':
    verify_dyadic()
    verify(json.loads((ROOT/'interval_weights.json').read_text()))
    verify_decimal(json.loads((ROOT/'decimal_weights.json').read_text()))
    print('PASS')
