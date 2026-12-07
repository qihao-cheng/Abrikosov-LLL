import OAI.Analysis.Triangular.Construction.ConcreteSchur

namespace OAI.AtomicTriangular.Construction
noncomputable section
open scoped lp

/-- Two-sided positive-node forcing, without prescribing origin or constant columns. -/
theorem solve_two_side_targets (r₁ r₂ : FiniteCoefficients) (s₁ s₂ : TailCoefficients) :
    ∃ (u₁ u₂ : FiniteCoefficients) (w₁ w₂ : TailCoefficients),
      u₁ = Roperator u₂ + Boperator w₂ + r₁ ∧
      u₂ = Roperator u₁ + Boperator w₁ + r₂ ∧
      w₁ = Doperator w₂ + Coperator u₂ - Aoperator u₁ + s₁ ∧
      w₂ = Doperator w₁ + Coperator u₁ - Aoperator u₂ + s₂ := by
  let up := correctionFinite 0 (r₁+r₂) (s₁+s₂)
  let um := correctionFinite 1 (r₁-r₂) (s₁-s₂)
  let wp := correctionTail 0 (r₁+r₂) (s₁+s₂)
  let wm := correctionTail 1 (r₁-r₂) (s₁-s₂)
  refine ⟨(1/2:ℝ) • (up+um), (1/2:ℝ) • (up-um),
    (1/2:ℝ) • (wp+wm), (1/2:ℝ) • (wp-wm), ?_⟩
  have fp : up=Roperator up+Boperator wp+(r₁+r₂) := by
    have h := congrArg (fun T : FiniteCoefficients →L[ℝ] FiniteCoefficients =>
      T ((r₁+r₂)+Boperator wp)) Lplus_left_inverse
    change up-Roperator up=(r₁+r₂)+Boperator wp at h
    exact (sub_eq_iff_eq_add.mp h).trans (by abel)
  have fm : um= -Roperator um-Boperator wm+(r₁-r₂) := by
    have h := congrArg (fun T : FiniteCoefficients →L[ℝ] FiniteCoefficients =>
      T ((r₁-r₂)-Boperator wm)) Lminus_left_inverse
    change um+Roperator um=(r₁-r₂)-Boperator wm at h
    exact (eq_sub_of_add_eq h).trans (by abel)
  have tp : wp=Doperator wp+(Coperator-Aoperator) up+(s₁+s₂) := correctionTail_equation 0 _ _
  have tm : wm=(-Doperator) wm+(-Coperator-Aoperator) um+(s₁-s₂) := correctionTail_equation 1 _ _
  refine ⟨?_,?_,?_,?_⟩
  all_goals ext i
  all_goals
    first
    | have a := congrArg (fun u : FiniteCoefficients => u i) fp
      have b := congrArg (fun u : FiniteCoefficients => u i) fm
    | have a := congrArg (fun u : TailCoefficients => u i) tp
      have b := congrArg (fun u : TailCoefficients => u i) tm
    simp only [map_smul,map_add,map_sub,ContinuousLinearMap.sub_apply,ContinuousLinearMap.neg_apply,
      lp.coeFn_add,lp.coeFn_sub,lp.coeFn_neg,lp.coeFn_smul,
      Pi.add_apply,Pi.sub_apply,Pi.neg_apply,Pi.smul_apply,smul_eq_mul] at a b ⊢
    linarith

#print axioms solve_two_side_targets
end
end OAI.AtomicTriangular.Construction
