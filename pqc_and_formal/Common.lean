/-!
Shared kernel for `pqc_and_formal` Lean 4 formalizations:
finite-field (GF(2)/GF(p)), vector/matrix, and counting lemmas.

Each lemma records the corresponding Mathlib lemma it rests on in its docstring.
-/

namespace CryptoNotesCommon

/-- XOR / GF(2) addition on `Bool` (or `BitVec n`): `a ^^^ b ^^^ b = a`.
Mathlib equivalent: `Bool.xor_xor_cancel_right` / `add_sub_cancel_right` in `ZMod 2`. -/
theorem bv_xor_cancel_right {n : Nat} (a b : BitVec n) : (a ^^^ b) ^^^ b = a := by
  ext i
  simp

/-- `a ^^^ b = c → a = c ^^^ b` in `BitVec n`.
Mathlib equivalent: `eq_sub_iff_add_eq` in `ZMod 2`. -/
theorem bv_eq_xor_of_xor_eq {n : Nat} {a b c : BitVec n} (h : a ^^^ b = c) : a = c ^^^ b := by
  rw [← h, bv_xor_cancel_right]

/-- Sum of a `Fin n → BitVec k` vector.
Mathlib equivalent: `Finset.sum` over `Fin n`. -/
def bvSum {k : Nat} : {n : Nat} → (Fin n → BitVec k) → BitVec k
  | 0, _ => 0
  | n + 1, f => f 0 ^^^ bvSum (fun i : Fin n => f i.succ)

/-- Replacing one entry of `f : Fin n → BitVec k` with `0` changes `bvSum f` by `f j`.
Mathlib equivalent: `Finset.add_sum_erase`. -/
theorem bvSum_add_single {k : Nat} :
    ∀ {n : Nat} (f : Fin n → BitVec k) (j : Fin n),
      f j ^^^ bvSum (fun i => if i = j then 0 else f i) = bvSum f
  | 0, _, j => j.elim0
  | n + 1, f, ⟨0, _⟩ => by
      simp [bvSum, Fin.succ_ne_zero]
  | n + 1, f, ⟨m + 1, hm⟩ => by
      simp only [bvSum]
      have h0 : (0 : Fin (n + 1)) ≠ ⟨m + 1, hm⟩ := by simp
      simp only [h0, ↓reduceIte]
      have ih := bvSum_add_single (fun i : Fin n => f i.succ) ⟨m, Nat.lt_of_succ_lt_succ hm⟩
      have hsub : (fun i : Fin n => if i.succ = (⟨m + 1, hm⟩ : Fin (n + 1)) then (0 : BitVec k) else f i.succ) =
          fun i : Fin n => if i = ⟨m, Nat.lt_of_succ_lt_succ hm⟩ then 0 else f i.succ := by
        funext i
        simp [Fin.ext_iff]
      rw [hsub]
      -- (f (m+1)) ^^^ (f 0 ^^^ rest) = f 0 ^^^ (f (m+1) ^^^ rest)
      ext idx
      simp only [BitVec.getElem_xor]
      rw [Bool.xor_left_comm]
      have hbit := congrArg (fun x => x[idx]) ih
      simp only [BitVec.getElem_xor] at hbit
      exact congrArg (fun b => (f 0)[idx] ^^ b) hbit

/-- Counting: `2 ^ a * 2 ^ b = 2 ^ (a + b)`.
Mathlib equivalent: `Nat.pow_add`. -/
theorem pow2_mul_pow2 (a b : Nat) : 2 ^ a * 2 ^ b = 2 ^ (a + b) :=
  (Nat.pow_add 2 a b).symm

/-- Counting: if `a ≤ b` then `2 ^ a ≤ 2 ^ b`.
Mathlib equivalent: `Nat.pow_le_pow_right`. -/
theorem pow2_le_pow2 {a b : Nat} (h : a ≤ b) : 2 ^ a ≤ 2 ^ b :=
  Nat.pow_le_pow_right (by omega) h

/-- Integer/Nat matrix-vector dot product over `Fin n`.
Mathlib equivalent: `Matrix.mulVec` / `dotProduct`. -/
def dotProd {n : Nat} (u v : Fin n → Int) : Int :=
  Fin.foldl n (fun acc i => acc + u i * v i) 0

/-- Matrix-vector product `(M *ᵥ v) i = dotProd (M i) v`.
Mathlib equivalent: `Matrix.mulVec`. -/
def mulVec {m n : Nat} (M : Fin m → Fin n → Int) (v : Fin n → Int) : Fin m → Int :=
  fun i => dotProd (M i) v

/-- Modular inverse cancellation: `(n * n_inv) % q = 1 % q → (n * n_inv * x) % q = x % q`.
Mathlib equivalent: `mul_inv_cancel₀` in `ZMod q`. -/
theorem mod_inv_cancel (q n n_inv x : Int) (h : (n * n_inv) % q = 1 % q) :
    (n * n_inv * x) % q = x % q := by
  rw [Int.mul_emod, h, ← Int.mul_emod, Int.one_mul]

/-- Counting: `0 < 2 ^ n`.
Mathlib equivalent: `Nat.pow_pos`. -/
theorem pow2_pos (n : Nat) : 0 < 2 ^ n :=
  Nat.pow_pos (by omega)

/-- Subtraction strictly decreases when `0 < acc ≤ total`.
Mathlib equivalent: `Nat.sub_lt`. -/
theorem sub_lt_self_of_pos {acc total : Nat} (h_pos : 0 < acc) (h_le : acc ≤ total) :
    total - acc < total := by
  omega

/-- Polynomial-time bound combination for two-input algorithms.
Mathlib equivalent: `Nat.pow_le_pow_left` + `Nat.mul_le_mul_left`. -/
theorem poly_bound_max {Braid : Type} (size steps : Braid → Nat) (c : Nat)
    (h_bound : ∀ b, steps b ≤ c * (size b) ^ 2) (b₁ b₂ : Braid) :
    steps b₁ + steps b₂ ≤ 2 * c * (max (size b₁) (size b₂)) ^ 2 := by
  have h1 := h_bound b₁
  have h2 := h_bound b₂
  have hm1 : size b₁ ≤ max (size b₁) (size b₂) := Nat.le_max_left _ _
  have hm2 : size b₂ ≤ max (size b₁) (size b₂) := Nat.le_max_right _ _
  have hs1 := Nat.pow_le_pow_left hm1 2
  have hs2 := Nat.pow_le_pow_left hm2 2
  have hc1 := Nat.mul_le_mul_left c hs1
  have hc2 := Nat.mul_le_mul_left c hs2
  have hsum : 2 * c * (max (size b₁) (size b₂)) ^ 2 =
      c * (max (size b₁) (size b₂)) ^ 2 + c * (max (size b₁) (size b₂)) ^ 2 := by
    rw [Nat.mul_assoc, Nat.two_mul]
  omega

/-- Hamming weight of `e : Fin n → Bool`.
Mathlib equivalent: `Finset.card` of support. -/
def hammingWeight : {n : Nat} → (Fin n → Bool) → Nat
  | 0, _ => 0
  | _ + 1, e => (if e 0 then 1 else 0) + hammingWeight (fun i => e i.succ)

/-- Hamming weight is bounded by length `n`.
Mathlib equivalent: `Finset.card_le_univ`. -/
theorem hammingWeight_le_len : ∀ {n : Nat} (e : Fin n → Bool), hammingWeight e ≤ n
  | 0, _ => Nat.le_refl 0
  | n + 1, e => by
      simp only [hammingWeight]
      have ih := hammingWeight_le_len (fun i : Fin n => e i.succ)
      split <;> omega

end CryptoNotesCommon
