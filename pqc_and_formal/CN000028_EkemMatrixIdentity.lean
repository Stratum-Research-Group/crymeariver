import Common

/-!
000028 (eKEM): The receiver's finishing linear algebra, as a matrix identity.

In eKEM, the receiver scrambles the second block of the permuted code with a
secret invertible matrix `M` (having inverse `M_inv`, so `mulVec M_inv (mulVec M v) = v`).
Given a ciphertext block `u₂' = mulVec M u₂`, unscrambling by `M_inv` recovers `u₂`,
so the receiver's agreement check `u₁ = mulVec M_inv u₂'` is equivalent to `u₁ = u₂`.
-/

namespace CN00028

open CryptoNotesCommon

/-- Receiver's finishing linear algebra identity: if `M_inv` is a left inverse of `M`
under `mulVec`, then unscrambling `u₂' = mulVec M u₂` recovers `u₂`, and agreement
with `u₁` holds iff `u₁ = u₂`. -/
theorem receiver_unscramble_iff {m : Nat}
    (M M_inv : Fin m → Fin m → Int)
    (h_inv : ∀ v : Fin m → Int, mulVec M_inv (mulVec M v) = v)
    (u₁ u₂ u₂' : Fin m → Int)
    (h_enc : u₂' = mulVec M u₂) :
    (u₁ = mulVec M_inv u₂') ↔ (u₁ = u₂) := by
  rw [h_enc, h_inv u₂]

#print axioms receiver_unscramble_iff

end CN00028
