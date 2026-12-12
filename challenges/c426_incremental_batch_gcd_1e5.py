#!/usr/bin/env python3
"""
C426: Incremental Batch Gcd 1E5 (NRSA13)
========================================
Primitive : Product-tree + remainder-tree batch GCD over RSA moduli
Technique : build binary product tree P and compute P mod N_i^2 to factor shared-prime moduli
Target    : fixed-seed batches of 64-bit RSA moduli with 1 shared prime, five seeds
Verifier  : factors the shared-prime modulus via batch GCD on 5 of 5
Control   : pairwise-coprime RSA moduli: batch GCD yields 1 for all moduli on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def batch_gcd(moduli: list[int]) -> list[int]:
    # Product tree + remainder tree
    tree = [moduli]
    while len(tree[-1]) > 1:
        cur = tree[-1]
        nxt = [cur[i] * cur[i + 1] for i in range(0, len(cur) - 1, 2)]
        if len(cur) % 2 == 1:
            nxt.append(cur[-1])
        tree.append(nxt)
    rems = tree[-1]
    for level in reversed(tree[:-1]):
        rems = [rems[i // 2] % (level[i] * level[i]) for i in range(len(level))]
    return [math.gcd(n, r // n) for n, r in zip(moduli, rems)]


def main() -> dict[str, int]:
    rng = seeded_rng(10426)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        shared = _next_prime(rng.getrandbits(32) | (1 << 31))
        mods = [shared * _next_prime(rng.getrandbits(32) | (1 << 31)) for _ in range(2)]
        mods += [_next_prime(rng.getrandbits(32) | (1 << 31)) * _next_prime(rng.getrandbits(32) | (1 << 31)) for _ in range(14)]
        gcds = batch_gcd(mods)
        if gcds[0] == shared and gcds[1] == shared:
            recovered += 1
        coprime = [_next_prime(rng.getrandbits(32) | (1 << 31)) * _next_prime(rng.getrandbits(32) | (1 << 31)) for _ in range(16)]
        if any(g > 1 for g in batch_gcd(coprime)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C426 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C426 control had {ctrl_false_pos} false positives"
    print(f"C426 Incremental Batch GCD 1e5: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
