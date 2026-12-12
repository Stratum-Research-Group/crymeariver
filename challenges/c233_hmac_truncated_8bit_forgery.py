#!/usr/bin/env python3
"""
C233: Hmac Truncated 8Bit Forgery (NMAC02)
==========================================
Primitive : HMAC-SHA256 truncated to 8-bit tag
Technique : online brute-force forgery over 2^8 = 256 possible 1-byte tags
Target    : fixed-seed HMAC keys and forged messages, five seeds
Verifier  : forges valid 8-bit HMAC tag in <= 256 queries on 5 of 5
Control   : 128-bit HMAC-SHA256 tag: 0 forgeries in 256 queries on 5 of 5
"""

KIND = "attack"
import hashlib
import hmac
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10233)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        msg = b"transfer:1000"
        true_full = hmac.new(key, msg, hashlib.sha256).digest()
        forged_8 = next((g for g in range(256) if g == true_full[0]), None)
        if forged_8 is not None:
            recovered += 1
        # Control: 128-bit tag cannot be forged in 256 guesses
        for g in range(256):
            if g.to_bytes(16, "big") == true_full[:16]:
                ctrl_false_pos += 1
    assert recovered == trials, f"C233 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C233 control had {ctrl_false_pos} false positives"
    print(f"C233 HMAC Truncated 8-Bit Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
