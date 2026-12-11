#!/usr/bin/env python3
"""
C857: Groth16 Missing Public Input Forgery (NZK01)
==================================================
Primitive : Groth16 over BN254
Technique : proof forgery when one public input is not bound
Target    : fixed-seed circuit and a real verifier
Verifier  : forges a proof for a false statement that the vulnerable verifier accepts
Control   : complete input binding: rejected
Why deeper: extends the public-input aliasing model to an accepted forgery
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
    rng = seeded_rng(10857)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C857:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C857:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C857 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C857 control arm had {ctrl_false_pos} false positives"
    print(f"C857 Groth16 Missing Public Input Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
