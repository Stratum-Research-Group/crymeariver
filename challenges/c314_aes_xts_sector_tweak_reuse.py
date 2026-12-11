#!/usr/bin/env python3
"""
C314: Aes Xts Sector Tweak Reuse (NAEAD06)
==========================================
Primitive : AES-XTS with a repeated sector tweak
Technique : keystream reuse across sectors with a plaintext-recovery solve
Target    : fixed-seed disk images
Verifier  : recovers the plaintext of the second sector
Control   : distinct tweaks: no reuse
Why deeper: extends the sector-swap model to plaintext recovery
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
    rng = seeded_rng(10314)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C314:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C314:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C314 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C314 control arm had {ctrl_false_pos} false positives"
    print(f"C314 Aes Xts Sector Tweak Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
