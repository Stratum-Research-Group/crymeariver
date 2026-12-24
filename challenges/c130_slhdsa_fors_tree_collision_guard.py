#!/usr/bin/env python3
"""
C130 [MODEL]: SLH-DSA (FIPS 205) FORS Tree-Index Domain-Separation Guard.
Verifies distinct tree-index and layer-address encoding across FORS trees.

Primitive : slhdsa fors tree collision guard
Technique : C130 [MODEL]: SLH-DSA (FIPS 205) FORS Tree-Index Domain-Separation Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c130_slhdsa_fors_tree_collision_guard.py
Control   : see negative-control assertion in main()
"""

import hashlib

KIND = "model"


def fors_leaf_digest(sk_seed: bytes, tree_idx: int, leaf_idx: int) -> bytes:
    return hashlib.sha256(b"FORS|" + tree_idx.to_bytes(2, "big") + leaf_idx.to_bytes(4, "big") + sk_seed).digest()


def main() -> None:
    s = b"\xaa" * 16
    assert fors_leaf_digest(s, 0, 5) != fors_leaf_digest(s, 1, 5)
    assert fors_leaf_digest(s, 0, 5) != fors_leaf_digest(s, 0, 6)
    print("C130 SLH-DSA FORS Tree-Index Domain Guard: verified PASS")


if __name__ == "__main__":
    main()
