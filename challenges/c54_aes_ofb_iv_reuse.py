#!/usr/bin/env python3
"""
C54: AES-128-OFB IV-Reuse Keystream Recovery
=============================================
OFB mode generates a keystream independent of plaintext. Reusing `(key, iv)`
across two messages `(P1, P2)` yields `C1 ^ C2 = P1 ^ P2`, so knowing `P1`
recovers `P2 = C1 ^ C2 ^ P1` (`20/20` recovered):
- Control: Unique random IV per message defeats keystream recovery (`0/20`).

Primitive : aes ofb iv reuse
Technique : C54: AES-128-OFB IV-Reuse Keystream Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c54_aes_ofb_iv_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

try:
    from cryptography.hazmat.decrepit.ciphers.modes import OFB
except ImportError:
    from cryptography.hazmat.primitives.ciphers.modes import OFB


def ofb_enc(key: bytes, iv: bytes, pt: bytes) -> bytes:
    e = Cipher(algorithms.AES(key), OFB(iv)).encryptor()
    return e.update(pt) + e.finalize()


def xor3(a: bytes, b: bytes, c: bytes) -> bytes:
    return bytes(x ^ y ^ z for x, y, z in zip(a, b, c))


def main():
    trials = 20
    reused_recovered = 0
    unique_ctrl = 0

    for i in range(trials):
        key = os.urandom(16)
        iv1 = os.urandom(16)
        iv2 = os.urandom(16)
        p1 = f"known-header-message-{i:02d}!".encode()
        p2 = f"secret-target-secret-{i:02d}!".encode()

        c1 = ofb_enc(key, iv1, p1)
        c2_reused = ofb_enc(key, iv1, p2)
        if xor3(c1, c2_reused, p1) == p2:
            reused_recovered += 1

        c2_unique = ofb_enc(key, iv2, p2)
        if xor3(c1, c2_unique, p1) == p2:
            unique_ctrl += 1

    print(
        f"c54_aes_ofb_iv_reuse: reused_iv_recovered={reused_recovered}/{trials}, "
        f"unique_iv_ctrl={unique_ctrl}/{trials}"
    )
    assert reused_recovered == trials
    assert unique_ctrl == 0
    return {"reused_recovered": reused_recovered, "unique_ctrl": unique_ctrl}


if __name__ == "__main__":
    main()
