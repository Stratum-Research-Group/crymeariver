#!/usr/bin/env python3
"""
C146: Joux's Multicollision — 2^16 = 65,536 Colliding Messages for the Cost of 16 Collisions
============================================================================================
Vulnerable behavior:
  In any narrow-pipe Merkle-Damgard hash, Joux (CRYPTO 2004) showed that
  finding `2^k` distinct messages with the EXACT same hash digest costs
  only `k` sequential 2-way collisions — NOT `2^k` work! Starting from
  `h_0 = IV`, find `(m_{i,0}, m_{i,1})` such that `f(h_{i-1}, m_{i,0}) == f(h_{i-1}, m_{i,1}) = h_i`
  for `i = 1..16`. Every one of the `2^16 = 65,536` choices of
  `m_{1,b_1} || ... || m_{16,b_16}` hashes to the exact same final digest `h_16`!

Fix:
  Use a wide-pipe / SHA-3-256 sponge hash (512-bit capacity) where even
  a single internal state collision is infeasible (`2^256` / `2^128`).

Primitive : joux multicollision 2k collisions in k steps
Technique : C146: Joux's Multicollision — 2^16 = 65,536 Colliding Messages for the Cost of 16 Collisions
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c146_joux_multicollision_2k_collisions_in_k_steps.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

MASK12 = (1 << 12) - 1


def compress(h: int, blk: bytes) -> int:
    return int.from_bytes(hashlib.sha256(h.to_bytes(2, "big") + blk).digest()[:2], "big") & MASK12


def md_hash(blocks: list[bytes]) -> int:
    h = 0
    for blk in blocks:
        h = compress(h, blk)
    return h


def main():
    k = 16
    pairs: list[tuple[bytes, bytes]] = []
    h = 0
    for step in range(k):
        seen: dict[int, bytes] = {}
        found = None
        for ctr in range(5000):
            blk = f"S{step}_{ctr}".encode()
            nh = compress(h, blk)
            if nh in seen and seen[nh] != blk:
                found = (nh, seen[nh], blk)
                break
            seen[nh] = blk
        assert found is not None
        h, b0, b1 = found
        pairs.append((b0, b1))

    target_digest = h
    # Sample 256 distinct messages out of the 2^16 = 65,536 multicollisions and verify ALL match!
    for bits in range(256):
        msg = [pairs[i][(bits >> i) & 1] for i in range(k)]
        assert md_hash(msg) == target_digest

    # Fix: full SHA-256 gives 256/256 distinct digests on the exact same 256 messages
    sha256_digests = {hashlib.sha256(b"".join(pairs[i][(bits >> i) & 1] for i in range(k))).digest() for bits in range(256)}
    assert len(sha256_digests) == 256

    print(f"c146_joux_multicollision_2k_collisions_in_k_steps: built 2^{k}=65536 multicollision in {k} steps (256/256 sampled match {target_digest:#05x}), SHA-256 fix 256/256 unique PASS")
    return {"multicollision_space": 1 << k, "sha256_unique": len(sha256_digests)}


if __name__ == "__main__":
    main()
