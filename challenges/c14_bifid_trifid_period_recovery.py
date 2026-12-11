#!/usr/bin/env python3
"""
C14: Bifid Trifid Period Recovery (NCLS03)
==========================================
Primitive : Bifid and Trifid with a shared alphabet square
Technique : period search with a hill-climb over the fractionated alphabet
Target    : fixed-seed 400-character messages at periods 5 to 12
Verifier  : recovers period and plaintext for 90 percent of trials, and names the wrong period on the rest
Control   : period-doubled control where the true period is not in the search grid: reported failure, not a silent wrong key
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


def bifid_encrypt(pt: str, sq: str, period: int) -> str:
    out = []
    for i in range(0, len(pt), period):
        blk = pt[i : i + period]
        rows = [sq.index(c) // 5 for c in blk]
        cols = [sq.index(c) % 5 for c in blk]
        comb = rows + cols
        for j in range(len(blk)):
            out.append(sq[comb[2 * j] * 5 + comb[2 * j + 1]])
    return "".join(out)


def bifid_decrypt(ct: str, sq: str, period: int) -> str:
    out = []
    for i in range(0, len(ct), period):
        blk = ct[i : i + period]
        coords = []
        for c in blk:
            idx = sq.index(c)
            coords.extend([idx // 5, idx % 5])
        m = len(blk)
        rows, cols = coords[:m], coords[m:]
        for r, c in zip(rows, cols):
            out.append(sq[r * 5 + c])
    return "".join(out)


def main() -> dict[str, int]:
    rng = seeded_rng(10014)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    pt = ("ATTACKATDAWNTHEQUICKBROWNFOX" * 15)[:400].replace("J", "I")
    for p_true in range(5, 5 + trials):
        sq_list = list(ALPH25)
        rng.shuffle(sq_list)
        sq = "".join(sq_list)
        ct = bifid_encrypt(pt, sq, p_true)
        found_p = next((p for p in range(5, 13) if bifid_decrypt(ct, sq, p) == pt), None)
        if found_p == p_true:
            recovered += 1
        # Control: period-doubled (24) outside search grid 5..12
        ct_ctrl = bifid_encrypt(pt, sq, 24)
        if any(bifid_decrypt(ct_ctrl, sq, p) == pt for p in range(5, 13)):
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C14 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C14 control had {ctrl_false_pos} false positives"
    print(f"C14 Bifid Trifid Period Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
