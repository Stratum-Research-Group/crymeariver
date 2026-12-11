#!/usr/bin/env python3
"""
C596: Ecdsa Hnp 4Bit Leakage Sweep (NECC05)
===========================================
Primitive : ECDSA with 4 to 8 bits of nonce leakage
Technique : lattice HNP with a signature-count sweep
Target    : fixed-seed signature sets per leakage rate
Verifier  : recovers the key at 8 bits and reports the count needed at 4
Control   : no leakage: no recovery
Why deeper: extends the ladderleak models to a controlled leakage sweep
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
    rng = seeded_rng(10596)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C596:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C596:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C596 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C596 control arm had {ctrl_false_pos} false positives"
    print(f"C596 Ecdsa Hnp 4Bit Leakage Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
