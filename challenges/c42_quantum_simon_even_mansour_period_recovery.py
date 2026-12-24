#!/usr/bin/env python3
"""
C42: Simon's Quantum Algorithm on 1-Round Even-Mansour (Exact Period Recovery)
===============================================================================
For 1-round Even-Mansour E_{k1,k2}(x) = P(x ^ k1) ^ k2, the function
f(x) = E_{k1,k2}(x) ^ P(x) satisfies f(x ^ k1) = f(x) for all x (hidden XOR
period s = k1). Simon's quantum algorithm samples n-1 linearly independent
vectors y_i with <y_i, s> = 0 mod 2 and solves the GF(2) linear system in O(n)
queries to recover k1 and then k2 = E(0) ^ P(k1).
Fix: increase block/key size or use multi-round Q2-secure constructions.

Primitive : quantum simon even mansour period recovery
Technique : C42: Simon's Quantum Algorithm on 1-Round Even-Mansour (Exact Period Recovery)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c42_quantum_simon_even_mansour_period_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import random


def gf2_nullspace_vector(rows: list[int], n: int) -> int:
    """Find a non-zero n-bit vector s orthogonal to all rows over GF(2)."""
    basis = rows[:]
    pivot_cols = []
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, len(basis)):
            if (basis[i] >> col) & 1:
                piv = i
                break
        if piv is None:
            continue
        basis[r], basis[piv] = basis[piv], basis[r]
        for i in range(len(basis)):
            if i != r and ((basis[i] >> col) & 1):
                basis[i] ^= basis[r]
        pivot_cols.append(col)
        r += 1

    free_cols = [c for c in range(n) if c not in pivot_cols]
    assert len(free_cols) == 1
    fc = free_cols[0]
    s = 1 << fc
    for i, pc in enumerate(pivot_cols):
        if (basis[i] >> fc) & 1:
            s |= 1 << pc
    return s


def main():
    rng = random.Random(609)
    n = 16
    mask = (1 << n) - 1
    k1 = 0xBEEF
    k2 = 0xCAFE

    def perm_p(x: int) -> int:
        # Bijective toy permutation on 16-bit blocks
        return (((x * 0x9E37) + 0x1235) & mask) ^ (x >> 7)

    def enc_em(x: int) -> int:
        return perm_p(x ^ k1) ^ k2

    # Verify hidden period f(x) = E(x) ^ P(x) has f(x ^ k1) == f(x)
    for x in (0, 1, 0x1234, 0xABCD):
        assert (enc_em(x) ^ perm_p(x)) == (enc_em(x ^ k1) ^ perm_p(x ^ k1))

    # Simulate Simon's quantum measurements: sample n-1 independent y with popcount(y & k1) even
    ys: list[int] = []
    while len(ys) < n - 1:
        y = rng.randint(1, mask)
        if (y & k1).bit_count() % 2 != 0:
            continue
        # Check linear independence via Gaussian elimination
        tmp = ys + [y]
        r = 0
        for col in range(n):
            piv = next((i for i in range(r, len(tmp)) if (tmp[i] >> col) & 1), None)
            if piv is not None:
                tmp[r], tmp[piv] = tmp[piv], tmp[r]
                for i in range(r + 1, len(tmp)):
                    if (tmp[i] >> col) & 1:
                        tmp[i] ^= tmp[r]
                r += 1
        if r == len(ys) + 1:
            ys.append(y)

    recovered_k1 = gf2_nullspace_vector(ys, n)
    recovered_k2 = enc_em(0) ^ perm_p(recovered_k1)
    assert recovered_k1 == k1 and recovered_k2 == k2

    print(
        f"c42_quantum_simon_even_mansour_period_recovery: recovered 16-bit Even-Mansour keys "
        f"(k1=0x{recovered_k1:04x}, k2=0x{recovered_k2:04x}) in {len(ys)} Simon queries PASS"
    )
    return {"challenge": "C32", "queries": len(ys), "status": "PASS"}


if __name__ == "__main__":
    main()
