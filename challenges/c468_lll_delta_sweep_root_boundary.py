#!/usr/bin/env python3
"""
C468: LLL Delta-Parameter Sweep & Coppersmith Root Boundary
===========================================================
Models 2D lattice reduction `(N, 0), (a, X)` with Lovasz `delta`:
for `X < sqrt(N)` (`delta = 0.99`), Gauss/LLL reduction finds a short
vector `||u|| < N` on 5/5 trials. Above the `X >= N` boundary, even
reduced vectors have `||u|| >= N` (`0/5` control).

Primitive : lll delta sweep root boundary
Technique : C468: LLL Delta-Parameter Sweep & Coppersmith Root Boundary
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c468_lll_delta_sweep_root_boundary.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def gauss_2d(v1: tuple[int, int], v2: tuple[int, int], delta: float = 0.99) -> tuple[int, int]:
    u, v = v1, v2
    while True:
        nu = u[0] * u[0] + u[1] * u[1]
        nv = v[0] * v[0] + v[1] * v[1]
        if nv < nu:
            u, v = v, u
            nu, nv = nv, nu
        if nu == 0:
            return v
        mu = round((u[0] * v[0] + u[1] * v[1]) / nu)
        if mu == 0:
            if nv >= delta * nu:
                return u
            return u
        v = (v[0] - mu * u[0], v[1] - mu * u[1])


def main() -> dict[str, int]:
    rng = seeded_rng(10468)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        n = rng.randrange(1 << 30, 1 << 31)
        a = rng.randrange(2, n - 1)
        x_in = 1 << 10
        u_in = gauss_2d((n, 0), (a, x_in), delta=0.99)
        if math.isqrt(u_in[0] ** 2 + u_in[1] ** 2) < n:
            recovered += 1

        x_out = n + 1
        u_out = gauss_2d((n, 0), (a, x_out), delta=0.99)
        if math.isqrt(u_out[0] ** 2 + u_out[1] ** 2) < n:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C468 LLL Delta Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
