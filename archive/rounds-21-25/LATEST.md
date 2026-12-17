# A252482 — consolidated research handoff, 2026-12-17 (Rounds 21–25)

**OPEN. No complete proof of finiteness or global effective cutoff.** Exact exclusion above 26 is stronger than finiteness. Historical finite scans retain the eleven known exponents 0,1,2,3,5,6,8,10,14,20,26.

## Read in order
1. [FOUNDATION.md](FOUNDATION.md): established core and dependency/status ledger.
2. [research/ROUND21_23_AUDIT.md](research/ROUND21_23_AUDIT.md): corrected polynomial amplification, conditional quantitative subspace rigidity, pending multivariable proof, dictionary/Smith barriers.
3. [research/ROUND24_25_AUDIT.md](research/ROUND24_25_AUDIT.md): four-route proof-design pivot, carry-state identities, conditional radical bound, exact finite replay, open obligations.
4. [research/ROUND19_20_SYNTHESIS.md](research/ROUND19_20_SYNTHESIS.md) and [research/WINDOW_TRANSFER.md](research/WINDOW_TRANSFER.md): prior certificates, Fourier/abc and window transfer audit. Previous handoff preserved at [archive/rounds-19-20/LATEST.md](archive/rounds-19-20/LATEST.md).
5. [experiments/round25/verify_carry.py](experiments/round25/verify_carry.py): exact reproducible finite tests. Run from repository root with python3. Earlier certificates [beal-lag](experiments/beal-lag), [mixed](experiments/mixed), [scan](experiments/scan) retain prior provenance.

## Reliability and useful results
- Elementary: fixed ordinary exponent weight and bounded positive atoms; each nonnegative integer center has stable zero certificate. R19.C2 periodic-defect bound. Old arbitrary-lag W5 certificate retains only eleven known candidates in its restricted families; not rerun in full.
- Classical S-adic transfer: R21.1 polynomial amplification and recursive elimination for fixed polynomials; D(B)!=0 required. R21.2 equal block repeat is subsumed by older Batch 6 arbitrary-position repeat rigidity.
- Conditional on the exact external EffectiveSubspace statement: R22.1 quantitative repeat upper bound, R23.1–2 growing-dimensional multiblock separation and rank. No local Lean build; these apply also to powers containing zeros. R21.3 and R22.2 are pending uniform coefficient/degree and multivariate recursion proofs, not established theorems.
- R22.3/R23.3–4 elementary: dictionary parameter product is subpower but position encoding carries height; even general digit words can have subpower dictionary product. Natural Smith matrix loses terminal valuation. No dimension-free conclusion.
- R24–25 elementary: exact prescribed-congruence zero-free multiples, Cantor endpoint equivalence for n>=1, exact normalized suffix path, positivity characterization, adjacent/nonadjacent gcd identities, translated-state prime transmission, LCM lower bound on zero-free paths, scoped exact-modular matrix rank obstruction. B25.1 radical bound conditional on external abc.
- Fresh finite replay: n=1..200, 21,592 internal transitions, 2,176 zero and 19,416 nonzero; carry and translated-product gcd identities checked. Earlier R19/R20 W5 and analytical Astra audit not independently replayed in this update.
- Source verification status distinct from local verification. Claude independent verification of formal statements reported by Sutherland; OpenAI scope docs inspected in earlier rounds. No claim of novelty or unconditional acceptance of any externally supplied new theorem beyond stated conditional implications.

## Core gap and next research decision
No digit-sensitive pointwise exclusion for all actual powers. A genuine zero-free isolated power may have high complexity in exponent and output; suffix trees and average counting do not exclude it. R25 carry identities identify zero-sensitive prime transmission but provide no upper budget on fresh prime mass; the LCM need not divide N. Before attempting a global LCM upper bound, stress-test whether it is true even on ordinary powers and zero-free smooth-multiple countermodels. Radical lower bounds are not upper budgets. Four tracks retained:
A: height of the least zero-free multiple (not more fixed congruences);
B: exact rational Cantor endpoint rigidity (not mere dimension);
C: design genuine zero-sensitive arithmetic potential/budget with endpoint constraints;
D: length-aware discrete infeasibility certificate (not exact long-block modulo rank alone).
Use R21–23 as auxiliary results only. Reopen other routes only for a concrete local-loss/phase-cancellation or cross-scale arithmetic lemma. No new H1 cylinder, no proof of the global bridge, no academic novelty claim. This is research consolidation on the personal branch, not an upstream PR.
