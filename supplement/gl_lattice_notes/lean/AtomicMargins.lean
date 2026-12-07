-- Margin-preserving adaptations of the pinned openai/math proofs, Apache-2.0.
-- Upstream: 4eaee87548250b2682affda7d05d947c05554bae, lean/LICENSE.
-- The modifications retain the rational surplus and quantify over the selected node.
import OAI.Analysis.Triangular.Schwartz.GaussianPair
namespace OAI.AtomicTriangular.Construction
noncomputable section
open scoped BigOperators lp
open Set
open OAI.AtomicTriangular.FiniteCertificate

lemma deleted_accuracy_explicit (side : Fin 2) {z : ℝ} (hz : 0<z) (hzB : z ≤ Z) (n : Fin 7) (y : Fin 2) {τ : ℝ} (hτ : τ∈Icc 0 1) :
    |deletedSecond (actualJ side z hz hzB) (nearNode n) (nearNode n+nearDisplacement n y*τ)-
      finiteTaylor side (nearNode n) (nearDisplacement n y) (actualParameter z) τ|<
      (1/100000:ℝ)*finiteCurvatureEnvelope (nearBase n y)+(3/1000000000)*tailCurvatureEnvelope (nearBase n y)+
        (if n.val=0 then (161/100000:ℝ) else 75/10000000) := by
  let corr := pairJ (coefficientInput 0 (extendFiniteError (actualFiniteError side z hz hzB)) (actualTail side z hz hzB))
      (coefficientInput 0 (extendFiniteError (actualFiniteError (otherSide side) z hz hzB)) (actualTail (otherSide side) z hz hzB))
  let K : ℝ := (1/100000)*finiteCurvatureEnvelope (nearBase n y)+(3/1000000000)*tailCurvatureEnvelope (nearBase n y)
  have hb : |deletedSecond corr (nearNode n) (nearNode n+nearDisplacement n y*τ)| ≤ K := by
    have hh := deletedSecond_bound (f:=corr) ((pairJ_contDiff _ _).of_le (by norm_num))
      (m:=(nearNode n:ℝ)) (s:=(nearNode n:ℝ)+nearDisplacement n y*τ) (C:=2*K) ?_
    · linarith
    · intro t ht
      have htB : curvaturePoint (nearBase n y) ≤ t := (le_min (nearBase_le_node n y) (nearBase_le_cell n y hτ)).trans ht.1
      have ha (side : Fin 2) : ‖extendFiniteError (actualFiniteError side z hz hzB)‖ ≤ (1/100000:ℝ) := by
        rw [extendFiniteError_norm]
        simpa only [show (10:ℝ)^5=100000 by norm_num] using (actualFiniteError_norm side hz hzB).le
      have hh := pairJ_curvature _ _ _ _ (nearBase n y) htB (ha side) (ha (otherSide side))
        (actualTail_norm side hz hzB).le (actualTail_norm (otherSide side) hz hzB).le
      norm_num at hh
      change |iteratedDeriv 2 corr t|/2 ≤ K at hh
      linarith
  rw [actualJ_split,deletedSecond_add ((finiteJ_contDiff _ _).of_le (by norm_num)) ((pairJ_contDiff _ _).of_le (by norm_num))]
  have he := finiteTaylor_error side hz hzB n (nearDisplacement_mul_radius n y hτ)
  have hh := abs_add_le (deletedSecond (finiteJ side (actualParameter z)) (nearNode n) (nearNode n+nearDisplacement n y*τ)-finiteTaylor side (nearNode n) (nearDisplacement n y) (actualParameter z) τ)
    (deletedSecond corr (nearNode n) (nearNode n+nearDisplacement n y*τ))
  dsimp only [K] at hb
  have rel := hh.trans_lt (add_lt_add_of_lt_of_le he hb)
  convert rel using 1
  · congr 1
    ring
  · ring

lemma near_positive_margin (e : Fin 8 → ℝ) (he : ParameterPolytope e)
    (n : Fin 7) (y : Fin 2) {τ : ℝ} (hτ : τ∈Icc 0 1) :
    nearError n y + 24037/100000000 < finiteTaylor 1 (nearNode n) (nearDisplacement n y) e τ := by
  fin_cases n <;> fin_cases y
  · have hh := ordinary_sign_1_0_0 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_0_1 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_1_0 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_1_1 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_2_0 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_2_1 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_3_0 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_3_1 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_4_0 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_4_1 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_5_0 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_5_1 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_6_0 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_1_6_1 e he hτ
    change _ < finiteTaylor 1 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
lemma near_negative_margin (e : Fin 8 → ℝ) (he : ParameterPolytope e)
    (n : Fin 7) (y : Fin 2) (hne : ¬(n=0 ∧ y=1)) {τ : ℝ} (hτ : τ∈Icc 0 1) :
    nearError n y + 24037/100000000 < (∑ r : Fin 8,ordinaryOffset n r*e r)-
      finiteTaylor 0 (nearNode n) (nearDisplacement n y) e τ := by
  fin_cases n <;> fin_cases y
  · have hh := ordinary_sign_0_0_0 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 0 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · exact False.elim (hne ⟨rfl,rfl⟩)
  · have hh := ordinary_sign_0_1_0 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 1 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_1_1 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 1 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_2_0 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 2 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_2_1 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 2 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_3_0 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 3 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_3_1 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 3 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_4_0 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 4 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_4_1 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 4 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_5_0 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 5 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_5_1 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 5 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_6_0 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 6 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh
  · have hh := ordinary_sign_0_6_1 e he hτ
    change _ < (∑ r : Fin 8,ordinaryOffset 6 r*e r)-finiteTaylor 0 _ _ e τ at hh
    exact lt_trans (by norm_num [nearError]) hh

lemma near_positive_divided_margin {z : ℝ} (hz : 0<z) (hzB : z ≤ Z)
    (n : Fin 7) (y : Fin 2) {τ : ℝ} (hτ : τ∈Icc 0 1) :
    24037/100000000 ≤ deletedSecond (actualJ 1 z hz hzB) (nearNode n) (nearNode n+nearDisplacement n y*τ) := by
  have hh := near_positive_margin (actualParameter z) (actualParameter_mem hz hzB) n y hτ
  have he := (abs_lt.mp (deleted_accuracy 1 hz hzB n y hτ)).1
  linarith
lemma near_ordinary_divided_margin {z : ℝ} (hz : 0<z) (hzB : z ≤ Z)
    (n : Fin 7) (y : Fin 2) (hne : ¬(n=0 ∧ y=1)) {τ : ℝ} (hτ : τ∈Icc 0 1) :
    deletedSecond (actualJ 0 z hz hzB) (nearNode n) (nearNode n+nearDisplacement n y*τ) + 24037/100000000 ≤
      deletedSecond (gaussianG z) (nearNode n) (nearNode n+nearDisplacement n y*τ) := by
  have hh := near_negative_margin (actualParameter z) (actualParameter_mem hz hzB) n y hne hτ
  have he := (abs_lt.mp (deleted_accuracy 0 hz hzB n y hτ)).2
  have hg := gaussian_ordinary_lower hz hzB n y hne hτ
  linarith

lemma near_exceptional_divided_margin {z : ℝ} (hz : 0<z) (hzB : z ≤ Z)
    {τ : ℝ} (hτ : τ∈Icc 0 1) :
    deletedSecond (actualJ 0 z hz hzB) 1 (1+τ) + 24037/100000000 ≤ deletedSecond (gaussianG z) 1 (1+τ) := by
  have he := (abs_lt.mp (deleted_accuracy_explicit 0 hz hzB 0 1 hτ)).2
  have hg := gaussian_deleted_right (m:=1) hz hτ.1
  have ht := exceptional_rational_comparison (actualParameter z) (actualParameter_mem hz hzB) hτ hz hzB
  change finiteTaylor 0 1 1 (actualParameter z) τ+3/1000 ≤ _ at ht
  norm_num [nearNode,finiteNode,residue,nearDisplacement,nearDisplacementNum,nearBase,finiteCurvatureEnvelope,tailCurvatureEnvelope] at he
  norm_num at hg
  change _ ≤ Q 1*((3*z+τ)/(6*z^2+4*z*τ+τ^2)) at ht
  linarith

lemma near_divided_margin {z : ℝ} (hz : 0<z) (hzB : z ≤ Z)
    (n : Fin 7) (y : Fin 2) {τ : ℝ} (hτ : τ∈Icc 0 1) :
    deletedSecond (actualJ 0 z hz hzB) (nearNode n) (nearNode n+nearDisplacement n y*τ) + 24037/100000000 ≤
      deletedSecond (gaussianG z) (nearNode n) (nearNode n+nearDisplacement n y*τ) := by
  by_cases he : n=0 ∧ y=1
  · rcases he with ⟨rfl,rfl⟩
    simpa [nearNode,finiteNode,residue,nearDisplacement,nearDisplacementNum] using near_exceptional_divided_margin hz hzB hτ
  · exact near_ordinary_divided_margin hz hzB n y he hτ

lemma near_node_margin {z s : ℝ} (hz : 0<z) (hzB : z ≤ Z) (hs : s∈Icc 0 (29/2)) :
    ∃ n : Node, (24037/100000000:ℝ)*(s-n.val)^2 ≤ gaussianG z s-actualJ 0 z hz hzB s ∧
      (24037/100000000:ℝ)*(s-n.val)^2 ≤ actualJ 1 z hz hzB s := by
  obtain ⟨n,y,τ,hτ,hs'⟩ := near_cell_cover hs
  have hn : 0<nearNode n ∧ nearNode n%36∈residues := finiteNode_node ⟨n.val,by omega⟩
  let m : Node := ⟨nearNode n,hn⟩
  refine ⟨m,?_⟩
  have hd := near_divided_margin hz hzB n y hτ
  have ht := near_positive_divided_margin hz hzB n y hτ
  rw [← hs'] at hd ht
  have hp := mul_le_mul_of_nonneg_left hd (sq_nonneg (s-nearNode n))
  have hq := mul_le_mul_of_nonneg_left ht (sq_nonneg (s-nearNode n))
  have hj := actual_interpolation hz hzB m
  have h0 := deletedSecond_identity (actualJ 0 z hz hzB) m.val s
  have h1 := deletedSecond_identity (actualJ 1 z hz hzB) m.val s
  have hg := deletedSecond_identity (gaussianG z) m.val s
  rw [hj.1,hj.2.1] at h0
  rw [hj.2.2.1,hj.2.2.2] at h1
  change (24037/100000000:ℝ)*(s-(nearNode n:ℝ))^2 ≤ _ ∧ (24037/100000000:ℝ)*(s-(nearNode n:ℝ))^2 ≤ _
  dsimp only [m] at h0 h1 hg
  constructor <;> nlinarith

lemma far_node_margin {z s : ℝ} (hz : 0<z) (hzB : z ≤ Z)
    (n : Node) (i : Fin 5) (hs : curvaturePoint i ≤ s) (hm : curvaturePoint i ≤ (n.val:ℝ))
    (hs14 : 29/2 ≤ s) (hm14 : 29/2 ≤ (n.val:ℝ))
    (hb : (farK i+24037/100000000)*(s-n.val)^2 ≤ (3/500)*realP s) :
    (24037/100000000:ℝ)*(s-n.val)^2 ≤ gaussianG z s-actualJ 0 z hz hzB s ∧
      (24037/100000000:ℝ)*(s-n.val)^2 ≤ actualJ 1 z hz hzB s := by
  have hj := actual_interpolation hz hzB n
  have hj0 := actualJ0_jets 0 hz hzB n
  have hj1 := actualJ0_jets 1 hz hzB n
  have h0 := mul_le_mul_of_nonneg_left (abs_le.mp (actualJ0_deleted 0 hz hzB n i hs hm hs14 hm14)).2 (sq_nonneg (s-n.val))
  have h1 := mul_le_mul_of_nonneg_left (abs_le.mp (actualJ0_deleted 1 hz hzB n i hs hm hs14 hm14)).1 (sq_nonneg (s-n.val))
  have hg := mul_nonneg (sq_nonneg (s-n.val)) (gaussian_deleted_nonneg hz n.val (s-n.val))
  simp only [add_sub_cancel] at hg
  have he0 := deletedSecond_identity (actualJ0 0 z hz hzB) n.val s
  rw [hj0.1,hj0.2,hj.1,hj.2.1] at he0
  have he1 := deletedSecond_identity (actualJ0 1 z hz hzB) n.val s
  rw [hj1.1,hj1.2,hj.2.2.1,hj.2.2.2] at he1
  have heG := deletedSecond_identity (gaussianG z) n.val s
  have hd0 := congrFun (actualJ_decompose 0 hz hzB) s
  have hd1 := congrFun (actualJ_decompose 1 hz hzB) s
  norm_num [Pi.add_apply,Pi.smul_apply,smul_eq_mul,sideConstant] at hd0 hd1
  constructor <;> nlinarith
lemma middle_node_margin {z s : ℝ} (hz : 0<z) (hzB : z ≤ Z) (hs : s∈Icc (29/2) 23) :
    ∃ n : Node, (24037/100000000:ℝ)*(s-n.val)^2 ≤ gaussianG z s-actualJ 0 z hz hzB s ∧
      (24037/100000000:ℝ)*(s-n.val)^2 ≤ actualJ 1 z hz hzB s := by
  obtain ⟨m,hm,hP⟩ := realP_middle_lower hs
  have hn : 0 < m ∧ m%36∈residues := by
    simp only [Finset.mem_insert,Finset.mem_singleton] at hm
    rcases hm with rfl|rfl|rfl <;> norm_num [residues]
  have hm14 : 29/2 ≤ (m:ℝ) := by
    simp only [Finset.mem_insert,Finset.mem_singleton] at hm
    rcases hm with rfl|rfl|rfl <;> norm_num
  refine ⟨⟨m,hn⟩,?_⟩
  apply far_node_margin hz hzB ⟨m,hn⟩ 3 hs.1 hm14 hs.1 hm14
  have hK : farK 3=(140109/10000000:ℝ) := by
    change (301/100:ℝ)*(465/100000)+(3/1000000000)*800+(3/500)*(2/1000)=_
    norm_num
  change (farK 3+24037/100000000)*(s-m)^2 ≤ (3/500)*realP s
  rw [hK]
  nlinarith [sq_nonneg (s-m)]
lemma later_node_margin {z s : ℝ} (hz : 0<z) (hzB : z ≤ Z) (hs : 23 ≤ s) :
    ∃ n : Node, (24037/100000000:ℝ)*(s-n.val)^2 ≤ gaussianG z s-actualJ 0 z hz hzB s ∧
      (24037/100000000:ℝ)*(s-n.val)^2 ≤ actualJ 1 z hz hzB s := by
  obtain ⟨n,hn,hP⟩ := realP_far_lower hs
  have hm : (23:ℝ) ≤ n.val := by exact_mod_cast (show (23:ℤ) ≤ n.val by omega)
  refine ⟨n,?_⟩
  apply far_node_margin hz hzB n 4 hs hm (by linarith) (by linarith)
  have hK : farK 4=(8363/100000000:ℝ) := by
    change (301/100:ℝ)*(23/1000000)+(3/1000000000)*800+(3/500)*(2/1000)=_
    norm_num
  rw [hK]
  nlinarith [sq_nonneg (s-n.val)]

/-- Both raw slacks at one and the same positive interpolation node. -/
theorem global_quadratic_node {z s : ℝ} (hz : 0<z) (hzB : z ≤ Z) (hs : 0 ≤ s) :
    ∃ n : Node, (24037/100000000:ℝ)*(s-n.val)^2 ≤ gaussianG z s-actualJ 0 z hz hzB s ∧
      (24037/100000000:ℝ)*(s-n.val)^2 ≤ actualJ 1 z hz hzB s := by
  by_cases h14 : s ≤ 29/2
  · exact near_node_margin hz hzB ⟨hs,h14⟩
  by_cases h23 : s ≤ 23
  · exact middle_node_margin hz hzB ⟨by linarith,h23⟩
  exact later_node_margin hz hzB (by linarith)

#print axioms global_quadratic_node

/-- A lower bound for any nonnegative lower bound on the distances to positive
nodes. In particular one may take the distance to their closed, discrete set. -/
theorem physical_quadratic_slacks {α : ℝ} (hα : 1 ≤ α) (x : Plane) {d : ℝ}
    (hd : 0 ≤ d) (hdn : ∀ n : Node, d ≤ |radial x-n.val|) :
    let p := OAI.AtomicTriangular.largeGaussianPair hα
    let c := (24037/100000000:ℝ)*Real.exp (-Real.pi*h*radial x)/normalizingDen (gaussianZ α)
    c*d^2 ≤ OAI.AtomicTriangular.gaussian α x - p.first x ∧
      c*d^2 ≤ (OAI.AtomicTriangular.realFourier p.first x).re := by
  have hz := (gaussianZ_bounds hα).1
  have hzB := (gaussianZ_bounds hα).2.le
  obtain ⟨n,h₀,h₁⟩ := global_quadratic_node hz hzB (radial_nonneg x)
  have hs : d^2 ≤ (radial x-n.val)^2 := by
    calc
      d^2 ≤ |radial x-n.val|^2 := by gcongr; exact hdn n
      _ = _ := sq_abs _
  have hraw := mul_le_mul_of_nonneg_left hs (show (0:ℝ)≤24037/100000000 by norm_num)
  have hfac := div_nonneg (Real.exp_pos (-Real.pi*h*radial x)).le (normalizingDen_pos hz).le
  have hv := mul_le_mul_of_nonneg_left (hraw.trans h₀) hfac
  have hw := mul_le_mul_of_nonneg_left (hraw.trans h₁) hfac
  change _ ≤ _ - actualSchwartz 0 _ hz hzB x ∧ _ ≤ (OAI.AtomicTriangular.realFourier (actualSchwartz 0 _ hz hzB) x).re
  rw [actualSchwartz_fourier,Complex.ofReal_re,actualSchwartz_apply,actualSchwartz_apply,←gaussian_normalization hα x]
  constructor
  · convert hv using 1 <;> ring
  · convert hw using 1 <;> ring

#print axioms physical_quadratic_slacks
end
end OAI.AtomicTriangular.Construction
