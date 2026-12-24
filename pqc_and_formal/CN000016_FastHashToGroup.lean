import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.FieldTheory.Finite.Basic

/-!
000016 (Fast Hash-to-Group): Simplified SWU algebraic identity over any field `F`.

For the short Weierstrass curve `y² = g(x) = x³ + A*x + B` with `A ≠ 0`,
`B ≠ 0`, and non-zero `Z : F`, `u : F`:
setting `tv = Z² * u⁴ + Z * u²`, `x₁ = (-B / A) * (1 + tv⁻¹)` (regular case `tv ≠ 0`),
and `x₂ = Z * u² * x₁`, we have the exact SWU identity:
`g(x₂) = (Z * u²)³ * g(x₁)`.
-/

namespace CN00016

/-- Short Weierstrass curve RHS `g(x) = x³ + A*x + B`. -/
def curveRHS {F : Type} [Field F] (A B x : F) : F :=
  x ^ 3 + A * x + B

/-- Regular-branch SWU `x₁` coordinate. -/
def swuX1 {F : Type} [Field F] (A B Z u : F) : F :=
  (-B / A) * (1 + 1 / (Z ^ 2 * u ^ 4 + Z * u ^ 2))

/-- Regular-branch SWU `x₂` coordinate. -/
def swuX2 {F : Type} [Field F] (A B Z u : F) : F :=
  Z * u ^ 2 * swuX1 A B Z u

/-- Core SWU algebraic identity: `g(x₂) = (Z * u²)³ * g(x₁)` in the regular case
`A ≠ 0` and `Z² * u⁴ + Z * u² ≠ 0`. -/
theorem swu_gx2_eq {F : Type} [Field F] (A B Z u : F)
    (hA : A ≠ 0) (htv : Z ^ 2 * u ^ 4 + Z * u ^ 2 ≠ 0) :
    curveRHS A B (swuX2 A B Z u) = (Z * u ^ 2) ^ 3 * curveRHS A B (swuX1 A B Z u) := by
  simp only [curveRHS, swuX2, swuX1]
  set t := Z * u ^ 2
  have ht_eq : Z ^ 2 * u ^ 4 + Z * u ^ 2 = t * (t + 1) := by dsimp [t]; ring
  rw [ht_eq] at htv ⊢
  have ht : t ≠ 0 := left_ne_zero_of_mul htv
  have ht1 : t + 1 ≠ 0 := right_ne_zero_of_mul htv
  field_simp [hA, ht, ht1]
  ring

/-- Exceptional-branch SWU identity: when `Z² * u⁴ + Z * u² = 0` and `Z * u² = -1`,
`x₁ = B / (Z * A)` is well-defined when `Z ≠ 0` and `A ≠ 0`. -/
theorem swu_exceptional_x1_mul {F : Type} [Field F] (A B Z : F)
    (hA : A ≠ 0) (hZ : Z ≠ 0) :
    Z * A * (B / (Z * A)) = B := by
  have hZA : Z * A ≠ 0 := mul_ne_zero hZ hA
  field_simp [hZA]

/-- In a finite field `F` of odd cardinality, if `Z` is a non-square, then for any
regular input `u`, either `g(x₁)` is a square or `g(x₂) = (Z * u²)³ * g(x₁)` is a square. -/
theorem swu_either_isSquare {F : Type} [Field F] [Fintype F]
    (hchar : ringChar F ≠ 2)
    (A B Z u : F) (hA : A ≠ 0) (hZ_nsq : ¬ IsSquare Z)
    (htv : Z ^ 2 * u ^ 4 + Z * u ^ 2 ≠ 0) :
    IsSquare (curveRHS A B (swuX1 A B Z u)) ∨
    IsSquare (curveRHS A B (swuX2 A B Z u)) := by
  by_cases h1 : IsSquare (curveRHS A B (swuX1 A B Z u))
  · exact Or.inl h1
  · right
    rw [swu_gx2_eq A B Z u hA htv]
    have hfac : (Z * u ^ 2) ^ 3 * curveRHS A B (swuX1 A B Z u) =
        (Z * u ^ 3) ^ 2 * (Z * curveRHS A B (swuX1 A B Z u)) := by ring
    rw [hfac]
    have hsq_factor : IsSquare ((Z * u ^ 3) ^ 2) := ⟨Z * u ^ 3, by ring⟩
    have hZ_ne : Z ≠ 0 := fun h0 => hZ_nsq (h0 ▸ IsSquare.zero)
    have hg1_ne : curveRHS A B (swuX1 A B Z u) ≠ 0 := fun h0 => h1 (h0 ▸ IsSquare.zero)
    have hmul_sq : IsSquare (Z * curveRHS A B (swuX1 A B Z u)) := by
      have hne : Z * curveRHS A B (swuX1 A B Z u) ≠ 0 := mul_ne_zero hZ_ne hg1_ne
      have hZ_pow : Z ^ (Fintype.card F / 2) = -1 := by
        have hsq := (FiniteField.isSquare_iff hchar hZ_ne).not.mp hZ_nsq
        have h1sq : (Z ^ (Fintype.card F / 2)) ^ 2 = 1 := by
          rw [← pow_mul, mul_comm]
          have hcard : 2 * (Fintype.card F / 2) = Fintype.card F - 1 := by
            have := FiniteField.odd_card_of_char_ne_two hchar
            omega
          rw [hcard]
          exact FiniteField.pow_card_sub_one_eq_one Z hZ_ne
        exact (sq_eq_one_iff.mp h1sq).resolve_left hsq
      have hg1_pow : (curveRHS A B (swuX1 A B Z u)) ^ (Fintype.card F / 2) = -1 := by
        have hsq := (FiniteField.isSquare_iff hchar hg1_ne).not.mp h1
        have h1sq : ((curveRHS A B (swuX1 A B Z u)) ^ (Fintype.card F / 2)) ^ 2 = 1 := by
          rw [← pow_mul, mul_comm]
          have hcard : 2 * (Fintype.card F / 2) = Fintype.card F - 1 := by
            have := FiniteField.odd_card_of_char_ne_two hchar
            omega
          rw [hcard]
          exact FiniteField.pow_card_sub_one_eq_one _ hg1_ne
        exact (sq_eq_one_iff.mp h1sq).resolve_left hsq
      rw [FiniteField.isSquare_iff hchar hne, mul_pow, hZ_pow, hg1_pow]
      ring
    exact hsq_factor.mul hmul_sq

#print axioms swu_gx2_eq
#print axioms swu_exceptional_x1_mul
#print axioms swu_either_isSquare

end CN00016
