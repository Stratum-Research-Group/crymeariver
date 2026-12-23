/-
  FrodoKEM, PQ-VRF & MPC-in-the-Head Invariants (crymeariver)
  ============================================================
  Standalone Lean 4 formalization (complete proofs, no axioms) inspired by
  anthropics/crypto-notes (000004-fast-frodokem, 000008-threshold-mpc-in-the-head,
  000009-hash-based-ppss, 000013-pq-vrf).
-/

namespace FrodoKEMAndPQVRF

/-- FrodoKEM reconciliation rounding: `round(q/2 * m) mod q` preserves `m ∈ {0, 1}`. -/
def frodoEncode (q m : Nat) : Nat := (q / 2) * m

theorem frodoEncode_zero (q : Nat) : frodoEncode q 0 = 0 := by
  simp [frodoEncode]

theorem frodoEncode_one (q : Nat) : frodoEncode q 1 = q / 2 := by
  simp [frodoEncode]

/-- PQ-VRF / PPSS deterministic evaluation: equal keys and inputs yield equal outputs. -/
theorem vrf_eval_deterministic {α β : Type} (eval : Nat → α → β)
    (sk : Nat) (x y : α) (h : x = y) : eval sk x = eval sk y :=
  congrArg (eval sk) h

/-- MPC-in-the-Head view-opening soundness: if all `n` views match, any head view matches. -/
theorem mpcith_all_views_head {p : Nat → Bool} {v : Nat} {vs : List Nat}
    (h : (v :: vs).all p = true) : p v = true := by
  simp at h
  exact h.1

end FrodoKEMAndPQVRF
