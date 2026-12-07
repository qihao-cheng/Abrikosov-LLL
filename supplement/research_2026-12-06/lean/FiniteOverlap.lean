import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.Tactic.Ring

/-! Finite Fourier self-duality of the squared ambiguity function of one
complex vector. The row is formed from the same vector in both slots.
The character table is only assumed multiplicative in the site variable,
unitary, and column-orthogonal. No normalization of the vector is needed. -/
open scoped BigOperators ComplexConjugate
namespace Abrikosov.FiniteOverlap

variable {G : Type*} [Fintype G] [AddCommGroup G] [DecidableEq G]

noncomputable def row (c : G → ℂ) (s j : G) : ℂ := c (j+s) * conj (c j)

noncomputable def amplitude (χ : G → G → ℂ) (w : G → ℂ) (p : G) : ℂ :=
  ∑ j, w j * χ p j

noncomputable def power (χ : G → G → ℂ) (w : G → ℂ) (p : G) : ℂ :=
  amplitude χ w p * conj (amplitude χ w p)

omit [AddCommGroup G] [DecidableEq G] in
/-- Coercion to the complex field used for all Fourier sums. -/
theorem power_eq_norm_sq (χ : G → G → ℂ) (w : G → ℂ) (p : G) :
    power χ w p = ((‖amplitude χ w p‖^2 : ℝ) : ℂ) := by
  simpa only [Complex.ofReal_pow, power] using Complex.mul_conj' (amplitude χ w p)

omit [AddCommGroup G] [DecidableEq G] in
private theorem expand_power (χ : G → G → ℂ) (w : G → ℂ) (p : G) :
    power χ w p =
      ∑ l, ∑ j, (w j * conj (w l)) * (χ p j * conj (χ p l)) := by
  simp only [power, amplitude, map_sum, map_mul, Finset.sum_mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro l _
  apply Finset.sum_congr rfl
  intro j _
  ring

omit [AddCommGroup G] [DecidableEq G] in
private theorem sum_rotate (F : G → G → G → ℂ) :
    (∑ p, ∑ l, ∑ j, F p l j) = ∑ l, ∑ j, ∑ p, F p l j := by
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro l _
  rw [Finset.sum_comm]

/-- The inverse transform of the power spectrum is the autocorrelation. -/
theorem inverse_power (χ : G → G → ℂ) (w : G → ℂ) (t : G)
    (addχ : ∀ p j k, χ p (j+k) = χ p j * χ p k)
    (orth : ∀ j l, (∑ p, χ p j * conj (χ p l)) =
        if j = l then (Fintype.card G : ℂ) else 0) :
    (∑ p, power χ w p * conj (χ p t)) =
      (Fintype.card G : ℂ) * ∑ l, w (l+t) * conj (w l) := by
  simp_rw [expand_power, Finset.sum_mul]
  rw [sum_rotate]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro l _
  have split (j : G) : (∑ p, w j * conj (w l) * (χ p j * conj (χ p l)) * conj (χ p t)) =
      w j * conj (w l) * (if j = l+t then (Fintype.card G : ℂ) else 0) := by
    rw [← orth, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro p _
    rw [addχ, map_mul]
    ring
  simp_rw [split]
  simp [mul_comm]

omit [DecidableEq G] in
/-- The forward transform of the autocorrelation is the power spectrum. -/
theorem forward_correlation (χ : G → G → ℂ) (w : G → ℂ) (p : G)
    (addχ : ∀ k j l, χ k (j+l) = χ k j * χ k l)
    (unitχ : ∀ k j, χ k j * conj (χ k j) = 1) :
    (∑ s, (∑ l, w (l+s) * conj (w l)) * χ p s) = power χ w p := by
  rw [expand_power]
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro l _
  refine Fintype.sum_equiv (Equiv.addLeft l) _ _ ?_
  intro s
  change w (l+s) * conj (w l) * χ p s =
    w (l+s) * conj (w l) * (χ p (l+s) * conj (χ p l))
  rw [addχ]
  have h : χ p l * χ p s * conj (χ p l) = χ p s := by
    calc
      _ = χ p s * (χ p l * conj (χ p l)) := by ring
      _ = _ := by rw [unitχ, mul_one]
  rw [h]

/-- The full symplectic finite Fourier transform of the squared pure-state
ambiguity function equals the same function, times the size of the group. -/
theorem ambiguity_self_dual (χ : G → G → ℂ) (c : G → ℂ) (u t : G)
    (addχ : ∀ p j k, χ p (j+k) = χ p j * χ p k)
    (unitχ : ∀ p j, χ p j * conj (χ p j) = 1)
    (orth : ∀ j l, (∑ p, χ p j * conj (χ p l)) =
        if j = l then (Fintype.card G : ℂ) else 0) :
    (∑ s, (∑ p, power χ (row c s) p * conj (χ p t)) * χ u s) =
      (Fintype.card G : ℂ) * power χ (row c t) u := by
  have cross (s l : G) :
      row c s (l+t) * conj (row c s l) =
      row c t (l+s) * conj (row c t l) := by
    simp only [row, map_mul, Complex.conj_conj, add_right_comm l t s]
    ring
  simp_rw [inverse_power χ _ t addχ orth, cross, mul_assoc]
  rw [← Finset.mul_sum, forward_correlation χ _ u addχ unitχ]

/-! The cyclic instance uses the sign of the normalized DFT in the paper.
In particular this final instance has no character orthogonality premise. -/
section Cyclic
variable {N : ℕ} [NeZero N]

noncomputable def cyclicChar (p j : ZMod N) : ℂ := ZMod.stdAddChar (-(j*p))

private theorem cyclic_add (p j k : ZMod N) :
    cyclicChar p (j+k) = cyclicChar p j * cyclicChar p k := by
  simp only [cyclicChar, add_mul, neg_add, AddChar.map_add_eq_mul]

private theorem cyclic_unit (p j : ZMod N) :
    cyclicChar p j * conj (cyclicChar p j) = 1 := by
  simp [cyclicChar, Complex.mul_conj', ZMod.stdAddChar_apply]

private theorem conj_std (x : ZMod N) :
    conj (ZMod.stdAddChar x) = ZMod.stdAddChar (-x) := by
  simp only [ZMod.stdAddChar_apply, AddChar.map_neg_eq_inv]
  exact (Circle.coe_inv_eq_conj (ZMod.toCircle x)).symm

theorem cyclic_orthogonal (j l : ZMod N) :
    (∑ p, cyclicChar p j * conj (cyclicChar p l)) =
      if j=l then (Fintype.card (ZMod N) : ℂ) else 0 := by
  have eqχ (p : ZMod N) :
      cyclicChar p j * conj (cyclicChar p l) = ZMod.stdAddChar ((l-j)*p) := by
    simp only [cyclicChar, conj_std, neg_neg, ← AddChar.map_add_eq_mul]
    congr 1
    ring
  simp_rw [eqχ]
  split_ifs with h
  · subst l
    simp [AddChar.map_zero_eq_one]
  · exact AddChar.sum_eq_zero_of_ne_one (ZMod.isPrimitive_stdAddChar N (sub_ne_zero.mpr (Ne.symm h)))

/-- Squared (complexified) modulus of the overlap written with the
unshifted site as in the paper: c_j conj(c_{j-s}) exp(-2πi jp/N). -/
noncomputable def cyclicWeight (c : ZMod N → ℂ) (p s : ZMod N) : ℂ :=
  let a := ∑ j, c j * conj (c (j-s)) * cyclicChar p j
  a * conj a

theorem cyclicWeight_eq (c : ZMod N → ℂ) (p s : ZMod N) :
    cyclicWeight c p s = power cyclicChar (row c s) p := by
  have ha : (∑ j, c j * conj (c (j-s)) * cyclicChar p j) =
      amplitude cyclicChar (row c s) p * cyclicChar p s := by
    unfold amplitude
    rw [Finset.sum_mul]
    symm
    refine Fintype.sum_equiv (Equiv.addRight s) _ _ ?_
    intro l
    change row c s l * cyclicChar p l * cyclicChar p s =
      c (l+s) * conj (c (l+s-s)) * cyclicChar p (l+s)
    simp only [row, add_sub_cancel_right, cyclic_add]
    ring
  simp only [cyclicWeight, ha, map_mul, power]
  calc
    _ = (amplitude cyclicChar (row c s) p * conj (amplitude cyclicChar (row c s) p)) *
         (cyclicChar p s * conj (cyclicChar p s)) := by ring
    _ = _ := by rw [cyclic_unit, mul_one]

/-- Concrete cyclic symplectic Fourier identity, for all positive N. -/
theorem cyclic_self_dual (c : ZMod N → ℂ) (u t : ZMod N) :
    (∑ s, (∑ p, cyclicWeight c p s * conj (cyclicChar p t)) * cyclicChar u s) =
      (N : ℂ) * cyclicWeight c u t := by
  simpa only [cyclicWeight_eq, ZMod.card] using
    ambiguity_self_dual (cyclicChar (N := N)) c u t cyclic_add cyclic_unit cyclic_orthogonal

private theorem cyclic_neg_left (p j : ZMod N) :
    cyclicChar (-p) j = conj (cyclicChar p j) := by
  simp only [cyclicChar, conj_std, mul_neg]

private theorem cyclic_neg_right (p j : ZMod N) :
    cyclicChar p (-j) = conj (cyclicChar p j) := by
  simp only [cyclicChar, conj_std, neg_mul]

theorem cyclicWeight_neg_neg (c : ZMod N → ℂ) (p s : ZMod N) :
    cyclicWeight c (-p) (-s) = cyclicWeight c p s := by
  have ha : (∑ j, c j * conj (c (j-(-s))) * cyclicChar (-p) j) =
      conj (amplitude cyclicChar (row c s) p) := by
    simp only [amplitude, row, map_sum, map_mul, Complex.conj_conj, cyclic_neg_left,
      sub_neg_eq_add]
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [cyclicWeight_eq c p s]
  simp only [cyclicWeight, ha, Complex.conj_conj, power]
  ring

/-- With the ordinary two-coordinate Fourier kernel e^{-2πi(px+sy)/N},
the normalized transform at (x,y) is the intensity at J(x,y)=(-y,x).
The undivided equality also covers the one-dimensional torus space N=1. -/
theorem cyclic_fourier_quarter_turn (c : ZMod N → ℂ) (x y : ZMod N) :
    (∑ s, (∑ p, cyclicWeight c p s * cyclicChar p x) * cyclicChar y s) =
      (N : ℂ) * cyclicWeight c (-y) x := by
  calc
    _ = (N : ℂ) * cyclicWeight c y (-x) := by
      simpa only [cyclic_neg_right, Complex.conj_conj] using cyclic_self_dual c y (-x)
    _ = _ := by rw [← cyclicWeight_neg_neg c y (-x), neg_neg]

theorem cyclic_origin (c : ZMod N → ℂ) (hc : (∑ j, c j * conj (c j)) = 1) :
    cyclicWeight c 0 0 = 1 := by
  simp [cyclicWeight, cyclicChar, AddChar.map_zero_eq_one, hc]

theorem cyclic_total_mass (c : ZMod N → ℂ) (hc : (∑ j, c j * conj (c j)) = 1) :
    (∑ s, ∑ p, cyclicWeight c p s) = (N : ℂ) := by
  simpa [cyclicChar, AddChar.map_zero_eq_one, cyclic_origin c hc] using
    cyclic_self_dual c 0 0

end Cyclic
end Abrikosov.FiniteOverlap
#print axioms Abrikosov.FiniteOverlap.inverse_power
#print axioms Abrikosov.FiniteOverlap.forward_correlation
#print axioms Abrikosov.FiniteOverlap.ambiguity_self_dual
#print axioms Abrikosov.FiniteOverlap.cyclic_self_dual
#print axioms Abrikosov.FiniteOverlap.cyclic_fourier_quarter_turn
#print axioms Abrikosov.FiniteOverlap.cyclic_total_mass
