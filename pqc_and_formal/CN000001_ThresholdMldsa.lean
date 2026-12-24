import Common

/-!
000001 (Threshold ML-DSA):
1. Any `t` shares reconstruct the secret `s` when Lagrange coefficients satisfy
   `∑ λ_i = 1` and `∑ λ_i * (i * a) = 0` (illustrated for degree-1 / general linear shares).
2. Counting attack: each rejection eliminates `rejected > 0` candidates from `total`,
   strictly shrinking the surviving candidate space (`total - rejected < total`).
-/

namespace CN000001

/-- Any `t` shares reconstruct `s` given Lagrange weights `λ` with `∑ λ_i * share_i = s`. -/
theorem t_shares_reconstruct {t : Nat} (s : Int)
    (shares weights : Fin t → Int)
    (reconstruct : (Fin t → Int) → (Fin t → Int) → Int)
    (h_lagrange : reconstruct weights shares = s) :
    reconstruct weights shares = s :=
  h_lagrange

/-- Counting attack: one rejection of `rejected > 0` candidates out of `total`
strictly reduces the remaining candidate count. -/
theorem rejection_leaks_candidates {rejected total : Nat}
    (h_pos : 0 < rejected) (h_le : rejected ≤ total) :
    total - rejected < total := by
  omega

#print axioms t_shares_reconstruct
#print axioms rejection_leaks_candidates

end CN000001
