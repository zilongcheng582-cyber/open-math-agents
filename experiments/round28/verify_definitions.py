#!/usr/bin/env python3
"""Exact integer replay; not a proof of global finiteness or of abc."""
from math import gcd
from collections import Counter


def main():
    counts = Counter()
    survivors = []
    for n in range(1,301):
        N=12**n
        word=str(N)
        L=len(word)
        R=(10**L-1)//9
        a=[0]+[(N%10**j)//2**j for j in range(1,L+1)]
        assert a[L]==2**(2*n-L)*3**n
        for j in range(2,L+1):
            d=int(word[-j]); g=gcd(a[j],a[j-1]); q,r=a[j]//g,a[j-1]//g
            assert gcd(q,r)==1 and d%g==0
            assert r+(d//g)*5**(j-1)==2*q
            assert (q==1)==(d==0)
            if d: assert 2*q>=5**(j-1)
            counts['chain_steps']+=1
        if N>=R:
            M=N-R
            carry=[]
            for j in range(1,L+1):
                e=N//10**j-M//10**j-R//10**j
                assert e in (0,1)
                assert e==int(N%10**j<R%10**j)
                carry.append(e)
                counts['cyclotomic_indices']+=1
            assert (not any(carry))==('0' not in word)
        else:
            assert '0' in word
            counts['below_repunit']+=1
        if '0' not in word: survivors.append(n)
        # Verify all top-prefix marker evaluations, including repeated marks.
        D=0
        for i in range(1,L):
            D=10*D+int(word[i-1]); g=gcd(D,10**i)
            A,B=10**i//g,D//g
            assert gcd(A,B)==1
            assert g*(A*a[L]-B*5**L)==5**i*a[L-i]
            assert A*a[L]-B*5**L>0
            counts['marker_values']+=1
    assert survivors==[1,2,3,5,6,8,10,14,20,26]
    print(dict(counts)); print('zero-free n=1..300:',survivors)

if __name__=='__main__': main()
