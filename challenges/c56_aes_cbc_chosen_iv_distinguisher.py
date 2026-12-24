#!/usr/bin/env python3
"""
C56: AES-CBC Predictable-IV IND-CPA Distinguisher (BEAST-Style)
================================================================
When AES-128-CBC uses a predictable IV (e.g., previous ciphertext block or
incrementing counter), an attacker observing `(IV1, C1 = E_K(P1 ^ IV1))` and
knowing the next `IV2` submits `P2 = P1_guess ^ IV1 ^ IV2`:
- If `P1_guess == P1`, then `P2 ^ IV2 == P1 ^ IV1`, so `C2 == C1`, confirming
  the plaintext guess with 100% certainty (`20/20` distinguished).
- Control: Unpredictable random IVs per message yield `0/20` matches.

Primitive : aes cbc chosen iv distinguisher
Technique : C56: AES-CBC Predictable-IV IND-CPA Distinguisher (BEAST-Style)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c56_aes_cbc_chosen_iv_distinguisher.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def cbc_block(key: bytes, iv: bytes, blk: bytes) -> bytes:
    e = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    return e.update(blk) + e.finalize()


def xor3(a: bytes, b: bytes, c: bytes) -> bytes:
    return bytes(x ^ y ^ z for x, y, z in zip(a, b, c))


def main():
    trials = 20
    distinguished = 0
    rand_iv_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        p1 = b"SECRET=YES_12345"
        iv1 = os.urandom(16)
        c1 = cbc_block(key, iv1, p1)

        # Vulnerable: next IV is predictable (e.g., iv2 = c1, BEAST-style)
        iv2_pred = c1
        p2 = xor3(p1, iv1, iv2_pred)
        c2 = cbc_block(key, iv2_pred, p2)
        if c2 == c1:
            distinguished += 1

        # Control: fresh unpredictable random IV
        iv2_rand = os.urandom(16)
        c2_ctrl = cbc_block(key, iv2_rand, p2)
        if c2_ctrl == c1:
            rand_iv_ctrl += 1

    print(
        f"c56_aes_cbc_chosen_iv_distinguisher: distinguished={distinguished}/{trials}, "
        f"rand_iv_ctrl={rand_iv_ctrl}/{trials}"
    )
    assert distinguished == trials
    assert rand_iv_ctrl == 0
    return {"distinguished": distinguished, "rand_iv_ctrl": rand_iv_ctrl}


if __name__ == "__main__":
    main()
