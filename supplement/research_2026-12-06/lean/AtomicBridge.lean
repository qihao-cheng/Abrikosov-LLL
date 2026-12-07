import AtomicMargins
import OAI.Analysis.Triangular.Energy.Gaussian

/-! Optional pinned upstream integration. The same Gaussian pair provides the
all-scale calibration and, on [1,B], a uniform margin up to the first shell. -/
namespace Abrikosov.AtomicBridge
noncomputable section
open OAI.AtomicTriangular
open OAI.AtomicTriangular.Construction
open scoped BigOperators

/-- Fully explicit normalizing denominator bound on a compact scale interval. -/
def ceilingDen (B : ℝ) : ℝ :=
  Q 1 * Z * Real.exp (Real.pi * (B / OAI.AtomicTriangular.Construction.b - h))

def margin (B : ℝ) : ℝ :=
  (24037/100000000 : ℝ) * Real.exp (-Real.pi*h) / ceilingDen B

theorem margin_pos (B : ℝ) : 0 < margin B := by
  have hZ : 0 < Z := by norm_num [Z]
  unfold margin ceilingDen
  exact div_pos (mul_pos (by norm_num) (Real.exp_pos _))
    (mul_pos (mul_pos Q_one_pos hZ) (Real.exp_pos _))

theorem normalizer_upper {α B : ℝ} (ha : 1 ≤ α) (hab : α ≤ B) :
    normalizingDen (gaussianZ α) ≤ ceilingDen B := by
  have hq := gaussianZ_bounds ha
  have hZ : 0 < Z := by norm_num [Z]
  have hexp : Real.exp (1 / gaussianZ α) ≤
      Real.exp (Real.pi * (B / OAI.AtomicTriangular.Construction.b - h)) := by
    apply Real.exp_le_exp.mpr
    simp only [gaussianZ, one_div_one_div]
    exact mul_le_mul_of_nonneg_left
      (sub_le_sub_right (div_le_div_of_nonneg_right hab Construction.b_pos.le) _) Real.pi_pos.le
  unfold normalizingDen ceilingDen
  exact mul_le_mul (mul_le_mul_of_nonneg_left hq.2.le Q_one_pos.le) hexp
    (Real.exp_pos _).le (mul_nonneg Q_one_pos.le hZ.le)

/-- Uniform local-in-scale estimate for every radius. The nonnegative d can
be chosen to be the distance to all positive interpolation nodes. -/
theorem compact_all_radii {α B d : ℝ} (ha : 1 ≤ α) (hab : α ≤ B)
    (x : OAI.AtomicTriangular.Plane) (hd : 0 ≤ d) (hn : ∀ n : Node, d ≤ |radial x-n.val|) :
    let p := gaussianPair α (lt_of_lt_of_le zero_lt_one ha)
    let w := ((24037/100000000 : ℝ)*Real.exp (-Real.pi*h*radial x)/ceilingDen B)*d^2
    w ≤ OAI.AtomicTriangular.gaussian α x - p.first x ∧ w ≤ (realFourier p.first x).re := by
  simp only [gaussianPair, dite_eq_left ha]
  have hs := physical_quadratic_slacks ha x hd hn
  have hc := div_le_div_of_nonneg_left
    (show 0 ≤ (24037/100000000:ℝ)*Real.exp (-Real.pi*h*radial x) by positivity)
    (normalizingDen_pos (gaussianZ_bounds ha).1) (normalizer_upper ha hab)
  have hm := mul_le_mul_of_nonneg_right hc (sq_nonneg d)
  exact ⟨hm.trans hs.1, hm.trans hs.2⟩

/-- Both remainders are uniformly quadratic on every compact interval of
scales [1,B]. Here radial x = b |x|²; the constant is independent of α and x. -/
theorem compact_first_shell {α B : ℝ} (ha : 1 ≤ α) (hab : α ≤ B)
    (x : OAI.AtomicTriangular.Plane) (hx : radial x ≤ 1) :
    let p := largeGaussianPair ha
    margin B * (1 - radial x)^2 ≤ OAI.AtomicTriangular.gaussian α x - p.first x ∧
      margin B * (1 - radial x)^2 ≤ (realFourier p.first x).re := by
  have hn : ∀ n : Node, 1 - radial x ≤ |radial x - n.val| := by
    intro n
    have hi : 1 ≤ n.val := by have := n.property.1; omega
    have ht : (1:ℝ) ≤ (n.val : ℝ) := by exact_mod_cast hi
    rw [abs_of_nonpos (by linarith)]
    linarith
  have slack := physical_quadratic_slacks ha x (sub_nonneg.mpr hx) hn
  have hz := normalizingDen_pos (gaussianZ_bounds ha).1
  have he : Real.exp (-Real.pi*h) ≤ Real.exp (-Real.pi*h*radial x) := by
    apply Real.exp_le_exp.mpr
    nlinarith [mul_nonneg (mul_pos Real.pi_pos h_pos).le (sub_nonneg.mpr hx)]
  have hc : margin B ≤ (24037/100000000 : ℝ) * Real.exp (-Real.pi*h*radial x) /
      normalizingDen (gaussianZ α) := by
    unfold margin
    exact div_le_div₀ (by positivity) (mul_le_mul_of_nonneg_left he (by norm_num))
      hz (normalizer_upper ha hab)
  have hm := mul_le_mul_of_nonneg_right hc (sq_nonneg (1-radial x))
  exact ⟨hm.trans slack.1, hm.trans slack.2⟩

/-- Real-valued origin calibration with the self term included. -/
theorem calibration {α : ℝ} (ha : 0 < α) :
    let p := gaussianPair α ha
    1 - p.first 0 + (realFourier p.first 0).re =
      ∑' v : ℤ × ℤ, OAI.AtomicTriangular.gaussian α (triangularPoint v) := by
  let p := gaussianPair α ha
  have hp := gaussianPair_poisson α ha
  have hfirst : HasSum (fun v : ℤ × ℤ => p.first (triangularPoint v)) (p.second 0) := by
    have hsum : (∑' v : ℤ × ℤ, p.first (triangularPoint v)) = p.second 0 := by
      rw [hp.poisson, tsum_eq_single 0 (fun v hv => p.lattice_zeros v hv), triangularPoint_zero]
    exact hsum ▸ hp.first_summable.hasSum
  let g (v : ℤ × ℤ) := OAI.AtomicTriangular.gaussian α (triangularPoint v) - p.first (triangularPoint v)
  have hs : HasSum g (g 0) := by
    apply hasSum_single 0
    intro j hj
    exact sub_eq_zero.mpr (p.lattice_contact j hj).symm
  have ht := (hs.add hfirst).tsum_eq
  change 1 - p.first 0 + (realFourier p.first 0).re = _
  rw [p.fourier_first,Complex.ofReal_re]
  have hzero : g 0 = 1 - p.first 0 := by
    simp [g, triangularPoint_zero, OAI.AtomicTriangular.gaussian]
  have heq : (fun v => g v + p.first (triangularPoint v)) =
      (fun v => OAI.AtomicTriangular.gaussian α (triangularPoint v)) :=
    funext (fun v => sub_add_cancel _ _)
  change tsum (fun v => g v + p.first (triangularPoint v)) = g 0 + p.second 0 at ht
  rw [heq, hzero] at ht
  exact ht.symm

/-- For α ≥ 1 the all-scale calibrated witness is precisely the one estimated
in the first-shell theorem; this identity precludes changing witnesses across
the two mathematical statements. -/
theorem calibrated_compact_margin {α B : ℝ} (ha : 1 ≤ α) (hab : α ≤ B)
    (x : OAI.AtomicTriangular.Plane) (hx : radial x ≤ 1) :
    let p := gaussianPair α (lt_of_lt_of_le zero_lt_one ha)
    margin B * (1-radial x)^2 ≤ OAI.AtomicTriangular.gaussian α x - p.first x ∧
      margin B * (1-radial x)^2 ≤ (realFourier p.first x).re := by
  simpa only [gaussianPair, dite_eq_left ha] using compact_first_shell ha hab x hx

#print axioms margin_pos
#print axioms normalizer_upper
#print axioms compact_all_radii
#print axioms compact_first_shell
#print axioms calibration
#print axioms calibrated_compact_margin
end
end Abrikosov.AtomicBridge
