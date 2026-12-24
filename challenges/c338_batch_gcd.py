#!/usr/bin/env python3
"""
C338: Shared-Prime Key Corpus (Batch GCD via Product Tree & Remainder Tree).
Reference: Heninger et al., "Mining your Ps and Qs", USENIX Security 2012.

Primitive : batch gcd
Technique : C338: Shared-Prime Key Corpus (Batch GCD via Product Tree & Remainder Tree).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c338_batch_gcd.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import math
import os
import random
import sys
import time


def product_tree(X: list[int]) -> list[list[int]]:
    tree = [X]
    while len(tree[-1]) > 1:
        cur = tree[-1]
        nxt = [cur[i] * cur[i + 1] for i in range(0, len(cur) - 1, 2)]
        if len(cur) % 2 == 1:
            nxt.append(cur[-1])
        tree.append(nxt)
    return tree


def batch_gcd(X: list[int]) -> list[int]:
    if len(X) <= 1:
        return [1] * len(X)
    tree = product_tree(X)
    R = tree[-1]
    for level in reversed(tree[:-1]):
        R = [R[i // 2] % (level[i] * level[i]) for i in range(len(level))]
    return [math.gcd(r // n, n) for r, n in zip(R, X)]


def run_corpus(N_keys: int = 1000, K_planted: int = 20, bits: int = 512, seed: int = 42):
    rng = random.Random(seed)
    t_gen = time.perf_counter()
    # Use fast odd random moduli for corpus-scale batch-GCD timing + planted shared prime
    p_shared = (rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1)) | 1)
    moduli = []
    planted_idx = set(rng.sample(range(N_keys), K_planted))
    for i in range(N_keys):
        if i in planted_idx:
            q = (rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1)) | 1)
            moduli.append(p_shared * q)
        else:
            moduli.append((rng.getrandbits(bits) | (1 << (bits - 1)) | 1))
    gen_ms = (time.perf_counter() - t_gen) * 1000

    t_gcd = time.perf_counter()
    gcds = batch_gcd(moduli)
    gcd_ms = (time.perf_counter() - t_gcd) * 1000
    found = {i for i, g in enumerate(gcds) if g > 1}
    assert planted_idx.issubset(found), f"Missed planted keys: {planted_idx - found}"
    print(f"C338 Batch GCD (N={N_keys}, K={K_planted}, {bits}-bit): found={len(planted_idx)}/{K_planted} planted (gcd={gcd_ms:.1f} ms, gen={gen_ms:.1f} ms)")


def run_unplanted_control(N_keys: int = 100, bits: int = 128, seed: int = 99):
    from sympy import nextprime
    rng = random.Random(seed)
    moduli = []
    for _ in range(N_keys):
        p = int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1))))
        q = int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1))))
        moduli.append(p * q)
    gcds = batch_gcd(moduli)
    found = [i for i, g in enumerate(gcds) if g > 1]
    assert len(found) == 0, f"False positives on unplanted corpus: {len(found)}"
    print(f"C338 Batch GCD unplanted control (N={N_keys}, K=0, {bits}-bit): false_positives={len(found)}/{N_keys} PASS")


def main():
    fast = os.environ.get("CRYMEARIVER_FAST") == "1" or "--fast" in sys.argv
    if fast:
        run_corpus(N_keys=64, K_planted=4, bits=256, seed=42)
        run_unplanted_control(N_keys=16, bits=64, seed=99)
        return
    run_corpus(N_keys=1000, K_planted=20, bits=512, seed=42)
    run_corpus(N_keys=10000, K_planted=20, bits=512, seed=43)
    run_unplanted_control(N_keys=100, bits=128, seed=99)


if __name__ == "__main__":
    main()
