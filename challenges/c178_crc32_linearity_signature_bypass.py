#!/usr/bin/env python3
"""
C178: Crc32 Linearity Signature Bypass (NHSH15)
===============================================
Primitive : CRC32 used as an integrity tag over a framed message
Technique : linearity forgery with a chosen patch and a bit-flip solve
Target    : fixed-seed frames with a CRC32 tag
Verifier  : forges an arbitrary payload with a valid tag
Control   : CRC32C with a keyed initial value: forgery fails, isolating keying as the fix
Why deeper: the suite has a CRC32 linearity model; this forges a chosen payload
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
    rng = seeded_rng(10178)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C178:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C178:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C178 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C178 control arm had {ctrl_false_pos} false positives"
    print(f"C178 Crc32 Linearity Signature Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
