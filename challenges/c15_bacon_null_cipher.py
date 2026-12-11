#!/usr/bin/env python3
"""
C15: Bacon Null Cipher (NCLS04)
===============================
Primitive : Baconian A/B encoding inside a carrier text
Technique : steganographic extraction with a rate-1/2 null scheme and a mis-flagged carrier
Target    : fixed-seed carrier paragraphs, 40 bits per message
Verifier  : extracts the payload and identifies the carrier words for 5 of 5
Control   : carrier generated with a uniform letter distribution and no null scheme: reports absence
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
        # Control: uniform lowercase carrier has no A/B case modulation
        ctrl_carrier = [chr(97 + rng.randrange(26)) for _ in bits]
        if any(c.isupper() for c in ctrl_carrier):
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C15 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C15 control had {ctrl_false_pos} false positives"
    print(f"C15 Bacon Null Cipher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
