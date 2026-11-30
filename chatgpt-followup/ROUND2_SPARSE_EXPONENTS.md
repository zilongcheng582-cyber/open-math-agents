# Round 2 — bounded exponent complexity (2026-11-30)

Ordinary mathematical proof and locally executed exact integer certificate. No Lean verification, literature originality claim, independent peer review, or full H1 proof.

## Stable suffix and digit-gap obstruction (Theorem I)

Let P_k=4*5^(k-1)=ord_(5^k)(12) by LTE. For r>=0 define R_k(r) in [0,10^k) by CRT: R_k(r)=0 mod 2^k and R_k(r)=12^r mod 5^k. Its padded k-digit word equals the genuine last k decimal digits of 12^n whenever n=r mod P_k and n>=k, since 2^k divides 12^n and 12^n>=10^k.

Every r has a computable K(r) such that the padded word R_K(r)(r) contains zero:
- r=0: K=5, word 09376.
- r=1: K=13, word 0981445312512.
- r>=2: set L=decimal length of 12^r. The inequality 12^r<10^(2r-1) implies L+1<=2r. Take K=L+1; 2^K divides 12^r, so R_K(r)=12^r and the padding gives a zero. Any actual zero position of 12^r is also a valid K.

If n=r+4*5^j*u with u>=1 and j>=K(r)-1, then n=r mod P_K(r) and n>=P_K(r)>=K(r); hence the zero is a genuine decimal digit of 12^n. This argument does not misidentify a leading zero of the smaller power as its genuine digit.

## Bounded exponent complexity (Theorem H)

Write n=4m+a, 0<=a<=3; let w_5(m) count nonzero base-5 digits (not digit sum). Let (j_i,d_i) be their increasing positions and nonzero values. At every lower prefix r=a+4*sum of already included d_i*5^j_i, any further digit of a possible exception must satisfy j<K(r)-1, by the obstruction, even if more high digits follow.

For fixed t, build the tree from roots (a,-1). A node (r,l) can terminate at r or generate (r+4*d*5^j,j) for l<j<K(r)-1, 1<=d<=4. Each node has finitely many computable children. Truncate at depth t. Every exception with w_5(floor(n/4))<=t appears among the finitely many visited nodes; exact arithmetic determines which nodes are exceptions. This proves effective finiteness for each fixed t and supplies a computable cutoff (maximum node) for that restricted family. No dependence on the Round 1 analytic estimates.

## Exact t=2 certificate

Run python verify_round2_sparse.py. For n<=512 inspect the full integer; for larger visited candidates inspect the genuine last 256 digits. Failure to find zero in the latter window aborts. The exact CRT certificates at r=0 and r=1 are checked.

Locally executed output:
    0 4 max_n 3 max_k 13 free [0, 1, 2, 3]
    1 92 max_n 781250001 max_k 70 free [5, 6, 8, 10, 14, 20]
    2 3416 max_n 5421010862427522170037264004349708557129023437501 max_k 111 free [26]
    PASS [0, 1, 2, 3, 5, 6, 8, 10, 14, 20, 26]

Thus S intersect {n:w_5(floor(n/4))<=2} equals the 11 known exceptions. Every unknown exception has weight >=3. The 3512 nodes are not an exhaustive interval scan. No additional full H1 mod-2500 class is established eliminated. The input family with fixed t has O_t((log X)^t) members below X; its sparsity limits coverage. Finite branching or finiteness at every fixed depth does NOT prove global finiteness. An infinite sequence of exceptions would have weight tending to infinity, not a contradiction. No uniform cutoff. The preceding E(X)=O(X^0.91337) remains a candidate ordinary proof, not a finiteness result. The next exploration is assigned externally; see ROUND2_EXTERNAL_PROMPT.md.