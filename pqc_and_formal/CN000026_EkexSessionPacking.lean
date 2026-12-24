import Common

/-!
000026 (eKEX): Session packing is a well-defined equivalence.

Packing a pair of bounded indices `(a, b) : Fin A × Fin B` (e.g. session/round
coordinates) into `Fin (A * B)` via `a.val * B + b.val` and unpacking via
`(/ B, % B)` is a two-sided inverse (a well-defined equivalence).
-/

namespace CN000026

/-- Pack `(a, b) : Fin A × Fin B` into `Fin (A * B)`. -/
def packSession {A B : Nat} (p : Fin A × Fin B) : Fin (A * B) :=
  ⟨p.1.val * B + p.2.val, by
    have ha : p.1.val + 1 ≤ A := p.1.isLt
    have hb : p.2.val < B := p.2.isLt
    calc p.1.val * B + p.2.val
        < p.1.val * B + B := Nat.add_lt_add_left hb _
      _ = (p.1.val + 1) * B := by rw [Nat.succ_mul]
      _ ≤ A * B := Nat.mul_le_mul_right B ha⟩

/-- Unpack `z : Fin (A * B)` into `Fin A × Fin B`. -/
def unpackSession {A B : Nat} (hB : 0 < B) (z : Fin (A * B)) : Fin A × Fin B :=
  (⟨z.val / B, Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq z.isLt (Nat.mul_comm A B))⟩,
   ⟨z.val % B, Nat.mod_lt z.val hB⟩)

/-- Left inverse: `unpackSession (packSession p) = p`. -/
theorem unpack_pack {A B : Nat} (hB : 0 < B) (p : Fin A × Fin B) :
    unpackSession hB (packSession p) = p := by
  ext
  · simp only [unpackSession, packSession]
    rw [Nat.mul_comm p.1.val B, Nat.mul_add_div hB, Nat.div_eq_of_lt p.2.isLt, Nat.add_zero]
  · simp only [unpackSession, packSession]
    rw [Nat.mul_comm p.1.val B, Nat.mul_add_mod, Nat.mod_eq_of_lt p.2.isLt]

/-- Right inverse: `packSession (unpackSession z) = z`. -/
theorem pack_unpack {A B : Nat} (hB : 0 < B) (z : Fin (A * B)) :
    packSession (unpackSession hB z) = z := by
  ext
  simp only [packSession, unpackSession]
  rw [Nat.mul_comm (z.val / B) B, Nat.div_add_mod]

#print axioms unpack_pack
#print axioms pack_unpack

end CN000026
