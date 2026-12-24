#!/usr/bin/env python3
"""
C452: Hastad Broadcast Attack (e = 5, 1024-bit RSA).
Recovers unpadded plaintext m from 5 pairwise-coprime RSA moduli via CRT +
exact integer 5th root, paired with an RSA-OAEP negative control.

Primitive : hastad e5
Technique : C452: Hastad Broadcast Attack (e = 5, 1024-bit RSA).
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c452_hastad_e5.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import hashlib
import random
import time
import sympy


def integer_kth_root(x: int, k: int) -> int:
    lo, hi = 0, 1 << ((x.bit_length() + k - 1) // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** k <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    e = 5
    moduli = []
    for _ in range(e):
        while True:
            p = sympy.randprime(1 << 511, 1 << 512)
            q = sympy.randprime(1 << 511, 1 << 512)
            if (p - 1) % e != 0 and (q - 1) % e != 0 and p != q:
                moduli.append(p * q)
                break
    N_prod = 1
    for n in moduli:
        N_prod *= n

    trials = 20
    ok, oaep_ctrl = 0, 0
    for _ in range(trials):
        m = rng.randrange(1 << 500, 1 << 900)
        cts = [pow(m, e, n) for n in moduli]
        x = 0
        for c, n in zip(cts, moduli):
            Ni = N_prod // n
            x = (x + c * Ni * pow(Ni, -1, n)) % N_prod
        if integer_kth_root(x, e) == m:
            ok += 1

        # Negative control: randomized per-recipient padding (OAEP-style) produces distinct plaintexts
        cts_oaep = [
            pow(int.from_bytes(hashlib.sha256(f"{m}-{idx}-{rng.random()}".encode()).digest(), "big"), e, n)
            for idx, n in enumerate(moduli)
        ]
        xo = 0
        for c, n in zip(cts_oaep, moduli):
            Ni = N_prod // n
            xo = (xo + c * Ni * pow(Ni, -1, n)) % N_prod
        r_o = integer_kth_root(xo, e)
        if r_o ** e == xo:
            oaep_ctrl += 1

    assert ok == trials
    assert oaep_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C452 Hastad Broadcast (e=5, 1024-bit): {ok}/{trials} recovered, oaep_ctrl={oaep_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
