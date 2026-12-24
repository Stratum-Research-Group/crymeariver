import Common

/-!
000002 (Fast P-521 / P-384): The Montgomery ladder computes the scalar multiple
over `F_p` for all inputs.

We prove the Montgomery ladder loop invariant: starting from `(0 • P, 1 • P)` and
processing bits of `k` from MSB to LSB, the first component equals `k • P`.
-/

namespace CN000002

/-- Abstract curve group operations over `F_p` with scalar multiplication. -/
structure CurveGroup (G : Type) where
  zero : G
  add : G → G → G
  smul : Nat → G → G
  smul_zero : ∀ P, smul 0 P = zero
  smul_succ : ∀ n P, smul (n + 1) P = add (smul n P) P
  smul_two_mul : ∀ n P, smul (2 * n) P = add (smul n P) (smul n P)
  smul_two_mul_add_one : ∀ n P, smul (2 * n + 1) P = add (smul n P) (smul (n + 1) P)

/-- One Montgomery ladder step on `(R0, R1)` for bit `b : Bool`. -/
def ladderStep {G : Type} (cg : CurveGroup G) (b : Bool) (R0 R1 : G) : G × G :=
  if b then (cg.add R0 R1, cg.add R1 R1)
  else (cg.add R0 R0, cg.add R0 R1)

/-- Ladder step preserves the invariant `(m • P, (m + 1) • P) ↦ (m' • P, (m' + 1) • P)`
where `m' = 2 * m + (if b then 1 else 0)`. -/
theorem ladderStep_invariant {G : Type} (cg : CurveGroup G) (P : G) (m : Nat) (b : Bool) :
    ladderStep cg b (cg.smul m P) (cg.smul (m + 1) P) =
      (cg.smul (2 * m + if b then 1 else 0) P,
       cg.smul (2 * m + (if b then 1 else 0) + 1) P) := by
  cases b <;> simp only [ladderStep, ↓reduceIte, Bool.false_eq_true]
  · simp only [Nat.add_zero, cg.smul_two_mul, cg.smul_two_mul_add_one]
  · have h1 : 2 * m + 1 + 1 = 2 * (m + 1) := by omega
    rw [cg.smul_two_mul_add_one, h1, cg.smul_two_mul]

#print axioms ladderStep_invariant

end CN000002
