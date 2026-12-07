import Std

/-! An arithmetic component of the growing-cell phase obstruction. This module
uses the bundled Lean standard library and can be checked independently. -/
namespace Abrikosov.Dyadic
def norm (p s : Int) := p*p - p*s + s*s

private theorem even_coords (p s : Int) (hn : 2 ∣ norm p s) : 2 ∣ p ∧ 2 ∣ s := by
  have hm : norm p s % 2 = 0 := Int.emod_eq_zero_of_dvd hn
  unfold norm at hm
  rw [Int.add_emod, Int.sub_emod, Int.mul_emod p p, Int.mul_emod p s, Int.mul_emod s s] at hm
  have hp : p % 2 = 0 ∨ p % 2 = 1 := by omega
  have hs : s % 2 = 0 ∨ s % 2 = 1 := by omega
  rcases hp with hp | hp <;> rcases hs with hs | hs <;> simp [hp, hs] at hm <;> omega

private theorem twice_norm (p s : Int) : norm (2*p) (2*s) = 4*norm p s := by
  unfold norm
  grind

/-- Integer shell condition on the homothetic dyadic cell grid. -/
theorem divisibility (k : Nat) (p s : Int) :
    4^k ∣ norm p s ↔ 2^k ∣ p ∧ 2^k ∣ s := by
  induction k generalizing p s with
  | zero => simp
  | succ k ih =>
    constructor
    · rintro ⟨v, hv⟩
      have hp2 : 2 ∣ norm p s := ⟨2 * (4^k * v), by rw [hv, Int.pow_succ]; grind⟩
      obtain ⟨⟨p', rfl⟩, ⟨s', rfl⟩⟩ := even_coords p s hp2
      rw [twice_norm, Int.pow_succ] at hv
      have hsmall : 4^k ∣ norm p' s' := ⟨v, by grind⟩
      obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := (ih p' s').mp hsmall
      exact ⟨⟨a, by rw [ha, Int.pow_succ]; grind⟩, ⟨b, by rw [hb, Int.pow_succ]; grind⟩⟩
    · rintro ⟨⟨a, ha⟩, ⟨b, hb⟩⟩
      have hsmall : 4^k ∣ norm (2^k * a) (2^k * b) := (ih _ _).mpr ⟨⟨a,rfl⟩,⟨b,rfl⟩⟩
      obtain ⟨v, hv⟩ := hsmall
      have hp : p = 2 * (2^k * a) := by rw [ha, Int.pow_succ]; grind
      have hs : s = 2 * (2^k * b) := by rw [hb, Int.pow_succ]; grind
      exact ⟨v, by rw [hp, hs, twice_norm, hv, Int.pow_succ]; grind⟩

#print axioms divisibility
end Abrikosov.Dyadic
