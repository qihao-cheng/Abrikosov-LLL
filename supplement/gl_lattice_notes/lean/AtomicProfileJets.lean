import AtomicSchur
import AtomicTestTargets
import OAI.Analysis.Triangular.Construction.ActualInterpolation
import OAI.Analysis.Triangular.Construction.CurvatureEnvelope
import OAI.Analysis.Triangular.Construction.DirectWaveJets
import OAI.Analysis.Triangular.Schwartz.FourierPair

namespace OAI.AtomicTriangular.Construction
noncomputable section
open scoped lp
open Complex

/- The five proofs below are from openai/math (Apache-2.0), commit
   4eaee87548250b2682affda7d05d947c05554bae, lean/OAI/Analysis/Triangular/
   Construction/Normalization.lean, lines 10–32. Keeping them private lets this
   bridge use the upstream Schwartz pair without importing the Gaussian sign proofs. -/
namespace ProfileJetCoordinates
private lemma waveFunctionJet_transformed_zero (q : Fin 2) (s : ℂ) :
    waveFunctionJet q 1 0 s=transformedFunction (damping q) h (damping_pos q) s := by
  simp only [waveFunctionJet,waveAmplitudeFunction,wavePhaseFunction,Fin.val_one,Nat.one_ne_zero,↓reduceIte,pow_zero,mul_one,transformedFunction]
private lemma inputJJet_transformed_zero (a : InputCoefficients) (s : ℂ) :
    inputJJet a 1 0 s=transformedInput a s := by
  rw [inputJJet,waveFunctionJet_transformed_zero,waveFunctionJet_transformed_zero]
  rfl
private lemma inputComplex_radialJ (a : InputCoefficients) (x : Plane) :
    inputComplex a x=exp (-(Real.pi:ℂ)*h*(radial x:ℂ))*inputJJet a 0 0 (radial x) := by
  rw [inputComplex_spectral,inputJJet,waveFunctionJet_zero_phase,waveFunctionJet_direct_zero]
  simp only [map_smul,smul_eq_mul,mul_add,←mul_assoc,damping,Fin.val_one,Nat.one_ne_zero,↓reduceIte]
  rw [←exp_add]
  congr 3
  ring
private lemma pairComplex_radialJ (a₁ a₂ : InputCoefficients) (x : Plane) :
    pairComplex a₁ a₂ x=exp (-(Real.pi:ℂ)*h*(radial x:ℂ))*pairJJet a₁ a₂ 0 (radial x) := by
  simp only [pairComplex,Pi.add_apply,inputComplex_radialJ,outputComplex,pairJJet,inputJJet_transformed_zero,mul_add]
private lemma pairSchwartz_radialJ (a₁ a₂ : InputCoefficients) (x : Plane) :
    pairSchwartz a₁ a₂ x=Real.exp (-Real.pi*h*radial x)*pairJ a₁ a₂ (radial x) := by
  rw [pairSchwartz_apply,pairComplex_radialJ]
  have he : exp (-(Real.pi:ℂ)*h*(radial x:ℂ))=(Real.exp (-Real.pi*h*radial x):ℝ) := by simp
  rw [he,mul_re]
  simp only [ofReal_re,ofReal_im,zero_mul,sub_zero,pairJ]
end ProfileJetCoordinates

/-- The two unprescribed oscillatory columns and the constant column have coefficient zero. -/
private def testInput (u : FiniteCoefficients) (w : TailCoefficients) : InputCoefficients :=
  coefficientInput 0 (extendFiniteError u) w

private def testRow (a b : InputCoefficients) (v : ℝ) (n : Node) (d : Fin 2) : ℝ :=
  (negativeJet v n.val d (pairJJet a b 0 n.val) (pairJJet a b 1 n.val)).re

private theorem testRow_finite (u t : FiniteCoefficients) (w z : TailCoefficients) (i : Fin 20) :
    testRow (testInput u w) (testInput t z) H (rowNode i) (rowDerivative i) =
      -u i + Boperator z i + Roperator t i := by
  simp only [testRow, testInput, pairJJet_negative, add_re, inputJJet_row_direct_negative,
    extendFiniteError_shift, inputJJet_row_transformed, zero_mul, add_zero,
    extendFiniteError_transformed] <;> ring

private theorem testRow_tail (u t : FiniteCoefficients) (w z : TailCoefficients)
    (p : TailNode × Fin 2) :
    testRow (testInput u w) (testInput t z) h p.1.val p.2 =
      -w p - Aoperator u p + Doperator z p + Coperator t p := by
  simp only [testRow, testInput, pairJJet_negative, add_re, inputJJet_tail_direct_negative,
    inputJJet_tail_transformed, AallOperator_extend, CallOperator_extend, zero_mul, add_zero] <;> ring

private theorem testRow_all {φ : ℝ → ℝ} {u t r : FiniteCoefficients} {w z s : TailCoefficients}
    (hu : u = Roperator t + Boperator z + r)
    (hw : w = Doperator z + Coperator t - Aoperator u + s)
    (hr : ∀ i, r i = profileTarget φ H (rowNode i) (rowDerivative i))
    (hs : ∀ p : TailNode × Fin 2, s p = profileTarget φ h p.1.val p.2) (n : Node) :
    ∃ v : ℝ, ∀ d : Fin 2, testRow (testInput u w) (testInput t z) v n d = -profileTarget φ v n d := by
  by_cases hn : n.val ∈ FiniteNodes
  · refine ⟨H, fun d => ?_⟩
    obtain ⟨i, hi, hd⟩ := rowNode_cover n hn d
    have he := congrArg (fun x : FiniteCoefficients => x i) hu
    simp only [lp.coeFn_add, Pi.add_apply] at he
    rw [← hi, ← hd, testRow_finite, ← hr i]
    linarith
  · refine ⟨h, fun d => ?_⟩
    let p : TailNode × Fin 2 := (⟨n, hn⟩, d)
    change testRow (testInput u w) (testInput t z) h p.1.val p.2 = -profileTarget φ h p.1.val p.2
    have he := congrArg (fun x : TailCoefficients => x p) hw
    simp only [lp.coeFn_add, lp.coeFn_sub, Pi.add_apply, Pi.sub_apply] at he
    rw [testRow_tail u t w z p, ← hs p]
    linarith

/-- Physical squared-radius profile of the plane Schwartz function `pairSchwartz`. -/
def physicalPairProfile (a b : InputCoefficients) (s : ℝ) : ℝ :=
  Real.exp (-Real.pi * h * s) * pairJ a b s

private theorem targetJet_negative (φ : ℝ → ℝ) (v : ℝ) (n : Node) (d : Fin 2) :
    (negativeJet v n.val d ((Real.exp (Real.pi*h*n.val) * φ n.val : ℝ) : ℂ)
      ((Real.exp (Real.pi*h*n.val) * (deriv φ n.val + Real.pi*h*φ n.val) : ℝ) : ℂ)).re =
      -profileTarget φ v n d := by
  rw [negativeJet_re]
  simp only [ofReal_re, profileTarget]
  have hm : Real.exp (Real.pi * v * n.val) =
      Real.exp (Real.pi * (v-h) * n.val) * Real.exp (Real.pi * h * n.val) := by
    rw [← Real.exp_add]
    congr 1 <;> ring
  rw [hm]
  split_ifs <;> ring

private theorem physicalPair_at_node {φ : ℝ → ℝ} {a b : InputCoefficients} {n : Node} {v : ℝ}
    (hy : ∀ d : Fin 2, testRow a b v n d = -profileTarget φ v n d) :
    physicalPairProfile a b n.val = φ n.val ∧ deriv (physicalPairProfile a b) n.val = deriv φ n.val := by
  have hj := negativeJet_injective v n (pairJJet a b 0 n.val) (pairJJet a b 1 n.val)
    ((Real.exp (Real.pi*h*n.val) * φ n.val : ℝ) : ℂ)
    ((Real.exp (Real.pi*h*n.val) * (deriv φ n.val + Real.pi*h*φ n.val) : ℝ) : ℂ)
    ((hy 0).trans (targetJet_negative φ v n 0).symm)
    ((hy 1).trans (targetJet_negative φ v n 1).symm)
  have hj0 : pairJ a b n.val = Real.exp (Real.pi*h*n.val) * φ n.val := hj.1
  have hj1 : (pairJJet a b 1 n.val).re = Real.exp (Real.pi*h*n.val) *
      (deriv φ n.val + Real.pi*h*φ n.val) := hj.2
  have hJ : HasDerivAt (pairJ a b) (pairJJet a b 1 n.val).re (n.val : ℝ) :=
    (hasDerivAt_pairJJet a b 0 n.val).real_of_complex
  have hE : HasDerivAt (fun x : ℝ => Real.exp (-Real.pi*h*x))
      (Real.exp (-Real.pi*h*n.val)*(-Real.pi*h)) (n.val : ℝ) := by
    simpa using (((hasDerivAt_id (n.val : ℝ)).const_mul (-Real.pi*h)).exp)
  have hcancel : Real.exp (-Real.pi*h*n.val)*Real.exp (Real.pi*h*n.val) = 1 := by
    rw [← Real.exp_add, show -Real.pi*h*(n.val:ℝ) + Real.pi*h*n.val = 0 by ring, Real.exp_zero]
  constructor
  · rw [physicalPairProfile, hj0, ← mul_assoc, hcancel, one_mul]
  · change deriv ((fun x : ℝ => Real.exp (-Real.pi*h*x)) * pairJ a b) n.val = deriv φ n.val
    rw [(hE.mul hJ).deriv, hj0, hj1]
    linear_combination (deriv φ (n.val:ℝ)) * hcancel

private theorem testInput_curvature (u t : FiniteCoefficients) (w z : TailCoefficients) :
    ∃ C : ℝ, ∀ x : ℝ, 0 ≤ x → |iteratedDeriv 2 (pairJ (testInput u w) (testInput t z)) x| ≤ C := by
  let L := max ‖extendFiniteError u‖ ‖extendFiniteError t‖
  let T := max ‖w‖ ‖z‖
  refine ⟨2*(L*finiteCurvatureEnvelope 0 + T*tailCurvatureEnvelope 0), fun x hx => ?_⟩
  have hx' : curvaturePoint 0 ≤ x := by simpa [curvaturePoint] using hx
  have he := pairJ_curvature (extendFiniteError u) (extendFiniteError t) w z 0 hx'
    (le_max_left _ _) (le_max_right _ _) (le_max_left _ _) (le_max_right _ _)
  change |iteratedDeriv 2 (pairJ (coefficientInput 0 (extendFiniteError u) w)
    (coefficientInput 0 (extendFiniteError t) z)) x| ≤ _
  dsimp only [L, T]
  linarith

/-- Independent upper-compact profiles on both sides, including the manuscript's second target zero.
    Values at the origin are unrestricted. `pairJ` is the exponentially reweighted profile. -/
theorem compact_two_profile_jets {φ ψ : ℝ → ℝ} {P S : ℝ}
    (hφ : ∀ x, P ≤ x → φ x = 0) (hψ : ∀ x, S ≤ x → ψ x = 0) :
    ∃ a b : InputCoefficients,
      (∀ n : Node, physicalPairProfile a b n.val = φ n.val ∧
        deriv (physicalPairProfile a b) n.val = deriv φ n.val) ∧
      (∀ n : Node, physicalPairProfile b a n.val = ψ n.val ∧
        deriv (physicalPairProfile b a) n.val = deriv ψ n.val) ∧
      (∃ C : ℝ, ∀ x : ℝ, 0 ≤ x → |iteratedDeriv 2 (pairJ a b) x| ≤ C) ∧
      (∃ C : ℝ, ∀ x : ℝ, 0 ≤ x → |iteratedDeriv 2 (pairJ b a) x| ≤ C) ∧
      (∀ x : Plane, pairSchwartz a b x = physicalPairProfile a b (radial x)) ∧
      (∀ x : Plane, pairSchwartz b a x = physicalPairProfile b a (radial x)) ∧
      (Radial (pairSchwartz a b) ∧ Radial (pairSchwartz b a)) ∧
      (∀ x : Plane, realFourier (pairSchwartz a b) x = (pairSchwartz b a x : ℂ)) := by
  obtain ⟨r, s, hr, hs⟩ := compact_profile_targets rowNode rowDerivative hφ
  obtain ⟨r', s', hr', hs'⟩ := compact_profile_targets rowNode rowDerivative hψ
  obtain ⟨u, t, w, z, hu, ht, hw, hz⟩ := solve_two_side_targets r r' s s'
  refine ⟨testInput u w, testInput t z, ?_, ?_, testInput_curvature u t w z,
    testInput_curvature t u z w, ProfileJetCoordinates.pairSchwartz_radialJ _ _,
    ProfileJetCoordinates.pairSchwartz_radialJ _ _,
    ⟨pairSchwartz_radial _ _, pairSchwartz_radial _ _⟩, pairSchwartz_fourier _ _⟩
  · intro n
    obtain ⟨v, hv⟩ := testRow_all hu hw hr hs n
    exact physicalPair_at_node hv
  · intro n
    obtain ⟨v, hv⟩ := testRow_all ht hz hr' hs' n
    exact physicalPair_at_node hv

#print axioms compact_two_profile_jets

/-- `lem:radial-interpolation` with its physical nodal data, Fourier transform and curvature.
    Only upper compact support is used to form the finite nodal data. -/
theorem compact_radial_interpolation {φ : ℝ → ℝ} {P : ℝ} (hφ : ∀ x, P ≤ x → φ x = 0) :
    ∃ a b : InputCoefficients,
      (∀ n : Node, physicalPairProfile a b n.val = φ n.val ∧
        deriv (physicalPairProfile a b) n.val = deriv φ n.val ∧
        physicalPairProfile b a n.val = 0 ∧ deriv (physicalPairProfile b a) n.val = 0) ∧
      (∃ C : ℝ, ∀ x : ℝ, 0 ≤ x → |iteratedDeriv 2 (pairJ a b) x| ≤ C) ∧
      (∃ C : ℝ, ∀ x : ℝ, 0 ≤ x → |iteratedDeriv 2 (pairJ b a) x| ≤ C) ∧
      (∀ x : Plane, pairSchwartz a b x = physicalPairProfile a b (radial x)) ∧
      (∀ x : Plane, pairSchwartz b a x = physicalPairProfile b a (radial x)) ∧
      (Radial (pairSchwartz a b) ∧ Radial (pairSchwartz b a)) ∧
      (∀ x : Plane, realFourier (pairSchwartz a b) x = (pairSchwartz b a x : ℂ)) := by
  obtain ⟨a, b, h₁, h₂, hrest⟩ := compact_two_profile_jets hφ
    (ψ := fun _ : ℝ => (0 : ℝ)) (S := 0) (fun _ _ => rfl)
  refine ⟨a, b, fun n => ⟨(h₁ n).1, (h₁ n).2, ?_⟩, hrest⟩
  simpa using h₂ n

#print axioms compact_radial_interpolation
end
end OAI.AtomicTriangular.Construction
