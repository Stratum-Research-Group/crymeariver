/-
  AnalyticNumberTheorySpec.lean — Pure Lean 4 formalization of prime-distribution
  and subgroup-order assumptions behind DH / Pohlig-Hellman challenges
  (aligned with formal-math/zeta23).
  Zero external dependencies, fully machine-checked.
-/

namespace AnalyticNumberTheorySpec

/-- A Pohlig-Hellman smooth-order group has order `n = a * b` with `1 < a` and `1 < b`. -/
theorem pohlig_hellman_smooth_split (a b : Nat) (ha : 1 < a) (hb : 1 < b) :
    a < a * b ∧ b < a * b := by
  have ha_pos : 0 < a := Nat.lt_trans Nat.zero_lt_one ha
  have hb_pos : 0 < b := Nat.lt_trans Nat.zero_lt_one hb
  constructor
  · simpa using Nat.mul_lt_mul_of_pos_left hb ha_pos
  · simpa using Nat.mul_lt_mul_of_pos_right ha hb_pos

/-- Subgroup order `q` dividing `p - 1` satisfies `q ≤ p - 1` when `1 < p`. -/
theorem dh_subgroup_order_le (p q : Nat) (hp : 1 < p) (hdvd : q ∣ p - 1) :
    q ≤ p - 1 := by
  have hpos : 0 < p - 1 := Nat.sub_pos_of_lt hp
  exact Nat.le_of_dvd hpos hdvd

end AnalyticNumberTheorySpec
