"""Exact arbitrary-lag change certificate for A252482."""
import argparse,time
from collections import Counter
KNOWN=[0,1,2,3,5,6,8,10,14,20,26]
def firstzero(u,mod,two,inv,H):
    s=str(two*(u*inv%mod)); p=s.rfind('0')
    if p>=0:return len(s)-p
    return len(s)+1 if len(s)<H else None

def sparse_prefix(H,W):
    mod=5**H;two=2**H;inv=pow(two,-1,mod)
    step=pow(12,4,mod);fs=[]
    for j in range(H):
        fs.append([pow(step,d,mod) for d in range(1,5)]);step=pow(step,5,mod)
    maxK=0;counts=Counter()
    def visit(u,last,w):
        nonlocal maxK
        counts[w]+=1;K=firstzero(u,mod,two,inv,H)
        if K is None:raise RuntimeError('unresolved sparse prefix')
        maxK=max(maxK,K)
        if K<=last+2 or w==W:return
        for j in range(last+1,K-1):
            for f in fs[j]:visit(u*f%mod,j,w+1)
    for a in range(4):visit(pow(12,a,mod),-1,0)
    return maxK,dict(counts)

def run_lag(h,H,W):
    mod=5**H;two=2**H;inv=pow(two,-1,mod)
    step=pow(pow(12,4,mod),pow(5**h-1,-1,5**(H-1)),mod);fs=[]
    for j in range(H):
        fs.append({d:pow(step,d,mod) for d in range(-4,5) if d});step=pow(step,5,mod)
    counts=Counter();maxK=0;unresolved=[];active={}
    def visit(u,last,w):
        nonlocal maxK
        counts[w]+=1;K=firstzero(u,mod,two,inv,H)
        if K is None:unresolved.append((u,last,w,dict(active)));return
        maxK=max(maxK,K)
        if K<=last+2 or w==W:return
        left=W-w-len(active)
        assert left>=0
        if left<2:js=sorted(j for r in active for j in range(last+1+(r-last-1)%h,K-1,h))
        else:js=range(last+1,K-1)
        for j in js:
            r=j%h;old=active.get(r,0)
            if old:choices=(0,) if left==0 else range(5)
            else:
                if left<2:continue
                choices=range(1,5)
            for new in choices:
                if new==old:continue
                if new:active[r]=new
                else:del active[r]
                visit(u*fs[j][old-new]%mod,j,w+1)
                if old:active[r]=old
                else:del active[r]
    for a in range(4):visit(pow(12,a,mod),-1,0)
    return dict(counts),maxK,unresolved

def main():
    p=argparse.ArgumentParser();p.add_argument('--weight',type=int,default=4);p.add_argument('--depth',type=int,default=240);p.add_argument('--from-h',type=int,default=1);p.add_argument('--to-h',type=int);a=p.parse_args()
    W=a.weight;H=a.depth;assert W>=2 and H>=2
    K,sp=sparse_prefix(H,W//2)
    print('sparse prefix:', 'W=',W//2,'maxK=',K,'nodes=',sp,flush=True)
    print('all h >=',K-1,'excluded for n >=',H,'by sparse prefix',flush=True)
    end=min(a.to_h or K-2,K-2);start=time.monotonic();total=0;unres=0;mx=0
    for h in range(a.from_h,end+1):
        counts,k,u=run_lag(h,H,W);total+=sum(counts.values());unres+=len(u);mx=max(mx,k)
        print('h=',h,'nodes=',sum(counts.values()),'maxK=',k,'unresolved=',len(u),'elapsed=',round(time.monotonic()-start,3),flush=True)
    small=[n for n in range(H) if '0' not in str(12**n)];assert small==KNOWN
    print('TOTAL lag nodes',total,'unresolved',unres,'maxK',mx,'small exact survivors',small,flush=True)
    complete=(a.from_h==1 and end==K-2 and unres==0)
    print('PASS all h >= 1, all n >= 0 (for each h the solutions are among KNOWN)' if complete else ('PARTIAL' if unres==0 else 'INCOMPLETE'),flush=True)
    return 0 if unres==0 else 1
if __name__=='__main__':raise SystemExit(main())
