#!/usr/bin/env python3
"""
C1362: Merkle Tree Internal-Node / Leaf Domain-Confusion Second-Preimage Forgery
===============================================================================
Demonstrates why RFC 6962 (Certificate Transparency) prefixes leaves with `0x00`
and internal nodes with `0x01`:
- When a Merkle tree hashes both leaves and internal nodes with unprefixed
  `SHA256(x)`, an attacker takes the 64-byte concatenation `H(L0) || H(L1)`
  of an internal node and presents it as a *forged leaf*, producing the exact
  same Merkle root (`20/20` second-preimage forgeries).
- Control: RFC 6962 domain separation (`0x00 || leaf` vs `0x01 || left || right`)
  prevents internal-node-as-leaf collisions (`0/20`).

Primitive : merkle leaf node confusion
Technique : C1362: Merkle Tree Internal-Node / Leaf Domain-Confusion Second-Preimage Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1362_merkle_leaf_node_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def h_raw(x: bytes) -> bytes:
    return hashlib.sha256(x).digest()


def h_leaf(x: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + x).digest()


def h_node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def main():
    rng = seeded_rng(312)
    trials = 20
    forged_unprefixed = 0
    rfc6962_ctrl = 0

    for _ in range(trials):
        l0, l1 = rng.randbytes(32), rng.randbytes(32)
        # Unprefixed 2-leaf tree root = H(H(l0) || H(l1))
        root_raw = h_raw(h_raw(l0) + h_raw(l1))
        # Forged 1-leaf tree using internal preimage as leaf:
        forged_leaf = h_raw(l0) + h_raw(l1)
        if h_raw(forged_leaf) == root_raw:
            forged_unprefixed += 1

        # Control: RFC 6962 domain separation
        root_safe = h_node(h_leaf(l0), h_leaf(l1))
        forged_leaf_safe = h_leaf(l0) + h_leaf(l1)
        if h_leaf(forged_leaf_safe) == root_safe:
            rfc6962_ctrl += 1

    assert forged_unprefixed == trials
    assert rfc6962_ctrl == 0
    print(f"c1362_merkle_leaf_node_confusion: forged_raw={forged_unprefixed}/{trials}, rfc6962_ctrl={rfc6962_ctrl}/{trials}")


if __name__ == "__main__":
    main()
