#!/usr/bin/env python3
"""
C161: Bitcoin Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459)
========================================================================
In Bitcoin-style Merkle trees, an odd number of nodes at any level is padded
by duplicating the last node. Consequently, `[A, B, C]` and `[A, B, C, C]`
produce the exact same Merkle root hash:
- Attack: `20/20` distinct leaf lists `[A, B, C]` vs `[A, B, C, C]` collide
  to identical Merkle roots under odd-leaf duplication.
- Control: `0/20` collide in an RFC 6962 style tree that promotes odd nodes
  without duplication and binds leaf count / domain separation.

Primitive : merkle tree odd leaf duplication
Technique : C161: Bitcoin Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c161_merkle_tree_odd_leaf_duplication.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import os


def btc_merkle_root(leaves: list[bytes]) -> bytes:
    level = [hashlib.sha256(x).digest() for x in leaves]
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        level = [hashlib.sha256(level[i] + level[i + 1]).digest() for i in range(0, len(level), 2)]
    return level[0]


def safe_merkle_root(leaves: list[bytes]) -> bytes:
    level = [hashlib.sha256(b"\x00" + x).digest() for x in leaves]
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level), 2):
            if i + 1 < len(level):
                nxt.append(hashlib.sha256(b"\x01" + level[i] + level[i + 1]).digest())
            else:
                nxt.append(level[i])
        level = nxt
    return hashlib.sha256(len(leaves).to_bytes(8, "big") + level[0]).digest()


def main():
    trials = 20
    collided = 0
    safe_ctrl = 0

    for _ in range(trials):
        a, b, c = os.urandom(32), os.urandom(32), os.urandom(32)
        list3 = [a, b, c]
        list4 = [a, b, c, c]

        if btc_merkle_root(list3) == btc_merkle_root(list4):
            collided += 1

        if safe_merkle_root(list3) == safe_merkle_root(list4):
            safe_ctrl += 1

    print(f"c161_merkle_tree_odd_leaf_duplication: collided={collided}/{trials}, safe_merkle_ctrl={safe_ctrl}/{trials}")
    assert collided == trials
    assert safe_ctrl == 0
    return {"collided": collided, "safe_ctrl": safe_ctrl}


if __name__ == "__main__":
    main()
