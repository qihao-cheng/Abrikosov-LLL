import OAI.Analysis.Triangular.Construction.ConcreteSchur

namespace OAI.AtomicTriangular.Construction
noncomputable section

def retainedSplitQ (e : Fin 2) : ℝ := 23 / 10^9 + 335 * beta * splitN e

theorem retainedSplitQ_values : retainedSplitQ 0 = 17315 / 10^10 ∧
    retainedSplitQ 1 = 5255 / 10^10 := by
  norm_num [retainedSplitQ, beta, splitN]

private lemma splitB_le_335 (e : Fin 2) : ‖splitB e‖ ≤ 335 := by
  fin_cases e <;> simpa [splitB] using Boperator_norm

private lemma splitD_le_23 (e : Fin 2) : ‖splitD e‖ ≤ 23 / 10^9 := by
  fin_cases e <;> simpa [splitD] using Doperator_norm

theorem retainedFinite_norm (e : Fin 2) (r : FiniteCoefficients) (s : TailCoefficients) :
    ‖correctionFinite e r s‖ ≤ splitN e * (‖r‖ + 335 * ‖correctionTail e r s‖) := by
  apply (ContinuousLinearMap.le_opNorm (splitL e) _).trans
  apply mul_le_mul (splitL_norm e) _ (norm_nonneg _) (splitN_nonneg e)
  apply (norm_add_le _ _).trans
  exact add_le_add_right ((ContinuousLinearMap.le_opNorm (splitB e) _).trans
    (mul_le_mul_of_nonneg_right (splitB_le_335 e) (norm_nonneg _))) _

theorem retainedTail_norm (e : Fin 2) (r : FiniteCoefficients) (s : TailCoefficients) :
    ‖correctionTail e r s‖ ≤ (‖s‖ + beta * splitN e * ‖r‖) / (1 - retainedSplitQ e) := by
  let u := correctionFinite e r s
  let w := correctionTail e r s
  change ‖w‖ ≤ _
  have hu : ‖u‖ ≤ splitN e * (‖r‖ + 335 * ‖w‖) := retainedFinite_norm e r s
  have hw : ‖w‖ ≤ (23 / 10^9) * ‖w‖ + beta * ‖u‖ + ‖s‖ := calc
    ‖w‖ = ‖splitD e w + splitK e u + s‖ := congrArg (fun z : TailCoefficients => ‖z‖)
      (correctionTail_equation e r s)
    _ ≤ ‖splitD e w‖ + ‖splitK e u‖ + ‖s‖ :=
      (norm_add_le _ _).trans (add_le_add (norm_add_le _ _) (le_refl ‖s‖))
    _ ≤ _ := add_le_add (add_le_add
      ((ContinuousLinearMap.le_opNorm (splitD e) _).trans
        (mul_le_mul_of_nonneg_right (splitD_le_23 e) (norm_nonneg _)))
      ((ContinuousLinearMap.le_opNorm (splitK e) _).trans
        (mul_le_mul_of_nonneg_right (splitK_norm e) (norm_nonneg _)))) (le_refl ‖s‖)
  have hbeta : 0 ≤ beta := by norm_num [beta]
  have hq : 0 < 1 - retainedSplitQ e := by fin_cases e <;> norm_num [retainedSplitQ, beta, splitN]
  apply (le_div_iff₀ hq).2
  unfold retainedSplitQ
  nlinarith only [hw, mul_le_mul_of_nonneg_left hu hbeta]

#print axioms retainedSplitQ_values
#print axioms retainedFinite_norm
#print axioms retainedTail_norm

end
end OAI.AtomicTriangular.Construction
