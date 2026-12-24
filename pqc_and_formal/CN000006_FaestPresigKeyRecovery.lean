import Common

/-!
000006 (FAEST): Two openings of one presignature recover the signing key.

A presignature commits to `N` leaves `R : Fin N → BitVec k`, forms `u = bvSum R`,
and publishes `d = w ^^^ u` where `w` is the signing key.
An opening for challenge `Δ : Fin N` reveals `R j` for all `j ≠ Δ`.
Given two openings for distinct challenges `Δ₁ ≠ Δ₂`, every leaf `R j` is
determined, hence `u = bvSum R` is determined, and `w = d ^^^ u` is recovered.
-/

namespace CN000006

open CryptoNotesCommon

/-- Reconstruct leaf `j` from two openings `open1` (at `Δ₁`) and `open2` (at `Δ₂`). -/
def reconstructLeaf {N k : Nat} (Δ₁ : Fin N)
    (open1 open2 : Fin N → BitVec k) (j : Fin N) : BitVec k :=
  if j = Δ₁ then open2 j else open1 j

/-- Two openings of one presignature for distinct challenges `Δ₁ ≠ Δ₂`
recover the signing key `w = d ^^^ bvSum (reconstructLeaf Δ₁ open1 open2)`. -/
theorem two_openings_recover_key {N k : Nat}
    (R : Fin N → BitVec k) (w d : BitVec k)
    (Δ₁ Δ₂ : Fin N) (h_distinct : Δ₁ ≠ Δ₂)
    (open1 open2 : Fin N → BitVec k)
    (h1 : ∀ j, j ≠ Δ₁ → open1 j = R j)
    (h2 : ∀ j, j ≠ Δ₂ → open2 j = R j)
    (hd : d = w ^^^ bvSum R) :
    d ^^^ bvSum (reconstructLeaf Δ₁ open1 open2) = w := by
  have hR : reconstructLeaf Δ₁ open1 open2 = R := by
    funext j
    simp only [reconstructLeaf]
    split
    · rename_i hj
      rw [hj]
      exact h2 Δ₁ h_distinct
    · rename_i hj
      exact h1 j hj
  rw [hR, hd]
  exact bv_xor_cancel_right w (bvSum R)

#print axioms two_openings_recover_key

end CN000006
