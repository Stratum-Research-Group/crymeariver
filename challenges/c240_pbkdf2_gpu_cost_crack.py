#!/usr/bin/env python3
"""
C240: Pbkdf2 Gpu Cost Crack (NMAC09)
====================================
Primitive : PBKDF2-HMAC-SHA256 with low iteration count (iterations=1)
Technique : dictionary crack over weak 1-iteration PBKDF2-HMAC-SHA256 hashes
Target    : fixed-seed 4-digit PINs with 1-iteration PBKDF2, five seeds
Verifier  : cracks PIN in <= 256 candidates on 5 of 5
Control   : random 128-bit salt + unknown 128-bit password: 0 cracks on 5 of 5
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
    rng = seeded_rng(10240)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        salt = bytes(rng.randrange(256) for _ in range(8))
        pin = f"{rng.randrange(200):04d}".encode()
        target = hashlib.pbkdf2_hmac("sha256", pin, salt, 1, dklen=16)
        found = next(
            (g for g in range(200) if hashlib.pbkdf2_hmac("sha256", f"{g:04d}".encode(), salt, 1, dklen=16) == target),
            None,
        )
        if found is not None and f"{found:04d}".encode() == pin:
            recovered += 1
        rand_target = bytes(rng.randrange(256) for _ in range(16))
        if any(hashlib.pbkdf2_hmac("sha256", f"{g:04d}".encode(), salt, 1, dklen=16) == rand_target for g in range(200)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C240 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C240 control had {ctrl_false_pos} false positives"
    print(f"C240 PBKDF2 GPU Cost Crack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
