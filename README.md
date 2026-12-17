# OEIS A252482 research workspace
Updated 2026-12-17 (Rounds 26–28 audited; shared-denominator next attack). Main target: prove that the set Z={n>=0: 12^n has no decimal zero} is finite. **No complete proof or global cutoff is known.**

## Start here
- [FOUNDATION.md](FOUNDATION.md) — consolidated foundation, dependencies and verification status.
- [LATEST.md](LATEST.md) — current handoff and remaining proof obligations.
- [research/ROUND26_28_AUDIT.md](research/ROUND26_28_AUDIT.md) — primitive carry chains, moving binary forms, exact height deficit and corrected scope.
- [research/NEXT_ROUND_MOVING_MARKS.md](research/NEXT_ROUND_MOVING_MARKS.md) — shared-denominator normalization, source audit plan and falsifiable next-round goals.
- [experiments/round28/verify_definitions.py](experiments/round28/verify_definitions.py) — exact replay of primitive chains, cyclotomic indices and moving-mark evaluations.
- [research/ROUND21_23_AUDIT.md](research/ROUND21_23_AUDIT.md) — polynomial amplification, conditional growing-dimensional rigidity and dictionary barriers.
- [research/ROUND24_25_AUDIT.md](research/ROUND24_25_AUDIT.md) — four-route proof-design pivot, carry-state arithmetic and conditional abc transfer.
- [experiments/round25/verify_carry.py](experiments/round25/verify_carry.py) — exact replay of 21,592 internal carry transitions.
- [research/ROUND19_20_SYNTHESIS.md](research/ROUND19_20_SYNTHESIS.md) — compact synthesis and precise reliability ledger.
- [research/WINDOW_TRANSFER.md](research/WINDOW_TRANSFER.md) — Family 385 source components, marker calculation, Ridout dependency and gap.
- [experiments/beal-lag](experiments/beal-lag) — arbitrary-lag finite covering algorithm and log summary.
- [experiments/mixed](experiments/mixed) — historical weight-4 reference and records.
- [experiments/scan](experiments/scan) — finite scan record.
- [experiments/round17](experiments/round17), [experiments/round18](experiments/round18) — preserved exact finite certificates.
- [archive/rounds-21-25](archive/rounds-21-25) — previous handoff preserved verbatim.
- [archive/rounds-19-20](archive/rounds-19-20) — previous handoff preserved verbatim.
- [archive/rounds-17-18](archive/rounds-17-18) — previous latest, preserved verbatim.
- [archive/rounds-01-16](archive/rounds-01-16) — original tree, unmodified; snapshot f7129e0e3c91e3b3de6a645bcf351003efd0bf65.

## Scope
Personal research branch only. No upstream edits or PR. Mathematical proofs, previous run logs, reported external results and Lean kernel validation are distinguished. No claim of novelty or solved status. Previous PR history preserved in archive.
