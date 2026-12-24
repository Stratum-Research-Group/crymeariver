import Common

/-!
000025 (KEM from Constant-Noise LPN): The compression band inequality.

For any modulus `Δ > 0` and value `x : Nat`, the distance from `x` to the nearest
multiple of `Δ` is at most `Δ / 2`: `min (x % Δ) (Δ - x % Δ) ≤ Δ / 2`.
-/

namespace CN000025

/-- Compression band inequality: `min (x % Δ) (Δ - x % Δ) ≤ Δ / 2` for `0 < Δ`. -/
theorem compression_band_ineq (x Δ : Nat) (hΔ : 0 < Δ) :
    min (x % Δ) (Δ - x % Δ) ≤ Δ / 2 := by
  have hmod : x % Δ < Δ := Nat.mod_lt x hΔ
  omega

#print axioms compression_band_ineq

end CN000025
