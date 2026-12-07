import Init.Data.Rat

namespace AbrikosovReplay

/-- Rational coefficients only. The Gaussian inequalities supplying these
quantities are separate upstream inputs. -/
theorem retained_margin_constants :
    let κ : Rat := 24037 / 100000000
    κ < 470/1000000 - 16/100000 ∧
    κ < 970/1000000 - 16/100000 ∧
    κ < 57/1000 - 18/1000 ∧
    κ < 11/1000 - 3/1000 ∧
    κ < 3/1000 - (46/100000 + 1160*3/1000000000 + 161/100000) ∧
    κ < (3/500)*3 - ((301/100)*(465/100000) + (3/1000000000)*800 + (3/500)*(2/1000)) ∧
    κ = (3/500)*(27/500) - ((301/100)*(23/1000000) + (3/1000000000)*800 + (3/500)*(2/1000)) := by
  decide +kernel

#print axioms retained_margin_constants

theorem schur_contraction_constants :
    let ε : Rat := 3 / 10000000000
    let γ : Rat := 23 / 1000000000
    γ + 335*ε*17 = 17315/10000000000 ∧
    γ + 335*ε*5 = 5255/10000000000 ∧
    γ + 335*ε*17 < 1 ∧ γ + 335*ε*5 < 1 := by
  decide +kernel

#print axioms schur_contraction_constants
end AbrikosovReplay
