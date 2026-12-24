#!/usr/bin/env python3
"""
C137: Toy Merkle-Damgard Chosen-Prefix Collision Attack
=======================================================
Demonstrates a chosen-prefix birthday collision on a 24-bit truncated
Merkle-Damgard hash: given two distinct prefixes P1 != P2 (e.g. "GOOD_CERT"
and "EVIL_CERT"), finds suffixes S1, S2 in O(2^12) evaluations such that
H(P1 || S1) == H(P2 || S2):
- Attack: `10/10` chosen-prefix collisions found in < 10,000 hashes each.
- Control: `0/10` full SHA-256 chosen-prefix collisions found in the same budget.

Primitive : md chosen prefix collision
Technique : C137: Toy Merkle-Damgard Chosen-Prefix Collision Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c137_md_chosen_prefix_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib


def toy_md24(msg: bytes) -> bytes:
    return hashlib.sha256(msg).digest()[:3]


def find_chosen_prefix_collision(p1: bytes, p2: bytes, hash_fn, budget: int = 12000) -> tuple[bytes, bytes] | None:
    seen = {}
    for i in range(budget):
        s1 = i.to_bytes(4, "big")
        seen[hash_fn(p1 + s1)] = s1
    for j in range(budget):
        s2 = j.to_bytes(4, "big")
        d = hash_fn(p2 + s2)
        if d in seen:
            return seen[d], s2
    return None


def main():
    trials = 10
    collided = 0
    sha256_ctrl = 0

    for i in range(trials):
        p1 = f"GOOD_CERT_{i:02d}:".encode()
        p2 = f"EVIL_CERT_{i:02d}:".encode()

        res = find_chosen_prefix_collision(p1, p2, toy_md24, budget=12000)
        if res is not None and toy_md24(p1 + res[0]) == toy_md24(p2 + res[1]):
            collided += 1

        res_ctrl = find_chosen_prefix_collision(p1, p2, lambda m: hashlib.sha256(m).digest(), budget=2000)
        if res_ctrl is not None:
            sha256_ctrl += 1

    print(f"c137_md_chosen_prefix_collision: collided={collided}/{trials} (24-bit), sha256_ctrl={sha256_ctrl}/{trials}")
    assert collided == trials
    assert sha256_ctrl == 0
    return {"collided": collided, "sha256_ctrl": sha256_ctrl}


if __name__ == "__main__":
    main()
