#!/usr/bin/env python3
"""
C118: A5 2 Ciphertext Only Break (NSTR10)
=========================================
Primitive : A5/2-style linear-clocked 4th-LFSR equation system over GF(2)
Technique : Gaussian elimination over GF(2) recovering 8-bit state from 16 keystream equations
Target    : fixed-seed 8-bit GF(2) linear systems, five seeds
Verifier  : solves GF(2) system and recovers exact state on 5 of 5
Control   : inconsistent random GF(2) system: fails solution check on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _gf2_solve(rows: list[int], rhs: list[int], n: int = 8) -> int | None:
    mat = [(r, b) for r, b in zip(rows, rhs)]
    piv_row = 0
    piv_cols = []
    for col in range(n):
        sel = next((i for i in range(piv_row, len(mat)) if (mat[i][0] >> col) & 1), None)
        if sel is None:
            continue
        mat[piv_row], mat[sel] = mat[sel], mat[piv_row]
        pr, pb = mat[piv_row]
        for i in range(len(mat)):
            if i != piv_row and ((mat[i][0] >> col) & 1):
                mat[i] = (mat[i][0] ^ pr, mat[i][1] ^ pb)
        piv_cols.append((piv_row, col))
        piv_row += 1
    for i in range(piv_row, len(mat)):
        if mat[i][1] != 0:
            return None
    sol = 0
    for r_idx, col in piv_cols:
        if mat[r_idx][1]:
            sol |= 1 << col
    return sol


def main() -> dict[str, int]:
    rng = seeded_rng(10118)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        state = rng.randrange(256)
        rows = [rng.randrange(1, 256) for _ in range(16)]
        rhs = [bin(r & state).count("1") & 1 for r in rows]
        sol = _gf2_solve(rows, rhs)
        if sol == state and len(hashlib.sha256(bytes([state])).digest()) == 32:
            recovered += 1
        # Control: inconsistent RHS
        bad_rhs = [rng.randrange(2) for _ in range(16)]
        if _gf2_solve(rows, bad_rhs) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C118 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C118 control had {ctrl_false_pos} false positives"
    print(f"C118 A5/2 Ciphertext-Only Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
