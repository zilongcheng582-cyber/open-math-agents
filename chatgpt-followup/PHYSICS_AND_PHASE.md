# Physics-inspired research: exact operators and no-go boundaries

Use physics as mathematical technique, not an analogy-based proof. Read CROSS_THEORY_SYNTHESIS.md first.

## 1. Full terminal partition function and target amplitude
D_L = all length-L words with nonzero decimal digits. Z_L(a,b)=#{N in D_L:2^a 3^b divides N}. Uniform reference 9^L/(2^a3^b), reference entropy log9-(a/L)log2-(b/L)log3. On the 12^n ray L~n log_10 12, this tends to -log(10/9). NOT a rigorous actual phase boundary; Z can equal 1 or more despite negative reference exponent. Since N<10^L, the modulus 12^n admits up to nine positive multiples. Counting all such multiples gives a sufficient exclusion, not equivalence to absence of 12^n; isolate j=1 or control eligible multiples. Hamiltonian |N-12^n| and zero-temperature partition function are exact reformulations only.

For any nonempty A, uniform measure mu mod Q, sum_a |mu_hat(a)| >=sum_a|mu_hat(a)|^2=Q sum_r mu(r)^2>=Q/|A|. Hence (|A|/Q)sum |mu_hat|>=1. Taking absolute values of every Fourier term cannot certify an empty target residue via count<1, even if each magnitude is exactly known. This is stronger than a particular Parseval exponent barrier; not a no-go for phase-sensitive or target-specific estimates.

Use weighted digits D=1+U+V+2W+4Z, psi(t)=E exp(2pi i D t)=exp(2pi i*5t) cos^2(pi t) cos(2pi t) cos(4pi t). Exact complex sibling identity:
 psi(t)+psi(t+1/2)=exp(2pi i*5t) cos(2pi t) cos(4pi t).
The two siblings share phase/sign, so sibling merging alone cannot create destructive interference. Any useful cancellation must occur between different branches or against target character. 
Let X_L=sum D_i10^i, conditional Y=X_L/2^L given 2^L|X_L. Dyadic marginal uniform. Exact conditional Fourier
 Psi_L(a)=sum_(t=0)^(2^L-1) product_(i=0)^(L-1) psi(10^i(a+tq)/(2^L q)).
 Then P(Y=y mod q | 2^L|X_L)=q^-1 sum_a exp(-2pi i a y/q) Psi_L(a). This is an exact complex transfer / path sum, not a new exclusion bound. If q>5^L, 0<=Y<5^L and y*=12^n/2^L, every admissible atom has conditional probability >=8^-L since each digit has probability >=1/16. Therefore a rigorous target-specific upper bound below 8^-L proves absence. This target is hard, with no proven gain from reformulation. Uniform D_L or A_L may give a more useful atom threshold; compare rather than presume the weighted law optimal.
For exact implementation, use integer coefficient polynomial P_L(z)=prod_i (sum_d w_d z^(d10^i)) in Z[z]/(z^Q-1), weights w=[1,2,2,2,2,2,2,2,1]. Q as above can be exponentially large; exact calculation is not a scalable proof by itself. Phase-sensitive Fourier tree and signed block transfer are the same coefficient problem.

## 2. Tensor rank and approximate compression obstruction (CRT x quantum information)
Split L=k+h, R low word in A_k, high W in D_h. Require R+10^k W divisible by 2^L. Write u=R/2^k; compatibility iff u+5^k W=0 mod 2^h. If h>=ceil(k log_2 5), 0<u<5^k<=2^h, each row R has a distinct required high residue; nonzero row supports disjoint. D_h mod2^h is surjective (binary digit choices suffice). Hence exact rank=|A_k|>=4^k over R or C. Taking k=floor(L/log_2 10), natural digit-order tensor train/MPS bond rank >=2^(0.60205999 L-O(1)). This concerns the whole allowed-state tensor, not the singleton target, another ordering, or every possible tensor network.
For the normalized amplitude state sqrt(P(R,W |2^L|X)), same disjoint support gives squared Schmidt coefficients exactly marginal probabilities P(R|condition), each <=4^-k (B3). Therefore entropy >=k log4. Stronger approximate statement: by Schmidt truncation/Eckart-Young, for any normalized state of Schmidt rank r, squared fidelity to this state <=sum of largest r Schmidt weights<=r4^-k. To achieve squared fidelity >=1-eps requires r>=(1-eps)4^k. This proves exponential obstruction even for fixed norm/fidelity error under this cut. It does not preclude target-aware, nonstandard, or approximate local-observable algorithms.

## 3. Block renormalization and transfer 
The exact buffered-pattern theorem and mixed completion theorem in CROSS_THEORY_SYNTHESIS.md are two rigorous instances of block conditioning. They preserve a dyadic boundary residue and control an independent gap; the latter cannot impose full terminal dyadic depth. To advance, find a renormalization with explicit error or invariant retaining the actual full exponent, 2^(2n) and 3^n and not merely a relaxed law. 
Two-dimensional vertex model for multiplication by 12: 12 d_(t,i)+c_(t,i)=d_(t+1,i)+10 c_(t,i+1), digits 0..9, carry 0..11; t=0 row is integer 1, low carry zero and sufficiently many high padded digits. No-zero restriction ONLY on true final-row digits, not intermediate rows or padded zeros. Exact local rule is tautological until a uniform boundary incompatibility is proved. Rank barrier above warns that generic low-rank contraction is unlikely to be proof-quality.

## 4. FUP and rigorous literature entry points
Fractal uncertainty principle and Dolgopyat cancellations: https://arxiv.org/abs/1903.02599 and https://arxiv.org/abs/1702.03619. These are mathematical leads, not an applicable theorem until supports and scales match. Need explicit position-frequency pair, normalized operator, scale-dependent porosity and target amplitude implication. Generic operator norm decay or pressure/escape rate does not guarantee one orbit misses a fractal. 
Main bottleneck: exploit n-specific full terminal arithmetic, not merely increase general mixing or factor complexity. Keep S-adic route as complementary, with actual bridge needed to log-scale collision bound. 
