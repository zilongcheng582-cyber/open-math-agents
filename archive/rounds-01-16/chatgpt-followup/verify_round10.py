"""Exact DP and numerical parameter checks; run with Python 3 (no dependencies)."""
import math
dp=[1]
for b in range(1,17):
    m=2**(b-1)
    inv=pow(5,-1,m) if m>1 else 0
    nxt=[0]*(2*m)
    for r in range(2*m):
        for d in range(1,10):
            if (r-d)%2==0:
                nxt[r]+=dp[((r-d)//2*inv)%m]
    dp=nxt
    assert sum(dp)==9**b
    if b in (2,4,8,12,16):
        print(b,max(dp))
assert max(dp)==32271381608
a=math.log(max(dp))/(16*math.log(5))
b=(a+math.log(45)/math.log(5))/4
rho=b/(1+b-a)
assert a-.008<rho<a
assert a-.5<b<a
print("alpha,beta,rho,delta_max,depth_multiplier:",a,b,rho,1-rho,1/(1+b-a))
print("window exponent:",rho-10*math.log(10/9))
