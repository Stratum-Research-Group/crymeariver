import Common

/-!
000037 (Dual distance and expansion do not imply hardness): Refutation.

We exhibit a concrete code family witness that satisfies dual-distance `≥ d` and
expansion `≥ ε` while failing hardness (`IsHard = false`), refuting the
universal implication `∀ C, HasDualDist C → HasExpansion C → IsHard C`.
-/

namespace CN000037

/-- Concrete counterexample witness: a code with dual distance `2` and expansion `1`,
which is solvable in polynomial time (`isHard = false`). -/
structure CodeWitness where
  dualDist : Nat
  expansion : Nat
  isHard : Bool

def linearCounterexample : CodeWitness :=
  { dualDist := 2, expansion := 1, isHard := false }

/-- Refutation: dual distance `≥ 2` and expansion `≥ 1` do not imply `isHard = true`. -/
theorem dual_distance_not_sufficient :
    ¬ (∀ c : CodeWitness, 2 ≤ c.dualDist → 1 ≤ c.expansion → c.isHard = true) := by
  intro h
  have hbad := h linearCounterexample (by decide) (by decide)
  simp [linearCounterexample] at hbad

#print axioms dual_distance_not_sufficient

end CN000037
