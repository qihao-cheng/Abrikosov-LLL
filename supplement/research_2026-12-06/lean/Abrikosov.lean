import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-! Comparison of real Bochner integrals in the normalization of the LLL
manuscript. Fourier pairing and calibration are hypotheses with the actual
integrals as their types. All remaining arguments in the stated lemmas are
proved here. A positive tempered measure on the plane is an application after
establishing the stated integrability conditions. -/

open MeasureTheory Filter
namespace Abrikosov

section Comparison
variable {X : Type*} [MeasurableSpace X]

/-- A unit atom at the distinguished point contributes the ordinary value. -/
theorem split_unit_atom [MeasurableSingletonClass X] (o : X) (μ : Measure X)
    (g : X → ℝ) (hg : Integrable g μ) :
    (∫ x, g x ∂(Measure.dirac o + μ)) = g o + ∫ x, g x ∂μ := by
  rw [integral_add_measure (integrable_dirac (by simp)) hg, integral_dirac]

/-- Subtract the calibrated reference after Fourier pairing. μ and ν represent
the two off-origin measures. No symmetry or finiteness of their mass is needed. -/
theorem two_slacks [MeasurableSingletonClass X] (o : X) (μ ν : Measure X)
    (g f F : X → ℝ) (θ : ℝ)
    (hg : Integrable g μ) (hf : Integrable f μ) (hF : Integrable F ν)
    (paired : (∫ x, f x ∂(Measure.dirac o + μ)) = ∫ x, F x ∂(Measure.dirac o + ν))
    (calibrated : θ = g o - f o + F o) :
    (∫ x, g x ∂(Measure.dirac o + μ)) - θ =
      (∫ x, g x - f x ∂μ) + ∫ x, F x ∂ν := by
  rw [split_unit_atom o μ f hf, split_unit_atom o ν F hF] at paired
  rw [split_unit_atom o μ g hg, integral_sub hg hf, calibrated]
  linarith

/-- Sharp comparison and equality in the certificate: both slacks vanish
almost everywhere for their respective measures. -/
theorem sharp_and_contact (μ ν : Measure X) (p q : X → ℝ) (δ : ℝ)
    (hp : Integrable p μ) (hq : Integrable q ν)
    (hp0 : ∀ᵐ x ∂μ, 0 ≤ p x) (hq0 : ∀ᵐ x ∂ν, 0 ≤ q x)
    (hδ : δ = (∫ x, p x ∂μ) + ∫ x, q x ∂ν) :
    0 ≤ δ ∧ (δ = 0 ↔ (p =ᵐ[μ] 0 ∧ q =ᵐ[ν] 0)) := by
  have h₁ := integral_nonneg_of_ae hp0
  have h₂ := integral_nonneg_of_ae hq0
  constructor
  · linarith
  · rw [← integral_eq_zero_iff_of_nonneg_ae hp0 hp, ← integral_eq_zero_iff_of_nonneg_ae hq0 hq]
    constructor
    · intro h
      constructor <;> linarith
    · rintro ⟨h, k⟩
      linarith

/-- On a pure state the radial Fourier-side weight can be integrated against
the same off-origin measure. If both slacks dominate a common weight w,
this gives twice its integral, including the factor two. -/
theorem doubled_margin (μ : Measure X) (p q w : X → ℝ) (a δ : ℝ)
    (hp : Integrable p μ) (hq : Integrable q μ) (hw : Integrable w μ)
    (h₁ : ∀ᵐ x ∂μ, a * w x ≤ p x) (h₂ : ∀ᵐ x ∂μ, a * w x ≤ q x)
    (hδ : δ = (∫ x, p x ∂μ) + ∫ x, q x ∂μ) :
    2 * a * (∫ x, w x ∂μ) ≤ δ := by
  have A := integral_mono_ae (hw.const_mul a) hp h₁
  have B := integral_mono_ae (hw.const_mul a) hq h₂
  rw [integral_const_mul] at A B
  linarith

/-- Signed radial tests: bounds on the two interpolating remainders control
their integrated sum, with the identical comparison constant. -/
theorem signed_test (μ ν : Measure X) (p q r s : X → ℝ) (C : ℝ)
    (hp : Integrable p μ) (hq : Integrable q ν)
    (hr : Integrable r μ) (hs : Integrable s ν)
    (h₁ : ∀ᵐ x ∂μ, |r x| ≤ C * p x) (h₂ : ∀ᵐ x ∂ν, |s x| ≤ C * q x) :
    |(∫ x, r x ∂μ) + ∫ x, s x ∂ν| ≤ C * ((∫ x, p x ∂μ) + ∫ x, q x ∂ν) := by
  have A := integral_mono_ae hr.abs (hp.const_mul C) h₁
  have B := integral_mono_ae hs.abs (hq.const_mul C) h₂
  rw [integral_const_mul] at A B
  have hR : |∫ x, r x ∂μ| ≤ ∫ x, |r x| ∂μ := by
    simpa only [Real.norm_eq_abs] using norm_integral_le_integral_norm (μ := μ) r
  have hS : |∫ x, s x ∂ν| ≤ ∫ x, |s x| ∂ν := by
    simpa only [Real.norm_eq_abs] using norm_integral_le_integral_norm (μ := ν) s
  calc
    _ ≤ |∫ x, r x ∂μ| + |∫ x, s x ∂ν| := abs_add_le _ _
    _ ≤ _ := by linarith

end Comparison

/-- Positive mixtures on any parameter space preserve an exact reference
zero, provided the component energies do. The coefficient is the integral
of the pointwise weight and need not have a positive essential infimum. -/
theorem positive_mixture {I : Type*} [MeasurableSpace I]
    (ν : Measure I) (w E : I → ℝ) (D : ℝ) (hD : 0 ≤ D) (hw : Integrable w ν)
    (hE : Integrable E ν) (hw₀ : ∀ᵐ i ∂ν, 0 ≤ w i)
    (mass : 0 < ν (Function.support w))
    (control : ∀ᵐ i ∂ν, D*w i ≤ E i) (zero : D=0 → E =ᵐ[ν] 0) :
    (0 < ∫ i, w i ∂ν) ∧ D*(∫ i, w i ∂ν) ≤ (∫ i, E i ∂ν) ∧
      ((∫ i, E i ∂ν)=0 ↔ D=0) := by
  have pos := (integral_pos_iff_support_of_nonneg_ae hw₀ hw).2 mass
  have lo := integral_mono_ae (hw.const_mul D) hE control
  rw [integral_const_mul] at lo
  refine ⟨pos, lo, ?_⟩
  constructor
  · intro hv
    by_contra hn
    have hp := mul_pos (lt_of_le_of_ne hD (Ne.symm hn)) pos
    linarith
  · intro hz
    simpa using integral_congr_ae (zero hz)

/-- Linear response to a signed perturbation which is relatively bounded by
the Gaussian deficit. The strict threshold propagates the exact zero set. -/
theorem perturbation (δ B C ε : ℝ) (hδ : 0 ≤ δ) (hB : |B| ≤ C * δ)
    (small : |ε| * C < 1) :
    (1 - |ε| * C) * δ ≤ δ + ε * B ∧ δ + ε * B ≤ (1 + |ε| * C) * δ ∧
    (δ + ε * B = 0 ↔ δ = 0) := by
  have h : |ε * B| ≤ |ε| * (C * δ) := by
    rw [abs_mul]; exact mul_le_mul_of_nonneg_left hB (abs_nonneg _)
  obtain ⟨lo, hi⟩ := abs_le.mp h
  have lower : (1 - |ε| * C) * δ ≤ δ + ε * B := by linarith
  refine ⟨lower, by linarith, ?_⟩
  constructor
  · intro vanish
    by_contra hn
    have hpos := mul_pos (sub_pos.mpr small) (lt_of_le_of_ne hδ (Ne.symm hn))
    linarith
  · rintro rfl
    have := abs_le.mp hB
    simp at this
    simp [le_antisymm this.2 this.1]

/-- Let s be the squared trial amplitude, M₂ its unscaled second moment, and M₄
its positive fourth moment. Exact square completion identifies the minimum. -/
theorem amplitude (s M₂ M₄ : ℝ) (h₄ : 0 < M₄) :
    M₄ * s^2 - 2 * M₂ * s + 1 - (1 - M₂^2 / M₄) =
      (M₄ * s - M₂)^2 / M₄ ∧
    (M₄ * s^2 - 2 * M₂ * s + 1 = 1 - M₂^2 / M₄ ↔ s = M₂ / M₄) := by
  have ident : M₄ * s^2 - 2 * M₂ * s + 1 - (1 - M₂^2 / M₄) =
      (M₄ * s - M₂)^2 / M₄ := by field_simp; ring
  refine ⟨ident, ?_⟩
  rw [← sub_eq_zero, ident, div_eq_zero_iff, pow_eq_zero_iff (by decide)]
  simp [ne_of_gt h₄, eq_div_iff (ne_of_gt h₄), sub_eq_zero, mul_comm]

/-- Disk conversion at finite radius. The error in replacing the ratio slope
by θ² times the discrepancy slope is exactly R(θ-b)²/b. -/
theorem disk_coefficient_remainder (R θ b : ℝ) (hθ : 0 < θ) (hb : 0 < b) :
    θ^2 * (R * ((1 - 1/θ) - (1 - 1/b))) - R * (θ-b) = R * (θ-b)^2 / b := by
  field_simp
  ring

/-- The conversion of limiting surface slopes works along any filter, hence
also along an individual radius subsequence. Existence of either physical
surface-energy limit is a separate issue. -/
theorem disk_slope_transfer {ι : Type*} {l : Filter ι} (R b : ι → ℝ) {θ σ : ℝ}
    (hθ : 0 < θ) (hb : ∀ i, 0 < b i) (hbθ : Tendsto b l (nhds θ))
    (hs : Tendsto (fun i => R i * ((1-1/θ) - (1-1/b i))) l (nhds σ)) :
    Tendsto (fun i => R i * (θ-b i)) l (nhds (θ^2 * σ)) := by
  have ht : Tendsto (fun i => (θ*b i) * (R i*((1-1/θ)-(1-1/b i))))
      l (nhds ((θ*θ)*σ)) := (tendsto_const_nhds.mul hbθ).mul hs
  have ident (i : ι) :
      (θ*b i)*(R i*((1-1/θ)-(1-1/b i))) = R i*(θ-b i) := by
    have hn := (hb i).ne'
    field_simp
    ring
  simpa only [ident, pow_two] using ht

/-- Finite-radius upper bound for the optimized ratio from a boundary trial
estimate. In the application A = 4/(π C), and e is the nonnegative projected
energy divided by R². The error input is already divided by R². -/
theorem disk_trial_bound (θ b A e L : ℝ) (hθ : 0 < θ) (hb : 0 < b)
    (ha : 0 ≤ A) (he : 0 ≤ e) (hL : L ≤ e)
    (trial : 1-1/b ≤ 1-1/θ-A*e) :
    b ≤ θ/(1+θ*A*max L 0) := by
  have hm : max L 0 ≤ e := max_le hL he
  have hh := mul_le_mul_of_nonneg_left hm ha
  have hden : 0 < 1 + θ*A*max L 0 := by positivity
  apply (le_div_iff₀ hden).mpr
  have hh' : 1/θ + A*max L 0 ≤ 1/b := by linarith
  calc
    b*(1+θ*A*max L 0) = (1/θ + A*max L 0)*(θ*b) := by field_simp
    _ ≤ (1/b)*(θ*b) := mul_le_mul_of_nonneg_right hh' (mul_nonneg hθ.le hb.le)
    _ = θ := by field_simp

/-- A sufficient criterion for a strict projective stability inequality.
x is the squared projective distance and V is a variance. -/
theorem phase_strict (x V δ lam c ε : ℝ) (hx : 0 < x) (hV : 0 ≤ V)
    (hc : 0 < c) (hlam : 0 < lam) (hε : 0 ≤ ε) (small : ε < c * lam)
    (metric : x ≤ V - c * V^2) (energy : lam * V - ε * x^2 ≤ δ) :
    lam * x < δ := by
  have hVx : x ≤ V := by nlinarith [mul_nonneg hc.le (sq_nonneg V)]
  have hpV : 0 < V := lt_of_lt_of_le hx hVx
  have hsq : x^2 ≤ V^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hVx) (add_nonneg hx.le hV)]
  have hm := mul_le_mul_of_nonneg_left metric hlam.le
  have he := mul_le_mul_of_nonneg_left hsq hε
  have hs := mul_lt_mul_of_pos_right small (sq_pos_of_pos hpV)
  nlinarith

end Abrikosov
