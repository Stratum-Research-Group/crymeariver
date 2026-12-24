#!/usr/bin/env python3
"""
C371: Pollard's Kangaroo (Lambda) Bounded-Range Discrete Logarithm
==================================================================
Vulnerable behavior:
  When a Diffie-Hellman / ECC private key `x` is sampled from a narrow
  interval `[a, b]` of width `W = b - a` (e.g., 20-bit biased scalar),
  Pollard's Kangaroo (Lambda) algorithm launches a tame kangaroo from `b`
  and a wild kangaroo from `y = g^x`, colliding in `O(sqrt(W))` group
  operations to recover `x` directly.

Fix:
  Sample private scalars uniformly over the full 256-bit prime order `q`
  so `sqrt(W) ~ 2^128` is computationally infeasible.

Primitive : pollard kangaroo bounded dlog
Technique : C371: Pollard's Kangaroo (Lambda) Bounded-Range Discrete Logarithm
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c371_pollard_kangaroo_bounded_dlog.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def pollard_kangaroo(g: int, y: int, p: int, a: int, b: int) -> int | None:
    W = b - a
    k = max(1, int(math.log2(math.isqrt(W))) - 1)
    jumps = [1 << i for i in range(k + 2)]
    mean_jump = sum(jumps) // len(jumps)
    tame_steps = max(20, (b - a) // max(1, mean_jump) + 4 * math.isqrt(W))

    # Tame kangaroo starting at b
    x_t = pow(g, b, p)
    d_t = 0
    for _ in range(tame_steps):
        idx = x_t % len(jumps)
        j = jumps[idx]
        x_t = (x_t * pow(g, j, p)) % p
        d_t += j
    trap_val = x_t
    trap_exp = b + d_t

    # Wild kangaroo starting at y = g^x
    x_w = y
    d_w = 0
    limit = trap_exp - a
    while d_w <= limit:
        if x_w == trap_val:
            return trap_exp - d_w
        idx = x_w % len(jumps)
        j = jumps[idx]
        x_w = (x_w * pow(g, j, p)) % p
        d_w += j
    return None


def main():
    rng = seeded_rng(475)
    a = 1_000_000
    W = 1 << 16  # 65,536-width interval -> O(256) kangaroo steps
    b = a + W
    x_true = rng.randrange(a, b)
    y = pow(G, x_true, P)

    x_rec = pollard_kangaroo(G, y, P, a, b)
    assert x_rec == x_true, f"Expected x={x_true}, got {x_rec}"

    # Control: full-range scalar outside [a, b] is not found in bounded search
    x_full = rng.randrange(b + 10_000_000, Q - 1)
    assert pollard_kangaroo(G, pow(G, x_full, P), P, a, b) is None

    print(f"c371_pollard_kangaroo_bounded_dlog: Pollard Kangaroo recovered bounded x={x_rec} in O(sqrt({W})), full-range control safe PASS")
    return {"recovered_x": x_rec}


if __name__ == "__main__":
    main()
