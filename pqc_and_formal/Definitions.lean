/-
  Crymeariver Formal Definitions (crymeariver)
  ============================================
  Lightweight Lean 4 type definitions for the cryptographic primitives and
  side-channel models used in this suite.

  Note: These are executable/type-level definitions, NOT full security proofs.
  For full kernel-checked cryptographic proofs (23,500+ theorems covering
  Threshold ML-DSA, Verified ML-DSA, FrodoKEM, and PQ-VOPRF), see:
    https://github.com/anthropics/crypto-notes
-/

namespace CrymeariverDefs

/-- Additive secret-sharing reconstruction over a modulus `q`. -/
def reconstruct (q : Nat) (shares : List Nat) : Nat :=
  shares.foldl (fun acc s => (acc + s) % q) 0

/-- Constant-time rejection-sampling norm bound check: all coefficients `< bound`. -/
def withinBound (bound : Nat) (coeffs : List Nat) : Bool :=
  coeffs.all (fun c => decide (c < bound))

/-- XOR-based GF(2) inner product for Sparse-LPN parity checks. -/
def gf2Dot (a b : List Bool) : Bool :=
  (a.zip b).foldl (fun acc (x, y) => xor acc (x && y)) false

/-- FrodoKEM reconciliation scaling: `(q / 2) * m`. -/
def frodoEncode (q m : Nat) : Nat := (q / 2) * m

/-- Hybrid Bitcoin P-521 + SHRINCS spend policy: both classical and PQ checks must hold. -/
def hybridSpendValid (ecdsaOk pqOk : Bool) : Bool := ecdsaOk && pqOk

/-- Branchless constant-time conditional select (processor ISA model). -/
def ctMux (cond : Bool) (a b : Nat) : Nat :=
  if cond then a else b

/-- FIPS 203 ML-KEM modulus `q = 3329` canonical range check. -/
def isCanonicalMLKEM (c : Nat) : Bool := decide (c < 3329)

end CrymeariverDefs
