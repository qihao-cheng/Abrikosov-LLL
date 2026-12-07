import OAI.Analysis.Triangular.Construction.L1Kernel

namespace OAI.AtomicTriangular.Construction
noncomputable section
open scoped lp Topology

/-- Physical-profile coordinates in the direct jet basis of the atomic certificate. -/
def profileTarget (φ : ℝ → ℝ) (v : ℝ) (n : Node) (d : Fin 2) : ℝ :=
  Real.exp (Real.pi * v * n.val) / Q n.val *
    (if d.val = 0 then φ n.val else deriv φ n.val + (Real.pi * v - D n.val) * φ n.val)

theorem profileTarget_eq_zero {φ : ℝ → ℝ} {R : ℝ} (hφ : ∀ x, R ≤ x → φ x = 0)
    {n : Node} (hn : R < (n.val : ℝ)) (v : ℝ) (d : Fin 2) : profileTarget φ v n d = 0 := by
  have he : φ =ᶠ[𝓝 (n.val : ℝ)] (fun _ => (0 : ℝ)) :=
    (lt_mem_nhds hn).mono (fun x hx => hφ x hx.le)
  have hd : deriv φ (n.val : ℝ) = 0 := by simpa using he.deriv_eq
  simp [profileTarget, hφ _ hn.le, hd]

private def tailLabel : TailNode × Fin 2 ↪ ℤ × Fin 2 where
  toFun p := (p.1.val.val, p.2)
  inj' := by
    intro p q hpq
    exact Prod.ext (Subtype.ext (Subtype.ext (congrArg (fun z : ℤ × Fin 2 => z.1) hpq)))
      (congrArg (fun z : ℤ × Fin 2 => z.2) hpq)

/-- Upper compact support suffices; the input can be nonzero at the origin. -/
theorem profileTarget_tail_summable {φ : ℝ → ℝ} {R : ℝ} (hφ : ∀ x, R ≤ x → φ x = 0) :
    Summable (fun p : TailNode × Fin 2 => |profileTarget φ h p.1.val p.2|) := by
  classical
  obtain ⟨K, hK⟩ := exists_int_gt R
  have hb := ((Set.finite_Icc (0 : ℤ) K).prod
    (Set.finite_univ : (Set.univ : Set (Fin 2)).Finite)).preimage_embedding tailLabel
  apply summable_of_hasFiniteSupport (hb.subset ?_)
  intro p hp
  change (0 ≤ p.1.val.val ∧ p.1.val.val ≤ K) ∧ p.2 ∈ (Set.univ : Set (Fin 2))
  refine ⟨⟨p.1.val.property.1.le, ?_⟩, Set.mem_univ _⟩
  by_contra! hlt
  have hn : R < (p.1.val.val : ℝ) := hK.trans (by exact_mod_cast hlt)
  exact hp (by simp [profileTarget_eq_zero hφ hn])

theorem compact_profile_targets (nodes : Fin 20 → Node) (orders : Fin 20 → Fin 2)
    {φ : ℝ → ℝ} {R : ℝ} (hφ : ∀ x, R ≤ x → φ x = 0) :
    ∃ (r : ℓ¹(Fin 20,ℝ)) (s : ℓ¹(TailNode × Fin 2,ℝ)),
      (∀ i, r i = profileTarget φ H (nodes i) (orders i)) ∧
      (∀ p : TailNode × Fin 2, s p = profileTarget φ h p.1.val p.2) := by
  let r : ℓ¹(Fin 20,ℝ) := OAI.AtomicTriangular.L1Kernel.column
    (fun i (_ : Unit) => profileTarget φ H (nodes i) (orders i))
    (fun _ => (hasSum_fintype _).summable) ()
  let s : ℓ¹(TailNode × Fin 2,ℝ) := OAI.AtomicTriangular.L1Kernel.column
    (fun (p : TailNode × Fin 2) (_ : Unit) => profileTarget φ h p.1.val p.2)
    (fun _ => profileTarget_tail_summable hφ) ()
  exact ⟨r, s, fun _ => rfl, fun _ => rfl⟩

#print axioms compact_profile_targets
end
end OAI.AtomicTriangular.Construction
