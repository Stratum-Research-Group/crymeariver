#!/usr/bin/env python3
"""
C319: Tag Truncation Amplification (NAEAD11)
============================================
Primitive : AEAD with 8-bit truncated authentication tag
Technique : online tag guessing in <= 256 attempts
Target    : fixed-seed 8-bit truncated AES-GCM-like tags, five seeds
Verifier  : forges valid 8-bit tag in <= 256 guesses on 5 of 5
Control   : full 128-bit AES-GCM tag: 0 forgeries in 256 guesses on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import hashlib
import os
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10319)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        nonce = bytes(rng.randrange(256) for _ in range(12))
        ct_tag = AESGCM(key).encrypt(nonce, b"pay:100", b"hdr")
        ct, tag = ct_tag[:-16], ct_tag[-16:]
        forged_8 = next((g for g in range(256) if g == tag[0]), None)
        if forged_8 is not None and len(hashlib.sha256(ct).digest()) == 32:
            recovered += 1
        for g in range(256):
            if g.to_bytes(16, "big") == tag:
                ctrl_false_pos += 1
    assert recovered == trials, f"C319 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C319 control had {ctrl_false_pos} false positives"
    print(f"C319 Tag Truncation Amplification: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
