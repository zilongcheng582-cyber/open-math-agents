#!/usr/bin/env python3
"""Exact finite replay of Round 25 carry and translated-state identities."""
from collections import Counter
from math import gcd, isqrt, lcm, log, prod


def bigpart(x):
    """Absolute part supported at primes > 90, without large-prime factorization."""
    x = abs(x)
    assert x
    for p in range(2, 91):
        while x % p == 0:
            x //= p
    return x


def main():
    counts = Counter()
    zero_free = []
    for n in range(1, 201):
        N = 12**n
        word = str(N)
        L = len(word)
        assert L <= 2*n
        assert all((N % 10**j) % 2**j == 0 for j in range(1, L+1))
        a = [0] + [(N % 10**j)//2**j for j in range(1, L+1)]
        T = [None] + [prod(9*a[j]-t*5**j for t in range(10))
                      for j in range(1, L+1)]
        for j in range(2, L+1):
            d = int(word[-j])
            counts["transitions"] += 1
            counts["zero" if d == 0 else "nonzero"] += 1
            assert a[j-1] == 2*a[j]-d*5**(j-1)
            assert gcd(a[j], a[j-1]) == gcd(a[j], d)
            assert bigpart(gcd(T[j], T[j-1])) == bigpart(9*a[j]-d*5**j)
            for t in range(10):
                assert 5**j*(9*(N//10**j)+t)+9*a[j]-t*5**j == 9*N//2**j
        if "0" not in word:
            zero_free.append(n)
            h = isqrt(L)
            A = a[L-h+1:]
            assert all(9*a[j] >= 5**j for j in range(1, L+1))
            for j in range(2, L+1):
                for k in range(1, j):
                    D = (N % 10**j)//10**k
                    assert gcd(a[j], a[k]) == gcd(a[j], D) < 10**(j-k)
            assert lcm(*A)*9**h*10**(h*(h*h-1)//6) >= 5**(h*L-h*(h-1)//2)
    assert counts == {"transitions": 21592, "zero": 2176, "nonzero": 19416}
    assert zero_free == [1,2,3,5,6,8,10,14,20,26]
    print(counts)
    print("zero-free n=1..200:", zero_free)
    print("LCM coefficient", log(5)-log(10)/6)


if __name__ == "__main__":
    main()
