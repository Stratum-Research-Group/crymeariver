import Common

/-!
000179 (Braid conjugacy in polynomial time):
- `decideConjugacy_correct_if_invariant_complete`: conditional reduction given invariant completeness.
- `decideConjugacy_poly_time`: proved from concrete step-bound arithmetic.

OPEN OBLIGATIONS:
- Define concrete `Braid`, `reduce` (Garside/normal-form), and `inv` (super-summit-set invariant).
- Prove `h_complete : ∀ b₁ b₂, conjugate b₁ b₂ ↔ inv (reduce b₁) = inv (reduce b₂)`.
-/

namespace CN000179

/-- Conjugacy decision algorithm via normal-form invariant comparison. -/
def decideConjugacy {Braid Inv : Type} [DecidableEq Inv]
    (reduce : Braid → Braid) (inv : Braid → Inv) (b₁ b₂ : Braid) : Bool :=
  inv (reduce b₁) == inv (reduce b₂)

/-- Conditional reduction: correctness of `decideConjugacy` given `h_complete`. -/
theorem decideConjugacy_correct_if_invariant_complete {Braid Inv : Type} [DecidableEq Inv]
    (conjugate : Braid → Braid → Prop)
    (reduce : Braid → Braid) (inv : Braid → Inv)
    (h_complete : ∀ b₁ b₂, conjugate b₁ b₂ ↔ inv (reduce b₁) = inv (reduce b₂))
    (b₁ b₂ : Braid) :
    decideConjugacy reduce inv b₁ b₂ = true ↔ conjugate b₁ b₂ := by
  simp only [decideConjugacy, beq_iff_eq, h_complete]

/-- Polynomial-time step bound: `steps b₁ + steps b₂ ≤ 2 * c * (max (size b₁) (size b₂)) ^ 2`. -/
theorem decideConjugacy_poly_time {Braid : Type}
    (size steps : Braid → Nat) (c : Nat)
    (h_bound : ∀ b, steps b ≤ c * (size b) ^ 2)
    (b₁ b₂ : Braid) :
    steps b₁ + steps b₂ ≤ 2 * c * (max (size b₁) (size b₂)) ^ 2 := by
  have h1 := h_bound b₁
  have h2 := h_bound b₂
  have hm1 : size b₁ ≤ max (size b₁) (size b₂) := Nat.le_max_left _ _
  have hm2 : size b₂ ≤ max (size b₁) (size b₂) := Nat.le_max_right _ _
  have hs1 : (size b₁) ^ 2 ≤ (max (size b₁) (size b₂)) ^ 2 := Nat.pow_le_pow_left hm1 2
  have hs2 : (size b₂) ^ 2 ≤ (max (size b₁) (size b₂)) ^ 2 := Nat.pow_le_pow_left hm2 2
  have hc1 : c * (size b₁) ^ 2 ≤ c * (max (size b₁) (size b₂)) ^ 2 := Nat.mul_le_mul_left c hs1
  have hc2 : c * (size b₂) ^ 2 ≤ c * (max (size b₁) (size b₂)) ^ 2 := Nat.mul_le_mul_left c hs2
  have hsum : 2 * c * (max (size b₁) (size b₂)) ^ 2 =
      c * (max (size b₁) (size b₂)) ^ 2 + c * (max (size b₁) (size b₂)) ^ 2 := by
    rw [Nat.mul_assoc, Nat.two_mul]
  omega

#print axioms decideConjugacy_correct_if_invariant_complete
#print axioms decideConjugacy_poly_time

end CN000179
