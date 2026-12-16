# Round 10 — Literature transfer and exponent-space Fourier decay (2026-11-30)

Status: coordinator ordinary proof, independent external audit pending. No global finiteness, effective uniform cutoff, new H1 class or novelty claim. H1 bookkeeping unchanged: 403/455 local candidate lifts remain. Historical .91337 candidate is not used.

## Sources and scope
- Han Yu, Ternary expansions of 2^n, https://arxiv.org/html/2611.35742v1 (26 Nov 2026), Theorem 1.3 and discrete L2 linearization; AI disclosure in text. Its ternary count exponent is log_3(2)-0.0258536438..., not finiteness.
- Idowu, https://arxiv.org/abs/2610.03789 (30 Sep), repunit coordinates; related to existing CRT, no finiteness.
- Darsana et al., https://arxiv.org/abs/2610.08310 (6 Oct), perfect powers with few digits/S-unit coefficients. Abstract reviewed; fixed sparsity is not the zero-free condition; no direct application and AI provenance unverified.
- https://github.com/openai/math/blob/main/overview.tex (catalog dated 24 Nov, 375 families/730 manuscripts); screened catalog, not all full proofs. #153 Bernoulli convolution arithmetic classification (classification.tex section read), #148 entropy-rate dimension formula, #007 Chowla/Elliott: method inspiration only, no target theorem. #159 progression counts do not control arbitrary sparse exceptions.
- https://github.com/anthropics/formal-math (README reviewed); no directly applicable theorem identified. Specific competition launch not confirmed. Do not treat catalog claims as universally independently certified.
- Full Round 8 and forward Round 9 local reports/scripts not obtained. Summaries received in chat; backward R9 report received as pasted text. See ROUND10_BRIDGE_STATUS.md for compact handoff, not a complete raw archive.

## Uniform block bound
Let D_k be k-digit strings of digits 1..9 as integers, A_k={R in D_k:2^k|R}, P_k=4*5^(k-1). Since units mod 5^k correspond bijectively to stable CRT residues divisible by 2^k, and every member of A_k is a unit mod 5 (last digit even and nonzero), exponent survivor set T_k has |A_k| elements. For actual n with 2n>=k, membership agrees with padded k-digit suffix; genuine length must be checked separately.

For any b, C_b=max_c #{W in D_b: W=c mod 2^b}. Appending W to R in A_k imposes W=-5^(-k)(R/2^k) mod 2^b. Thus |A_k|<=C_b^floor(k/b)*9^(k mod b). Integer DP certificate C_16=32271381608; alpha=log(C_16)/(16 log 5)=.939669933411123. A reproducible small verifier is included (prior exact DP run in chat, not claimed newly run as a file).

## Theorem: nonprimitive-inclusive Fourier bound
Let k=2m, P=P_2m, F(h)=sum_{r in T_2m} e(hr/P). Let B=|A_m|. For h with s=v_5(h)<m,
|F(h)| <= (B * 5^(m+s) * 9^m)^(1/2).
For s>=m use |F(h)|<=|A_2m|.

Proof: write R=R0+10^m W, R0 in A_m, W in D_m(c), c=-5^(-m)R0/2^m mod 2^m. Let r0 in [0,P_m) correspond to R0; all lifts are r=r0+P_m t. LTE gives 12^P_m=1+5^m u, 5 not dividing u. Modulo 5^(2m),
12^(r0+P_m t)=12^r0(1+5^m u t).
Thus t=b(R0)+a(R0)W mod 5^m, with a(R0)=2^m/(u R0) mod 5^m. All a(R0) are distinct units because distinct stable R0 are distinct mod 5^m. In F(h) each R0 contributes a phase times the Fourier sum of D_m(c) at h a(R0) mod 5^m. Cauchy-Schwarz over R0, then group by c. Write q=5^(m-s); for each group the frequency h a(R0)/5^s mod q occurs at most 5^s times. In fixed c, W mod 5^m is injective by CRT since W is in [0,10^m), and W mod q has multiplicity at most 5^s. Parseval on Z/q gives sum over its frequencies of squared D_m(c) Fourier sums <= q*5^s*|D_m(c)|=5^m|D_m(c)|. Sum over c (a partition of D_m) yields the claimed bound. No unproved uniformity or independence assumption.

## Theorem: interval count
Set beta=(alpha+log_5 45)/4=.8262205805957734. For any interval of X consecutive exponent residues, P>4X,
#(T_2m intersect I) <= O(X P^(alpha-1)+P^beta).
Proof: on Z/P use the nonnegative majorant M=(1_J*1_K)/|K| with K a centered interval of X consecutive residues, J=I-K (interval enlarged by K), convolution unnormalized. Then M>=1 on I, Mhat(0)=O(X/P), and normalized Mhat(h)=O(min(X/P,P/(X |h|^2))) for centered 0<|h|<=P/2, by geometric sums. For every j>=0, sum of |Mhat(h)| over nonzero multiples of 5^j is O(5^-j): split at |h|=P/X or bound the decreasing envelope by its integral on the mesh. For v5(h)=s<m, apply preceding bound O(P^beta 5^(s/2)), sum O(P^beta sum 5^(-s/2)). Remaining nonzero frequencies are multiples of 5^m (including those whose conductor is only a factor of 4), giving O(P^alpha 5^-m)=O(P^(alpha-1/2)), absorbed in P^beta. Zero mode gives first term. No exceptional high-valuation frequencies omitted.

Choose m so P~X^(1/(1+beta-alpha)) (adjacent even depths change P by 25). Then rho=beta/(1+beta-alpha)=.931949667195594, strictly below alpha. For large X, P>4X, 2m=(log_5 X)/(1+beta-alpha)+O(1)=1.127965... log_5 X+O(1). (Use exact coefficient expression rather than rounded constant.) In [1,X], n with 2n<2m contribute O(log X); others with zero-free genuine expansion and L(n)>=2m belong to T_2m. Therefore E(X)=O(X^rho). For strict records with T(n)<2m there are at most 2m such records, and the rest obey the same interval bound, so R(X)=O(X^rho). Likewise C'_X, the candidate set on [X,2X) surviving all k0+w low digits (k0=floor(log_5 X), w=ceil(10 ln X)), is O(X^rho) since k0+w>2m eventually. This is a power-saving relative to the conservative alpha bound, NOT necessarily relative to actual |C_X| and NOT relative to an independently certified .91337 theorem. If .91337 were established as a uniform tree exponent, this calculation would yield rho=.904410975796..., conditional only. Do not reuse rho as uniform tree exponent; it is an interval count.

## Consequences
Near-critical record jump criterion now allows delta<1-rho=.0680503328044 instead of .0603300665889, conditional on this proof's audit. Short-window mean bound improves from X^(alpha-10 ln(10/9)) to X^(rho-10 ln(10/9)) for the deeper C'_X. No pointwise escape follows. Count bound is effective in principle from finite DP and explicit geometric sums but does not give a cutoff for the original problem.

## Next attack (not a direction reset)
Try weighted/conditional versions of the discrete L2 argument; investigate an L1 refinement with actual interval weights and carry classes, and whether multiplicative fourth-energy recurrence gives better control than Cauchy-Schwarz. Optimize only when a genuine improvement over existing uniform COUNT or interval rho is proved. Main target remains signed Bulk or true seed/carry exclusion; a count exponent above zero is not enough. The new Han Yu proof is directly relevant but still does not resolve its own Erdős finiteness conjecture.
