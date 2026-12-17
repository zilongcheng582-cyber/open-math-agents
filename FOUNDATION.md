# Consolidated foundation: Rounds 1–16
Date 2026-12-16. Historical material is immutable in [archive/rounds-01-16](archive/rounds-01-16), with full original scripts, sources, formalization drafts, and failed routes. This index does not promote unverified historical claims.

## Target and official reductions
Z={n in N: 0 not in Nat.digits 10 (12^n)}; prove noZeroExponents.Finite. Known candidates 0,1,2,3,5,6,8,10,14,20,26. Exact exclusion above 26 is stronger than finiteness. Upstream R1 and Haruzame0 ten-digit subreduction merged; our H2/H3/H4/R2 and batch not merged. See archived PR_LEDGER and HANDOFF. Original fork snapshot f7129e0e3c91e3b3de6a645bcf351003efd0bf65.
Official: https://lefttosolve.com/p/oeis-a252482 ; OEIS: https://oeis.org/A252482.

## Established elementary foundations (ordinary mathematics)
1. P_k=4*5^(k-1)=ord_(5^k)(12) by LTE. For sufficiently large n, CRT gives stable suffix R_k(n) with R_k=0 mod 2^k and R_k=12^n mod 5^k. Each stable surviving prefix has four or five surviving one-step lifts. Thus every fixed depth has arbitrarily large exponents passing the suffix test. This is not a full-power construction.
2. Every integer center r>=0 has a padded stable zero at computable depth K(r). r=0: 09376 at depth 5; r=1: 0981445312512 at depth 13; r>=2 use depth decimal_length(12^r)+1 <=2r. If n=r+4*5^j*u with u>=1 and j>=K(r)-1, the zero is genuine in 12^n.
3. Fixed w_5(floor(n/4)) finiteness: tree of ascending nonzero base-5 positions; at each prefix r any next position j must be <K(r)-1. Finite depth and branching prove R2.H1, independently of R2.H2. R2.H2 (uniform bound) is OPEN and, given H1, equivalent to main. The R2 Lean file proves only H1 -> H2 -> main, not either premise.
4. Rounds 4–5: transition and periodic-template methods use rational/possibly negative centers; only the certified families are established, not all rational centers. Historical computations w5<=2, C5<=3, prefix length<=2/period<=2 yield the known eleven candidates in those respective restricted families.
5. Stable digit-word counts via N_j(x)=# nonzero j-digit words equal x mod 2^j; positive recursion and finite certificates give upper/lower growth 4.500002 and 4.499998. Interval exponent is not tree dimension. See latest for re-run certificates and analytic status.

## Analytical and algebraic assets, scope
- Rounds 1, 10, 13: Fourier/Gauss, carry-aware linearization, conductor decomposition, two-layer inverse branch operator. Historical proposed interval bound O(N^.91292) (not a finiteness result); finite operator inequalities rerun in Round 17. See ROUND13_SYNTHESIS.md and latest audit.
- Rounds 6–7: modular completion and partial valuation obstruction, S-adic rigidity for bounded-dimensional macroscopic repeats, dual-end constraints, weighted carry and Fourier identities. These do not prove pointwise zero.
- Rounds 11–14: primitive projection, exact packet remainder, signed mask, near-leading repeated-hit rigidity and Matveev, global record localization. Retained high-conductor signed term remains uncontrolled.
- Round 15: factor concentration in actual digit polynomial F(10)=12^n; irreducibility and high-degree low-height factors in certain derivative classes. Applies also to powers with zero digits. Local prime weights cannot be counted as unweighted valuations.
- Round 16: fixed-deficit global record predecessor drift criteria; modified multiplier orbits reproduce finite history but not true global height. No full cutoff.

## Main dependencies
CRT -> finite integer-center certificates -> R2.H1 -> bounded-atom generalization (Round 17).
CRT -> digit-count DP -> Fourier/interval estimates (analytic proof separately audited) -> record-count bound -> conditional record-jump criterion.
Digit polynomial + actual terminal 2/3 valuations -> factor concentration -> new height tools; missing additional independent digit-specific constraint.

## Archive index
All paths are within the preserved [original chatgpt-followup directory](archive/rounds-01-16/chatgpt-followup).
- ASSET_REGISTER.md: full inventory with historical status and dependencies.
- ROUND2_SPARSE_EXPONENTS.md; ROUND4_5_VERIFIED_SYNTHESIS.md: structured exponent proofs and certificates.
- ROUND13_SYNTHESIS.md; ROUND14_COORDINATOR_SYNTHESIS.md: Fourier and global record framework.
- ROUND15_FACTOR_CONCENTRATION.md; ROUND16_RECORD_PREDECESSOR.md: factor and true-record approaches.
- PR_LEDGER.md; formalization-drafts/: formalization and upstream history.
- ARCHIVE_COVERAGE.md: limitations of prior external source recovery.
Do not treat every archived external report as independently verified. No deletion of historical proofs or failures.


## Rounds 19–20 and arbitrary-lag classification (2026-12-17)
Read [LATEST.md](LATEST.md) and [research/ROUND19_20_SYNTHESIS.md](research/ROUND19_20_SYNTHESIS.md) before further attacks. These distinguish independently reviewed elementary proofs, previous computation logs, external theorem transfers and Astra's reported results. The earlier Round 17/18 latest is preserved verbatim at archive/rounds-17-18/LATEST.md.

- R19.C2 (elementary proof): for an h-period mismatch cover of J disjoint blocks of widths w_j, ordered from most significant to least, L < h*Lambda^(J+1)+sum_j w_j*Lambda^j <= (h+sum w_j)*Lambda^(J+1), Lambda=log_2(10). No linear forms needed. Applies also to powers containing zeros. Classical run-growth prior art: Blecksmith–Filaseta–Nicol (1993), Bugeaud (2012); no novelty claim.
- Fixed ordinary positive exponent atoms (R2.H1/B17.1) give finite sparse prefix trees. For any fixed W, the arbitrary-lag identity (5^h-1)m=sum_j(c_(j-h)-c_j)5^j reduces all h>=K_floor(W/2)-1 by sparse prefix certificates. For W=5, K_2=111. Prior recorded finite certificate covers h=1..109, max K=268, zero unresolved. See experiments/beal-lag and synthesis for provenance and replay. General W and all rational/negative centers remain open; do not promote them to unconditional finite families. The finite certificates are ordinary computer-assisted mathematics, not Lean proofs.
- R19.D1 O(N^.91292): Astra reports end-to-end analytical audit in R19 and R20; this update does not independently reproduce that audit. Retain finite exact inequalities as verified, and analytic bound as reported/audit pending. Record implications remain dependent on it.
- R19.B2/R20.1: radical and all-position periodic-gap bounds follow conditionally from the explicit abc theorem in Family 383; external statement/scope inspected, no new Lean build. R19.B1 complete 3-full exclusion and R19.A1-A3, R19.B3 and C2.* broader transfers are reported, not promoted.
- Round 20 A1.1 pure 3-adic mask cycle identity and the small-multiple counterexample are useful. Spectral estimates, L1-mask barriers, Teichmuller classification and entropy counts have specific hypotheses; do not infer universal no-go results or pointwise constraints on Z from typical suffix-tree statistics.
- Family 385 marker correction and polynomial window increment: see research/WINDOW_TRANSFER.md for exact source locations, a scoped RMS lower bound and the unresolved local-loss bridge. Family 385's accompanying height/tensor papers are not covered by the documented Lean formalization.
- Stop criterion: no more budget expansion, deeper suffix scans or relabelled linear cuts merely for scale. Resume only with a candidate lemma that forces a digit-sensitive middle/global constraint or a certified effective bound. Exact finite classification beyond 26 is stronger than the main task.
