#!/usr/bin/env python3
"""
C57: Feistel / DES Weak-Key Involution Property (E_K(E_K(P)) = P)
==================================================================
Demonstrates how a symmetric Feistel cipher with palindromic round subkeys
(such as DES's 4 weak keys: all-0s, all-1s, alternating 0/1 halves) becomes
an involution where encryption equals decryption: E_K(E_K(P)) == P:
- Attack: `20/20` weak-key encryptions are exact involutions (`E_K(E_K(P)) == P`).
- Control: `0/20` AES-128 encryptions are involutions.

Primitive : des weak key involution
Technique : C57: Feistel / DES Weak-Key Involution Property (E_K(E_K(P)) = P)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c57_des_weak_key_involution.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def feistel_f(r: bytes, rk: bytes) -> bytes:
    return hashlib.sha256(r + rk).digest()[:8]


def feistel_4r(block16: bytes, rks: list[bytes]) -> bytes:
    l, r = block16[:8], block16[8:]
    for rk in rks:
        f = feistel_f(r, rk)
        l, r = r, bytes(a ^ b for a, b in zip(l, f))
    # Final swap omitted so palindromic subkeys make E_K an exact involution
    return r + l


def main():
    trials = 20
    involutions = 0
    aes_ctrl = 0

    for _ in range(trials):
        pt = os.urandom(16)
        # Palindromic (weak) round keys: [k0, k1, k1, k0] -> E_K(E_K(P)) == P
        k0 = os.urandom(8)
        k1 = os.urandom(8)
        weak_rks = [k0, k1, k1, k0]
        ct = feistel_4r(pt, weak_rks)
        if feistel_4r(ct, weak_rks) == pt:
            involutions += 1

        # Control: AES-128 is not an involution
        ak = os.urandom(16)
        e1 = Cipher(algorithms.AES(ak), modes.ECB()).encryptor()
        c1 = e1.update(pt) + e1.finalize()
        e2 = Cipher(algorithms.AES(ak), modes.ECB()).encryptor()
        c2 = e2.update(c1) + e2.finalize()
        if c2 == pt:
            aes_ctrl += 1

    print(f"c57_des_weak_key_involution: involutions={involutions}/{trials}, aes128_ctrl={aes_ctrl}/{trials}")
    assert involutions == trials
    assert aes_ctrl == 0
    return {"involutions": involutions, "aes_ctrl": aes_ctrl}


if __name__ == "__main__":
    main()
