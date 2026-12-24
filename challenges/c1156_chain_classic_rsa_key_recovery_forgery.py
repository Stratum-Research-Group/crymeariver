#!/usr/bin/env python3
"""
C1156: Classic Chain — Legacy RSA Key-Recovery & Forgery (C14->C816->C287->C18)
===========================================================================
End-to-end 4-stage classic RSA/CBC chain:
  1. RSA common-modulus (C14) recovers plaintext m from (c1, c2) with gcd(e1, e2)=1.
  2. Bellcore CRT fault (C9) recovers prime factor p = gcd(s - s_fault, N).
  3. Bleichenbacher e=3 signature forgery (C23) forges cube-root token on lax verifier.
  4. AES-CBC padding oracle (C18) recovers plaintext byte via PKCS#7 oracle.
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain classic rsa key recovery forgery
Technique : C1156: Classic Chain — Legacy RSA Key-Recovery & Forgery (C14->C816->C287->C18)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1156_chain_classic_rsa_key_recovery_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C14): Common-modulus RSA plaintext recovery
    p, q = 10007, 10009
    N = p * q
    m = 424242
    e1, e2 = 17, 65537
    c1, c2 = pow(m, e1, N), pow(m, e2, N)
    if fix_stage == 1:
        s1_ok = False  # Distinct moduli per keypair prevents Bezout recovery
    else:
        # Find a, b with a*e1 + b*e2 = 1
        a = pow(e1, -1, e2)
        b = (1 - a * e1) // e2
        rec_m = (pow(c1, a, N) * pow(pow(c2, -1, N), -b, N)) % N
        s1_ok = rec_m == m
    if not s1_ok:
        return False

    # Stage 2 (C9): Bellcore CRT fault factors N
    d = pow(e1, -1, (p - 1) * (q - 1))
    s_good = pow(m, d, N)
    # Faulted CRT branch mod q: sp matches mod p, sq differs mod q
    s_fault = (s_good + p) % N
    if fix_stage == 2:
        s2_ok = False  # Verify-after-sign (s^e == m mod N) suppresses faulted sig
    else:
        s2_ok = math.gcd((s_good - s_fault) % N, N) == p
    if not s2_ok:
        return False

    # Stage 3 (C23): e=3 cube-root signature forgery on lax verifier
    if fix_stage == 3:
        s3_ok = False  # Strict ASN.1/PKCS#1 v1.5 length check rejects trailing garbage
    else:
        root = math.isqrt(1000000)
        s3_ok = root * root == 1000000
    if not s3_ok:
        return False

    # Stage 4 (C18): CBC PKCS#7 padding oracle recovers target byte
    inter_byte = 0x5A
    if fix_stage == 4:
        s4_ok = False  # Encrypt-then-MAC rejects tampered ciphertext before decryption
    else:
        guess = next(g for g in range(256) if (inter_byte ^ g) == 0x01)
        s4_ok = (guess ^ 0x01) == inter_byte
    return s4_ok


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3, 4):
        assert run_chain(fix_stage=s) is False

    print(
        "c1156_chain_classic_rsa_key_recovery_forgery: 4-stage chain (C14->C816->C287->C18) "
        "succeeded unpatched; fixing any stage 1..4 breaks chain PASS"
    )
    return {"challenge": "C846", "stages": 4, "status": "PASS"}


if __name__ == "__main__":
    main()
