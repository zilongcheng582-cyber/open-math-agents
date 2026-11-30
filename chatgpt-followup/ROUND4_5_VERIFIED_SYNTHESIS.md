# Round 4–5 — unified external research batch: Pascal-9 and structured exponents

Date: 2026-11-30. Two external reports responding to the same exploration prompt have been consolidated. Ordinary mathematical verification and independent exact computation only. No Lean, novelty audit, official PR, or new exploration prompt in this batch. No new whole H1 residue class or uniform cutoff; the earlier candidate reduction excludes 52 of 455 lifts, leaving 403, and the candidate E(X)=O(X^0.91337) is unchanged.

## 1. Round 4: global digit moments (verified)

Let D(X)=sum_(i=0)^(L-1) d_i X^i, M_j=sum_(i=j)^(L-1) binom(i,j)d_i. Taylor/binomial expansion gives D(1+Y)=sum_j M_j Y^j, hence D(10)=sum_j 9^j M_j. If all digits are in 1..9, the hockey-stick identity gives binom(L,j+1)<=M_j<=9 binom(L,j+1) for 0<=j<L.

With c_(-1)=0 and 9c_j=M_j+c_(j-1), any 12^n with no zero has positive integer c_j for 0<=j<floor(n/2), since v_3(12^n)=n. More precisely c_j=(sum_(i=0)^j 9^i M_i)/9^(j+1), so integrality of the first m carries is equivalent to 9^m | D(10), not an independent restriction beyond divisibility. For odd n the floor(n/2) chain only captures 3^(n-1); the extra factor 3 must be imposed separately. Positivity follows from the positive digits; chain length alone gives no contradiction.

For the split D(X)=V(X)+X^k U(X), with V the low k-digit polynomial and U the upper polynomial, define V_j and U_j by their binomial expansions at 1 (zero outside their degrees). Then M_j=V_j+sum_(r=0)^j binom(k,r) U_(j-r), by coefficient comparison. This gives exact prefix/suffix coupling with the stable CRT suffix and prior high-block uniqueness formulas. No exclusion follows just from this identity.

Round 4's literature leads (Bugeaud–Kaneko, Lagarias, Burrell–Yu, Yavicoli–Yu) were reported by the external model; this consolidation did not independently re-search them or certify originality.

## 2. Round 5 Result P: modular completion barrier (verified)

If q>=1, gcd(q,10)=1, and h arbitrary decimal positions are free to take digits 1..9 while other digits are fixed, all residues mod q can be realized whenever 8h>=q-1.

Proof: each free digit contributes a translate of {0,u,...,8u}, u=10^i a unit mod q. For any nonempty A, A union (A+u) either has size at least |A|+1 or equals A, in which case invariance under the generator u implies A is the entire group. Apply this eight times to obtain |A+{0,u,...,8u}|>=min(q,|A|+8). Iterate over h positions starting from a singleton. q=1 is trivial. In particular 9^m<=8h+1 permits a completion satisfying the Pascal-9 chain through m steps. This rules out using just arbitrary fixed nonzero digits and these low-depth mod-9 constraints for a universal contradiction, NOT the linear-depth m~n/2 regime or simultaneous high 2-adic constraints.

## 3. Round 5 Results L–M: generalized centers and exponent transitions (verified)

For a in {0,1,2,3}, xi in Z_5, set e_k=a+4*(xi mod 5^(k-1)), and define R_k(a,xi) by CRT in [0,10^k), congruent 0 mod 2^k and 12^e_k mod 5^k. These words are compatible across k by the exact order P_k. Let K(a,xi) be the first zero position in this infinite padded decimal word, or infinity. If K is finite, m=xi mod 5^(K-1), and n=a+4m>=K, the zero is genuine in 12^n. This is the Round 3 survivor-set framework in coordinates (a,m), not a separate new p-adic space.

Write m=sum b_j 5^j with b_(-1)=0 and eventually b_j=0, and C_5(m)=#{j>=0:b_j != b_(j-1)}, including the final return to zero. Telescoping gives n=a+sum_j (b_(j-1)-b_j)*5^j. After the first transitions, let z=a+sum of the included terms, l the last position, d the current digit, and xi=(z-a)/4 in Z_5 (not necessarily an ordinary nonnegative integer). If the next transition is at j>l, m=xi mod 5^j by the telescoping formula. If K is finite and j>=K-1, this implies a zero in 12^n: for j>=1, a digit at j-1 or j is nonzero, so n>=4*5^(j-1)>=j+1>=K. At j=0 the exclusion condition cannot occur because every stable units digit is nonzero. Consequently every true exception must satisfy j<K-1 (vacuous for K=infinity).

Generate children (a,z+(d-e)5^j,j,e) for e in {0,...,4} different from d, l<j<K-1. A node with d=0 represents a possible terminal integer z. Roots are (a,a,-1,0). If each needed center has a finite certificate, finite-depth search is complete. In particular the hypothesis K(a,xi)<infinity for all rational xi in Z_5 suffices for effective finiteness for each fixed C_5 bound, but is open; for this specific transition tree it suffices to have certificates for the centers (z-a)/4 with integer z. Fixed complexity does not imply unrestricted finiteness.

## 4. Result N: independent exact bounded-transition certificate

The original external script was named but not provided. The coordinator independently reconstructed and executed the certificate (verify_round4_5.py). Results:
depth | all states | terminal candidates | zero-free
0 | 4 | 4 | 0,1,2,3
1 | 92 | 0 | none
2 | 3184 | 796 | 5,6,8,10,14,20,26
3 | 114368 | 21437 | none
22237 distinct terminal candidates; maximum n=10339757656912845935892608650892725563608109951019257812501. Every required intermediate center had a zero within the 256-digit certified window; any failure aborts. Terminal candidates are checked by actual integer digits for n<256 and genuine modular suffixes otherwise. Hence S intersect {n:C_5(floor(n/4))<=3} equals S_known. This is an infinite family result, including arbitrarily long constant and two adjacent nonzero runs; no exhaustive scan up to the maximum n is claimed. It complements the bounded-weight result, rather than subsuming every bounded-weight case.

## 5. Result O: independent exact short-period template certificate

For prefix length l, prefix integer r in [0,5^l), and repeated block B in [0,5^h), h>=1, the infinite 5-adic template is xi=r+5^l B/(1-5^h). A finite canonical m with J base-5 digits matching the first J template digits has m=xi mod 5^J. If J>=K(a,xi)-1 and J>=1, n>=4*5^(J-1)>=J+1>=K, so the certificate applies. The case m=0 is separately included. Using canonical length avoids treating arbitrarily padded representations as long genuine indices.

Independent exact verification with l=0,1,2 and h=1,2: 3720 templates including a; 2500 distinct (a,xi); maximum K=90; 13734 distinct candidate integers from all prefixes J<K-1 (including m=0). All required centers have a zero certificate. The only zero-free exponents among these candidates are S_known. Therefore no n>26 with this short-period canonical exponent template is zero-free. In particular the result covers alternating runs with both weight and transition count unbounded. No universal rational-center certificate theorem is claimed.

## 6. Result Q: rational approximation barrier (verified)

For each fixed a there are uncountably many survivor centers eta in Z_5 because every cylinder has at least four children. Choose irrational eta. For each j let Q=ceil(5^(j/2)). Pigeonhole the residues of 0,eta,...,Q eta mod 5^j into Q intervals of size at most Q. Their difference gives integers 1<=q<=Q and |p|<=Q with q eta=p mod 5^j. Write v=v_5(q). Then v<=log_5 Q<j for sufficiently large j and 5^v divides p. Reduce xi_j=p/q to lowest terms. Its denominator is a 5-adic unit and eta=xi_j mod 5^(j-v); H(xi_j)<=Q/5^v. Since eta is a survivor, K(a,xi_j)>j-v+1, possibly infinite. Also 2log_5 H(xi_j)<=j-2v+O(1). The precision j-v tends to infinity, so irrationality of eta forces H(xi_j) to infinity (otherwise a finite set of rationals would approximate eta arbitrarily closely). It follows that limsup_(H(xi)->infinity) K(a,xi)/log_5 H(xi)>=2. Thus a uniform bound K<=(2-epsilon)log_5 H+O(1) cannot hold. This does not disprove all rational approximation methods or prove that every rational center has finite K. The cutoff 2 is a lower barrier, not an achieved universal upper bound.

## 7. Joint interpretation and remaining proof obligations

Both reports point toward the same global problem. For the same digit vector, let B_k=sum_(i<k) d_i10^i, u_k=B_k/2^k. For 12^n all u_k are integers for k<=L, and
    2u_(k+1)=u_k+d_k*5^k,
    9c_j=M_j+c_(j-1),
    u_L=2^(2n-L)*3^n.
The final condition already encodes the exact original integer; the pair of recurrences is a structural representation, not independent evidence of exclusion. Need a genuinely new joint invariant/inequality or other global tool, not integrality/positivity alone. The terminal condition and high 2-adic precision are essential; low Pascal-depth completion does not address them. Retain quantitative 5-adic separation SEP as another global route. Do not mechanically extend fixed complexity or repeat ordinary finite scans; structured families are sparse (fixed transition bound gives polylogarithmic counts, fixed template parameters at most logarithmic). They nevertheless enlarge the rigorously excluded infinite families.

Any unknown exception must have w_5>=3, C_5>=4, and not match the short-period templates just excluded. This does not bound the remaining high-complexity population, improve the candidate E(X) exponent, eliminate a new entire H1 class, or settle finiteness. Keep main target H1/A252482. Next prompt deferred at the owner's request; no new exploration conducted in the coordinator conversation.
