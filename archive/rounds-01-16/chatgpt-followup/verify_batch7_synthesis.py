"""Small independent exact checks for Batch 7 / synthesis. No index-range scan."""
from collections import Counter
from math import cos, pi, log, log10, sin, prod

assert pow(12,71,1000)==888
rho=cos(pi/11)*cos(2*pi/11)
tau=-log(rho)/log(1/(1-log10(2)))
print('rho,tau',rho,tau)
# floating diagnostics: infinite-product tails converge quadratically
c1=prod(abs(sin(9*pi*t)/(9*sin(pi*t))) for t in [(100/99)*10.**(-j) for j in range(1,30)])
c2=prod(abs(cos(pi*t)**2*cos(2*pi*t)*cos(4*pi*t)) for t in [(100/99)*10.**(-j) for j in range(1,30)])
print('uniform,weighted resonance constants',c1,c2)
C=2*30**6*3**4.5*log(12)*log(10)
print('Matveev chosen constant',C)
A=[0]
for L,expected in enumerate([2,3,5,6,9,11,12,14],1):
    A=[v+d*10**(L-1) for v in A for d in range(1,10) if (v+d*10**(L-1))%2**L==0]
    S=[v//2**L for v in A];m=0
    while len(S)>=2**(m+1) and len({s%2**(m+1) for s in S})==2**(m+1):m+=1
    assert m==expected
    print('A_L quotient surjectivity',L,len(A),m)
# exhaustive buffered-pattern count (including zero digits and padding)
for b in range(1,6):
    for j in range(b):
        for t in range(1,b-j+1):
            for r in range(2**b):
                counts=Counter((v//10**j)%10**t for v in range(r,10**b,2**b))
                for w in range(10**t):
                    a=(r-10**j*w)%2**(j+t)
                    num=max(0,(10**j-1-a)//2**(j+t)+1)
                    assert counts[w]==num*5**(b-j-t)
    print('buffered pattern formula',b,'PASS')
print('PASS')
