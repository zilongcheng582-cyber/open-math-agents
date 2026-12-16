# OEIS A252482 research workspace
Updated 2026-12-16 (Round 18). Main target: prove that the set Z={n>=0: 12^n has no decimal zero} is finite. No complete proof or global cutoff is known.

## Start here
- [FOUNDATION.md](FOUNDATION.md) — consolidated mathematical foundation, dependency graph, verification status and prior-art pointers.
- [LATEST.md](LATEST.md) — current Round 17/18 work, detailed proofs, limitations and next obligation.
- [experiments/round17](experiments/round17) — interval-count finite certificates and verifier.
- [experiments/round18](experiments/round18) — exact logarithm bounds, digit identities and output.
- [archive/rounds-01-16](archive/rounds-01-16) — complete original research tree, preserved without rewriting its contents. Original snapshot: f7129e0e3c91e3b3de6a645bcf351003efd0bf65.

## Scope
This is the personal research branch, NOT upstream main. No PR is created by this update. R1 #92855 and R1.H1.R1 #132649 were merged upstream; #158203, #158385, #158683, #158859 and #177809 were closed without merge as last checked 2026-12-16. Mathematical proofs are distinguished from finite numerical checks, conditional results, and Lean kernel validation. No novelty claim until literature review. No sorry, additional axiom, or native_decide for a future submission.

Current target: pointwise effective cutoff via height/arithmetical structure, not incremental fixed-suffix enumeration.
