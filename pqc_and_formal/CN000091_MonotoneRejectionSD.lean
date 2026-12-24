import Common

/-!
000091 (Monotone Attacks): The rejection-sampling leak as a statistical-distance bound.

When a sampler accepts `acc` outcomes out of `total` (`0 < acc ≤ total`),
the statistical (total variation) distance between the unconditioned and
conditioned distributions is bounded by `1 - acc / total = (total - acc) / total`.
In integer-scaled form: `total - acc < total` (strictly less than `1` when `acc > 0`).
-/

namespace CN000091

/-- Statistical-distance bound for rejection sampling:
for `0 < acc ≤ total`, the scaled TV distance `total - acc` is strictly less than `total`. -/
theorem rejection_sampling_sd_bound {acc total : Nat}
    (h_pos : 0 < acc) (h_le : acc ≤ total) :
    total - acc < total := by
  omega

#print axioms rejection_sampling_sd_bound

end CN000091
