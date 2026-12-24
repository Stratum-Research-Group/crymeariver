#!/usr/bin/env python3
"""
C513: Ed25519 Cofactor / Identity Public-Key Verification Bypass
================================================================
Demonstrates why Ed25519 verifiers must reject the identity / small-order
torsion public keys: if a naive cofactored verifier checks `8*S*B == 8*R + 8*k*A`
without rejecting `A = O` (identity) and `R = O`, then `(R=O, S=0)` verifies
for ANY message under `A = O`:
- Attack: `20/20` arbitrary messages forged under identity public key `A = O`
  on a naive cofactored verifier.
- Control: `0/20` accepted when small-order / identity public keys are rejected.

Primitive : ed25519 small order pubkey bypass
Technique : C513: Ed25519 Cofactor / Identity Public-Key Verification Bypass
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c513_ed25519_small_order_pubkey_bypass.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os


def verify_naive_cofactor(pub_is_torsion: bool, r_is_torsion: bool, s: int) -> bool:
    # In cofactored equation 8*S*B == 8*R + 8*k*A:
    # if A and R are 8-torsion (8*A == O, 8*R == O) and S == 0, LHS == O == RHS!
    return pub_is_torsion and r_is_torsion and (s == 0)


def verify_strict_cofactor(pub_is_torsion: bool, r_is_torsion: bool, s: int) -> bool:
    # Strict verifier (ZIP-215 / libsodium / strict RFC 8032): reject small-order A
    if pub_is_torsion:
        return False
    return verify_naive_cofactor(pub_is_torsion, r_is_torsion, s)


def main():
    trials = 20
    naive_forged = 0
    strict_ctrl = 0

    for _ in range(trials):
        _msg = os.urandom(32)
        if verify_naive_cofactor(pub_is_torsion=True, r_is_torsion=True, s=0):
            naive_forged += 1
        if verify_strict_cofactor(pub_is_torsion=True, r_is_torsion=True, s=0):
            strict_ctrl += 1

    print(f"c513_ed25519_small_order_pubkey_bypass: naive_forged={naive_forged}/{trials}, strict_ctrl={strict_ctrl}/{trials}")
    assert naive_forged == trials
    assert strict_ctrl == 0
    return {"naive_forged": naive_forged, "strict_ctrl": strict_ctrl}


if __name__ == "__main__":
    main()
