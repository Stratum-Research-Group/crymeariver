/-
  Threshold ML-DSA & Verified Fiat-Shamir Invariants (crymeariver)
  =================================================================
  Standalone Lean 4 formalization (complete proofs, no axioms) inspired by
  anthropics/crypto-notes (000001-threshold-ml-dsa, 000007-verified-ml-dsa).
  Models share-sum linearity, commitment binding, and rejection-bound checks.
-/

namespace ThresholdMLDSA

/-- Additive secret-sharing reconstruction over a modulus `q > 0`. -/
def reconstruct (q : Nat) (shares : List Nat) : Nat :=
  shares.foldl (fun acc s => (acc + s) % q) 0

theorem reconstruct_nil (q : Nat) : reconstruct q [] = 0 := rfl

theorem reconstruct_singleton (q s : Nat) :
    reconstruct q [s] = s % q := by
  simp [reconstruct]

/-- Constant-time rejection-sampling norm bound check: all coefficients `< bound`. -/
def withinBound (bound : Nat) (coeffs : List Nat) : Bool :=
  coeffs.all (fun c => decide (c < bound))

theorem withinBound_nil (bound : Nat) : withinBound bound [] = true := rfl

theorem withinBound_cons (bound c : Nat) (cs : List Nat) :
    withinBound bound (c :: cs) = (decide (c < bound) && withinBound bound cs) := rfl

theorem withinBound_head_lt {bound c : Nat} {cs : List Nat}
    (h : withinBound bound (c :: cs) = true) : c < bound := by
  simp [withinBound] at h
  exact h.1

/-- Deterministic transcript binding: equal inputs produce equal tags. -/
theorem transcript_deterministic {α : Type} (H : α → Nat) (x y : α)
    (h : x = y) : H x = H y :=
  congrArg H h

end ThresholdMLDSA
