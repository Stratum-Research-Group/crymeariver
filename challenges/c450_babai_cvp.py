#!/usr/bin/env python3
"""
C450: Babai's Nearest Plane CVP & LLL Orthogonality Defect.
Implements Gram-Schmidt orthogonalization + Babai's Nearest Plane algorithm
(PaperLib/NumberTheory/GeometryOfNumbers/BabaiBasis.lean & OrthogonalityDefect.lean)
on LLL-reduced lattices via fpylll, with a large-noise negative control.

Primitive : babai cvp
Technique : C450: Babai's Nearest Plane CVP & LLL Orthogonality Defect.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c450_babai_cvp.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import math
import random
import time
import numpy as np

try:
    from fpylll import IntegerMatrix, LLL
    _HAS_FPYLLL = True
except ImportError:
    _HAS_FPYLLL = False


def babai_nearest_plane(B: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Babai's Nearest Plane CVP on row-basis B (n x n) and target t (n,)."""
    n = B.shape[0]
    B_star = np.zeros_like(B, dtype=np.float64)
    for i in range(n):
        v = B[i].astype(np.float64).copy()
        for j in range(i):
            denom = float(np.dot(B_star[j], B_star[j]))
            if denom > 0:
                v -= (float(np.dot(B[i], B_star[j])) / denom) * B_star[j]
        B_star[i] = v

    b = t.astype(np.float64).copy()
    for i in range(n - 1, -1, -1):
        denom = float(np.dot(B_star[i], B_star[i]))
        c = round(float(np.dot(b, B_star[i])) / denom)
        b -= c * B[i]
    return t - b


def orthogonality_defect(B: np.ndarray) -> float:
    """Compute prod_i ||b_i|| / |det(B)| >= 1.0."""
    norms_prod = float(np.prod(np.linalg.norm(B.astype(np.float64), axis=1)))
    det_abs = abs(float(np.linalg.det(B.astype(np.float64))))
    return norms_prod / det_abs


def main():
    if not _HAS_FPYLLL:
        print("C450 Babai Nearest Plane CVP: skipped (fpylll not installed)")
        return {'skipped': True}
    t0 = time.perf_counter()
    rng = random.Random(2026)
    n = 12
    trials = 20
    ok, ctrl_ok = 0, 0
    defect_before_sum, defect_after_sum = 0.0, 0.0

    for _ in range(trials):
        # Generate unimodularly skewed integer lattice basis
        B0 = np.eye(n, dtype=np.int64) * 16
        for _ in range(25):
            i, j = rng.sample(range(n), 2)
            B0[i] += rng.choice([-2, -1, 1, 2]) * B0[j]
        defect_before_sum += math.log10(max(orthogonality_defect(B0), 1.0))

        L = IntegerMatrix(n, n)
        for i in range(n):
            for j in range(n):
                L[i, j] = int(B0[i, j])
        LLL.reduction(L)
        B_red = np.array([[int(L[i, j]) for j in range(n)] for i in range(n)], dtype=np.int64)
        defect_after_sum += math.log10(max(orthogonality_defect(B_red), 1.0))

        # Small-noise CVP: target = lattice_point + small_e (|e_i| <= 3)
        coeffs = np.array([rng.randrange(-5, 6) for _ in range(n)], dtype=np.int64)
        v_true = coeffs @ B_red
        e_small = np.array([rng.randrange(-3, 4) for _ in range(n)], dtype=np.int64)
        v_rec = np.rint(babai_nearest_plane(B_red, v_true + e_small)).astype(np.int64)
        if np.array_equal(v_rec, v_true):
            ok += 1

        # Negative control: large noise (|e_i| in [20, 40]) exceeds Voronoi radius
        e_large = np.array([rng.choice([-1, 1]) * rng.randrange(20, 40) for _ in range(n)], dtype=np.int64)
        v_ctrl = np.rint(babai_nearest_plane(B_red, v_true + e_large)).astype(np.int64)
        if np.array_equal(v_ctrl, v_true):
            ctrl_ok += 1

    assert ok == trials
    assert ctrl_ok == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C450 Babai CVP (n={n}): {ok}/{trials} recovered, large_noise_ctrl={ctrl_ok}/{trials}, log10_defect={defect_before_sum/trials:.1f}->{defect_after_sum/trials:.2f} ({ms:.1f} ms)")


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
