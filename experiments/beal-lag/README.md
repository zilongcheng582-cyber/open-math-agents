# Arbitrary-lag finite classification (previous run, archived 2026-12-17)
Mathematical covering proof: ../../research/ROUND19_20_SYNTHESIS.md, section 1. The original certificate package A252482_Beal_lag5_certificate.zip SHA-256:
38c5a9c5d534abd5058a34ae93424c9bb0db4d0418c81c892403c7f8115edcd0

Included reference Python and two GMP implementations from that package. This directory is a selected reproducible subset, not a byte-for-byte copy of the ZIP or all original period-by-period logs. The local ZIP's audit_logs.py was rerun on 2026-12-17 and reported PASS (log coverage, not second full tree execution).

Historical replay commands (not run in this upload; do NOT expand budget):
    python lag_certificate.py --weight 4 --depth 240
    python lag_certificate.py --weight 5 --depth 280
    g++ -O3 -std=c++17 lag_fast.cpp -lgmpxx -lgmp -o lag_fast
    g++ -O3 -std=c++17 lag_hybrid.cpp -lgmpxx -lgmp -o lag_hybrid
    ./lag_fast 240 4 1 109
    ./lag_hybrid 280 4 1 109
    ./lag_fast 280 5 2 109
    ./lag_fast 280 5 1 1 0 0
    ./lag_hybrid 280 5 1 1 1 1
    ./lag_hybrid 280 5 1 1 2 2
    ./lag_hybrid 280 5 1 1 3 3

Do not compile with -DNDEBUG: assertions include computations. Python W5 is a slower alternative, not a completed independent replay. The source must use exact modular arithmetic and reject unresolved nodes; H=280 is a safe fixed computation depth, observed maxK=268. h>=110 excluded by sparse weight-2 prefix theorem. See audit_summary.txt. W5 remains computer-assisted; no Lean proof.
