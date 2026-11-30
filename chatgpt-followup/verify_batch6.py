"""Independent numerical checks of external batch 6 (exact matrix and residues;
floating-point trigonometric diagnostics)."""
import math
from collections import Counter
M=[None,1/math.tan(math.pi/20)/9]+[1/(9*math.sin(math.pi*(b-.5)/10)) for b in range(2,6)]
print('M',M[1:],'1/log(1/M1)',1/math.log(1/M[1]))
print('ratios',[ (M[b]/M[1])**5 for b in range(2,6)])
for r in (8,10,15,20,25,30):
    sig=2*sum(x**r for x in M[1:5])+M[5]**r
    K=math.ceil(math.log(1.5)/math.log1p(sig))-1
    print('completion',r,K,r*K)
w=Counter(a+b-c-d for a in range(1,10) for b in range(1,10)
          for c in range(1,10) for d in range(1,10))
mat=[[w[10*j-i] for j in (-1,0,1)] for i in (-1,0,1)]
assert mat==[[120,480,56],[84,489,84],[56,480,120]]
disc=665**2-4*(176*489-480*168)
assert disc==420529
lam=(665+math.sqrt(disc))/2
print('matrix',mat,'lambda',lam,'rho',10*lam/9**4)
A=[0]
expected=[1,2,3,4,5,6,8,9]
for l in range(1,9):
    A=[x+d*10**(l-1) for x in A for d in range(1,10)
       if (x+d*10**(l-1))%2**l==0]
    m=0
    while len(A)>=3**(m+1) and len({x%3**(m+1) for x in A})==3**(m+1):
        m+=1
    assert m==expected[l-1]
    print('A',l,len(A),m)
for m in range(3,8):
    Q=3**m
    tot=0.
    for a in range(1,Q):
        z=1.; t=a
        for i in range(m):
            z*=abs(math.sin(9*math.pi*t/Q)/(9*math.sin(math.pi*t/Q)))
            t=t*10%Q
        tot+=z
    print('Fourier diagnostic',m,tot)
