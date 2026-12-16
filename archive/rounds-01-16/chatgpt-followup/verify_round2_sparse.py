from collections import Counter

KNOWN = {0, 1, 2, 3, 5, 6, 8, 10, 14, 20, 26}

def stable_suffix(n, k):
    a, b = 2**k, 5**k
    return str(a * (pow(12, n, b) * pow(a, -1, b) % b)).zfill(k)

def certificate(n):
    # Return (stable zero position k, is_zero_free).
    if n in (0, 1):
        k = {0: 5, 1: 13}[n]
        assert '0' in stable_suffix(n, k)
        return k, True
    if n <= 512:
        s = str(12**n)
        k = s[::-1].find('0') + 1
        if k:
            assert k <= 2*n
            return k, False
        k = len(s) + 1
        assert k <= 2*n
        assert '0' in stable_suffix(n, k)
        return k, True
    # Only actual digits, since k <= n <= length of 12**n.
    k = min(256, n)
    s = str(pow(12, n, 10**k)).zfill(k)
    i = s[::-1].find('0') + 1
    assert i > 0, (n, 'no zero certificate in first 256 digits')
    return i, False

frontier = [(a, -1) for a in range(4)]
found = set()
for depth in range(3):
    next_frontier = []
    zeros = []
    max_k = 0
    for n, last in frontier:
        k, free = certificate(n)
        max_k = max(k, max_k)
        if free:
            found.add(n)
            zeros.append(n)
        if depth < 2:
            for j in range(last + 1, k - 1):
                for d in range(1, 5):
                    next_frontier.append((n + 4*d*5**j, j))
    assert len({n for n,_ in frontier}) == len(frontier)
    print(depth, len(frontier), 'max_n', max(n for n,_ in frontier), 'max_k', max_k, 'free', sorted(zeros))
    frontier = next_frontier
assert found == KNOWN
print('PASS', sorted(found))
