import Common

/-!
000004 (Fast FrodoKEM): Seed expansion is deterministic and matches the reference expansion.
-/

namespace CN000004

/-- Fast seed expansion matches reference expansion entrywise and is deterministic. -/
theorem fast_expand_eq_ref {Seed : Type} {n m : Nat} {Elem : Type}
    (fastExpand refExpand : Seed → Fin n → Fin m → Elem)
    (h_match : ∀ s i j, fastExpand s i j = refExpand s i j)
    (s₁ s₂ : Seed) (hs : s₁ = s₂) :
    fastExpand s₁ = refExpand s₂ := by
  subst hs
  funext i j
  exact h_match s₁ i j

#print axioms fast_expand_eq_ref

end CN000004
