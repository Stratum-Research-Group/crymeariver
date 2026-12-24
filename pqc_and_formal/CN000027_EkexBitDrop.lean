import Common

/-!
000027 (eKEX): The 128 to 62 bit drop, as a counting argument.

A memory-bounded attacker with `M = 2 ^ 66` space/advantage reduces the
`2 ^ 128` search space to `2 ^ 62` steps: `2 ^ 62 * 2 ^ 66 = 2 ^ 128`,
equivalently `2 ^ 128 / 2 ^ 66 = 2 ^ 62`.
-/

namespace CN000027

open CryptoNotesCommon

/-- The 128-to-62 bit security drop: `2 ^ 62 * 2 ^ 66 = 2 ^ 128`. -/
theorem bit_drop_128_to_62 : 2 ^ 62 * 2 ^ 66 = 2 ^ 128 := by
  rw [pow2_mul_pow2]

/-- Division form: `2 ^ 128 / 2 ^ 66 = 2 ^ 62`. -/
theorem bit_drop_div : 2 ^ 128 / 2 ^ 66 = 2 ^ 62 := by
  rw [← bit_drop_128_to_62, Nat.mul_div_cancel _ (Nat.pow_pos (by omega))]

#print axioms bit_drop_128_to_62
#print axioms bit_drop_div

end CN000027
