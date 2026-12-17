# A252482 — consolidated research handoff, 2026-12-17

**OPEN. No global effective cutoff or complete proof of finiteness.** Exact classification of the eleven known exponents is a stronger goal, not a prerequisite.

## Read in order
1. [FOUNDATION.md](FOUNDATION.md): established core and dependency/status ledger.
2. [research/ROUND19_20_SYNTHESIS.md](research/ROUND19_20_SYNTHESIS.md): useful mathematical results, finite certificate coverage, corrections, scoped obstacles, and remaining obligations, based on the supplied Astra reports and our previous work.
3. [research/WINDOW_TRANSFER.md](research/WINDOW_TRANSFER.md): primary-source window/marker analysis, direct transfer calculation, and effective Ridout interface; no new global theorem.
4. [experiments/beal-lag](experiments/beal-lag): exact Python reference algorithm and previous run summary; archive hashes identify original ZIPs. [experiments/mixed](experiments/mixed): previous sparse/balanced certificate reference. [experiments/scan](experiments/scan): historical finite range record (not repeated here).
5. [archive/rounds-17-18/LATEST.md](archive/rounds-17-18/LATEST.md): verbatim previous latest. Historical R1–16 tree preserved.

## Strongest useful results
- Elementary fixed ordinary weight finiteness and bounded positive atoms; explicit stable zero certificate for every nonnegative integer center.
- R19.C2 elementary defect-block bound, much stronger than R18.2 in that scope.
- Prior computer-assisted classifications: ordinary/balanced weight <=4, ordinary changes <=4, arbitrary lag changes <=5, all give only the eleven known candidates in those classes. All arbitrary-lag periods h>=110 are theoretically excluded for n>=111; 109 finite period checks give max stable zero depth 268. For n>=268, every lag of the lowest 267 base-5 digits of floor(n/4) must have >=6 changes if n belongs to Z. Previous run logs, not a Lean proof; W5 has not been fully independently replayed. No larger search in this update.
- R19.B2/R20.1 conditional on documented effective abc: quantitative radical restriction and uniform bound on every periodic matching interval. These do not use absence of zero.
- R19.D1: reported analytical audit by Astra, not independently certified by this upload. Retain its conditional role in REC-FIXED/REC-BACKWARD.
- Primary-source marker/window and Ridout assets retained with exact source pointers. Rabbit is not identified from the supplied material; no substitute attribution.

## Missing bridge
A hypothetical isolated, genuine 12^n with no zero may be high-complexity in the exponent and output. Fixed suffix trees survive, average Fourier bounds allow a singleton, and linear height constructions can balance their radical cost. We need a digit-sensitive pointwise inequality on the genuine whole power or on a growing middle interval, with enough local gain to exceed all global corrections. No such lower bound has been obtained. A sufficient uniform complexity bound is an equivalent reformulation given the appropriate fixed-complexity finiteness theorem, not itself a proof. General signed/periodic trees require additional rational-center hypotheses.

## Decision
Archive the useful results and stop repetitive searches. Reopen only for a concrete new local-loss/phase-cancellation or cross-scale arithmetic lemma, with exact hypotheses and proof. This branch update is a research consolidation, not an upstream PR or a Lean verification. Astra's local R19/R20 scripts and full detailed proofs at file:///home/antigravity are not accessible here; their claims are labelled reported and not copied as if independently verified. Original external papers remain linked, not vendored.
