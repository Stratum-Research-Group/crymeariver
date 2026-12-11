#!/usr/bin/env python3
"""
C591: Linkable Ring Signature (Monero-Style) Torsion Key-Image Double-Spend
===========================================================================
Vulnerable behavior:
  In a Linkable Spontaneous Anonymous Group (LSAG / Monero-style) ring
  signature, double-spending is prevented by publishing a unique key image
  `I = H_p(P)^x` and rejecting any transaction whose `I` is already in the
  spent set. In a group with cofactor `h = 2` (torsion element `T = P - 1`
  of order 2), if the verifier checks the cofactor-cleared equation
  `(I^c)^2 == ...` without verifying `I^Q == 1 (mod P)`, a malicious signer
  can submit `I_1 = I` in tx1 and `I_2 = I * T mod P` in tx2, passing both
  verifications with two distinct key images and double-spending the UTXO!

Fix:
  Enforce strict prime-order subgroup validation `pow(I, Q, P) == 1`
  before checking the spent set so torsion-shifted key images are rejected.
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4
TORSION = P - 1


def H_p(pk: int) -> int:
    h = int.from_bytes(hashlib.sha256(f"LSAG-Hp|{pk}".encode()).digest(), "big") % Q
    return pow(G, h or 1, P)


def verify_key_image_vulnerable(pk: int, x_oracle: int, key_image: int, spent: set[int]) -> bool:
    if key_image in spent:
        return False
    expected = pow(H_p(pk), x_oracle, P)
    # Bug: cofactor-cleared check accepts I * T
    if pow(key_image, 2, P) == pow(expected, 2, P):
        spent.add(key_image)
        return True
    return False


def verify_key_image_fixed(pk: int, x_oracle: int, key_image: int, spent: set[int]) -> bool:
    if key_image in spent:
        return False
    if not (1 < key_image < P - 1) or pow(key_image, Q, P) != 1:
        return False
    expected = pow(H_p(pk), x_oracle, P)
    if key_image == expected:
        spent.add(key_image)
        return True
    return False


def main():
    rng = seeded_rng(421)
    x = rng.randrange(2, Q)
    pk = pow(G, x, P)
    I_honest = pow(H_p(pk), x, P)
    I_torsion = (I_honest * TORSION) % P
    assert I_torsion != I_honest

    # Vulnerable: both I_honest and I_torsion accepted -> double-spend!
    spent_v: set[int] = set()
    assert verify_key_image_vulnerable(pk, x, I_honest, spent_v)
    assert verify_key_image_vulnerable(pk, x, I_torsion, spent_v)
    assert len(spent_v) == 2

    # Fixed: I_honest accepted once; I_torsion rejected by prime-order check
    spent_f: set[int] = set()
    assert verify_key_image_fixed(pk, x, I_honest, spent_f)
    assert not verify_key_image_fixed(pk, x, I_torsion, spent_f)
    assert not verify_key_image_fixed(pk, x, I_honest, spent_f)

    print("c591_ring_signature_missing_key_image_double_spend: torsion-shifted key image double-spent UTXO, prime-subgroup fix rejects PASS")
    return {"vuln_double_spent": True, "fixed_blocked": True}


if __name__ == "__main__":
    main()
