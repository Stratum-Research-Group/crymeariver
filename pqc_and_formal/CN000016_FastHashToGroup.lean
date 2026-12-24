import Common

/-!
000016 (Fast Hash-to-Group): Conditional reduction — on-curve property given branch soundness.

OPEN OBLIGATIONS:
- Define concrete `curveRHS`, `isExceptional`, `mapRegular`, and `mapExceptional` over `F_p`.
- Prove `h_reg` for the regular SWU branch.
- Prove `h_exc` for the exceptional branch.
-/

namespace CN000016

/-- Conditional reduction: hash-to-curve lands on `y * y = curveRHS x` given `h_reg` and `h_exc`. -/
theorem hash_to_curve_on_curve_if_branches_sound {F : Type}
    (curveRHS : F → F) (mul : F → F → F)
    (isExceptional : F → Bool)
    (mapRegular mapExceptional : F → F × F)
    (h_reg : ∀ u, isExceptional u = false →
      let p := mapRegular u; mul p.2 p.2 = curveRHS p.1)
    (h_exc : ∀ u, isExceptional u = true →
      let p := mapExceptional u; mul p.2 p.2 = curveRHS p.1)
    (u : F) :
    let p := if isExceptional u then mapExceptional u else mapRegular u
    mul p.2 p.2 = curveRHS p.1 := by
  cases h : isExceptional u
  · simp only [Bool.false_eq_true, ↓reduceIte]
    exact h_reg u h
  · simp only [↓reduceIte]
    exact h_exc u h

#print axioms hash_to_curve_on_curve_if_branches_sound

end CN000016
