# Three structured-family formalization obligations
Ordinary proofs and historical exact certificates are archived; no compiled Lean proof of these results yet.

Let S be the zero-free exponent set, S0={0,1,2,3,5,6,8,10,14,20,26}, m=floor(n/4), a=n mod 4. Stable suffix period P_k=4*5^(k-1). Ensure each certified zero is a genuine digit.

## Fixed weight — R2.H1 candidate
For every t, S intersect {n: w5(m)<=t} is finite, where w5 counts nonzero canonical base-5 digits. [Proof](../ROUND2_SPARSE_EXPONENTS.md); [certificate](../verify_round2_sparse.py).
1. Certify stable zero for every fixed prefix r: K=5 for r=0, K=13 for r=1, and decimal length of 12^r plus 1 for r>=2 (<=2r).
2. Prove n=r+4*5^j*u, u>=1, j>=K-1 implies genuine zero via CRT and size.
3. Induct over nonzero base-5 digit positions. Each next position j in a zero-free exponent satisfies j<2r+12 for lower exponent prefix r. B0=3, B_(s+1)=B_s+16*5^(2B_s+12) gives a computable bound for weight <=t.
4. Separately prove exact w5<=2 classification by coverage of the archived 3512-node tree, then finite witness verification.
R2.H1 can be filed only after the parent reduction merges. Uniform weight R2.H2 remains open.

## Bounded transitions
S intersect {n:C5(m)<=3}=S0, with C5 defined including initial zero and final return to zero as in [Round 4–5](../ROUND4_5_VERIFIED_SYNTHESIS.md). [Certificate](../verify_round4_5.py).
Prove telescoping, stable signed centers, pruning when the next transition position is >=K-1, and exhaustive finite tree coverage. Archived 22,237 distinct terminal candidates; verify only S0 zero-free. No official independent target ID yet.

## Short periodic templates
For canonical m matching the base-5 prefix of xi=r+5^ell*B/(1-5^h), 0<=ell<=2, 1<=h<=2, 0<=r<5^ell, 0<=B<5^h, n>26 implies a genuine decimal zero. [Round 4–5](../ROUND4_5_VERIFIED_SYNTHESIS.md); [certificate](../verify_round4_5.py).
Prove template congruence, enumerate rational-center witnesses (3720 templates, 2500 distinct centers, max K=90), show coverage of shorter prefixes including m=0, and verify the archived 13,734 candidates. No claim for arbitrary rational centers. No official independent target ID yet.

All three: actual proof obligations, not formal proof files. Use approved task board or legitimate target for the last two; do not submit against a stronger unsolved conjecture.
