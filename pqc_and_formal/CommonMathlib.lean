import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Algebra.Ring.GeomSum

/-!
Shared Mathlib-backed kernel for `pqc_and_formal/` (`v4.33.1`).
Holds reusable `ZMod p`, `Matrix`, and `IsPrimitiveRoot` lemmas shared by
`CN000003`, `CN000016`, `CN000028`, and future Mathlib-backed proofs.
-/

namespace CryptoNotesMathlib

/-- For any invertible matrix `M` over a field `F`, left-multiplying by `M⁻¹`
cancels left-multiplying by `M`. -/
theorem matrix_unscramble_iff {F : Type} [Field F] {m : Nat}
    (M : Matrix (Fin m) (Fin m) F) (h_unit : IsUnit M.det)
    (u₁ u₂ : Fin m → F) :
    (u₁ = M⁻¹.mulVec (M.mulVec u₂)) ↔ (u₁ = u₂) := by
  rw [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul M h_unit, Matrix.one_mulVec]

/-- Geometric-sum vanishing for any `r ≠ 1` with `r ^ n = 1` over a field `F`. -/
theorem geom_sum_eq_zero_of_pow_eq_one {F : Type} [Field F]
    {r : F} {n : Nat} (hne : r ≠ 1) (hpow : r ^ n = 1) :
    ∑ k ∈ Finset.range n, r ^ k = 0 := by
  have hgeom := geom_sum_mul r n
  rw [hpow, sub_self] at hgeom
  rcases mul_eq_zero.mp hgeom with hsum | hsub
  · exact hsum
  · exact absurd (sub_eq_zero.mp hsub) hne

end CryptoNotesMathlib
