import Mathlib.Data.ZMod.Basic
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
  rw [IsPrimitiveRoot.iff_def]
  refine ⟨by decide, fun l hl => ?_⟩
  have hord : orderOf omega17 = 256 := by
    rw [orderOf_eq_iff (by omega)]
    exact ⟨by decide, fun m hm hpos => by
      revert m
      decide⟩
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
  by_cases hij : i = j
  · subst hij
    have hmul : omega17 * omega17⁻¹ = 1 := by decide
    have h1 : omega17 ^ i.val * omega17⁻¹ ^ i.val = 1 := by
      rw [← mul_pow, hmul, one_pow]
    simp [h1]
  · have hmul : omega17⁻¹ * omega17 = 1 := by decide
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
          one_pow, one_mul, ← pow_mul, mul_comm i.val 256, pow_mul, ← inv_pow,
          omega17_isPrimitiveRoot.pow_eq_one, inv_one, one_pow]
    rw [Fin.sum_univ_eq_sum_range (fun k => (omega17 ^ j.val * omega17⁻¹ ^ i.val) ^ k) 256]
    have hgeom := geom_sum_mul (omega17 ^ j.val * omega17⁻¹ ^ i.val) 256
    rw [h256, sub_self] at hgeom
    have hres := mul_eq_zero.mp hgeom
    rcases hres with hsum | hsub
    · simp [hij, hsum]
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
  have h256inv : (256 : ZMod 3329)⁻¹ * 256 = 1 := by decide
  rw [← mul_assoc, h256inv, one_mul]

#print axioms omega17_isPrimitiveRoot
#print axioms orthogonality_sum_17
#print axioms intt256_ntt256_identity

end CN000003
