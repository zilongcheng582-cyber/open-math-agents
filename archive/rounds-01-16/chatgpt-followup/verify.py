#!/usr/bin/env python3
"""Exact integer checks for OEIS A252482; no external dependencies."""
import json, math, argparse
R = {0,1,3,5,6,8,10,12,14,15,16,17,19,20,21,22,24,25,26,29,30,35,36,37,39,40,41,42,43,44,46,48,49,50,51,52,53,54,55,57,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,77,81,82,83,84,85,86,88,89,91,92,93,94,95,96,97,99,100,102,103,104,105,106,108,109,111,112,114,115,117,119,120,121,122,123,124}

def nonzero_suffix(x,k):
    return len(str(x)) == k and '0' not in str(x)

def scan(bound):
    # n>=3001 guarantees every checked position exists for k<=256.
    assert bound>=3001
    candidates=[n for q in range(3001//500,bound//500+1) for r in sorted(R) if 3001 <= (n:=500*q+r) <= bound]
    counts={'initial':len(candidates)}; last=[]
    for k in (9,16,32,64,128,145,256):
        mod=10**k
        candidates=[n for n in candidates if nonzero_suffix(pow(12,n,mod),k)]
        counts[str(k)]=len(candidates)
        if k==128: last=candidates[:]
    first_zero={str(n):next((j+1 for j,d in enumerate(str(pow(12,n,10**256)).zfill(256)[::-1]) if d=='0'),None) for n in last}
    return {'bound':bound,'counts':counts,'survivors_after_128_first_zero':first_zero,'final_survivors':candidates}

def block_dp(max_b):
    out=[]
    for b in range(1,max_b+1):
        m=2**b; counts=[0]*m; counts[0]=1
        for _ in range(b):
            nxt=[0]*m
            for r,c in enumerate(counts):
                if c:
                    for d in range(1,10): nxt[(10*r+d)%m]+=c
            counts=nxt
        assert sum(counts)==9**b
        C=max(counts)
        out.append({'b':b,'C':C,'alpha':math.log(C)/(b*math.log(5)),**({'counts':counts} if b==2 else {})})
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--bound',type=int,default=10_000_000);p.add_argument('--max-block',type=int,default=16);a=p.parse_args()
    prefix=[n for n in range(27,3001) if n%500 in R]; assert all('0' in str(12**n) for n in prefix)
    lifts=[r for r in range(2500) if r%500 in R]; covered=[r for r in lifts if pow(12,2500+r,10**5)//10**4==0]
    print(json.dumps({'H1_residues':len(R),'lifts':len(lifts),'covered':len(covered),'finite_prefix':len(prefix),'scan':scan(a.bound),'blocks':block_dp(a.max_block)},indent=2))
if __name__=='__main__':main()
