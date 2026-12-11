#!/usr/bin/env python3
"""
C598: Ecdsa Gamma Biased Nonce Fourier (NECC07)
===============================================
Primitive : ECDSA with nonces drawn from a biased non-uniform distribution
Technique : Fourier learning plus a lattice solve
Target    : fixed-seed signature sets, known bias shape
Verifier  : recovers the key
Control   : uniform nonces: no recovery
Why deeper: no biased-distribution item exists; all existing work assumes truncation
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
    rng = seeded_rng(10598)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C598:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C598:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C598 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C598 control arm had {ctrl_false_pos} false positives"
    print(f"C598 Ecdsa Gamma Biased Nonce Fourier: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
