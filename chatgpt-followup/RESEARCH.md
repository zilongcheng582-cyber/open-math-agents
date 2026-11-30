# OEIS A252482 — independent follow-up research (2026-11-30)

Status: **research artifact, not a formal proof submission**. No upstream PR should include these Markdown/Python/JSON files. The existing single-file reduction candidate is unchanged.

## Latest research status and handoff

**CURRENT ENTRY POINT: [START_HERE.md](START_HERE.md).** Batch 7, late Report C, cross-theory deductions and physics-inspired operators are integrated. See [ASSET_REGISTER.md](ASSET_REGISTER.md), [BATCH7_SYNTHESIS.md](BATCH7_SYNTHESIS.md), [CROSS_THEORY_SYNTHESIS.md](CROSS_THEORY_SYNTHESIS.md), [PHYSICS_AND_PHASE.md](PHYSICS_AND_PHASE.md), [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md). Anti-Gravity should execute [ANTIGRAVITY_PROMPT.md](ANTIGRAVITY_PROMPT.md), not historical prompts. New buffered pattern escape is density-one; general smooth multiblock rigidity, mixed compatibility and approximate rank barrier are not full exclusion. Quantitative rational-center logarithmic exponent remains pending precise theorem-parameter audit. No new H1 class or effective cutoff. All older files kept at original paths.

External batch 6 (two reports) is consolidated in [BATCH6_VERIFIED_SYNTHESIS.md](BATCH6_VERIFIED_SYNTHESIS.md). New: uniform modular completion to log Q of order h/log h via Holder/Fourier, exact full-period 3-power product and fourth-moment transfer matrix, general smooth-integer longest-repeat o(log N) by S-adic Subspace Theorem, rational-center superlinear factor complexity, context-free language obstruction. Exact residue and matrix tests and floating-point diagnostics independently rerun; [verify_batch6.py](verify_batch6.py). Scope corrections included. No new H1 class, effective cutoff or count exponent; novelty not certified. Next exploration prompt: [BATCH6_EXTERNAL_PROMPT.md](BATCH6_EXTERNAL_PROMPT.md).

Round 4 and Round 5 are one external exploration batch, consolidated in [ROUND4_5_VERIFIED_SYNTHESIS.md](ROUND4_5_VERIFIED_SYNTHESIS.md). Round 4 gives Pascal-9 digit moments and Vandermonde coupling; Round 5 gives the modular-completion and rational-approximation barriers, generalized 5-adic centers, and exact exclusion of bounded-transition (<=3) and short-period (preperiod<=2, period<=2) exponent families. Independent exact reconstruction [verify_round4_5.py](verify_round4_5.py) reproduced 22,237 and 13,734 candidates, respectively, and only the 11 known exceptions. The Pascal chain is equivalent to its stated 9-power divisibility, with an extra factor 3 needed for odd n. No new whole H1 class, uniform cutoff, or improved count exponent. New external prompt deferred at owner's request.

Round 3 external exploration has been checked and consolidated in [ROUND3_VERIFIED_SYNTHESIS.md](ROUND3_VERIFIED_SYNTHESIS.md). New assets: exact 5-adic survivor-set distance, infinite sparse-tree depth, signed digit-2 obstruction, high/low coupling and periodic-run bound, scoped uniform-envelope square-root diagnostic, SEP and corrected NC3 reductions. [verify_round3.py](verify_round3.py) checks the finite signed and branching certificates. The sharp Hausdorff lower bound uses prior uniform descendant counts, the Fourier diagnostic is not universal, and NC3 simplifies to eligible small-multiple suffix tests. No new full H1 class, uniform cutoff, or E(X) exponent. External next round should focus on NEW exploration, not repeated review: [ROUND3_EXTERNAL_PROMPT.md](ROUND3_EXTERNAL_PROMPT.md).

Round 2 verifies a deterministic digit-gap obstruction and effective finiteness for each fixed base-5 nonzero-digit count of floor(n/4). The exact t=2 certificate returns the 11 known zero-free exponents (3512 nodes). See [ROUND2_SPARSE_EXPONENTS.md](ROUND2_SPARSE_EXPONENTS.md), [verify_round2_sparse.py](verify_round2_sparse.py), and [ROUND2_EXTERNAL_PROMPT.md](ROUND2_EXTERNAL_PROMPT.md). No full H1 proof, uniform cutoff, or additional entire residue class elimination is claimed. Ordinary proof only; novelty and Lean verification outstanding.

See [ROUND1_SUPPLEMENT.md](ROUND1_SUPPLEMENT.md) for the current candidate bound E(X)=O(X^0.91337), two-sided residue growth bounds, and limsup zero-free suffix coefficient >=1.32349; see [verify_round1_supplement.py](verify_round1_supplement.py) for certificate code. [PRIOR_ART_AND_HANDOFF.md](PRIOR_ART_AND_HANDOFF.md) records the preliminary Exa literature screen, related Left to Solve targets and separate research tracks. No confirmed novelty, no Lean verification or official PR for these results. Exploration continues before formalization.

## External exploration round 1 — initial analytic result

See [ROUND1_SYNTHESIS.md](ROUND1_SYNTHESIS.md) and [verify_round1.py](verify_round1.py). The midpoint Postnikov / multiplicative-character argument, with independently reconstructed exact certificates, gives the ordinary mathematical bound E(X)=O(X^0.91363); an elementary transfer bound gives O(X^0.92880). Both remain unformalized and novelty-unreviewed. Earlier full-period estimates are historical. Continue mathematical exploration before Lean.

## Current update — Phase 2

See [PHASE2_BINARY_COVERAGE.md](PHASE2_BINARY_COVERAGE.md) for the independent Gemini review, fixed prefix/suffix barrier, DP through b=18, and exact rational matrix certificate yielding E(X)=O(X^0.935505). Run [verify_phase2.py](verify_phase2.py) for reproducibility. The Phase 1 bound below is historical, not the current strongest bound. The owner has explicitly deferred Lean formalization until exploration is sufficiently mature. No official PR or CI is claimed.

## 1. Scope and provenance

- Target: [OEIS A252482](https://oeis.org/A252482), the finiteness of exponents n with no zero in the ordinary decimal representation of 12^n.
- Existing project subproblem: [oeis-a252482.R1.H1](https://lefttosolve.com/p/oeis-a252482.R1.H1), which asks for a zero digit for every n > 26 in 91 specified residue classes modulo 500.
- [Original merged reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/oeis-a252482.R1.lean).
- [Existing candidate reduction at 64d0883a](https://github.com/zilongcheng582-cyber/open-math-agents/blob/64d0883a/reductions/oeis-a252482.R1.H1.R1.lean).
- Earlier Codex research: 52 of 455 lifts modulo 2500, and all 528 H1 exponents through 3000. The new results below are a ChatGPT-assisted independent mathematical derivation and computational follow-up. They are not claimed as literature-original.

## 2. Reproducible finite-range result

For every H1 exponent 27 <= n <= 10,000,000, the decimal expansion of 12^n contains a zero digit. **Computational verification only; no new Lean proof has been run.**

For 27..3000, exact full integer powers verify the 528 applicable exponents. For 3001..10,000,000, use modular exponentiation modulo 10^k and filter candidates with no zero in the low k digits. For n >= 3001, every one of the <=256 inspected digit positions exists because 12^n >= 10^256. A remainder shorter than k digits has a zero in the padded suffix, which is a genuine digit of the full power in this range.

| inspected trailing digits | surviving H1 exponents in 3001..10^7 |
|---:|---:|
| initial | 1819454 |
| 9 | 1060144 |
| 16 | 508099 |
| 32 | 94169 |
| 64 | 3314 |
| 128 | 4 |
| 145 | 0 |
| 256 | 0 |

The four survivors after 128 digits have the following first zero positions, counted from the right starting at one: 397575 -> 141; 6537075 -> 145; 7049602 -> 145; 7643075 -> 130.

The exact direct modular-power computation was rerun in Python. Run `python verify.py` in this directory. No floating-point arithmetic is used for digit decisions; floating point is used only to display logarithmic exponents. These data are not a certified record for the largest previously checked exponent in the literature.

## 3. General theorem candidate: sublinear count of zero-free powers

Let E(X) count positive integer n <= X for which 12^n has no zero in its decimal expansion. This counts all exponents, not merely H1.

For b >= 1, let C_b be the maximum, over residues a modulo 2^b, of the number of b-digit strings from {1,...,9} whose integer value is congruent to a modulo 2^b.

**Claim:** For every fixed b with C_b > 1,
E(X) = O_b(X^(log(C_b)/(b log 5))).

In particular, b=2 gives C_2=23 and exponent log(23)/log(25)=0.9740960467..., and b=16 gives C_16=32271381608 and exponent 0.9396699334... . Consequently E(X)=O(X^0.939670), and E(X)/X tends to zero. This proves a density-zero statement if the argument is accepted; it does NOT establish E(X)=O(1), nor solve H1.

### Proof (ordinary mathematical argument, not yet formalized)

1. **Exact order.** 12 has order 4 modulo 5; 12^4-1=20735=5*4147 has 5-adic valuation 1. By the binomial expansion (or LTE), v_5(12^(4m)-1)=1+v_5(m) for positive m. Thus ord_(5^k)(12)=4*5^(k-1)=P_k, for k>=1. In particular, different n modulo P_k have different residues of 12^n modulo 5^k.

2. **Integer suffix constraint.** For n >= k, 12^n >= 10^k and 2^k divides 12^n. If 12^n contains no zero, r=12^n mod 10^k is a k-digit zero-free integer divisible by 2^k. Moreover, when two exponents give the same r, their residues modulo P_k are equal, by reducing modulo 5^k and applying step 1.

3. **Block bound.** Let A_j count zero-free length-j strings whose value r is divisible by 2^j, taking A_0=1. A zero-free length-(j+b) string of value s has unique form s=r+10^j*t, where r is the low j digits and t is the upper b digits. If 2^(j+b) divides s, then 2^j divides r and r/2^j+5^j*t = 0 mod 2^b. Since 5^j is invertible modulo 2^b, t must lie in one fixed residue class. Hence A_(j+b) <= C_b*A_j, and A_k <= C_b^(k/b) for k a positive multiple of b.

4. **Count exponents.** At most A_k residue classes modulo P_k can contain any zero-free power with n>=k, by steps 1–3. Each such class has at most floor(X/P_k)+1 representatives between 1 and X. Thus E(X) <= (k-1) + A_k*(floor(X/P_k)+1).

5. **Choose k with X.** For X>=5^b, take k=b*floor(log_5(X)/b). Then k>=1, X/5^b < 5^k <= X, and P_k=(4/5)*5^k > 4X/5^(b+1). Hence floor(X/P_k)+1 is bounded by a constant depending only on b. Also A_k <= C_b^(log_5(X)/b) = X^(log(C_b)/(b log 5)). The O(log X) small-exponent term is absorbed by the positive power of X. This establishes the claimed bound.

For b=2 the four counts for residues 0,1,2,3 are exactly [18,22,18,23] (81 total). This version is the lowest-cost useful formalization target. The b=16 bound uses a finite DP certificate: start with D_0(0)=1, D_0(a)=0 otherwise; transition D_(l+1)((10r+d) mod 2^b) += D_l(r) for d=1..9. The sum of final counts is 9^b. See results.json for all b=1..16.

**Limitations:** exact finite DP values were independently reproduced; the general proof was reviewed mathematically but not independently formalized or peer-reviewed. The bound is nontrivial but weak relative to the finiteness conjecture. A separate issue is whether stronger known results already imply it.

## 4. Why fixed suffix length cannot prove the entire H1

The existing handoff's observation can be made precise: for every fixed k, there are arbitrarily large n in H1 for which all k low decimal digits are nonzero.

For k=4 start with n=500 (class 0 mod 500), whose low digits are 9376. For k>=4, P_k is divisible by 500. Given a zero-free k-digit suffix from n>=k+1, consider the five exponents n+j*P_k, j=0..4. Their low k digits agree: modulo 5^k by the order, modulo 2^k because all are sufficiently large. Their residues modulo 5^(k+1) are distinct since the exact order is 5P_k. Hence their low k+1 digit residues are distinct, with identical low k digits. At most one has a zero at the new position, leaving at least four extensions. All remain in the H1 class 0 modulo 500. Before each extension n can be increased by a multiple of P_k to ensure n>=k+1 without changing its low k digits; after the final extension n can be increased arbitrarily in multiples of P_k. For k<4 the same starting class suffices.

This argument does not say anything about higher digits and is not a counterexample to A252482. It is a barrier to solving the problem solely by exhaustively checking a globally fixed number of trailing digits. It remains to be formalized.

## 5. Next steps for Codex / Dot

- Read the official latest problem brief and desk status; do not assume the old lease is active.
- Formalize the exact-order lemma and simple b=2 block bound first (integer inequalities can express a rational-power bound or a discrete bound without real logarithms).
- For a formal finite-range contribution, use a compact certificate or an inductive residue sieve, rather than embedding a million witnesses in a Lean file. Check official resource limits and verify the exact original statement.
- If official project does not accept these independent theorems under existing IDs, share them as a research note or ask maintainers about a suitable statement; do not file a proof or reduction PR with an unrelated conclusion.
- The existing reduction is a separate contribution candidate. Its 52 infinite residue classes are genuine progress; merely enlarging the finite prefix or splitting by parity does not solve the infinite tail.
- To tackle finiteness, explore an obstruction involving growing digit positions or interactions between leading and trailing digits. Equidistribution alone does not imply eventual avoidance of shrinking exceptional sets.
- Do not claim a full proof, official acceptance, or originality without appropriate verification.

## 6. Literature leads (not a claim of exhaustive novelty review)

- [OEIS A252482](https://oeis.org/A252482) — sequence and conjectured finiteness.
- Robert I. Saye (2022), [On two conjectures concerning the ternary digits of powers of two](https://arxiv.org/abs/2202.13256) — recursive trailing-digit search, finite verification in a different base and problem.
- Jeffrey C. Lagarias (2009), [Ternary expansions of powers of 2](https://arxiv.org/abs/math/0512006) — real and p-adic dynamical systems and upper bounds for exceptional iterates; analogous, not a direct theorem for 12 in base 10.
- Vicente Saavedra-Araya, [Distribution of integers with digit restrictions via Markov chains](https://arxiv.org/abs/2411.07418) — digit-restricted sets and arithmetic progressions.
- David G. Radcliffe, [The growth of digital sums of powers of two](https://arxiv.org/abs/1605.02839) — nonzero digit lower bounds, which do not imply the existence of a zero digit.

