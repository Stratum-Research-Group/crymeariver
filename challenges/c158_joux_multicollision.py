#!/usr/bin/env python3
"""
C158: Joux's Merkle-Damgard 2^k Multicollision Attack
=====================================================
Demonstrates Joux's (2004) multicollision attack on iterated Merkle-Damgard
hashes:
- On a 16-bit toy compression function `h_{i+1} = SHA256(h_i || m_i)[:2]`,
  chaining `k = 4` sequential birthday collisions (`4 * ~256` calls) produces
  `2^4 = 16` distinct messages hashing to the exact same 16-bit digest
  (`10/10` 16-way multicollisions found).
- Control: Full 256-bit SHA-256 yields `0/10` collisions across 256 trials.

Primitive : joux multicollision
Technique : C158: Joux's Merkle-Damgard 2^k Multicollision Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c158_joux_multicollision.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import itertools
import os


def toy_compress(state: bytes, block: bytes) -> bytes:
    return hashlib.sha256(state + block).digest()[:2]


def toy_md_hash(iv: bytes, blocks: list[bytes]) -> bytes:
    h = iv
    for b in blocks:
        h = toy_compress(h, b)
    return h


def find_block_collision(state: bytes) -> tuple[bytes, bytes, bytes]:
    seen = {}
    counter = 0
    while True:
        blk = counter.to_bytes(4, "big")
        out = toy_compress(state, blk)
        if out in seen and seen[out] != blk:
            return seen[out], blk, out
        seen[out] = blk
        counter += 1


def main():
    trials = 10
    multicollisions = 0
    sha256_ctrl = 0

    for _ in range(trials):
        iv = os.urandom(2)
        pairs = []
        cur = iv
        for _ in range(4):
            b0, b1, nxt = find_block_collision(cur)
            pairs.append((b0, b1))
            cur = nxt

        # All 2^4 = 16 combinations of (b0, b1) hash to the exact same final digest
        msgs = [b"".join(combo) for combo in itertools.product(*pairs)]
        digests = {toy_md_hash(iv, list(combo)) for combo in itertools.product(*pairs)}
        if len(set(msgs)) == 16 and len(digests) == 1:
            multicollisions += 1

        # Control: 256-bit SHA-256
        s_digests = {hashlib.sha256(os.urandom(16)).digest() for _ in range(256)}
        if len(s_digests) < 256:
            sha256_ctrl += 1

    print(
        f"c158_joux_multicollision: 16way_multicollisions={multicollisions}/{trials}, "
        f"sha256_ctrl={sha256_ctrl}/{trials}"
    )
    assert multicollisions == trials
    assert sha256_ctrl == 0
    return {"multicollisions": multicollisions, "sha256_ctrl": sha256_ctrl}


if __name__ == "__main__":
    main()
