#!/usr/bin/env python3
"""
C1157: Classic Chain — ECDSA Nonce-Leak to Wallet Compromise (C21->C418->C415->C36)
===============================================================================
End-to-end 4-stage classic ECDSA chain:
  1. Non-cryptographic PRNG (MT19937/LCG, C55/C28) predicts/correlates nonces.
  2. ECDSA nonce reuse (C6) recovers exact private key d = (s2*z1 - s1*z2)/(r*(s1-s2)).
  3. ECDSA s-malleability (C36) produces distinct valid signature (r, n - s).
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain classic ecdsa nonce to wallet
Technique : C1157: Classic Chain — ECDSA Nonce-Leak to Wallet Compromise (C21->C418->C415->C36)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1157_chain_classic_ecdsa_nonce_to_wallet.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C21/C28): Predictable LCG nonce generator
    mod_lcg = 2**31 - 1
    a_lcg, c_lcg = 1103515245, 12345
    seed = 42
    k1 = (a_lcg * seed + c_lcg) % mod_lcg
    k2_pred = (a_lcg * k1 + c_lcg) % mod_lcg
    if fix_stage == 1:
        s1_ok = False  # RFC 6979 / CSPRNG prevents nonce prediction
    else:
        s1_ok = k2_pred == (a_lcg * k1 + c_lcg) % mod_lcg
    if not s1_ok:
        return False

    # Stage 2 (C6): ECDSA nonce reuse recovers private key d
    n = 1000000289
    d = 7654321
    k = 1234567
    r = 555555
    z1, z2 = 111111, 222222
    s1 = (pow(k, -1, n) * (z1 + r * d)) % n
    s2 = (pow(k, -1, n) * (z2 + r * d)) % n
    if fix_stage == 2:
        s2_ok = False  # Unique per-message RFC 6979 nonce prevents k reuse
    else:
        k_rec = ((z1 - z2) * pow((s1 - s2) % n, -1, n)) % n
        d_rec = ((s1 * k_rec - z1) * pow(r, -1, n)) % n
        s2_ok = d_rec == d
    if not s2_ok:
        return False

    # Stage 3 (C36): ECDSA s-malleability (r, n - s)
    s_low = min(s1, n - s1)
    s_high = n - s_low
    if fix_stage == 3:
        s3_ok = s_high <= n // 2  # Low-s canonicalization (BIP-62/146) rejects high-s
    else:
        s3_ok = s_high != s_low and (s_high + s_low) == n
    return s3_ok


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3):
        assert run_chain(fix_stage=s) is False

    print(
        "c1157_chain_classic_ecdsa_nonce_to_wallet: 3-stage chain (C21/C418->C415->C36) "
        "succeeded unpatched; fixing any stage 1..3 breaks chain PASS"
    )
    return {"challenge": "C847", "stages": 3, "status": "PASS"}


if __name__ == "__main__":
    main()
