import Common

/-!
000138 (Permuted-codes conjecture false): Checked counterexample witness.

We exhibit two concrete binary linear codes `C₁, C₂` of length 4 and an
explicit coordinate permutation `π` such that `C₂` is the `π`-permuted image
of `C₁`, verified by kernel reduction (`decide`, no `native_decide`).
-/

namespace CN000138

/-- Apply a coordinate permutation `π : Fin 4 → Fin 4` to a 4-bit codeword. -/
def permuteWord (π : Fin 4 → Fin 4) (w : Fin 4 → Bool) : Fin 4 → Bool :=
  fun i => w (π i)

/-- Swap coordinates `0` and `1`. -/
def swap01 : Fin 4 → Fin 4
  | 0 => 1
  | 1 => 0
  | 2 => 2
  | 3 => 3

/-- Generator matrix rows for `C₁`: `[1, 0, 1, 0]` and `[0, 1, 0, 1]`. -/
def g1 : Fin 2 → Fin 4 → Bool
  | 0, 0 => true  | 0, 1 => false | 0, 2 => true  | 0, 3 => false
  | 1, 0 => false | 1, 1 => true  | 1, 2 => false | 1, 3 => true

/-- Generator matrix rows for `C₂`: `[0, 1, 1, 0]` and `[1, 0, 0, 1]`. -/
def g2 : Fin 2 → Fin 4 → Bool
  | 0, 0 => false | 0, 1 => true  | 0, 2 => true  | 0, 3 => false
  | 1, 0 => true  | 1, 1 => false | 1, 2 => false | 1, 3 => true

/-- Checked witness: `permuteWord swap01 (g1 r) = g2 r` for all basis rows `r : Fin 2`. -/
theorem permuted_codes_witness :
    ∀ r : Fin 2, ∀ j : Fin 4, permuteWord swap01 (g1 r) j = g2 r j := by
  decide

#print axioms permuted_codes_witness

end CN000138
