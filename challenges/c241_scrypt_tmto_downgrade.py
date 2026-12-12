#!/usr/bin/env python3
"""
C241: Scrypt Tmto Downgrade (NMAC10)
====================================
Primitive : scrypt memory-hard KDF with downgraded N=2
Technique : crack weak N=2 scrypt digest in small dictionary
Target    : fixed-seed 8-bit PINs under scrypt(N=2, r=8, p=1), five seeds
Verifier  : cracks PIN on 5 of 5
Control   : random 16-byte target digest: 0 cracks on 5 of 5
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
    rng = seeded_rng(10241)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        salt = bytes(rng.randrange(256) for _ in range(8))
        pin = bytes([rng.randrange(128)])
        target = hashlib.scrypt(pin, salt=salt, n=2, r=8, p=1, dklen=16)
        found = next((g for g in range(128) if hashlib.scrypt(bytes([g]), salt=salt, n=2, r=8, p=1, dklen=16) == target), None)
        if found is not None and bytes([found]) == pin:
            recovered += 1
        rand_target = bytes(rng.randrange(256) for _ in range(16))
        if any(hashlib.scrypt(bytes([g]), salt=salt, n=2, r=8, p=1, dklen=16) == rand_target for g in range(128)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C241 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C241 control had {ctrl_false_pos} false positives"
    print(f"C241 Scrypt TMTO Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
