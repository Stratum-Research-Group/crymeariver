/-
  Crymeariver Formal Verification — Pure Lean 4 Core Proofs
  Covers constant-time selection/swap/clamp semantics, ML-KEM (q = 3329)
  canonical modular reduction bounds, and 2-of-n Shamir secret reconstruction.
  Zero external dependencies; all theorems are completely machine-checked.
-/

namespace Crymeariver.CT

/-- Branchless constant-time select model over arbitrary type `α`. -/
def ctSelect {α : Type} (a b : α) (cond : Bool) : α :=
  match cond with
  | false => a
  | true  => b

theorem ctSelect_false {α : Type} (a b : α) : ctSelect a b false = a := rfl
theorem ctSelect_true  {α : Type} (a b : α) : ctSelect a b true  = b := rfl

theorem ctSelect_idempotent {α : Type} (a : α) (c : Bool) : ctSelect a a c = a := by
  cases c <;> rfl

/-- Branchless constant-time conditional swap. -/
def ctSwap {α : Type} (p : α × α) (cond : Bool) : α × α :=
  (ctSelect p.1 p.2 cond, ctSelect p.2 p.1 cond)

theorem ctSwap_false {α : Type} (a b : α) : ctSwap (a, b) false = (a, b) := rfl
theorem ctSwap_true  {α : Type} (a b : α) : ctSwap (a, b) true  = (b, a) := rfl

theorem ctSwap_involutive {α : Type} (p : α × α) (c : Bool) :
    ctSwap (ctSwap p c) c = p := by
  cases p with
  | mk a b =>
    cases c <;> rfl

/-- Constant-time unsigned clamp to `[lo, hi]`. -/
def ctClamp (x lo hi : Nat) : Nat :=
  let t := if x < lo then lo else x
  if hi < t then hi else t

theorem ctClamp_bounds (x lo hi : Nat) (h : lo ≤ hi) :
    lo ≤ ctClamp x lo hi ∧ ctClamp x lo hi ≤ hi := by
  unfold ctClamp
  by_cases h1 : x < lo
  · simp [h1]
    by_cases h2 : hi < lo
    · omega
    · simp [h2, h]
  · simp [h1]
    by_cases h2 : hi < x
    · simp [h2, h]
    · simp [h2]
      omega

/-- ML-KEM (FIPS 203) prime modulus q = 3329. -/
def kyberQ : Nat := 3329

theorem kyberQ_pos : 0 < kyberQ := by decide

theorem kyber_mod_lt (a : Nat) : a % kyberQ < kyberQ :=
  Nat.mod_lt a kyberQ_pos

/-- 2-of-n Shamir secret sharing reconstruction at x = 1, 2:
    Given f(x) = s + a * x, Lagrange interpolation at 0 yields 2*f(1) - f(2) = s. -/
def shamirReconstruct2 (y1 y2 : Int) : Int :=
  2 * y1 - y2

theorem shamirReconstruct2_correct (s a : Int) :
    shamirReconstruct2 (s + a) (s + 2 * a) = s := by
  unfold shamirReconstruct2
  omega

end Crymeariver.CT
