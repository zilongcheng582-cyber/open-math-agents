"""Finite-branch certificate for A252482, ordinary and balanced base-5 weight.
For n >= H a zero in stable H-digit CRT suffix is a genuine digit zero.
At each prefix, find first zero K <= H. Any later nonzero digit at j >= K-1
preserves this zero. If a node has no zero at depth H, report UNRESOLVED;
never silently prune it. Pure Python exact integer arithmetic.
"""
import argparse, time
from collections import Counter

def run(H, W, signed):
    mod = 5**H; two = 2**H; inv = pow(two,-1,mod)
    digits = (-2,-1,1,2) if signed else (1,2,3,4)
    powers = [1]
    for _ in range(H): powers.append(5*powers[-1])
    step = pow(12,4,mod); mult=[]
    for j in range(H):
        mult.append([(d,pow(step,d,mod)) for d in digits]); step=pow(step,5,mod)
    counts=Counter(); leaves=Counter(); prunes=Counter(); unresolved=[]; maxK=0; maxJ=-1; maxAbs=0
    small = [n for n in range(H) if '0' not in str(12**n)]
    start=time.monotonic()
    def visit(r,u,last,w):
        nonlocal maxK,maxJ,maxAbs
        counts[w]+=1; maxJ=max(maxJ,last); maxAbs=max(maxAbs,abs(r))
        R=two*(u*inv%mod)
        # Check LSD first, including the zero padding of the CRT residue.
        s=str(R); pos=s.rfind('0')
        if pos<0 and len(s)==H:
            unresolved.append((r,last,w)); return
        K=len(s)-pos if pos>=0 else len(s)+1; maxK=max(maxK,K)
        # Every completion is n == r mod 4*5**(last+1) and n>=H.
        if K<=last+2: # period for zero K uses 5**(K-1)
            prunes[w]+=1; return
        if w==W:
            leaves[w]+=1; return
        for j in range(last+1,K-1):
            for d, f in mult[j]:
                visit(r+4*d*powers[j],u*f%mod,j,w+1)
    for a in range(4): visit(a,pow(12,a,mod),-1,0)
    def weight(n):
        m=n//4; w=0
        while m:
            m,d=divmod(m,5)
            if signed and d>2: m+=1; d-=5
            w+=bool(d)
        return w
    print(f'mode={"balanced" if signed else "ordinary"} H={H} W={W}',flush=True)
    print('nodes by weight:', sorted(counts.items()),flush=True)
    print('pruned by fixed zero:', sorted(prunes.items()),flush=True)
    print('terminal weight leaves:', sorted(leaves.items()),flush=True)
    print('max first-zero depth:',maxK,'max visited position:',maxJ,'max abs prefix:',maxAbs,flush=True)
    print('unresolved:',len(unresolved),unresolved[:5],flush=True)
    print('small exact survivors in class:',[n for n in small if weight(n)<=W],flush=True)
    print('PASS' if not unresolved else 'INCOMPLETE', 'elapsed seconds:',round(time.monotonic()-start,3),flush=True)
    return not unresolved

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--depth',type=int,default=200);p.add_argument('--weight',type=int,default=4);p.add_argument('--mode',choices=['ordinary','balanced','both'],default='both');a=p.parse_args(); assert a.depth>=1 and a.weight>=0
    modes=[False,True] if a.mode=='both' else [a.mode=='balanced']
    ok=True
    for signed in modes: ok=run(a.depth,a.weight,signed) and ok
    raise SystemExit(0 if ok else 1)
