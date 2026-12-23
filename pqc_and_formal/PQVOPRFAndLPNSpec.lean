/-
  PQ-VOPRF & Sparse-LPN Parity Invariants (crymeariver)
  =====================================================
  Standalone Lean 4 formalization (complete proofs, no axioms) inspired by
  anthropics/crypto-notes (000005-pq-voprf, 000035-sparse-lpn-search-to-decision).
  Models blind-unblind cancellation over Z_q and XOR parity linearity for LPN.
-/

namespace PQVOPRFAndLPN

/-- XOR-based GF(2) inner product for Sparse-LPN parity checks. -/
def gf2Dot (a b : List Bool) : Bool :=
  (a.zip b).foldl (fun acc (x, y) => xor acc (x && y)) false

theorem gf2Dot_nil_left (b : List Bool) : gf2Dot [] b = false := rfl

theorem gf2Dot_nil_right (a : List Bool) : gf2Dot a [] = false := by
  simp [gf2Dot]

/-- Zero noise preserves exact GF(2) parity. -/
theorem lpn_noiseless_exact (y : Bool) : xor y false = y := by
  cases y <;> rfl

/-- Blinding-unblinding cancellation in a multiplicative group mod `q`. -/
theorem blind_unblind_cancel (x r rInv q : Nat) (hq : q > 1)
    (hinv : (r * rInv) % q = 1) :
    (((x * r) % q) * rInv) % q = x % q := by
  have h1 : (((x * r) % q) * rInv) % q = (x * (r * rInv)) % q := by
    rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, Nat.mul_assoc]
  rw [h1, Nat.mul_mod, hinv]
  simp

end PQVOPRFAndLPN
