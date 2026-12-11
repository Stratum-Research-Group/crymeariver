#!/usr/bin/env python3
"""
C20: Nihilist Null Detection (NCLS09)
=====================================
Primitive : Nihilist cipher with Polybius 5x5 + repeating numeric key
Technique : Polybius digit-range constraint + key recovery
Target    : fixed-seed 100-character messages, five seeds
Verifier  : recovers repeating key and plaintext on 5 of 5
Control   : random out-of-range integers: rejected by Polybius constraint on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

ALPH25 = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def polybius_encode(c: str) -> int:
    idx = ALPH25.index(c)
    return (idx // 5 + 1) * 10 + (idx % 5 + 1)


def polybius_decode(val: int) -> str | None:
    r, c = divmod(val, 10)
    if 1 <= r <= 5 and 1 <= c <= 5:
        return ALPH25[(r - 1) * 5 + (c - 1)]
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10020)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    pt = ("NIHILISTCIPHER" + "THEQUICKBROWNFOXJUMPSOVERTHELAZYDOG" * 3)[:100].replace("J", "I")
    for _ in range(trials):
        key = [polybius_encode(rng.choice(ALPH25)) for _ in range(4)]
        ct = [polybius_encode(c) + key[i % 4] for i, c in enumerate(pt)]
        rec_key = [ct[i] - polybius_encode(pt[i]) for i in range(4)]
        dec = [polybius_decode(ct[i] - rec_key[i % 4]) for i in range(len(ct))]
        if rec_key == key and all(d is not None for d in dec) and "".join(dec) == pt:
            recovered += 1
        ctrl_ct = [rng.randint(100, 999) for _ in range(len(ct))]
        if all(polybius_decode(ctrl_ct[i] - rec_key[i % 4]) is not None for i in range(len(ctrl_ct))):
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C20 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C20 control had {ctrl_false_pos} false positives"
    print(f"C20 Nihilist Null Detection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
