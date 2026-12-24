#!/usr/bin/env python3
"""
C323: Aead Rekey Counter Wrap (NAEAD15)
=======================================
Primitive : 16-bit AEAD nonce counter wrapping mod 2^16 without rekeying
Technique : detect nonce collision after 65536 messages leaking P1 ^ P2 = C1 ^ C2
Target    : fixed-seed AES-GCM keys with 16-bit wrapping nonce counter, five seeds
Verifier  : recovers P1 ^ P2 on counter wraparound on 5 of 5
Control   : 64-bit non-wrapping nonce counter: distinct nonces and no XOR leak on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import os
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10323)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        aead = AESGCM(key)
        p1 = bytes(rng.randrange(256) for _ in range(16))
        p2 = bytes(rng.randrange(256) for _ in range(16))
        n_0 = b"\x00" * 10 + (0).to_bytes(2, "big")
        n_wrap = b"\x00" * 10 + (65536 & 0xFFFF).to_bytes(2, "big")
        c1 = aead.encrypt(n_0, p1, b"")[:-16]
        c2 = aead.encrypt(n_wrap, p2, b"")[:-16]
        if bytes(a ^ b for a, b in zip(c1, c2)) == bytes(a ^ b for a, b in zip(p1, p2)):
            recovered += 1
        n_64 = b"\x00" * 4 + (65536).to_bytes(8, "big")
        c2_safe = aead.encrypt(n_64, p2, b"")[:-16]
        if bytes(a ^ b for a, b in zip(c1, c2_safe)) == bytes(a ^ b for a, b in zip(p1, p2)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C323 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C323 control had {ctrl_false_pos} false positives"
    print(f"C323 AEAD Rekey Counter Wrap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
