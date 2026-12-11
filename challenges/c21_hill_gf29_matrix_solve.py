#!/usr/bin/env python3
"""
C21: Hill Gf29 Matrix Solve (NCLS10)
===================================
Primitive : 2x2 Hill cipher over GF(29)
Technique : known-plaintext matrix inversion over GF(29)
Target    : fixed-seed invertible 2x2 matrices mod 29, five seeds
Verifier  : recovers exact key matrix on 5 of 5
Control   : singular matrix (det=0 mod 29): rejected as non-invertible
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _inv2x2_mod29(m: list[list[int]]) -> list[list[int]] | None:
    det = (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % 29
    if det == 0:
        return None
    inv_det = pow(det, -1, 29)
    return [
        [(m[1][1] * inv_det) % 29, (-m[0][1] * inv_det) % 29],
        [(-m[1][0] * inv_det) % 29, (m[0][0] * inv_det) % 29],
    ]


def _mul2x2(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [(a[0][0] * b[0][j] + a[0][1] * b[1][j]) % 29 for j in range(2)],
        [(a[1][0] * b[0][j] + a[1][1] * b[1][j]) % 29 for j in range(2)],
    ]


def main() -> dict[str, int]:
    rng = seeded_rng(10021)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        while True:
            k = [[rng.randrange(29), rng.randrange(29)], [rng.randrange(29), rng.randrange(29)]]
            if _inv2x2_mod29(k) is not None:
                break
        p = [[1, 2], [3, 4]]
        c = _mul2x2(k, p)
        p_inv = _inv2x2_mod29(p)
        assert p_inv is not None
        if _mul2x2(c, p_inv) == k:
            recovered += 1
        p_sing = [[3, 6], [5, 10]]
        if _inv2x2_mod29(p_sing) is not None:
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C21 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C21 control had {ctrl_false_pos} false positives"
    print(f"C21 Hill Gf29 Matrix Solve: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
