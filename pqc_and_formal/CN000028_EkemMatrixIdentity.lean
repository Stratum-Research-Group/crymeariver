import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic.NormNum.Prime

/-!
000028 (eKEM): The receiver's finishing linear algebra, as a matrix identity
over `ZMod 37` (the actual eKEM field) using `Mathlib`'s `Matrix.mulVec` and `IsUnit`.
-/

namespace CN00028

instance : Fact (Nat.Prime 37) := ⟨by norm_num⟩

/-- Receiver's finishing linear algebra identity over `ZMod 37`:
for any invertible matrix `M : Matrix (Fin m) (Fin m) (ZMod 37)` (`IsUnit M.det`),
unscrambling `u₂' = M.mulVec u₂` with `M⁻¹` recovers `u₂`, so agreement with `u₁`
holds iff `u₁ = u₂`. -/
theorem receiver_unscramble_iff {m : Nat}
    (M : Matrix (Fin m) (Fin m) (ZMod 37))
    (h_unit : IsUnit M.det)
    (u₁ u₂ : Fin m → ZMod 37) :
    (u₁ = M⁻¹.mulVec (M.mulVec u₂)) ↔ (u₁ = u₂) := by
  rw [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul M h_unit, Matrix.one_mulVec]

#print axioms receiver_unscramble_iff

end CN00028
