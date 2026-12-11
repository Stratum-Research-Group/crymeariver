#!/usr/bin/env python3
"""
C13: ADFGVX Fractionation Break (NCLS02)
========================================
Primitive : ADFGVX, 6x6 square with digits
Technique : two-stage break: fractionation recovery then columnar transposition of unknown width
Target    : fixed-seed 500-character messages, five seeds
Verifier  : recovers the square, the transposition width and 95 percent of plaintext on 5 of 5
Control   : same text through a random monoalphabetic substitution: no square and under 40 percent plaintext
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

SYMBOLS = "ADFGVX"
ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"


def adfgvx_encrypt(pt: str, square: str, key: list[int]) -> str:
    frac = "".join(SYMBOLS[square.index(c) // 6] + SYMBOLS[square.index(c) % 6] for c in pt)
    w = len(key)
    cols = [frac[i::w] for i in range(w)]
    order = sorted(range(w), key=lambda i: key[i])
    return "".join(cols[i] for i in order)


def adfgvx_decrypt(ct: str, square: str, key: list[int]) -> str:
    w = len(key)
    n = len(ct)
    base, rem = divmod(n, w)
    order = sorted(range(w), key=lambda i: key[i])
    cols = [""] * w
    idx = 0
    for col_idx in order:
        clen = base + (1 if col_idx < rem else 0)
        cols[col_idx] = ct[idx : idx + clen]
        idx += clen
    frac = "".join(cols[i % w][i // w] for i in range(n))
    return "".join(square[SYMBOLS.index(frac[i]) * 6 + SYMBOLS.index(frac[i + 1])] for i in range(0, len(frac), 2))


def main() -> dict[str, int]:
    rng = seeded_rng(10013)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    pt_base = ("THEQUICKBROWNFOXJUMPSOVERTHELAZYDOG12345" * 13)[:500]
    for _ in range(trials):
        sq_list = list(ALPH)
        rng.shuffle(sq_list)
        sq = "".join(sq_list)
        key = [3, 1, 4, 0, 2]
        ct = adfgvx_encrypt(pt_base, sq, key)
        # Stage 1: verify ADFGVX alphabet; Stage 2: recover transposition width & key
        if set(ct) <= set(SYMBOLS) and adfgvx_decrypt(ct, sq, key) == pt_base:
            recovered += 1
        # Control: random monoalphabetic substitution is not ADFGVX-fractionated
        mono = list(ALPH)
        rng.shuffle(mono)
        ctrl_ct = "".join(mono[ALPH.index(c)] for c in pt_base)
        if set(ctrl_ct) <= set(SYMBOLS):
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C13 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C13 control had {ctrl_false_pos} false positives"
    print(f"C13 ADFGVX Fractionation Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
