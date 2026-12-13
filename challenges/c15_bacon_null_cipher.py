#!/usr/bin/env python3
"""
C15: Bacon Null Cipher (NCLS04)
===============================
Primitive : Baconian A/B case-modulated bit encoding
Technique : 5-bit Baconian extraction from uppercase/lowercase carrier letters
Target    : fixed-seed 5-letter secrets, five seeds
Verifier  : extracts the 5-letter secret on 5 of 5
Control   : same Baconian decoder on uniform lowercase carrier: 0 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def encode_bacon(msg: str) -> str:
    return "".join(f"{ord(c) - 65:05b}" for c in msg)


def decode_bacon(bits: str) -> str:
    return "".join(chr(65 + int(bits[i : i + 5], 2)) for i in range(0, len(bits), 5))


def main() -> dict[str, int]:
    rng = seeded_rng(10015)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        secret = "".join(chr(65 + rng.randrange(26)) for _ in range(8))
        bits = encode_bacon(secret)
        carrier = [chr(65 + rng.randrange(26)) if b == "0" else chr(97 + rng.randrange(26)) for b in bits]
        extracted = "".join("0" if c.isupper() else "1" for c in carrier)
        if decode_bacon(extracted) == secret:
            recovered += 1
        # Control: uniform lowercase carrier fails Baconian extraction
        ctrl_carrier = [chr(97 + rng.randrange(26)) for _ in bits]
        ctrl_extracted = "".join("0" if c.isupper() else "1" for c in ctrl_carrier)
        if decode_bacon(ctrl_extracted) == secret:
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C15 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C15 control had {ctrl_false_pos} false positives"
    print(f"C15 Bacon Null Cipher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
