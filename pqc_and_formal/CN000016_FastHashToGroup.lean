import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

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

#print axioms swu_gx2_eq
#print axioms swu_exceptional_x1_mul

end CN00016
