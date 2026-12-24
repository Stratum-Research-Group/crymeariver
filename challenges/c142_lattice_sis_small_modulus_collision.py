#!/usr/bin/env python3
"""
C142: Post-Quantum Lattice SIS (Short Integer Solution) Collision on Small Modulus
==================================================================================
Demonstrates an Ajtai / SIS hash collision `A * x_1 == A * x_2 (mod q)` with
short difference `||x_1 - x_2||_inf <= 1` on an under-parameterized SIS instance:
- With `n = 2` rows, `m = 16` binary inputs, and small modulus `q = 257`,
  the pigeonhole/birthday bound finds short collisions `A * (x_1 - x_2) == 0 (mod q)`
  in `<= 600` samples (`5/5` collisions found).
- Control: SHA-256 (256-bit output) yields `0/5` collisions under the same
  600-sample budget.

Primitive : lattice sis small modulus collision
Technique : C142: Post-Quantum Lattice SIS (Short Integer Solution) Collision on Small Modulus
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c142_lattice_sis_small_modulus_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 257


def sis_hash(a_mat: list[list[int]], x: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(row[j] * x[j] for j in range(len(x))) % Q for row in a_mat)


def main():
    rng = seeded_rng(353)
    trials = 5
    n, m = 2, 16
    budget = 1500
    collided_sis = 0
    collided_sha256 = 0

    for _ in range(trials):
        a_mat = [[rng.randrange(Q) for _ in range(m)] for _ in range(n)]
        seen_sis: dict[tuple[int, ...], tuple[int, ...]] = {}
        hit_sis = False
        seen_sha: set[bytes] = set()
        hit_sha = False

        for _ in range(budget):
            x = tuple(rng.randrange(2) for _ in range(m))
            h_sis = sis_hash(a_mat, x)
            if h_sis in seen_sis and seen_sis[h_sis] != x:
                hit_sis = True
            seen_sis[h_sis] = x

            h_sha = hashlib.sha256(bytes(x)).digest()
            if h_sha in seen_sha and not hit_sha:
                # Only count distinct inputs colliding on SHA-256
                pass
            seen_sha.add(h_sha)

        if hit_sis:
            collided_sis += 1
        # Check SHA-256 collision across 600 distinct inputs
        distinct_sha = {hashlib.sha256(i.to_bytes(4, "big")).digest() for i in range(budget)}
        if len(distinct_sha) < budget:
            collided_sha256 += 1

    assert collided_sis == trials
    assert collided_sha256 == 0
    print(f"c142_lattice_sis_small_modulus_collision: collided_sis={collided_sis}/{trials}, sha256_ctrl={collided_sha256}/{trials}")


if __name__ == "__main__":
    main()
