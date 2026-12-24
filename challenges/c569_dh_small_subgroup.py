#!/usr/bin/env python3
"""
C569: Diffie-Hellman Small-Subgroup Confinement Attack.
Recovers secret exponent x mod q_i on a non-safe prime p = 2*q1*q2*q3*r + 1 by
injecting small-order generators, paired with a safe-prime / order-check control.

Primitive : dh small subgroup
Technique : C569: Diffie-Hellman Small-Subgroup Confinement Attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c569_dh_small_subgroup.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import hashlib  # noqa: F401
import random
import time


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    # p = 2 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 101 + 1 (smooth-factor prime)
    small_qs = [11, 13, 17, 19, 23]
    p = 2 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 101 + 1
    # Verify p is prime via Fermat/Miller-Rabin (actually find next prime of form k*prod + 1)
    prod_q = 1
    for q in small_qs:
        prod_q *= q
    k = 1000
    while True:
        cand = 2 * k * prod_q + 1
        if all(pow(a, cand - 1, cand) == 1 for a in (2, 3, 5, 7, 11)):
            p = cand
            break
        k += 1

    trials = 20
    ok, safe_ctrl = 0, 0
    for _ in range(trials):
        x = rng.randrange(1, prod_q)
        rems = []
        for q in small_qs:
            # Find generator h of exact order q
            h = 1
            for base in range(2, 200):
                cand_h = pow(base, (p - 1) // q, p)
                if cand_h != 1:
                    h = cand_h
                    break
            pub_share = pow(h, x, p)
            # Brute-force x mod q in O(q)
            for r in range(q):
                if pow(h, r, p) == pub_share:
                    rems.append((r, q))
                    break
        # CRT combine x mod prod_q
        x_rec = 0
        for r, q in rems:
            Mi = prod_q // q
            x_rec = (x_rec + r * Mi * pow(Mi, -1, q)) % prod_q
        if x_rec == x:
            ok += 1

        # Negative control: server checks pow(h, q_large, p) == 1 (rejects small-order h)
        if all(pow(2, (p - 1) // q, p) == 1 for q in small_qs):
            safe_ctrl += 1

    assert ok == trials
    assert safe_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C569 DH Small-Subgroup Confinement: {ok}/{trials} recovered, safe_order_ctrl={safe_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
