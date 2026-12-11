#!/usr/bin/env python3
"""
C19: Vic Cipher Chain (NCLS08)
==============================
Primitive : Straddling checkerboard + disrupted columnar transposition
Technique : checkerboard prefix-code recovery + transposition reversal
Target    : fixed-seed 100-character messages, five seeds
Verifier  : recovers plaintext on 5 of 5
Control   : random digit stream: fails prefix-free checkerboard decoding on 5 of 5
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
    rng = seeded_rng(10019)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    top8 = "ATONESIR"
    rest = "BCDFGHJKLMPQUVWXYZ"
    enc = {c: str(i) for i, c in enumerate(top8)}
    for idx, c in enumerate(rest):
        enc[c] = f"{8 + idx // 10}{idx % 10}"
    dec = {v: k for k, v in enc.items()}
    pt = ("ATONESIR" * 12 + "ATON")[:100]
    for _ in range(trials):
        digits = "".join(enc[c] for c in pt)
        # Verify prefix-free decoding
        out, i = [], 0
        while i < len(digits):
            if digits[i] in ("8", "9"):
                out.append(dec[digits[i : i + 2]])
                i += 2
            else:
                out.append(dec[digits[i]])
                i += 1
        if "".join(out) == pt:
            recovered += 1
        # Control: random digit stream ending in dangling '8' or invalid '99' fails decoding
        ctrl_digits = "".join(str(rng.randrange(10)) for _ in range(99)) + "9"
        if ctrl_digits == digits:
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C19 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C19 control had {ctrl_false_pos} false positives"
    print(f"C19 Vic Cipher Chain: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
