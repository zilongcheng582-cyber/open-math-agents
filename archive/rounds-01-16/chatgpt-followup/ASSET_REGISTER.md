# Asset register and dependency graph

Labels: ACCEPTED = ordinary proof checked, not formalized or peer-reviewed; COMPUTATIONAL = finite certificate only; CANDIDATE = partial proof or dependency not fully audited; TARGET = unproved; HISTORICAL = previous report not freshly reproduced.

| ID | Asset | State | Source / dependency | Use |
|---|---|---|---|---|
| CRT | ord_(5^k)12=4*5^(k-1); stable suffix | ACCEPTED | RESEARCH, ROUND2 | exact tree, all later CRT |
| H1 | 52/455 candidate lift exclusions; 403 remaining, finite through 10^7 | HISTORICAL/COMPUTATIONAL | RESEARCH, results.json, verify.py, existing reduction | official target bookkeeping |
| COUNT | E(X) candidate exponent .91337, uniform count bounds | CANDIDATE | ROUND1_SUPPLEMENT | analytic counts; not finiteness |
| TREE | survivor Cantor distance, infinite branches | ACCEPTED; dimension interval depends on COUNT uniform bounds | ROUND3 | SEP target, no fixed-depth elimination |
| SPARSE | bounded w5 finiteness, w5<=2 exact | ACCEPTED/COMPUTATIONAL | ROUND2_SPARSE_EXPONENTS | structured exponent families |
| TRANS | C5<=3 and bounded period templates | ACCEPTED/COMPUTATIONAL | ROUND4_5 | 22237 and 13734 certificates |
| CENTERS | stable rational centers, height barrier >=2 | ACCEPTED | ROUND4_5 | bounded families, not all rational centers |
| PASCAL | moments/carry chain and split Vandermonde | ACCEPTED identity | ROUND4_5 | equivalent divisibility, not extra contradiction |
| MOD | arbitrary consecutive free digits, log Q~h/log h | ACCEPTED | BATCH6 | completion, not exclusion |
| ENERGY | exact fourth moment, 3-power complete-period product | ACCEPTED | BATCH6 | special Fourier structures |
| RIGID | smooth N macroscopic repeats o(log N) | ACCEPTED ineffective | BATCH6 | fixed-dimensional S-adic |
| RC | rational centers superlinear factor complexity | ACCEPTED ineffective | BATCH6 | not zero certificate |
| LANG | no infinite CFL in linear dyadic zero-free words | ACCEPTED | BATCH6 | expressive no-go |
| DUAL | signed complement, double-missing dimension log_5 4 | ACCEPTED corrected | CROSS_THEORY section 5, CRT | paired exclusion only |
| PERIOD | effective dual-end bounds, finite P_n(l)>=l+1 | ACCEPTED proof outline; exact Matveev convention check before formal use | BATCH7 A1,A2 | macroscopic/effective |
| QRC | limsup logarithmic enhancement eta<1/4 | CANDIDATE | BATCH7 A3 | verify quantitative EF parameters |
| RES | general mod uniform + weighted L1 resonance | ACCEPTED | BATCH7 A4, CROSS_THEORY 4 | close uniform L1 optimization |
| DYAD | D_L onto 2^(L+2) | ACCEPTED | BATCH7 A5 | lower completion boundary |
| MULTI | multi-block smooth rigidity | ACCEPTED ineffective | BATCH7 B1, CROSS_THEORY 3, RIGID | macro relations |
| WEIGHT | dyadic weighted tree exact marginal and mixed q | ACCEPTED | BATCH7 B2 | O(log L) additional depth |
| COMP | high-complexity compatible words at mixed valuations | ACCEPTED | BATCH7 B3, CROSS_THEORY 2 | no-go for partial arithmetic |
| BUFFER | conditional pattern escape, density-one all t words | ACCEPTED | CROSS_THEORY 1, CRT | new positive, not uniform |
| PHASE | exact complex conditional transfer | ACCEPTED identity | PHYSICS_AND_PHASE, WEIGHT | target amplitude still unknown |
| RANK | exponential exact and approximate Schmidt rank | ACCEPTED | PHYSICS_AND_PHASE, CRT, WEIGHT | generic natural-cut compression barrier |
| SEP | T(n)<=kappa n+O(1), kappa<log_10 12 | TARGET | ROUND3 | sufficient finite cutoff |
| COLL | collision energy <J^2/9^k | TARGET | BATCH7 B4 | sufficient for zero |
| TERM | actual integer 12^n not in D_L | TARGET | all assets | main problem |

Bridge dependency graph (plain-text):
 CRT -> TREE, DUAL, BUFFER, RANK
 MOD + WEIGHT + MULTI sparse valuation -> COMP (near-full dyadic/deep odd, many words)
 RIGID + MULTI -> general smooth multi-block theorem
 MOD + RES + WEIGHT -> uniform L1 ceiling
 WEIGHT + CRT -> PHASE, RANK
 PHASE + full terminal arithmetic -> [missing target-specific estimate] -> TERM
 MULTI + collision energy -> [missing log-scale bridge] -> TERM
 TREE + ordinary integer arithmetic -> [missing SEP] -> TERM
No edge from COMP, BUFFER, entropy or rank alone to TERM.

## Round 10 additions
| ID | Asset | State | Source / dependency | Use |
|---|---|---|---|---|
| YU-COUNT | Carry-aware two-block discrete log Fourier bound, interval exponent rho=.9319496672 | CANDIDATE pending external audit of complete coordinator proof | ROUND10_LITERATURE_TRANSFER, C16, Han Yu arXiv:2611.35742 | record and deeper window candidate count; not uniform tree exponent |
| REC | Near-critical record excess sufficient criterion | ACCEPTED derivation, target OPEN | ROUND10_BRIDGE_STATUS | delta<1-rho if YU-COUNT validated |
| SEED-MOM | Fixed-order conditional seed moments and subexponential sparse rigidity | CANDIDATE, ineffective, audit pending | ROUND10_BRIDGE_STATUS | conditional average, not actual seed |
| CARRY | True dyadic square lift, short carry family, exponential bad fraction | exact identity / CANDIDATE quantitative proof | ROUND10_BRIDGE_STATUS | actual carry exclusion OPEN |
| R8R9 | external forward results | HISTORICAL summaries, full local proofs not obtained | ROUND10_BRIDGE_STATUS | signed Bulk, Postnikov energy; no official closure |

## Round 12/13 additions
| ID | Asset | State | Use |
|---|---|---|---|
| PACKET-EXACT | full projection onto <=9 multiples, first-digit S0=c1 K | ordinary proof checked | higher Taylor order not sufficient; masked signed margin OPEN |
| TREE-U-V | uniform dyadic slice bounds 4.499998^k to 4.500002^k up to constants | exact DP rerun | historical .91337 interval only |
| SEP-COUNT | separated two-layer omissions, 4.094 rational operator bound, rho<.91292 | integer certificate rerun / ordinary analytic proof pending external audit | translated interval sieve and record counts |
| REC-WEIGHT | weighted gap/jump sufficient condition | elementary proof, arithmetic premise OPEN | delta<.08708(1-p) |
| REC-LOCAL | near-saturated global record localization | source ordinary proof | H=log X gives D=O(log X), excess >=c(log X)^.08701 (source) |
| REPLAY | real local history can repeat with huge local jumps | source proof, example not rerun | need full global extremality |
| FURST-HIT | bounded-gap repeated windows force finite rational center | source ordinary proof, external theorem | no isolated hit exclusion |
| MATVEEV-HIT | near-leading window O((D+1)log n) threshold, computable topology parameters | coordinator ordinary proof, algorithm not executed | no global cutoff |
| SCALE-COVER | true bad-scale union of O(Y^rho) intervals under uniform prefilter | elementary proof | covering-length bound OPEN |

## Round 14 additions
| ID | Asset | State | Use |
|---|---|---|---|
| MASK-J9 | arbitrary bounded-mask remainder O((243/256)^n) | elementary ordinary proof, external audit pending | only remainder; retained terms open |
| MASK-LOW | exact low-conductor endpoint projection | ordinary proof | isolate mean-zero high component; no high bound |
| H1-LOGENDS | growing logarithmic prefix/suffix simultaneous count lower bound | ordinary proof using Matveev, TREE-U-V | scoped local-sieve obstruction, no full cylinder result |
| JOINT-CARRY | explicit q_j and binomial C_j system, full terminal constraint | exact algebra, contradiction OPEN | next independent attack |
| R14-SOURCE | multiscale dichotomy, abstract countermodel, single-prime L1, mask duality, partial joint valuation, H1 layer audit | source summary only, original proofs/code not obtained | audit definitions and quantifiers before reliance |


## Round 15 additions
| ID | Asset | State | Use |
|---|---|---|---|
| POLY-HEIGHT | two-sided factor evaluation and Mahler height bound | ordinary proof, audit pending | full terminal factors, works with zeros |
| POLY-CONCENTRATION | Hasse derivative prime allocation, dual-root and O(log n) degree complement when derivatives bounded | ordinary proof, audit pending | actual low-height/high-degree inverse relation, not contradiction |
| POLY-CARRY | O(log n) degree complement after selecting 2/3 carriers | ordinary proof, audit pending | exact full valuation, no independent-count assumption |
| POLY-H1 | 390/403 classes s2<=3, degree >half for n>=100 | exact small certificate executed / ordinary proof | structural restriction only, no class excluded |
| POLY-ODD | n=1 mod4 and s3=0 implies irreducible; s3=1 dichotomy | ordinary proof, audit pending | n=33 with zero shows no digit exclusion alone |


## Round 16 additions
| ID | Asset | State | Use |
|---|---|---|---|
| REC-FIXED | fixed-deficit limsup excess criterion | ordinary implication, premise OPEN | onset may depend on fixed deficit, tree count sufficient |
| REC-BACKWARD | predecessor gap/deficit drift propagation criterion | ordinary implication, premises OPEN | true global predecessors, no count exponent optimization |
| REC-MULTIPLIER | exact whole-history and full 2/3 valuation obstruction with variable multiplier | ordinary construction and exact small certificate | requires true size and absence of extra prime factors; not a counterexample to original orbit |
