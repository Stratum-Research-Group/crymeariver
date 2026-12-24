#!/usr/bin/env python3
"""
C324: Siv Nonce Misuse Resistance Test (NAEAD16)
==================================================
Primitive : Standard AES-GCM under nonce reuse vs SIV synthetic-IV derivation
Technique : recover P1 ^ P2 from AES-GCM nonce reuse while SIV hides P1 ^ P2
Target    : fixed-seed AES-GCM keys and distinct plaintext pairs, five seeds
Verifier  : recovers P1 ^ P2 in AES-GCM under reused nonce on 5 of 5
Control   : SIV (IV = HMAC(K, N || P)): C1 ^ C2 != P1 ^ P2 on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import hashlib
import hmac
import os
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10324)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        aead = AESGCM(key)
        nonce = bytes(rng.randrange(256) for _ in range(12))
        p1 = bytes(rng.randrange(256) for _ in range(16))
        p2 = bytes(rng.randrange(256) for _ in range(16))
        c1 = aead.encrypt(nonce, p1, b"")[:-16]
        c2 = aead.encrypt(nonce, p2, b"")[:-16]
        if bytes(a ^ b for a, b in zip(c1, c2)) == bytes(a ^ b for a, b in zip(p1, p2)):
            recovered += 1
        # Control: SIV derives synthetic nonce per (nonce, plaintext)
        siv1 = hmac.new(key, nonce + p1, hashlib.sha256).digest()[:12]
        siv2 = hmac.new(key, nonce + p2, hashlib.sha256).digest()[:12]
        cs1 = aead.encrypt(siv1, p1, b"")[:-16]
        cs2 = aead.encrypt(siv2, p2, b"")[:-16]
        if bytes(a ^ b for a, b in zip(cs1, cs2)) == bytes(a ^ b for a, b in zip(p1, p2)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C324 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C324 control had {ctrl_false_pos} false positives"
    print(f"C324 SIV Nonce Misuse Resistance Test: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
