"""Exact local checks for the finite Round 3 claims, no large search."""
from collections import Counter

def stable(r, k, sign=1):
    a, b = 2**k, 5**k
    return str(a * (sign * pow(12, r, b) * pow(a, -1, b) % b)).zfill(k)

expected = {0: 4, 1: 12, 2: 17, 3: 25, 4: 12, 5: 20, 7: 42, 11: 30, 15: 43}
assert [r for r in range(501) if '9' not in str(12**r)] == list(expected)
for r,k in expected.items():
    assert all('0' not in stable(r,j,-1) for j in range(1,k))
    assert '0' in stable(r,k,-1)
    print('signed',r,k,stable(r,k,-1))
for k,(c3,c4) in enumerate([(2,2),(8,10),(32,49),(145,219),(638,1000)],1):
    P=4*5**(k-1)
    counts=Counter(sum('0' not in stable(r+d*P,k+1) for d in range(1,5))
                   for r in range(P) if '0' not in stable(r,k))
    assert counts=={3:c3,4:c4}
    print('branch',k,dict(counts))
print('PASS: signed suffix certificates (9), branch distributions (5 levels)')
