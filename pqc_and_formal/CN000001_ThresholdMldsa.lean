import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Tactic.NormNum.Prime

/-!
000001 (Threshold ML-DSA):
1. Concrete Shamir/Lagrange interpolation over `ZMod 8380417` (the ML-DSA prime `q`):
   any `t` distinct evaluation points reconstruct the degree `< t` secret polynomial `f`,
   and in particular recover `f.eval 0`.
2. Counting attack: each rejection eliminates `rejected > 0` candidates from `total`,
   strictly shrinking the surviving candidate space (`total - rejected < total`).
-/

namespace CN000001

instance : Fact (Nat.Prime 8380417) := ⟨by norm_num⟩

/-- Any `t` shares at distinct points `v : Fin t → ZMod 8380417` reconstruct the
secret `f.eval 0` of any polynomial `f` with `f.natDegree < t` via `Lagrange.interpolate`. -/
theorem t_shares_reconstruct_lagrange {t : Nat}
    (s : Finset (Fin t)) (v : Fin t → ZMod 8380417)
    (h_inj : Set.InjOn v s)
    (f : Polynomial (ZMod 8380417))
    (h_deg : f.degree < (s.card : WithBot Nat)) :
    (Lagrange.interpolate s v (fun i => f.eval (v i))).eval 0 = f.eval 0 := by
  have heq : Lagrange.interpolate s v (fun i => f.eval (v i)) = f :=
    (Lagrange.eq_interpolate_of_eval_eq (fun i => f.eval (v i)) h_inj h_deg (fun _ _ => rfl)).symm
  rw [heq]

/-- Counting attack: one rejection of `rejected > 0` candidates out of `total`
strictly reduces the remaining candidate count. -/
theorem rejection_leaks_candidates {rejected total : Nat}
    (h_pos : 0 < rejected) (h_le : rejected ≤ total) :
    total - rejected < total := by
  omega

#print axioms t_shares_reconstruct_lagrange
#print axioms rejection_leaks_candidates

end CN000001
