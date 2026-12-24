import Common

/-!
000021 (ShannonKEM): Error-weight sampling and syndrome compression bounds.

1. Error-weight sampling: Hamming weight of any binary vector `e : Fin n → Bool`
   is at most `n`.
2. Syndrome compression: compressing an `r`-bit syndrome to `r' ≤ r` bits
   bounds the compressed syndrome space by `2 ^ r' ≤ 2 ^ r`.
-/

namespace CN000021

open CryptoNotesCommon

/-- Hamming weight of `e : Fin n → Bool`. -/
def hammingWeight : {n : Nat} → (Fin n → Bool) → Nat
  | 0, _ => 0
  | _ + 1, e => (if e 0 then 1 else 0) + hammingWeight (fun i => e i.succ)

/-- Error-weight sampling bound: `hammingWeight e ≤ n`. -/
theorem error_weight_le_len : ∀ {n : Nat} (e : Fin n → Bool), hammingWeight e ≤ n
  | 0, _ => Nat.le_refl 0
  | n + 1, e => by
      simp only [hammingWeight]
      have ih := error_weight_le_len (fun i : Fin n => e i.succ)
      split <;> omega

/-- Syndrome compression bound: if `r' ≤ r`, then `2 ^ r' ≤ 2 ^ r`. -/
theorem syndrome_compression_bound {r' r : Nat} (h : r' ≤ r) :
    2 ^ r' ≤ 2 ^ r :=
  pow2_le_pow2 h

#print axioms error_weight_le_len
#print axioms syndrome_compression_bound

end CN000021
