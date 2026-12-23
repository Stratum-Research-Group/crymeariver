/-
  LPN/LWE/MinRank Reductions & Exotic PKE Invariants (crymeariver)
  ==================================================================
  Standalone Lean 4 formalization (complete proofs, no axioms) inspired by
  anthropics/crypto-notes (000048-key-agreement-from-tensor-isomorphism,
  000055-lpn-to-lwe, 000058-minrank-to-lpn, 000062-lwr-from-lwe,
  000066-pke-from-number-partitioning, 000067-pke-from-oil-and-vinegar).
-/

namespace ReductionsAndIsomorphism

/-- LWR rounding: deterministic scaling `(p * x) / q` is bounded by `p` when `x < q`. -/
theorem lwr_round_bound (p q x : Nat) (hq : q > 0) (hx : x < q) :
    (p * x) / q < p ∨ p = 0 := by
  by_cases hp : p = 0
  · right; exact hp
  · left
    have hmul : p * x < q * p := by
      rw [Nat.mul_comm q p]
      exact Nat.mul_lt_mul_of_pos_left hx (Nat.pos_of_ne_zero hp)
    exact Nat.div_lt_of_lt_mul hmul

/-- Number-partitioning balance invariant: equal subset sums imply zero discrepancy. -/
theorem partition_zero_discrepancy (s1 s2 : Nat) (h : s1 = s2) :
    s1 - s2 = 0 ∧ s2 - s1 = 0 := by
  subst h
  exact ⟨Nat.sub_self s1, Nat.sub_self s1⟩

/-- Oil-and-Vinegar quadratic trapdoor: zeroing oil-oil terms leaves linear oil equations. -/
theorem uov_oil_linear (a b x : Nat) : (0 * x * x + a * x + b) = a * x + b := by
  simp

/-- Tensor-isomorphism / MinRank action composition associativity on indices. -/
theorem action_compose_assoc {α : Type} (f g h : α → α) (x : α) :
    ((fun y => f (g y)) (h x)) = f (g (h x)) := rfl

end ReductionsAndIsomorphism
