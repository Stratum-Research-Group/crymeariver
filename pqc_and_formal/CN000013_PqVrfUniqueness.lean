import Common

/-!
000013 (PQ-VRF): Conditional reduction — uniqueness given sound verification.

OPEN OBLIGATIONS:
- Define concrete `KeyRel`, `Eval`, and `Verify` for `000013` PQ-VRF.
- Prove `h_sound : ∀ pk sk x y π, keyRel pk sk → verify pk x y π → y = eval sk x`.
-/

namespace CN000013

/-- Conditional reduction: VRF uniqueness given `h_sound`. -/
theorem vrf_uniqueness_if_sound {PK SK X Y Pi : Type}
    (keyRel : PK → SK → Prop)
    (eval : SK → X → Y)
    (verify : PK → X → Y → Pi → Prop)
    (h_sound : ∀ pk sk x y π, keyRel pk sk → verify pk x y π → y = eval sk x)
    (pk : PK) (sk : SK) (hk : keyRel pk sk)
    (x : X) (y₁ y₂ : Y) (π₁ π₂ : Pi)
    (hv₁ : verify pk x y₁ π₁) (hv₂ : verify pk x y₂ π₂) :
    y₁ = y₂ := by
  have h1 := h_sound pk sk x y₁ π₁ hk hv₁
  have h2 := h_sound pk sk x y₂ π₂ hk hv₂
  rw [h1, h2]

#print axioms vrf_uniqueness_if_sound

end CN000013
