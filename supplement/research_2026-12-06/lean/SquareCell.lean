import Std

/-! Arithmetic obstruction to an exactly square basis in the Eisenstein
lattice; the discrete gap is attained on the Pell subsequence. -/
namespace Abrikosov.SquareCell

def lengthSq (a b : Int) := a*a - a*b + b*b
def twiceDot (a b c d : Int) := 2*a*c - a*d - b*c + 2*b*d
def det (a b c d : Int) := a*d - b*c
def distortion (a b c d : Int) :=
  (lengthSq a b - lengthSq c d)^2 + (twiceDot a b c d)^2

theorem discriminant (a b c d : Int) : distortion a b c d =
    (lengthSq a b + lengthSq c d)^2 - 3*(det a b c d)^2 := by
  unfold distortion lengthSq twiceDot det
  grind

private theorem three_of_square (x : Int) (h : 3 ∣ x*x) : 3 ∣ x := by
  have hm := Int.emod_eq_zero_of_dvd h
  rw [Int.mul_emod] at hm
  have hr : x%3=0 ∨ x%3=1 ∨ x%3=2 := by omega
  rcases hr with hr | hr | hr <;> simp [hr] at hm <;> omega

private theorem no_ratio (n m : Int) (he : m*m = 3*n*n) : n = 0 := by
  suffices aux : ∀ t : Nat, ∀ x y : Int, x.natAbs = t → y*y=3*x*x → x = 0 from
    aux n.natAbs n m rfl he
  intro t
  induction t using Nat.strongRecOn with
  | ind t ih =>
    intro x y hsize h
    by_cases hz : x=0
    · exact hz
    have hy : 3 ∣ y*y := ⟨x*x, by grind⟩
    obtain ⟨v, hv⟩ := three_of_square y hy
    have hsmall : x*x = 3*v*v := by rw [hv] at h; grind
    have hx : 3 ∣ x*x := ⟨v*v, by grind⟩
    obtain ⟨u, hu⟩ := three_of_square x hx
    have hr : v*v = 3*u*u := by rw [hu] at hsmall; grind
    have hu0 : u.natAbs ≠ 0 := by intro he; simp at he; grind
    have hlt : u.natAbs < t := by
      rw [← hsize, hu, Int.natAbs_mul]
      change u.natAbs < 3*u.natAbs
      omega
    have hu' := ih u.natAbs hlt u v rfl hr
    grind

theorem discrete_gap (a b c d : Int) (hdet : det a b c d ≠ 0) :
    1 ≤ distortion a b c d := by
  have hpos : 0 ≤ distortion a b c d := by
    unfold distortion
    exact Int.add_nonneg (Int.sq_nonneg _) (Int.sq_nonneg _)
  have hn : distortion a b c d ≠ 0 := by
    intro h
    have hD := discriminant a b c d
    have contra := no_ratio (det a b c d) (lengthSq a b + lengthSq c d) (by grind)
    exact hdet contra
  omega

theorem pell_attains (p q : Int) (hpell : p*p - 3*q*q = 1) :
    distortion p 0 q (2*q) = 1 := by
  unfold distortion lengthSq twiceDot
  grind

#print axioms discriminant
#print axioms discrete_gap
#print axioms pell_attains
end Abrikosov.SquareCell
