"""Exact finite certificate for digit-change complexity of m=floor(n/4).
Include the implicit zero digit before and after the ordinary base-5 word.
The signed difference sum b=4*m, with term (old-new)*5**j at each change.
The exponent component mod 4 is fixed as a; mod 5**(H-1) is a+b.
"""
import argparse,time
from collections import Counter

def run(H,W):
    start=time.monotonic(); mod=5**H; two=2**H; inv=pow(two,-1,mod)
    principal=pow(pow(12,4,mod),pow(4,-1,5**(H-1)),mod)
    assert pow(principal,4,mod)==pow(12,4,mod) and principal%5==1
    steps=[]; step=principal
    for j in range(H):
        steps.append({d:pow(step,d,mod) for d in range(-4,5) if d});step=pow(step,5,mod)
    nodes=Counter(); pruned=Counter(); terminal=Counter(); unresolved=[]; maxK=0; maxJ=-1
    def dfs(u,last,w,c):
        nonlocal maxK,maxJ
        nodes[w]+=1; maxJ=max(maxJ,last)
        s=str(two*(u*inv%mod));pos=s.rfind('0')
        if pos<0 and len(s)==H:
            unresolved.append((u,last,w,c));return
        K=len(s)-pos if pos>=0 else len(s)+1; maxK=max(maxK,K)
        if K<=last+2: pruned[w]+=1;return
        if w==W:
            terminal[(w,c==0)]+=1;return
        # A nonzero last digit must return to zero with its last change.
        choices=range(5) if w+1<W else (0,)
        for j in range(last+1,K-1):
            for new in choices:
                if new!=c: dfs(u*steps[j][c-new]%mod,j,w+1,new)
    for a in range(4):dfs(pow(12,a,mod),-1,0,0)
    def changes(n):
        m=n//4; c=w=0
        while m:
            m,d=divmod(m,5);w+=d!=c;c=d
        return w+(c!=0)
    print('mode=ordinary digit changes including both zero boundaries; H=',H,' W=',W,flush=True)
    print('nodes by change count:',sorted(nodes.items()),flush=True)
    print('pruned by fixed zero:',sorted(pruned.items()),flush=True)
    print('terminal:',sorted(terminal.items()),flush=True)
    print('max first-zero depth:',maxK,'max position:',maxJ,flush=True)
    print('unresolved:',len(unresolved),flush=True)
    print('small exact survivors in class:',[n for n in range(H) if changes(n)<=W and '0' not in str(12**n)],flush=True)
    print('PASS' if not unresolved else 'INCOMPLETE','elapsed seconds:',round(time.monotonic()-start,3),flush=True)
    return not unresolved
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--depth',type=int,default=240);p.add_argument('--changes',type=int,default=4);a=p.parse_args();assert a.depth>=2 and a.changes>=0
    raise SystemExit(0 if run(a.depth,a.changes) else 1)
