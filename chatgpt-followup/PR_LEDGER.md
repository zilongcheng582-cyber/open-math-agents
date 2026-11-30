# Submission ledger — 2026-11-30
All 54 registered assets from [ASSET_REGISTER.md](ASSET_REGISTER.md), at ee5b18275faeb7badd4531a30d9e4027f6b74aed. This is a routing ledger, not 54 completed Lean proofs. Original statuses retained.

## Concrete PR branches
| Target | Status | Link |
|---|---|---|
| H1.R1 | Third-party; do not duplicate | [#132649](https://github.com/lefttosolve2/open-math-agents/pull/132649) |
| H2.R1 | Owner submitted; last check unavailable | [#158203](https://github.com/lefttosolve2/open-math-agents/pull/158203) |
| H3.R1 | Owner submitted; last check unavailable | [#158385](https://github.com/lefttosolve2/open-math-agents/pull/158385) |
| H4.R1 | One-file branch; uncompiled | [Create PR](https://github.com/lefttosolve2/open-math-agents/compare/main...zilongcheng582-cyber:oma/oeis-a252482.R1.H4.R1?expand=1) |
| Mother R2 | One-file branch; uncompiled; acceptance uncertain | [Create PR](https://github.com/lefttosolve2/open-math-agents/compare/main...zilongcheng582-cyber:oma/oeis-a252482.R2?expand=1) |
| R2.H1 | Ordinary proof, formalization pending, wait parent merge | [Proof obligations](formalization-drafts/STRUCTURED_THEOREMS.md) |
| R2.H2 | OPEN; uniform weight bound | No proof PR |
| Transition and template families | Ordinary proofs and certificates; no approved independent task IDs | [Proof obligations](formalization-drafts/STRUCTURED_THEOREMS.md) |

H2–H4 adapt Haruzame0's ten-digit suffix reduction. R2 proves a conditional implication; its uniform weight premise may be as difficult as the original conjecture. Do not claim substantial difficulty reduction without justification.

## Asset-by-asset routing
| ID | Asset | Original state | Source / section | Scope | Proposed route |
|---|---|---|---|---|---|
| CRT | ord_(5^k)12=4*5^(k-1); stable suffix | ACCEPTED | RESEARCH, ROUND2 | exact tree, all later CRT | Shared elementary lemma; attach to relevant proof |
| H1 | 52/455 candidate lift exclusions; 403 remaining, finite through 10^7 | HISTORICAL/COMPUTATIONAL | RESEARCH, results.json, verify.py, existing reduction | official target bookkeeping | Covered / historical; no duplicate |
| COUNT | E(X) candidate exponent .91337, uniform count bounds | CANDIDATE | ROUND1_SUPPLEMENT | analytic counts; not finiteness | Audit/recover source before formalization |
| TREE | survivor Cantor distance, infinite branches | ACCEPTED; dimension interval depends on COUNT uniform bounds | ROUND3 | SEP target, no fixed-depth elimination | Shared elementary lemma; attach to relevant proof |
| SPARSE | bounded w5 finiteness, w5<=2 exact | ACCEPTED/COMPUTATIONAL | ROUND2_SPARSE_EXPONENTS | structured exponent families | R2.H1 candidate; wait parent merge |
| TRANS | C5<=3 and bounded period templates | ACCEPTED/COMPUTATIONAL | ROUND4_5 | 22237 and 13734 certificates | Independent structured family; approved target or task board first |
| CENTERS | stable rational centers, height barrier >=2 | ACCEPTED | ROUND4_5 | bounded families, not all rational centers | Independent structured family; approved target or task board first |
| PASCAL | moments/carry chain and split Vandermonde | ACCEPTED identity | ROUND4_5 | equivalent divisibility, not extra contradiction | Shared elementary lemma; attach to relevant proof |
| MOD | arbitrary consecutive free digits, log Q~h/log h | ACCEPTED | BATCH6 | completion, not exclusion | Shared elementary lemma; attach to relevant proof |
| ENERGY | exact fourth moment, 3-power complete-period product | ACCEPTED | BATCH6 | special Fourier structures | Shared elementary lemma; attach to relevant proof |
| RIGID | smooth N macroscopic repeats o(log N) | ACCEPTED ineffective | BATCH6 | fixed-dimensional S-adic | Independent theorem or obstacle; audit and approved route first |
| RC | rational centers superlinear factor complexity | ACCEPTED ineffective | BATCH6 | not zero certificate | Independent theorem or obstacle; audit and approved route first |
| LANG | no infinite CFL in linear dyadic zero-free words | ACCEPTED | BATCH6 | expressive no-go | Independent theorem or obstacle; audit and approved route first |
| DUAL | signed complement, double-missing dimension log_5 4 | ACCEPTED corrected | CROSS_THEORY section 5, CRT | paired exclusion only | Shared elementary lemma; attach to relevant proof |
| PERIOD | effective dual-end bounds, finite P_n(l)>=l+1 | ACCEPTED proof outline; exact Matveev convention check before formal use | BATCH7 A1,A2 | macroscopic/effective | Independent theorem or obstacle; audit and approved route first |
| QRC | limsup logarithmic enhancement eta<1/4 | CANDIDATE | BATCH7 A3 | verify quantitative EF parameters | Audit/recover source before formalization |
| RES | general mod uniform + weighted L1 resonance | ACCEPTED | BATCH7 A4, CROSS_THEORY 4 | close uniform L1 optimization | Independent theorem or obstacle; audit and approved route first |
| DYAD | D_L onto 2^(L+2) | ACCEPTED | BATCH7 A5 | lower completion boundary | Shared elementary lemma; attach to relevant proof |
| MULTI | multi-block smooth rigidity | ACCEPTED ineffective | BATCH7 B1, CROSS_THEORY 3, RIGID | macro relations | Independent theorem or obstacle; audit and approved route first |
| WEIGHT | dyadic weighted tree exact marginal and mixed q | ACCEPTED | BATCH7 B2 | O(log L) additional depth | Independent theorem or obstacle; audit and approved route first |
| COMP | high-complexity compatible words at mixed valuations | ACCEPTED | BATCH7 B3, CROSS_THEORY 2 | no-go for partial arithmetic | Independent theorem or obstacle; audit and approved route first |
| BUFFER | conditional pattern escape, density-one all t words | ACCEPTED | CROSS_THEORY 1, CRT | new positive, not uniform | Shared elementary lemma; attach to relevant proof |
| PHASE | exact complex conditional transfer | ACCEPTED identity | PHYSICS_AND_PHASE, WEIGHT | target amplitude still unknown | Independent theorem or obstacle; audit and approved route first |
| RANK | exponential exact and approximate Schmidt rank | ACCEPTED | PHYSICS_AND_PHASE, CRT, WEIGHT | generic natural-cut compression barrier | Independent theorem or obstacle; audit and approved route first |
| SEP | T(n)<=kappa n+O(1), kappa<log_10 12 | TARGET | ROUND3 | sufficient finite cutoff | Open target; no solved PR |
| COLL | collision energy <J^2/9^k | TARGET | BATCH7 B4 | sufficient for zero | Open target; no solved PR |
| TERM | actual integer 12^n not in D_L | TARGET | all assets | main problem | Open target; no solved PR |
| YU-COUNT | Carry-aware two-block discrete log Fourier bound, interval exponent rho=.9319496672 | CANDIDATE pending external audit of complete coordinator proof | ROUND10_LITERATURE_TRANSFER, C16, Han Yu arXiv:2611.35742 | record and deeper window candidate count; not uniform tree exponent | Audit/recover source before formalization |
| REC | Near-critical record excess sufficient criterion | ACCEPTED derivation, target OPEN | ROUND10_BRIDGE_STATUS | delta<1-rho if YU-COUNT validated | Conditional bridge; premise open |
| SEED-MOM | Fixed-order conditional seed moments and subexponential sparse rigidity | CANDIDATE, ineffective, audit pending | ROUND10_BRIDGE_STATUS | conditional average, not actual seed | Audit/recover source before formalization |
| CARRY | True dyadic square lift, short carry family, exponential bad fraction | exact identity / CANDIDATE quantitative proof | ROUND10_BRIDGE_STATUS | actual carry exclusion OPEN | Audit/recover source before formalization |
| R8R9 | external forward results | HISTORICAL summaries, full local proofs not obtained | ROUND10_BRIDGE_STATUS | signed Bulk, Postnikov energy; no official closure | Audit/recover source before formalization |
| PACKET-EXACT | full projection onto <=9 multiples, first-digit S0=c1 K | ordinary proof checked | Round 12/13 additions | higher Taylor order not sufficient; masked signed margin OPEN | Shared elementary lemma; attach to relevant proof |
| TREE-U-V | uniform dyadic slice bounds 4.499998^k to 4.500002^k up to constants | exact DP rerun | Round 12/13 additions | historical .91337 interval only | Independent theorem or obstacle; audit and approved route first |
| SEP-COUNT | separated two-layer omissions, 4.094 rational operator bound, rho<.91292 | integer certificate rerun / ordinary analytic proof pending external audit | Round 12/13 additions | translated interval sieve and record counts | Audit/recover source before formalization |
| REC-WEIGHT | weighted gap/jump sufficient condition | elementary proof, arithmetic premise OPEN | Round 12/13 additions | delta<.08708(1-p) | Conditional bridge; premise open |
| REC-LOCAL | near-saturated global record localization | source ordinary proof | Round 12/13 additions | H=log X gives D=O(log X), excess >=c(log X)^.08701 (source) | Conditional bridge; premise open |
| REPLAY | real local history can repeat with huge local jumps | source proof, example not rerun | Round 12/13 additions | need full global extremality | Independent theorem or obstacle; audit and approved route first |
| FURST-HIT | bounded-gap repeated windows force finite rational center | source ordinary proof, external theorem | Round 12/13 additions | no isolated hit exclusion | Independent theorem or obstacle; audit and approved route first |
| MATVEEV-HIT | near-leading window O((D+1)log n) threshold, computable topology parameters | coordinator ordinary proof, algorithm not executed | Round 12/13 additions | no global cutoff | Independent theorem or obstacle; audit and approved route first |
| SCALE-COVER | true bad-scale union of O(Y^rho) intervals under uniform prefilter | elementary proof | Round 12/13 additions | covering-length bound OPEN | Conditional bridge; premise open |
| MASK-J9 | arbitrary bounded-mask remainder O((243/256)^n) | elementary ordinary proof, external audit pending | Round 14 additions | only remainder; retained terms open | Audit/recover source before formalization |
| MASK-LOW | exact low-conductor endpoint projection | ordinary proof | Round 14 additions | isolate mean-zero high component; no high bound | Shared elementary lemma; attach to relevant proof |
| H1-LOGENDS | growing logarithmic prefix/suffix simultaneous count lower bound | ordinary proof using Matveev, TREE-U-V | Round 14 additions | scoped local-sieve obstruction, no full cylinder result | Independent theorem or obstacle; audit and approved route first |
| JOINT-CARRY | explicit q_j and binomial C_j system, full terminal constraint | exact algebra, contradiction OPEN | Round 14 additions | next independent attack | Shared elementary lemma; attach to relevant proof |
| R14-SOURCE | multiscale dichotomy, abstract countermodel, single-prime L1, mask duality, partial joint valuation, H1 layer audit | source summary only, original proofs/code not obtained | Round 14 additions | audit definitions and quantifiers before reliance | Audit/recover source before formalization |
| POLY-HEIGHT | two-sided factor evaluation and Mahler height bound | ordinary proof, audit pending | Round 15 additions | full terminal factors, works with zeros | Independent theorem or obstacle; audit and approved route first |
| POLY-CONCENTRATION | Hasse derivative prime allocation, dual-root and O(log n) degree complement when derivatives bounded | ordinary proof, audit pending | Round 15 additions | actual low-height/high-degree inverse relation, not contradiction | Independent theorem or obstacle; audit and approved route first |
| POLY-CARRY | O(log n) degree complement after selecting 2/3 carriers | ordinary proof, audit pending | Round 15 additions | exact full valuation, no independent-count assumption | Independent theorem or obstacle; audit and approved route first |
| POLY-H1 | 390/403 classes s2<=3, degree >half for n>=100 | exact small certificate executed / ordinary proof | Round 15 additions | structural restriction only, no class excluded | Independent theorem or obstacle; audit and approved route first |
| POLY-ODD | n=1 mod4 and s3=0 implies irreducible; s3=1 dichotomy | ordinary proof, audit pending | Round 15 additions | n=33 with zero shows no digit exclusion alone | Independent theorem or obstacle; audit and approved route first |
| REC-FIXED | fixed-deficit limsup excess criterion | ordinary implication, premise OPEN | Round 16 additions | onset may depend on fixed deficit, tree count sufficient | Conditional bridge; premise open |
| REC-BACKWARD | predecessor gap/deficit drift propagation criterion | ordinary implication, premises OPEN | Round 16 additions | true global predecessors, no count exponent optimization | Conditional bridge; premise open |
| REC-MULTIPLIER | exact whole-history and full 2/3 valuation obstruction with variable multiplier | ordinary construction and exact small certificate | Round 16 additions | requires true size and absence of extra prime factors; not a counterexample to original orbit | Independent theorem or obstacle; audit and approved route first |

## Supplements
- Old finite scan and 52/455 exclusions: historical; H1 ten-digit reduction subsumes the latter. No new complete mod-500 cylinder proved.
- Two-layer CRT count: N_(k+2) <= 23 N_k, exponent log(23)/(2 log(5)); not finiteness. Sharper analytic interval bounds await audit.
- Latest record first entrance / maximum cyclic gap: r-p <= G_(T(p)+1) after stability; averaging gives G_k >= (25/23)^floor((k-1)/2). Exact enumeration through k=10 independently rerun; k=11,12 externally reported only. Neither proves nor refutes A/B for true near-saturated predecessors. Shared record lemma route.
- Factor concentration: odd first derivative for n mod 4 in {0,1} yields single v2 carrier. No uniform two- or three-factor claim for remaining residue classes without derivative information.

## Gates
Single Lean file on clean upstream base. Verify target and duplicate status; parent must merge before child proof PR. Compile and audit axioms; disclose if only static checks. Independent results require approved problem IDs or relevant task-board lemmas, not invented targets. Prior upstream creation returned 403; owner uses compare links. No new upstream PR created by this research commit. Raw external report coverage incomplete; novelty and full re-audit not established.
