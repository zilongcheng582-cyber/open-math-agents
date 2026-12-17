# Bounded primary-source transfer audit: window comparison and marker
2026-12-17. Sources inspected through GitHub. This is a scoped mathematical check, not a full reading/audit of the long papers. Rabbit identity remains unconfirmed (no verified link identifying it in the supplied materials).

## Asset 1: Family 385 windows
OpenAI, The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions, main.tex blob 0c61c5d1d951daec7e452352a0f42b4109a1d6a0:
https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L3660-L3765
Theorem F:PF: fix a number field K and allowed sectors; constant-top test, mode M requires integral window argument x and J=I, uniform assignment mean, nonempty finite alphabet, and all nonintegral places included in the finite set in the general formula. The population of positive-scale systems and its mean are furnished by the theorem, not arbitrary independent choices. For mode M the top is unchanged, so
sum_(v in V) n_v [C(T)-E_v W_v(T)] <= sum_(v arch) n_v F_v,
F_v = kappa*omega(I)*(1/l-1/u)*(log sqrt(1+E|x|_v^2)+psi(u/l)).
This is an UPPER bound for the expected finite-place loss, not a lower bound from the presence of a witness. With q^2 symbols, one value q and the rest 0, E|x|^2=1; at [kappa*a0,kappa*b0] the correction is independent of q. Original proof uses a penalty to control every large input before averaging; see https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L4922-L5008 .

The real bridge in that paper is separate: independent leaf alphabets, a fixed integral bilinear gate and controlled quotient precision. Proposition J:Jet(ii)-(iv) yields output jet J_2(J,T_m/4) from input markers on the enlarged half-frequency band (M:markers, lines 9063–9105). Then T:growth/T:cal/T:compare recover capacity by independent digit-block enlargement and temperature gradients; lines 9473–9525 and 10677–10755. In A252482 neither the needed packet construction nor a comparable witness-dependent local-deficit lower bound is proved. Do not transfer the numerical net gain without these hypotheses.

Companion Simultaneous adelic comparison, blob 440a38e44279db31aef0cc1d03dd94debf1e7a81:
https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9790-L9900
Theorem L6: independent fresh ring variables in one sector, tapped at zero in a rescaled limit system; fixed finite exponent set, scalar coefficients; beta=min_(nu!=0) k(c_nu). For every floor-zero window F, increment int(F-beta/r)_+ d omega dr/r. Constant term is free, and beta=0 attains capacity. Formal substitution P(X)=sum 10^j X_j-12^n leaves beta=0 (coefficient of X_0 is 1) for every fixed L, so shifting the target to zero is not a gain. This theorem is about fresh ring variables, not automatically about the constrained finite digit alphabet or a family of increasing L. The fixed-support hypothesis cannot be silently made uniform in n.

### New elementary scoped marker calculation [E]
Suppose a hypothetical witness exists. Uniform independent digits in {1,...,9}^L have N=9^L assignments, exactly one of which gives 12^n by decimal uniqueness. Take an integer-valued marker x=B on that one assignment, 0 otherwise. Mode M sees E|x|^2=B^2/9^L. If the proposed construction additionally requires the *nonzero marker amplitude itself* to have v2>=2n and v3>=n, then |B|>=12^n and
log sqrt(1+E|x|^2) >= n log12 - (L/2)log9
>= (1-(log_10 9)/2)*n log12 - (log9)/2,
with slope about 1.29930487118 >0 since L<=n log_10 12+1. Thus on this natural unreplicated alphabet the original one-large-input constant-RMS trick cannot simultaneously give a marker carrying both full terminal valuations and bounded RMS. At band [kappa*a0,kappa*b0] its correction has this linear contribution multiplied by omega(I)(1/a0-1/b0). This is an exact algebraic inequality under the explicitly stated amplitude assumption. It is not a lower bound on C(T)-E W(T), and not a proof against every marker design. Dummy labels, other amplitudes, or a more sophisticated marker are allowed in the source; they need a NEW connection between the original witness and actual finite-place loss. A Cartesian subalphabet consisting exclusively of witnesses is at most a singleton and no longer provides fresh digit-block entropy. Thus selecting a branch by fiat is not the missing bridge.

What remains: for a concrete valid test, derive a lower bound for sum finite deficits depending on a genuine single digit witness, exceeding the full archimedean correction including window recalibrations. Neither a fixed-n verification nor a mean estimate over all words does this. Do not claim a contradiction from F:PF alone.

Family 385 formalization scope directly inspected:
https://github.com/openai/math/blob/main/lean/docs/385.md
It says the Lean Beal proof differs from paper proof and does not cover the main results of the other three papers, including windows and absolute spectral height. Use their statements conditionally, not as kernel-checked results. Absolute Spectral Height paper and prior scoped obstruction preserved in archive/rounds-17-18/LATEST.md; no full re-audit of its proofs here.

## Asset 2: actual effective Ridout proof path
https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/03-effective-mordell-skolem-ridout/src/Statements/EffectiveRidoutProved.lean
Read wrapper: definitions_agree and statement_eq_proof_type are rfl; theoremProved invokes Arithmetic.Roth.effectiveRidout.
https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/03-effective-mordell-skolem-ridout/src/P/AbcPolynomialMethod/EffectiveRidoutTheorem/RidoutExplicit.lean
Read implementation: imports ComputableCondition and Poly, gives explicit constant and ridoutExplicitBound; effectiveRidout := ridoutWith_3 (fun d t _ => ridoutExplicitBound d t) (factorialRidoutWith DepZMODTheory.cardCondition_18).2.2.2.1. This is actual dependency, not just a challenge statement. Repository describes independent checker builds (Lean v4.34.1); not reproduced here. It can support a fixed algebraic irrational target approximation bound with the theorem's degree/height/S hypotheses. Does NOT show that the mantissa or an arbitrary middle block of a zeroless power is close enough to any fixed algebraic irrational target. Do not promote the earlier Ridout prefix reduction as new progress or assert all dependencies were audited.

## Stop
No new growing net finite-place gain was obtained. Retain these two assets as exact interfaces; pause repeating the same marker, direct matrix or fixed-suffix experiments. No claim that all variants of external mathematics are exhausted.
