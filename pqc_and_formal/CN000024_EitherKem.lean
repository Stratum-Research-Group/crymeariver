import Common

/-!
000024 (EitherKEM):
- `eitherkem_mode_correct_if_modes_sound`: conditional reduction given per-mode correctness.
- `error_sampler_bound`: proved from concrete definitions.

OPEN OBLIGATIONS:
- Define concrete `encaps`, `decaps`, and `keyRel` for `000024` EitherKEM.
- Prove `hA : ∀ pk sk, keyRel .modeA pk sk → let (ct, ss) := encaps .modeA pk; decaps .modeA sk ct = ss`.
- Prove `hB : ∀ pk sk, keyRel .modeB pk sk → let (ct, ss) := encaps .modeB pk; decaps .modeB sk ct = ss`.
-/

namespace CN000024

inductive KemMode where
  | modeA
  | modeB
  deriving DecidableEq

/-- Conditional reduction: mode switch correctness given `hA` and `hB`. -/
theorem eitherkem_mode_correct_if_modes_sound {PK SK CT SS : Type}
    (encaps : KemMode → PK → CT × SS)
    (decaps : KemMode → SK → CT → SS)
    (keyRel : KemMode → PK → SK → Prop)
    (hA : ∀ pk sk, keyRel .modeA pk sk →
      let (ct, ss) := encaps .modeA pk; decaps .modeA sk ct = ss)
    (hB : ∀ pk sk, keyRel .modeB pk sk →
      let (ct, ss) := encaps .modeB pk; decaps .modeB sk ct = ss)
    (m : KemMode) (pk : PK) (sk : SK) (hk : keyRel m pk sk) :
    decaps m sk (encaps m pk).1 = (encaps m pk).2 := by
  cases m
  · exact hA pk sk hk
  · exact hB pk sk hk

/-- Error-sampler bound: centered binomial / bounded sampler output `e` satisfies
`e.natAbs ≤ B` when `e = a - b` with `a ≤ B` and `b ≤ B`. -/
theorem error_sampler_bound (a b B : Nat) (ha : a ≤ B) (hb : b ≤ B) :
    ((a : Int) - (b : Int)).natAbs ≤ B := by
  omega

#print axioms eitherkem_mode_correct_if_modes_sound
#print axioms error_sampler_bound

end CN000024
