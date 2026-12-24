#!/usr/bin/env python3
"""
C342: Pollard's Rho Discrete-Log Attack (Floyd Cycle-Finding).
Recovers discrete logarithm x from h = g^x mod p in O(sqrt(q)) steps on a
small prime-order subgroup (q = 100003), paired with a large-order bounded-step
negative control.

Primitive : pollard rho dlog
Technique : C342: Pollard's Rho Discrete-Log Attack (Floyd Cycle-Finding).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c342_pollard_rho_dlog.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import math
import random
import time


def pollard_rho_dlog(g: int, h: int, p: int, q: int, max_steps: int = 50000) -> int | None:
    def step(x: int, a: int, b: int) -> tuple[int, int, int]:
        r = x % 3
        if r == 0:
            return (x * x) % p, (2 * a) % q, (2 * b) % q
        if r == 1:
            return (x * g) % p, (a + 1) % q, b
        return (x * h) % p, a, (b + 1) % q

    x1, a1, b1 = 1, 0, 0
    x2, a2, b2 = 1, 0, 0
    for _ in range(max_steps):
        x1, a1, b1 = step(x1, a1, b1)
        x2, a2, b2 = step(*step(x2, a2, b2))
        if x1 == x2:
            db = (b2 - b1) % q
            if db == 0 or math.gcd(db, q) != 1:
                return None
            return ((a1 - a2) * pow(db, -1, q)) % q
    return None


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    # Small prime-order subgroup: q = 100003, p = 2*q + 1 = 200007? No, find p = 2*k*q + 1 prime
    q = 100003
    k = 1
    while True:
        cand = 2 * k * q + 1
        if all(pow(a, cand - 1, cand) == 1 for a in (2, 3, 5, 7, 11)):
            p = cand
            break
        k += 1
    g = pow(2, (p - 1) // q, p)
    assert g != 1 and pow(g, q, p) == 1

    trials = 10
    ok = 0
    for _ in range(trials):
        x = rng.randrange(1, q)
        h = pow(g, x, p)
        if pollard_rho_dlog(g, h, p, q) == x:
            ok += 1

    # Negative control: 256-bit group order with bounded steps (max_steps=2000) returns None
    p_big = (1 << 255) - 19
    q_big = (p_big - 1) // 2
    ctrl_ok = 0
    for _ in range(3):
        x_b = rng.randrange(1, q_big)
        h_b = pow(2, x_b, p_big)
        if pollard_rho_dlog(2, h_b, p_big, q_big, max_steps=2000) == x_b:
            ctrl_ok += 1

    assert ok >= 8 and ctrl_ok == 0, f"C240 failed: ok={ok}/{trials}, ctrl={ctrl_ok}/3"
    ms = (time.perf_counter() - t0) * 1000
    print(f"C342 Pollard Rho DLog (q={q}): {ok}/{trials} recovered, 256-bit_ctrl={ctrl_ok}/3 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
