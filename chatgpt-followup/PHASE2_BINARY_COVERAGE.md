# Phase 2 — independent review and Binary Coverage (2026-11-30)

Status: ordinary mathematical arguments and reproducible arithmetic; no new Lean proof, no official CI, no novelty claim. Owner requested further exploration before GPT Work / Lean formalization. Keep the existing reduction PR branch separate.

## 1. Gemini review and corrections

The independent Gemini review agreed with the exact-order lemma, fixed-suffix barrier, and block count bound in RESEARCH.md. It clarified that fixed prefix/suffix barriers do not exclude dynamic-length digit tests, carries, or other global constraints. It proposed a joint 2-adic / 3-adic automaton and carry analysis; these are research leads, not established reductions.

Gemini's purported doubly stochastic mixing argument is incorrect. For the transition x -> 10x+d modulo 2^b, d in {1,...,9}, each source has nine outgoing edges. For every even target there are eight incoming edges counting multiplicities, and for every odd target there are ten. Thus the uniform distribution is not stationary: parity is odd with probability 5/9 for every nonempty string. In particular C_b >= (10/9)*(9/2)^b, by averaging over the odd residues, so C_b ~ (9/2)^b is false. The weaker exponential-rate conjecture C_b^(1/b) -> 9/2 remains plausible.

## 2. Exact DP through b=18

All values through b=18 were independently recomputed using exact integer arithmetic (int64 is safe here because 9^18 < 2^63). The normalized maximum R_b=C_b/(9/2)^b is monotonically nondecreasing: each residue modulo 2^b has two lifts modulo 2^(b+1), and appending an arbitrary most significant nonzero digit multiplies the number of strings for that residue by nine. At least one of the lifts has >= (9/2) times the old count. This proves monotonicity but not boundedness.

b=16: C_b=32271381608, R_b=1.1413460456533584.
b=17: C_b=145221217346, R_b=1.141346046517888.
b=18: C_b=653495478075, R_b=1.1413460465493255.

The apparent limit near 1.141346 is empirical, not a proved constant. If R_b is bounded then E(X)=O(X^log_5(4.5)); if only the exponential-rate limit is proved, the consequence is E(X)=O_epsilon(X^(log_5(4.5)+epsilon)). Neither proves finiteness.

## 3. Binary Coverage Lemma

Let N=sum_{j=0}^{b-1} d_j*10^j with independent uniformly sampled digits d_j from {1,...,9}. Call a digit good if it lies in {1,...,8} (probability 8/9), bad if it equals 9 (probability 1/9). Conditional on the good/bad pattern, the good digits independently have representation d=1+u+2v+4w, where u,v,w are independent fair bits. A good digit at position j supplies bits of coefficients with 2-adic valuations j,j+1,j+2.

Define U as the number of levels i in {0,...,b-1} not covered by any good digit at j in {i,i-1,i-2} intersected with {0,...,b-1}. Choose one bit per covered level. All chosen bits are distinct and have coefficients with distinct valuations below b. Conditional on all remaining bits, their subset sums are injective modulo 2^b: for any two different assignments, the changed term of least valuation is unique, and its difference cannot be cancelled by terms of strictly greater valuation. Consequently any residue has conditional probability at most 2^(-(b-U)). Averaging over patterns gives C_b <= (9/2)^b E[2^U].

The expected factor is encoded by the nonnegative matrix

    B = [[8,1,0],[8,0,1],[8,0,2]]
    M = B/9.

State 0,1,2 denotes the number of consecutive bad digits truncated at two. Start in state 2, so the missing digits below position zero are treated as bad. A good digit resets to state 0; a bad digit advances to state 1 or 2. Only a bad digit from state 2 leaves the current level uncovered, contributing an extra factor 2. With e_2 the row vector of state 2 and 1 the all-ones column, E[2^U]=e_2 M^b 1.

Numerically rho(M)=1.0015596986873279, giving a growth rate 4.507018644092975 and log_5 of that rate = 0.9355041712169899. These approximations are not used as proof.

### Exact rational certificate

Set q=225351/25000=9.01404 and v=(1,25351/25000,712873201/625000000)^T. All entries of v are at least one. Direct exact arithmetic gives

    q*v - B*v = (0,0,3028668551/15625000000000)^T >= 0.

Induction using nonnegativity therefore gives B^b 1 <= B^b v <= q^b v. Combining with the probability bound yields

    C_b <= v_2*(q/2)^b
        = (712873201/625000000)*(225351/50000)^b.

Using the suffix counting argument in RESEARCH.md with k=floor(log_5 X), P_k=4*5^(k-1), gives

    E(X) <= k-1 + C_k*(floor(X/P_k)+1)
         = O(X^log_5(225351/50000)).

Here A_k <= C_k suffices, so no fixed block length is needed. The exponent is approximately 0.9355043581415053, strictly below 0.935505. If decimal exponents are undesirable in formalization, the exact expression log_5(225351/50000) is the authoritative bound.

This is an ordinary mathematical proof with an exact rational certificate; it has not been checked by Lean or peer reviewed. The improvement over the previous b=16 bound is genuine but does not imply E(X)=O(1). Natural density zero is strictly weaker than finiteness.

## 4. Fixed prefix + suffix barrier

For any fixed positive lengths a,k and bound N, choose an exponent residue class r mod P_l, l=max(4,k), in H1 (0 mod 500) whose last l digits are zero-free, using the inductive extension proof in RESEARCH.md. For sufficiently large n=r+m P_l, the suffix stays fixed. Since alpha=log_10(12) is irrational, P_l*alpha is irrational and the fractional parts of (r+m P_l)*alpha visit every nonempty open subinterval of [0,1) infinitely often. Choose the interval of fractional logarithms corresponding to a leading block of a ones (or any admissible nonzero block). Thus arbitrarily large n in H1 have both the required fixed prefix and suffix zero-free. This excludes only tests based on those fixed edge positions; it does not exclude growing prefixes/suffixes or global arithmetic constraints. No full zero-free power is constructed.

## 5. Why joint 3-adic and carry routes remain open

Writing 12^n=r+10^k*h, the constraint 3^n | 12^n says h = -r*10^(-k) modulo 3^n. Because 10 is a unit modulo 3^n, every r permits some integer h; this cannot independently prune r. A useful constraint must simultaneously restrict h's digits, its size and its relation to n. No proved joint spectral improvement or 0.90 exponent exists yet.

Likewise, showing that some multiplication by 12 introduces a zero in a bounded number of steps only bounds runs of zero-free iterates. Zeros need not persist under multiplication. Eventual absence of zero-free iterates would require a stronger argument. Do not claim a finite automaton is acyclic without a proof that its abstraction captures arbitrary-length reachable strings.

## 6. Reproduction and next work

The 10^7 H1 scan was rerun independently on 2026-11-30 and matched every prior count. Run verify.py for it. Run verify_phase2.py for exact DP counts, normalized ratios and the rational vector inequality. The latter is standard-library-only and may take several seconds for b=18. Neither is a Lean proof.

Next mathematical tasks: (1) establish boundedness or growth rate of normalized 2-adic digit counts using the exact distribution, (2) seek a genuinely restrictive coupling between low/high digits and the 3-adic valuation, (3) search literature for directly stronger theorems and assess originality. Defer Lean formalization until the owner decides the exploration is mature. The original H1 and the full finiteness conjecture remain open in this research.
