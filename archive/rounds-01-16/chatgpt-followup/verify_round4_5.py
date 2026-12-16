"""Independent exact reconstruction of Round 5 transition and periodic certificates."""
from fractions import Fraction
from functools import lru_cache

CAP = 256
P = 5**CAP
PE = 5**(CAP-1)
A = 2**CAP
INV = pow(A, -1, P)
MOD = 10**CAP
KNOWN = {0,1,2,3,5,6,8,10,14,20,26}

@lru_cache(None)
def K(a, xi):
    m = xi.numerator * pow(xi.denominator, -1, PE) % PE
    e = a + 4*m
    s = str(A * (pow(12,e,P)*INV % P)).zfill(CAP)[::-1]
    k = s.find('0')+1
    assert k>0, (a,xi,'no stable zero certificate')
    return k

def free(n):
    assert n>=0
    if n<CAP:
        return '0' not in str(12**n)
    s = str(pow(12,n,MOD)).zfill(CAP)
    assert '0' in s, (n,'no genuine zero certificate')
    return False

front = [(a,a,-1,0) for a in range(4)]
all_terms = set()
for t, (states, terms_count) in enumerate([(4,4),(92,0),(3184,796),(114368,21437)]):
    terms = [z for a,z,l,d in front if d==0]
    assert len(front)==states and len(terms)==terms_count==len(set(terms))
    assert all(z>=0 and z%4==a for a,z,l,d in front if d==0)
    assert not (all_terms & set(terms))
    print(t,len(front),len(terms),max(terms,default=0),sorted(n for n in terms if free(n)))
    all_terms.update(terms)
    if t<3:
        front=[(a,z+(d-e)*5**j,j,e)
               for a,z,l,d in front
               for j in range(l+1,K(a,Fraction(z-a,4))-1)
               for e in range(5) if e!=d]
assert len(all_terms)==22237
assert max(all_terms)==10339757656912845935892608650892725563608109951019257812501
assert {n for n in all_terms if free(n)}==KNOWN
print('PASS transitions',sorted(KNOWN))

centers=set()
candidates=set()
max_k=0
templates=0
for a in range(4):
    for l in range(3):
        for h in (1,2):
            for r in range(5**l):
                for b in range(5**h):
                    templates+=1
                    xi=Fraction(r)+Fraction(5**l*b,1-5**h)
                    centers.add((a,xi))
                    kk=K(a,xi)
                    max_k=max(max_k,kk)
                    for j in range(kk-1):
                        v=xi.numerator*pow(xi.denominator,-1,5**j)%5**j if j else 0
                        candidates.add(a+4*v)
assert (templates,len(centers),max_k,len(candidates))==(3720,2500,90,13734)
assert {n for n in candidates if free(n)}==KNOWN
print('templates',templates,'unique_centers',len(centers),'max_certificate_length',max_k,'distinct_candidates',len(candidates))
print('PASS periodic templates',sorted(KNOWN))
