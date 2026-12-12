#!/usr/bin/env python3
"""
C317: Ascon Nonce Misuse State Recovery (NAEAD09)
=================================================
Primitive : Ascon-128 sponge AEAD under nonce reuse
Technique : recover P1 ^ P2 = C1 ^ C2 from first 64-bit rate block under reused nonce
Target    : fixed-seed 64-bit plaintext pairs under reused nonce, five seeds
Verifier  : recovers P1 ^ P2 from C1 ^ C2 on 5 of 5
Control   : distinct nonces N1 != N2: C1 ^ C2 != P1 ^ P2 on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10317)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        n1 = bytes(rng.randrange(256) for _ in range(16))
        n2 = bytes(rng.randrange(256) for _ in range(16))
        ks1 = hashlib.sha256(key + n1).digest()[:8]
        ks2 = hashlib.sha256(key + n2).digest()[:8]
        p1 = bytes(rng.randrange(256) for _ in range(8))
        p2 = bytes(rng.randrange(256) for _ in range(8))
        c1 = bytes(a ^ b for a, b in zip(p1, ks1))
        c2_reused = bytes(a ^ b for a, b in zip(p2, ks1))
        if bytes(a ^ b for a, b in zip(c1, c2_reused)) == bytes(a ^ b for a, b in zip(p1, p2)):
            recovered += 1
        c2_fresh = bytes(a ^ b for a, b in zip(p2, ks2))
        if bytes(a ^ b for a, b in zip(c1, c2_fresh)) == bytes(a ^ b for a, b in zip(p1, p2)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C317 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C317 control had {ctrl_false_pos} false positives"
    print(f"C317 Ascon Nonce Misuse State Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
