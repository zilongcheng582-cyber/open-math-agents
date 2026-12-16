# External exploration — Round 1 consolidated research record (2026-11-30)

Status: ordinary mathematical research, not a Lean proof or upstream submission. Three external reports supplied by the owner were consolidated and critically reviewed. Original authorship and novelty relative to mathematical literature remain unverified. Local paths cited in external reports are not accessible here; the new rational certificates were independently reconstructed. This file supersedes earlier descriptions of 0.934536 as a general suffix-only barrier.

## Executive summary

The principal advance is an analytic counting argument that uses a suffix window longer than a full exponent period at scale X. The ordinary mathematical proof yields

    E(X) = O(X^0.91363).

Two exact rational certificates for the auxiliary transfer operators have been reconstructed independently. A simpler elementary variant, using Fourier orthogonality instead of numerical Ruelle estimates, yields E(X)=O(X^0.92880). Neither result is yet formalized, peer reviewed, nor claimed as a solution of the OEIS finiteness conjecture. E(X)=O(1) is still open here.

The 2-adic density problem is a valuable but secondary line. The exact count data through b=22 agree with convergence of the normalized maximum to about 1.1413460468 and normalized zero residue to about 0.8876940431. Uniform boundedness of the density is not proved.

## 1. Notation and established baseline

Let E(X)=#{1<=n<=X: the ordinary decimal representation of 12^n has no zero}. Let D_k be all integers with exactly k decimal digits, all nonzero; let Aset_k={r in D_k: 2^k divides r}, A_k=|Aset_k|. Set C_k=max over residues a mod 2^k of #{r in D_k:r=a mod 2^k} and R_k=C_k/(9/2)^k, with C_0=R_0=1.

LTE gives ord_(5^k)(12)=P_k=4*5^(k-1). The precise threshold for periodicity modulo 10^k is n>=ceil(k/2), since v_2(12^n)=2n. This does NOT guarantee k genuine decimal positions at that threshold; in exceptional-index counting discard n<k (O(k)) to avoid leading-zero errors. For n>=k, 12^n>=10^k.

Every r in Aset_k is even and has a nonzero last digit, hence 5 does not divide r. CRT gives an exact bijection between the surviving exponent classes modulo P_k and Aset_k. For a surviving k-digit suffix r the five lifts to k+1 digits have new digit parity equal to r/2^k modulo 2, and their new digits are distinct by the exact order modulo 5^(k+1). Thus they run through all five digits of that parity. If A_k^even counts r with r/2^k even, and A_k^odd the rest, then

    A_(k+1)=4*A_k^even+5*A_k^odd.

This strengthens the previous fixed-suffix barrier and explains exactly why the H1 set had 52 removals among 455 lifts, leaving 403. It does not prove a limiting growth ratio of 4.5 or an H1 share of exactly 1/4 asymptotically.

## 2. Main advance: multiplicative character cancellation beyond the period

Write e(t)=exp(2*pi*i*t), phi(t)=(1/9)*sum_(d=1)^9 e(dt), g=|phi|. Define

    G_m(y)=sum_(t=0)^(10^m-1) product_(j=0)^(m-1) g(10^j*(y+t)/10^m).
    (L F)(y)=sum_(a=0)^9 g((y+a)/10) F((y+a)/10).

The grid identity G_m=L^m 1 follows by writing t=a+10t'. An arbitrarily shifted grid alpha+t/10^m has the same product sum G_m({10^m alpha}). Assume G_m(y)<=C_lambda lambda^m uniformly.

Elementary certificate: by discrete Fourier orthogonality,

    sum_(a=0)^9 |phi((y+a)/10)|^2=10/9.

Cauchy-Schwarz gives L1<=10/3, hence lambda=10/3 with C_lambda=1. This improves the first report's manual bound 3.60554.

### Theorem 1 (character sum)

For a character chi modulo 5^k of exact conductor 5^s, 2<=s<=k, put m=floor(s/2), ell=ceil(s/2), d=k-s. Then

    |sum_(r in Aset_k) chi(r)|
      <= 5*C_lambda*((9/2)*lambda)^m*((9/2)*sqrt(2))^d*sqrt(R_d).

Proof. Write r=r0+10^ell*r1, r0 in Aset_ell and r1 in D_(m+d). The condition 2^k|r is equivalent to r1=c(r0) modulo 2^(m+d), where c(r0)=-(r0/2^ell)*(5^ell)^(-1). Since 2ell>=s, the map u -> 1+5^ell*u is an additive-to-multiplicative isomorphism from Z/5^m to the subgroup congruent to 1 modulo 5^ell. Exact conductor gives chi(1+5^ell*u)=e(a_chi*u/5^m) with a_chi a unit. Hence

    chi(r)=chi(r0)*e(beta(r0)*r1/5^m),
    beta(r0)=a_chi*2^ell/r0 mod 5^m.

Apply additive Fourier inversion to r1=c(r0) modulo 2^(m+d), expand independent digit choices, and take absolute values. The resulting bound is

    (9/2)^(m+d) sum_(r0 in Aset_ell) sum_(h mod 2^(m+d))
           product_(j=0)^(m+d-1) g(10^j*(beta(r0)/5^m+h/2^(m+d))).

For each beta, r0 is fixed modulo 5^m and divisible by 2^m, hence fixed modulo 10^m. With ell=m its multiplicity is at most 1; with ell=m+1 the upper digit has prescribed parity, so at most 5. Replace the beta sum by all residues modulo 5^m with factor at most 5.

Write h=h0+2^d*h1, h0 mod 2^d, h1 mod 2^m. For j<m, the pair (beta,h1) runs over a complete CRT grid of size 10^m shifted by h0/2^(m+d), so its product sum is <=C_lambda lambda^m. For j=m+i, the argument is 5^m*h0*10^i/2^d modulo 1, independent of beta,h1. As multiplication by 5^m permutes residues modulo 2^d, the remaining sum is sum_h |Phi_d(h)|, where Phi_d is the characteristic function of N_d mod 2^d for independent uniform nonzero digits. Parseval gives sum_h |Phi_d(h)|^2=(1/2^d)sum_a f_d(a)^2<=R_d, where f_d is the normalized density of this distribution. Cauchy-Schwarz gives sum_h |Phi_d(h)|<=sqrt(2^d R_d). Combining gives the displayed theorem. No independence assumption about actual digits of 12^n is used.

### Theorem 2 (exceptional exponent count)

Suppose R_b<=C_R rho^b, rho>=1, 9rho<10, and B=sqrt((9/2)*lambda)>max(1,0.9*sqrt(2rho)). Put alpha=log_5(10/(9rho))>0, gamma=log_5 B>0. Then

    E(X)=O(X^(gamma/(alpha+gamma))*(log X)^(alpha/(alpha+gamma))).

Proof. For n>=k a zero-free power has its k-digit suffix in Aset_k. Use the exact order of 12 and character orthogonality modulo 5^k to count the interval k<=n<=X. The principal term is <=X*A_k/P_k=O(X*5^(-alpha*k)). For each conductor 5^s the sum over nonprincipal characters of the absolute geometric progression over the interval is O(P_s log(2P_s)); this follows from |sum e(an/P_s)|<=min(X,1/(2||a/P_s||)) and summation over 1<=a<P_s. Exact-conductor characters are a subset of these frequencies. For s=1 the contribution is O(k*5^(-alpha*k)) using the trivial bound A_k. For s>=2, Theorem 1 and P_s/P_k=5^(-d) give total at most

    O(k*B^k*sum_(d=0)^(k-2) (0.9*sqrt(2rho)/B)^d)=O(k*B^k).

The finitely many excluded small n contribute O(k). Choose k=floor(log_5(X/log_5 X)/(alpha+gamma)) for sufficiently large X. Then the main term and error are balanced, yielding the theorem.

## 3. Independent finite rational certificates

See verify_round1.py. It generates positive integer vectors by integer iteration; validity is certified by exact inequalities, not by convergence or floating-point eigenvalue estimates.

Ruelle operator: N=100, cells I_i=[i/N,(i+1)/N). For y in I_i, (y+a)/10 lies in cell floor((a*N+i)/10). Bound g on this image interval via 32 midpoint subdivisions, rational cos Taylor enclosures and a 14-Lipschitz bound. The resulting nonnegative matrix M with rational entries satisfies M*w<= (258/125)*w. The exact maximum ratio for the reconstructed integer weights is 20953002936412855441/10158140876000000000, about 2.062680878. This proves lambda<=2.064.

2-adic operator: f_b(x)=2^b*Pr(N_b=x mod 2^b), periodic on Z_2. The exact recurrence is

    f_(b+1)(x)=(2/9)*sum_(d in 1..9, d=x mod 2) f_b((x-d)/10).

Here division by 10 on even x-d is division by 2 followed by the unit inverse of 5. For Q=2^K and a mod Q, set

    T_K v(a)=max_(x=a,a+Q) (2/9)*sum_(d=x mod 2) v(((x-d)/2)*5^(-1) mod Q).

If T_K v<=rho*v and v>0, induction gives f_b(x)<=(max normalization)*rho^b*v(x mod Q); in particular R_b=O(rho^b). For K=8 the independently generated vector has maximum ratio 45030817622/45030687165, about 1.000002897069, strictly below rho=1000003/1000000.

Theorem 2 numerical instances (logarithmic factor retained in exact formula):
- Previous Binary Coverage rho=225351/225000, lambda=10/3: beta=0.928796940121..., strict decimal exponent 0.92880.
- Previous Binary Coverage rho and lambda=2.064: beta=0.914788332037... (optional intermediate).
- K=8 rho and lambda=2.064: beta=0.913621494988..., strict decimal exponent 0.91363; k~1.319515 log_5 X.

The script checks strict decimal comparisons by exact rational exponentiation: for p/q>beta, B^(2(q-p)) < (10/(9rho))^(2p), so the residual log factor can be absorbed. The original external certificate vectors were not supplied; the above are independent replacements.

## 4. 2-adic distribution theory: useful supporting results

N_infty=sum_(j>=0) D_j*10^j converges in Z_2, D_j iid uniform on 1..9. Its law mu has dyadic cell densities f_b forming a nonnegative Haar martingale. R_b is nondecreasing, and sup R_b<infty iff mu is absolutely continuous with L-infinity density. Without absolute continuity, the martingale limit is the density of the absolutely continuous component only.

Fourier coefficient at odd u/2^m:

    muhat(u/2^m)=product_(j=0)^(m-1) phi(u*5^j/2^(m-j)).

For m<=3 the coefficient equals 9^(-m)*e(-u/2^m): the first eight digits sum to zero on each nontrivial character of order dividing 8, leaving digit 9; direct multiplication gives the phase. At r=-1 mod 8 all seven low modes add positively in Fourier inversion. They contribute the density value

    1+1/9+2/81+4/729=832/729=1.14128943758...

This explains the low-level peak, NOT the full limit or its existence. Let S_m=sum_(u odd mod 2^m) |muhat(u/2^m)|; summability of S_m would prove a continuous bounded density, but is open in this research.

Independent exact DP via the physical-space recurrence (counts, no float decisions) through b=22:
b | C_b | A_b | R_b approx | f_b(0) approx
--- | --- | --- | --- | ---
4 | 468 | 364 | 1.1412894376 | 0.8876695626
8 | 191918 | 149268 | 1.1413414741 | 0.8877007845
16 | 32271381608 | 25099410745 | 1.1413460457 | 0.8876940427
18 | 653495478075 | 508263067945 | 1.1413460465 | 0.8876940433
20 | 13233283433681 | 10292327123878 | 1.1413460468 | 0.8876940431
22 | 267973989537439 | 208419624257654 | 1.1413460468 | 0.8876940431

Even/odd-position split: nu=law sum_i D_i*100^i, mu=nu*(times10)_*nu. If nu has an L2 Haar density h, then ||f_mu||_infty<=sqrt(2)*||h||_2^2 by Cauchy-Schwarz; the factor sqrt(2) is the Haar scaling of multiplication by 2. This is a sufficient condition, not an equivalence. The digit identity D-1=U+3V with independent uniform U,V in {0,1,2} gives nu (up to translation)=nu_U*(times3)_*nu_U. Here nu_U has IFS maps x->u+100*x, distinct mod4 images and dimension log(3)/log(4). Dimension sum greater than 1 is not sufficient to prove L2 convolution density; both factors have the same contraction 100 and a unit dilation 3, so real Furstenberg-Shmerkin theorems cannot simply be invoked. The empirical L2 values from the external report were not independently reproduced here.

## 5. Corrections and boundaries

- Fixed-length prefix/suffix tests fail, and the set of n passing both tests has positive natural density for a fixed surviving residue class by equidistribution. This does not exclude dynamic or internal digits. Use l=max(4,k) to keep the H1 class fixed.
- A_k=Theta(Lambda^k) would give min_k A_k(X/P_k+1)+O(k) of order X^log_5 Lambda for 1<Lambda<5. This describes only that particular full-period estimate. Theorem 2 explicitly escapes it by exploiting multiplicative character cancellation. Do not claim a universal tail-method barrier.
- R_b boundedness is sufficient for E(X)=O(X^log_5(4.5)), not necessary for that estimate. Even the growth-rate limit C_b^(1/b)->4.5 only gives arbitrary epsilon loss unless additional bounds are established.
- The reported H1 asymptotic fraction 1/4 is not proved by its initial cardinality. Exact lift branching is 4 or 5, not identically 4.5.
- Fourier cancellation in the zero residue for m=2,3 follows from roots-of-unity sums, not antisymmetry under u->2^m-u of a cosine.
- The Haar example with digits 0..3 at scale 4 is valid by independent uniform base-4 digits; digits 0..7 also contain an independent uniform low two-bit component. Avoid formal telescoping through 0/0 factors. This is an example, not a proof for digits 1..9 at scale 100.
- The suggested joint 2-adic/3-adic divisibility and decimal length do not uniquely identify 12^n: multiples may have the same length, e.g. 12 and 84 are two-digit numbers with the same v2=2, v3=1, v5=0. Exact magnitude or additional structure is needed.
- Prefix-discrepancy comparisons and additive-character square-root estimates only constrain their stated proof strategies. Claims of impossibility for all combined methods are not justified. In particular k>log_5 X does not itself make X*(9/10)^k tend to zero.
- External literature claims, proposed citations and novelty assertions were not independently reviewed in this consolidation. The theorem is not claimed literature-original or ready for publication without that work.

## 6. Round 2 exploration priorities (no Lean yet)

A. Primary: sharpen the character sum itself. Exploit r0 sparsity, chi(r0) phase, bilinear cancellation, or a higher-degree Postnikov expansion with ell~s/3 and p-adic differencing. Aim to lower gamma; define exact sums and identify where triangle inequalities lose information. Under ideal rho=1 the present gamma~0.6924 already dominates the exponent; merely improving rho yields limited benefit.

B. Secondary: optimize Ruelle bounds or derive sharper norm inequalities; search for cancellation beyond absolute values and quantify the best achievable exponent under the present midpoint method. Establish lower bounds or barriers for this particular method, not universal impossibility.

C. Secondary: prove absolute Fourier summability of mu or L2 regularity of nu, or find simpler direct bounds on f_b(0). Numerical stability is not proof. Explore arithmetic-aware frequency transfer, not an unconstrained real map that includes the fixed point at zero.

D. Longer-term: add the unused valuation v3(12^n)=n to a genuinely joint constraint on full decimal strings or an arithmetic correlation estimate. Do not impose divisibility by 3^n on the suffix itself. Avoid assuming a new spectral saving until proved.

E. Conduct independent prior-art review (missing-digit sets, restricted-digit character sums, p-adic character sums, multiplicative orbits), and only after mathematical exploration stabilizes ask GPT Work/Lean to formalize. No upstream PR or lease changes in this round.
