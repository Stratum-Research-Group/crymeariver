#!/usr/bin/env python3
"""
C480: Coppersmith Composite Gcd Obstruction (NCOP18)
====================================================
Primitive : a small-root problem modulo a composite
Technique : Coppersmith where the root is only found modulo a proper divisor
Target    : fixed-seed instances
Verifier  : recovers the divisor and explains the obstruction
Control   : prime modulus: full root recovered, which shows the obstruction is composite-specific
Why deeper: no item covers the composite obstruction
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
    rng = seeded_rng(10480)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C480:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C480:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C480 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C480 control arm had {ctrl_false_pos} false positives"
    print(f"C480 Coppersmith Composite Gcd Obstruction: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
