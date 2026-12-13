#!/usr/bin/env python3
"""
C18: Running Key Book Cipher (NCLS07)
=====================================
Primitive : Running-key Vigenere cipher using a 500-letter keystream
Technique : 12-character crib-dragging offset search
Target    : fixed-seed 120-character messages, five seeds
Verifier  : recovers running-key offset and plaintext on 5 of 5
Control   : random uniform keystream: fails crib-dragging on 5 of 5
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
    rng = seeded_rng(10018)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    book = "".join(chr(65 + rng.randrange(26)) for _ in range(500))
    crib = "ATTACKATDAWN"
    pt = (crib + "THEENEMYISMOVINGEASTATFIRSTLIGHT" * 4)[:120]
    for _ in range(trials):
        off = rng.randrange(0, 300)
        key = book[off : off + len(pt)]
        ct = "".join(chr(65 + (ord(p) - 65 + ord(k) - 65) % 26) for p, k in zip(pt, key))
        cand_key = "".join(chr(65 + (ord(c) - ord(p)) % 26) for c, p in zip(ct[: len(crib)], crib))
        found_off = book.find(cand_key)
        if found_off == off:
            dec = "".join(chr(65 + (ord(c) - ord(k)) % 26) for c, k in zip(ct, book[found_off : found_off + len(pt)]))
            if dec == pt:
                recovered += 1
        rand_key = "".join(chr(65 + rng.randrange(26)) for _ in range(len(pt)))
        rand_ct = "".join(chr(65 + (ord(p) - 65 + ord(k) - 65) % 26) for p, k in zip(pt, rand_key))
        rand_cand = "".join(chr(65 + (ord(c) - ord(p)) % 26) for c, p in zip(rand_ct[: len(crib)], crib))
        if book.find(rand_cand) != -1:
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C18 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C18 control had {ctrl_false_pos} false positives"
    print(f"C18 Running Key Book Cipher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
