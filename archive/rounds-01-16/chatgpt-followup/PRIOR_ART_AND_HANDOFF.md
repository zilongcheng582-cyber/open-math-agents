# Prior-art screen and research handoff (2026-11-30)

Status: preliminary literature comparison, not an originality certificate or proof audit. Exa was used for 18 targeted searches and selected primary-paper/official brief fetches. No claim of world-best, first proof or publishability without full expert comparison. Existing analytic claims and certificates are in ROUND1_SYNTHESIS.md and ROUND1_SUPPLEMENT.md; this round did not rerun the certificates or formalize them.

## Findings
- Banks, Conflitti, Shparlinski, Character sums over integers with restricted g-ary digits (2002), https://doi.org/10.1215/ijm/1258130986 : already studies restricted-digit multiplicative/exponential sums; main stated results use a prime modulus p greater than g^r. Compare their methods beyond stated range.
- Moshchevitin, Shkredov, On the multiplicative properties modulo m of numbers with missing digits (2007), https://homepage.mi-ras.ru/~ishkredov/Papers/9.pdf : composite modulus character sums, explicitly assumes gcd(m,base)=1. Our 5^k modulus / decimal base is not covered by that assumption.
- Lagarias, Ternary expansions of powers of 2 (2009), https://arxiv.org/abs/math/0512006 : Narkiewicz's count O(X^log_3 2) for ternary powers of 2, extensions to 3-adic systems; asks for stronger count / quantitative correlation of high and low digits. Different base and digit; not a competing numerical exponent for our decimal problem.
- Maynard, Primes with restricted digits (2019), https://arxiv.org/abs/1604.01041 : established digital Fourier products, Markov approximations and moment bounds, e.g. sum |S_A(a/Y)| << |A|Y^0.36 for Y=10^k. With our normalization this gives the general grid bound L_k << (0.9*10^0.36)^k. Our proposed 1.844 bound for missing zero is a special-case certificate, not a novel transfer-operator method; compare precise shifted-grid variants and zero-specific estimates before claiming an improved bound.
- Saye, On two conjectures concerning the ternary digits of powers of two (2022), https://arxiv.org/abs/2202.13256 : recursive suffix search, record functions rho_chi(k), computations through very large exponents. Thus suffix extremes are not a new research object. A rigorous logarithmic lower bound above the full-period scale in the decimal setting is a possible distinct contribution.
- Hare, Vavra, Self-similar sets and self-similar measures in the p-adics (2024), https://doi.org/10.4171/jfg/154 : path-set and local dimension results under conditions; check nontrivial unit contraction 10=2*5 and density (not just dimension).
- Zhao, Li, On beta-adic expansions of powers of algebraic integer omitting a digit (v2 2025), https://arxiv.org/abs/2405.06220 : extends Narkiewicz to coprime algebraic integers. Cannot apply the coprime hypothesis directly to a=12 or 2 and base 10.
- Noda, Upper Bounds for Digitwise Generating Functions of Powers of Two: A Problem and a Matrix Representation (2025), https://arxiv.org/abs/2510.18414 : explicitly identifies reachable suffixes via CRT and derives parity-weighted matrix recursion. This overlaps our full-period bijection / digit recurrence. Problem 1 asks whether limsup (1/k) log[ (1/|Omega_k|) sum_{omega in Omega_k} prod_j h(omega_j)] <= log[(sum_{d=0}^9 h(d))/10] for all nonnegative h. Our zero-excluding weight h(0)=0, h(1..9)=1 is a special case, not yet solved at the exact rate. Problem 2 uses h(0)=x>=1, others=1, a different case. Pursue separately; do not claim that proving boundedness for our one digit law solves all weights.
- Altassan and Luca, On a Curious Property of F184 (2019), https://doi.org/10.1080/00150517.2019.12427638 : density-zero count O(X^log_10 9) for Fibonacci numbers with no zero, not directly the powers of 2 or 12. The official A252482 brief refers to Altassan-Luca type estimates, which should not be mistaken for a directly applicable theorem.
- Saavedra-Araya, Distribution of integers with digit restrictions via Markov chains, https://arxiv.org/abs/2411.07418 : related arithmetic-progression distribution theory; check growing noncoprime modulus hypotheses before applying.

## Novelty candidates and boundaries
1. Highest priority: conductor-sensitive multiplicative character sums over Aset_k={k-digit nonzero decimal integers divisible by 2^k}, modulus 5^k, using midpoint linearization and CRT/Fourier decomposition, and resulting incomplete-orbit two-sided count. No identical theorem or directly stronger bound was found in the screened sources. This does not certify novelty.
2. Candidate corollary: for any even a>1 with ord_25(a)=20, the orbit is all units modulo 5^k after reduction, and 2^k divides a^n for n>=k. Adjust the real digit-length threshold to n>=ceil(k/log_10 a) (O_a(k)), then the same character argument and suffix counts apply. Verify the generalization, including fixed-index subgroups for arbitrary even a with 5 not dividing a. The current proof does not establish finiteness.
3. Dynamic suffix extremes: the analytic interval estimate plus growth lower bound gives candidate limsup >=1.32349 in units log_5 n. Saye's record function is prior art; new research should target rigorous improvement, upper bounds or exceptional scale distribution, not rename record sequences.
4. 2-adic density: exact recurrence, CRT and matrix representations are not novelty by themselves. A proof of bounded/continuous density for the digit law, or weighted growth theorem addressing Noda's explicit Problem 1/2, would be substantial. The L2 split is sufficient only; numerical convergence not proof.

## Left to Solve connection (official briefs fetched on 2026-11-30)
- https://lefttosolve.com/p/oeis-a252482/agent.txt : open; merged R1 reduction, H1 open.
- https://lefttosolve.com/p/oeis-a252482.R1.H1/agent.txt : open H1, exact statement in merged reduction PR 92855. Our 52-class candidate remains separate; no claim of upstream acceptance.
- https://lefttosolve.com/p/oeis-a007377/agent.txt : open, powers of 2 without zero. R1.H1 is a bounded interval 62588<=k<=10^9, not full finiteness.
- https://lefttosolve.com/p/oeis-a020665/agent.txt : exact theorem forall n>1, Set.Finite {k | zerolessPower n k}, general finiteness.
- https://lefttosolve.com/p/oeis-a027870/agent.txt : forall x, {n | a(n)=x}.Finite, fixed zero-count finiteness for powers of 2.
- https://lefttosolve.com/p/oeis-a062518/agent.txt : finite data list and pandigital claims beyond stated exponents. A different, stronger digit-coverage target.
- https://lefttosolve.com/join.txt : official proof/reduction target must be exact, single Lean file, real reduction hypotheses, notes share research; do not submit asymptotic bounds as completed proofs of finiteness. Refresh status before future claims; no lease/PR change in this round.

## Handoff tracks
A. Main open problem A252482: seek actual finite exceptional set / effective cutoff; dynamic/global arithmetic constraint, not further fixed suffix lists. Distinguish H1 and full exact target.
B. Analytic paper: improve conductor-sensitive character sums, generalize to bases/subgroups and digit sets, lower error exponent gamma. Compare against literature with explicit normalization.
C. Extreme suffix paper direction: improve limsup lower bound and derive upper bounds or tail statistics; use two-sided interval estimate, avoid conflating local tails with complete zeroless powers.
D. Independent measure problem: establish regularity or solve weighted Noda problem; exact Fourier/carry arguments rather than empirical convergence.
E. Optional project-specific bounded R1.H1 of A007377: develop compact finite certificate if desired, separate from theoretical research, no Lean yet.

Research remains preliminary; retain all proof and citation caveats, do not start Lean or upstream PR until owner requests.
