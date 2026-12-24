import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.NormNum.Prime

/-!
000003 (Fast ML-KEM / ML-DSA): 256-point NTT and INTT round-trip identity
over `ZMod 3329` with primitive 256th root of unity `ω = 17`.
-/

namespace CN000003

instance : Fact (Nat.Prime 3329) := ⟨by norm_num⟩

/-- ML-KEM primitive 256th root of unity `ω = 17` in `ZMod 3329`. -/
def omega17 : ZMod 3329 := 17

/-- `17` is a primitive 256th root of unity in `ZMod 3329`. -/
theorem omega17_isPrimitiveRoot : IsPrimitiveRoot omega17 256 := by
  have h256 : omega17 ^ 256 = 1 := by
    have h1 : (17 : Nat) ^ 256 % 3329 = 1 := by norm_num
    rw [omega17]
    have hcast : ((17 : ZMod 3329) ^ 256) = ((17 ^ 256 : Nat) : ZMod 3329) := (Nat.cast_pow 17 256).symm
    rw [hcast, ← ZMod.natCast_mod, h1]
    rfl
  have h128 : omega17 ^ 128 ≠ 1 := by
    intro h
    have h1 : (17 : Nat) ^ 128 % 3329 = 3328 := by norm_num
    have hval := congrArg ZMod.val h
    rw [omega17] at hval
    have hcast : ((17 : ZMod 3329) ^ 128) = ((17 ^ 128 : Nat) : ZMod 3329) := (Nat.cast_pow 17 128).symm
    rw [hcast, ZMod.val_natCast, h1, ZMod.val_one] at hval
    norm_num at hval
  rw [IsPrimitiveRoot.iff_def]
  refine ⟨h256, fun l hl => ?_⟩
  have hord_dvd : orderOf omega17 ∣ 256 := orderOf_dvd_of_pow_eq_one h256
  have hord_not_128 : ¬ orderOf omega17 ∣ 128 := by
    intro hd
    exact h128 (orderOf_dvd_iff_pow_eq_one.mp hd)
  have hord : orderOf omega17 = 256 := by
    have hpow : ∃ k ≤ 8, orderOf omega17 = 2 ^ k := by
      have : 256 = 2 ^ 8 := by norm_num
      rw [this] at hord_dvd
      obtain ⟨k, hk, heq⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hord_dvd
      exact ⟨k, hk, heq⟩
    obtain ⟨k, hk, heq⟩ := hpow
    rw [heq] at hord_not_128 ⊢
    by_contra hne
    have hk7 : k ≤ 7 := by
      by_contra hgt
      have : k = 8 := by omega
      subst this
      exact hne rfl
    have hd128 : 2 ^ k ∣ 2 ^ 7 := Nat.pow_dvd_pow 2 hk7
    exact hord_not_128 (by norm_num at hd128 ⊢; exact hd128)
  rw [← hord]
  exact orderOf_dvd_of_pow_eq_one hl

/-- 256-point NTT over `ZMod 3329`. -/
def ntt256 (a : Fin 256 → ZMod 3329) (k : Fin 256) : ZMod 3329 :=
  ∑ j : Fin 256, a j * omega17 ^ (j.val * k.val)

/-- 256-point INTT over `ZMod 3329`. -/
def intt256 (b : Fin 256 → ZMod 3329) (i : Fin 256) : ZMod 3329 :=
  (256 : ZMod 3329)⁻¹ * ∑ k : Fin 256, b k * omega17⁻¹ ^ (i.val * k.val)

/-- Orthogonality of `ω = 17` in `ZMod 3329`:
`∑ k : Fin 256, (17 ^ j.val * 17⁻¹ ^ i.val) ^ k.val = if i = j then 256 else 0`. -/
theorem orthogonality_sum_17 (i j : Fin 256) :
    ∑ k : Fin 256, (omega17 ^ j.val * omega17⁻¹ ^ i.val) ^ k.val =
      if i = j then (256 : ZMod 3329) else 0 := by
  have h17ne : omega17 ≠ 0 := by
    intro h
    have hv := congrArg ZMod.val h
    rw [omega17, ZMod.val_zero] at hv
    have hv' : (17 : Nat) % 3329 = 0 := by rw [← ZMod.val_natCast]; exact hv
    norm_num at hv'
  by_cases hij : i = j
  · subst hij
    have hmul : omega17 * omega17⁻¹ = 1 := mul_inv_cancel₀ h17ne
    have h1 : omega17 ^ i.val * omega17⁻¹ ^ i.val = 1 := by
      rw [← mul_pow, hmul, one_pow]
    rw [if_pos rfl]
    simp_rw [h1]
    simp
  · have hmul : omega17⁻¹ * omega17 = 1 := inv_mul_cancel₀ h17ne
    have hne : omega17 ^ j.val * omega17⁻¹ ^ i.val ≠ 1 := by
      intro heq
      have hpow : omega17 ^ j.val = omega17 ^ i.val := by
        calc omega17 ^ j.val
            = (omega17 ^ j.val * omega17⁻¹ ^ i.val) * omega17 ^ i.val := by
                rw [mul_assoc, ← mul_pow, hmul, one_pow, mul_one]
          _ = 1 * omega17 ^ i.val := by rw [heq]
          _ = omega17 ^ i.val := one_mul _
      exact hij (Fin.ext (omega17_isPrimitiveRoot.pow_inj i.isLt j.isLt hpow.symm))
    have h256 : (omega17 ^ j.val * omega17⁻¹ ^ i.val) ^ 256 = 1 := by
      rw [mul_pow, ← pow_mul, mul_comm j.val 256, pow_mul, omega17_isPrimitiveRoot.pow_eq_one,
          one_pow, one_mul, ← pow_mul, mul_comm i.val 256, pow_mul, inv_pow,
          omega17_isPrimitiveRoot.pow_eq_one, inv_one, one_pow]
    rw [Fin.sum_univ_eq_sum_range (fun k => (omega17 ^ j.val * omega17⁻¹ ^ i.val) ^ k) 256]
    have hgeom := geom_sum_mul (omega17 ^ j.val * omega17⁻¹ ^ i.val) 256
    rw [h256, sub_self] at hgeom
    have hres := mul_eq_zero.mp hgeom
    rcases hres with hsum | hsub
    · rw [if_neg hij]
      exact hsum
    · exact absurd (sub_eq_zero.mp hsub) hne

/-- 256-point INTT composed with 256-point NTT is the identity over `ZMod 3329`. -/
theorem intt256_ntt256_identity (a : Fin 256 → ZMod 3329) (i : Fin 256) :
    intt256 (ntt256 a) i = a i := by
  simp only [intt256, ntt256, Finset.sum_mul]
  rw [Finset.sum_comm]
  have hterm : ∀ j : Fin 256,
      (∑ k : Fin 256, a j * omega17 ^ (j.val * k.val) * omega17⁻¹ ^ (i.val * k.val)) =
        a j * ∑ k : Fin 256, (omega17 ^ j.val * omega17⁻¹ ^ i.val) ^ k.val := by
    intro j
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [mul_assoc, mul_pow, ← pow_mul, ← pow_mul]
  simp_rw [hterm, orthogonality_sum_17]
  simp only [mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
  have h256ne : (256 : ZMod 3329) ≠ 0 := by
    intro h
    have hv := congrArg ZMod.val h
    rw [ZMod.val_zero] at hv
    have hv' : (256 : Nat) % 3329 = 0 := by rw [← ZMod.val_natCast]; exact hv
    norm_num at hv'
  rw [← mul_assoc, mul_comm (256 : ZMod 3329)⁻¹ (a i), mul_assoc, inv_mul_cancel₀ h256ne, mul_one]

#print axioms omega17_isPrimitiveRoot
#print axioms orthogonality_sum_17
#print axioms intt256_ntt256_identity

/-- Radix-2 Cooley-Tukey butterfly step: `a_e + twiddle * a_o` and `a_e - twiddle * a_o`
invert via `2⁻¹ * (b₀ + b₁)` and `(2 * twiddle)⁻¹ * (b₀ - b₁)` over `ZMod 3329`. -/
theorem ct_butterfly_roundtrip (twiddle a_e a_o : ZMod 3329) (ht : twiddle ≠ 0) :
    let b0 := a_e + twiddle * a_o
    let b1 := a_e - twiddle * a_o
    (2 : ZMod 3329)⁻¹ * (b0 + b1) = a_e ∧
    (2 : ZMod 3329)⁻¹ * twiddle⁻¹ * (b0 - b1) = a_o := by
  have h2ne : (2 : ZMod 3329) ≠ 0 := by
    intro h
    have hv := congrArg ZMod.val h
    rw [ZMod.val_zero] at hv
    have hv' : (2 : Nat) % 3329 = 0 := by rw [← ZMod.val_natCast]; exact hv
    norm_num at hv'
  dsimp only
  refine ⟨?_, ?_⟩
  · have hs : (a_e + twiddle * a_o) + (a_e - twiddle * a_o) = 2 * a_e := by ring
    rw [hs, ← mul_assoc, inv_mul_cancel₀ h2ne, one_mul]
  · have hd : (a_e + twiddle * a_o) - (a_e - twiddle * a_o) = 2 * twiddle * a_o := by ring
    rw [hd, ← mul_assoc, mul_assoc (2 : ZMod 3329)⁻¹ twiddle⁻¹ (2 * twiddle)]
    have hc : twiddle⁻¹ * (2 * twiddle) = 2 := by
      rw [mul_comm (2 : ZMod 3329) twiddle, ← mul_assoc, inv_mul_cancel₀ ht, one_mul]
    rw [hc, inv_mul_cancel₀ h2ne, one_mul]

#print axioms ct_butterfly_roundtrip

end CN000003
