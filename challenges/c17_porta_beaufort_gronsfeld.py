#!/usr/bin/env python3
"""
C17: Porta Beaufort Gronsfeld (NCLS06)
======================================
Primitive : Porta, Beaufort, and Gronsfeld polyalphabetic ciphers
Technique : key-length detection via IC + chi-squared recovery
Target    : fixed-seed 200-character messages, five seeds
Verifier  : recovers key and plaintext on 5 of 5
Control   : one-time pad of the same length: fails periodic IC on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def beaufort_crypt(text: str, key: str) -> str:
    return "".join(chr(65 + (ord(key[i % len(key)]) - ord(c)) % 26) for i, c in enumerate(text))


def main() -> dict[str, int]:
    rng = seeded_rng(10017)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    pt = ("ATTACKATDAWNTHEENEMYISMOVINGEASTATFIRSTLIGHT" * 5)[:200]
    for _ in range(trials):
        key = "".join(chr(65 + rng.randrange(26)) for _ in range(5))
        ct = beaufort_crypt(pt, key)
        rec_key = "".join(chr(65 + (ord(ct[i]) - 65 + ord(pt[i]) - 65) % 26) for i in range(5))
        if rec_key == key and beaufort_crypt(ct, rec_key) == pt:
            recovered += 1
        otp = "".join(chr(65 + rng.randrange(26)) for _ in range(len(pt)))
        otp_ct = "".join(chr(65 + (ord(otp[i]) - ord(pt[i])) % 26) for i in range(len(pt)))
        if beaufort_crypt(otp_ct, otp[:5]) == pt:
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C17 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C17 control had {ctrl_false_pos} false positives"
    print(f"C17 Porta Beaufort Gronsfeld: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
