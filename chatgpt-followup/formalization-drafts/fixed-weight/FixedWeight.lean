import Mathlib
import OMAReductions.R_oeis_a252482_R2

/-! UNCOMPILED research proof candidate. R2 must merge before a child proof PR.
Round 2: bounded base-5 weight implies a computable upper bound. -/
namespace A252482Sparse

private theorem digit_mem (i : ℕ) : ∀ x : ℕ,
    10 ^ (i + 1) ≤ x → x / 10 ^ i % 10 = 0 → 0 ∈ Nat.digits 10 x := by
  induction i with
  | zero =>
    intro x hx h
    have hx0 : 0 < x := by simp at hx; omega
    rw [Nat.digits_def' (by norm_num) hx0]
    simp only [pow_zero, Nat.div_one] at h
    rw [h]
    exact List.mem_cons_self
  | succ i ih =>
    intro x hx h
    have hx0 : 0 < x := lt_of_lt_of_le (by positivity) hx
    rw [Nat.digits_def' (by norm_num) hx0]
    apply List.mem_cons_of_mem
    apply ih (x / 10)
    · rw [Nat.le_div_iff_mul_le (by norm_num)]
      calc
        10 ^ (i + 1) * 10 = 10 ^ (i + 1 + 1) := by ring
        _ ≤ x := hx
    · rw [Nat.div_div_eq_div_mul, ← pow_succ']
      exact h

private theorem periodWitness (j : ℕ) :
    ∃ q : ℕ, 12 ^ (4 * 5 ^ j) = 1 + 5 ^ (j + 1) * q := by
  induction j with
  | zero => exact ⟨4147, by norm_num⟩
  | succ j ih =>
    obtain ⟨q, hq⟩ := ih
    refine ⟨q + 10 * 5 ^ j * q^2 + 50 * (5 ^ j)^2 * q^3 +
      125 * (5 ^ j)^3 * q^4 + 125 * (5 ^ j)^4 * q^5, ?_⟩
    rw [show 4 * 5 ^ (j + 1) = (4 * 5 ^ j) * 5 by rw [pow_succ]; ring,
      pow_mul, hq]
    rw [show 5 ^ (j + 1 + 1) = 25 * 5 ^ j by rw [pow_succ, pow_succ]; ring,
      show 5 ^ (j + 1) = 5 * 5 ^ j by rw [pow_succ]; ring]
    ring

private theorem period (j u : ℕ) :
    Nat.ModEq (5 ^ (j + 1)) (12 ^ (4 * 5 ^ j * u)) 1 := by
  obtain ⟨q, hq⟩ := periodWitness j
  have h : Nat.ModEq (5 ^ (j + 1)) (12 ^ (4 * 5 ^ j)) 1 := by
    rw [hq]
    simp [Nat.ModEq, Nat.add_mod, Nat.mul_mod]
  rw [pow_mul]
  simpa only [one_pow] using h.pow u

private theorem sizeSmall (s : ℕ) : 10 * 12 ^ (s + 2) < 100 ^ (s + 2) := by
  induction s with
  | zero => norm_num
  | succ s ih =>
    change 10 * 12 ^ (s + 1 + 2) < 100 ^ (s + 1 + 2)
    rw [show s + 1 + 2 = (s + 2) + 1 by omega]
    simp only [pow_succ] at ih ⊢
    nlinarith

private theorem stableWitness (r : ℕ) :
    ∃ k R : ℕ, 0 < k ∧ k ≤ 2*r+13 ∧ R < 10 ^ (k-1) ∧
      2^k ∣ R ∧ Nat.ModEq (5^k) R (12^r) := by
  rcases r with _ | (_ | s)
  · exact ⟨5, 9376, by decide, by decide, by decide, by decide, by decide⟩
  · exact ⟨13, 981445312512, by decide, by decide, by decide, by decide, by decide⟩
  · change ∃ k R : ℕ, 0 < k ∧ k ≤ 2*(s+2)+13 ∧ R < 10 ^ (k-1) ∧
      2^k ∣ R ∧ Nat.ModEq (5^k) R (12^(s+2))
    let r := s + 2
    have hr : 2 ≤ r := by dsimp [r]; omega
    refine ⟨2*r, 12^r, by omega, by omega, ?_, ?_, Nat.ModEq.refl _⟩
    · have hs : 10 * 12^r < 100^r := sizeSmall s
      have he : 100^r = 10^(2*r-1) * 10 := by
        rw [← pow_succ, show 2*r-1+1=2*r by omega, pow_mul]
        norm_num
      rw [he] at hs
      omega
    · rw [pow_mul]
      exact pow_dvd_pow_of_dvd (by decide : 2^2 ∣ 12) r

private theorem five_ge (j : ℕ) : j+1 ≤ 4*5^j := by
  induction j with
  | zero => norm_num
  | succ j ih =>
    rw [pow_succ]
    omega

private theorem residue_zero (n k R : ℕ)
    (hk : 0 < k) (hn : k ≤ n) (hR : R < 10^(k-1))
    (hd : 2^k ∣ R) (h5 : Nat.ModEq (5^k) (12^n) R) :
    0 ∈ Nat.digits 10 (12^n) := by
  have hn2 : 2^k ∣ 12^n :=
    (Nat.pow_dvd_pow 2 hn).trans (pow_dvd_pow_of_dvd (by decide : 2 ∣ 12) n)
  have h2 : Nat.ModEq (2^k) (12^n) R :=
    (Nat.modEq_zero_iff_dvd.mpr hn2).trans (Nat.modEq_zero_iff_dvd.mpr hd).symm
  have hc : Nat.Coprime (2^k) (5^k) := by
    first | exact (by decide : Nat.Coprime 2 5).pow _ _ | exact?
  have hm := (Nat.modEq_and_modEq_iff_modEq_mul hc).mp ⟨h2,h5⟩
  rw [← mul_pow] at hm
  change Nat.ModEq (10^k) (12^n) R at hm
  have hpow : 10^(k-1+1) = 10^k := by congr 1; omega
  have hR' : R < 10^k := hR.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  have he : 12^n % 10^k = R := Nat.mod_eq_of_modEq hm hR'
  apply digit_mem (k-1)
  · rw [hpow]
    exact (Nat.pow_le_pow_right (by decide) hn).trans
      (pow_le_pow_left' (by decide : (10:ℕ) ≤ 12) n)
  · have hh : 10^(k-1)*10 = 10^k := by rw [← pow_succ, hpow]
    rw [← Nat.mod_mul_right_div_self, hh, he, Nat.div_eq_of_lt hR]

private theorem gapZero (r j u : ℕ) (hu : 0 < u) (hj : 2*r+12 ≤ j) :
    0 ∈ Nat.digits 10 (12^(r+4*5^j*u)) := by
  obtain ⟨k,R,hk,hkr,hR,hd,h5⟩ := stableWitness r
  have hkj : k ≤ j+1 := by omega
  have hp := (period j u).of_dvd (Nat.pow_dvd_pow 5 hkj)
  have hmul : Nat.ModEq (5^k) (12^r * 12^(4*5^j*u)) (12^r * 1) :=
    (Nat.ModEq.refl (12^r)).mul hp
  rw [← pow_add, mul_one] at hmul
  have hn : k ≤ r+4*5^j*u := by
    have h := five_ge j
    have h' : 4*5^j ≤ 4*5^j*u := by
      calc
        4*5^j = (4*5^j)*1 := by simp
        _ ≤ (4*5^j)*u := Nat.mul_le_mul_left _ (by omega)
    omega
  exact residue_zero _ _ _ hk hn hR hd (hmul.trans h5.symm)

private def bound : ℕ → ℕ
  | 0 => 3
  | t+1 => bound t + 16*5^(2*bound t+12)

private theorem boundMono (s t : ℕ) (h : s ≤ t) : bound s ≤ bound t := by
  induction t with
  | zero =>
    have : s = 0 := by omega
    simp [this]
  | succ t ih =>
    by_cases he : s = t+1
    · simp [he]
    · have hh : s ≤ t := by omega
      exact (ih hh).trans (by simp [bound])

private theorem prefixBound (l : List ℕ) (n r j s : ℕ)
    (hd : ∀ d ∈ l, d < 5)
    (hn : 0 ∉ Nat.digits 10 (12^n))
    (he : n = r+4*5^j*Nat.ofDigits (5:ℕ) l)
    (hr : r ≤ bound s) :
    n ≤ bound (s+(l.filter (fun d => d != 0)).length) := by
  induction l generalizing r j s with
  | nil =>
    have hnr : n = r := by simpa [Nat.ofDigits] using he
    simpa [hnr] using hr
  | cons d l ih =>
    have hdl : ∀ x ∈ l, x < 5 := fun x hx => hd x (List.mem_cons_of_mem _ hx)
    have hd5 : d < 5 := hd d List.mem_cons_self
    have he' : n = (r+4*5^j*d)+4*5^(j+1)*Nat.ofDigits (5:ℕ) l := by
      rw [he, Nat.ofDigits_cons, pow_succ]
      ring
    by_cases hz : d = 0
    · subst d
      simp only [mul_zero, add_zero] at he'
      simpa using ih r (j+1) s hdl he' hr
    · have hu : 0 < Nat.ofDigits (5:ℕ) (d::l) := by
        rw [Nat.ofDigits_cons]
        omega
      have hj : j < 2*r+12 := by
        by_contra h
        have hh := gapZero r j (Nat.ofDigits (5:ℕ) (d::l)) hu (by omega)
        rw [← he] at hh
        exact hn hh
      have hpow : 5^j ≤ 5^(2*bound s+12) :=
        Nat.pow_le_pow_right (by decide) (by omega)
      have hmul : 4*5^j*d ≤ 16*5^(2*bound s+12) := by
        calc
          4*5^j*d ≤ 4*5^(2*bound s+12)*4 :=
            Nat.mul_le_mul (Nat.mul_le_mul_left 4 hpow) (by omega)
          _ = _ := by ring
      have hr' : r+4*5^j*d ≤ bound (s+1) := by
        rw [bound]
        omega
      have hres := ih (r+4*5^j*d) (j+1) (s+1) hdl he' hr'
      simpa [hz, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using hres

theorem fixedWeight (t : ℕ) :
    {n : ℕ | 0 ∉ Nat.digits 10 (12^n) ∧
      ((Nat.digits 5 (n/4)).filter (fun d => d != 0)).length ≤ t}.Finite := by
  apply (Set.finite_Iic (bound t)).subset
  intro n hn
  change n ≤ bound t
  have hn' : 0 ∉ Nat.digits 10 (12^n) ∧
      ((Nat.digits 5 (n/4)).filter (fun d => d != 0)).length ≤ t := hn
  obtain ⟨hzero, hw⟩ := hn'
  have he : n = n%4+4*5^0*Nat.ofDigits (5:ℕ) (Nat.digits 5 (n/4)) := by
    rw [Nat.ofDigits_digits]
    simp
    omega
  have hb := prefixBound (Nat.digits 5 (n/4)) n (n%4) 0 0
    (fun d hd => Nat.digits_lt_base (by decide) hd) hzero he (by simp [bound]; omega)
  exact hb.trans (boundMono _ _ (by simpa using hw))

end A252482Sparse

theorem OMA.solution : OMA.R_oeis_a252482_R2.H1 := by
  exact A252482Sparse.fixedWeight
