#!/usr/bin/env python3
"""
C190: Merkle Tree Second-Preimage / Leaf-Node Confusion Attack.
Demonstrates forging a valid inclusion proof for an internal node (concatenation
of two child hashes) in a naive Merkle tree without domain separation, paired
with an RFC 6962 (0x00 leaf / 0x01 internal) domain-separation negative control.

Primitive : merkle second preimage
Technique : C190: Merkle Tree Second-Preimage / Leaf-Node Confusion Attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c190_merkle_second_preimage.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import hashlib
import time


def h_naive(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def h_leaf_rfc6962(data: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + data).digest()


def h_node_rfc6962(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def main():
    t0 = time.perf_counter()
    leaves = [f"tx-{i}".encode() for i in range(4)]

    # Naive Merkle tree (no domain separation)
    l_hashes = [h_naive(x) for x in leaves]
    n0 = h_naive(l_hashes[0] + l_hashes[1])
    n1 = h_naive(l_hashes[2] + l_hashes[3])
    root_naive = h_naive(n0 + n1)

    # Second-preimage attack: treat (l_hashes[0] || l_hashes[1]) as a forged leaf!
    forged_leaf = l_hashes[0] + l_hashes[1]
    forged_root = h_naive(h_naive(forged_leaf) + n1)
    assert forged_root == root_naive

    # Negative control: RFC 6962 domain separation (0x00 leaf vs 0x01 node)
    l_sec = [h_leaf_rfc6962(x) for x in leaves]
    n0_sec = h_node_rfc6962(l_sec[0], l_sec[1])
    n1_sec = h_node_rfc6962(l_sec[2], l_sec[3])
    root_sec = h_node_rfc6962(n0_sec, n1_sec)
    forged_leaf_sec = l_sec[0] + l_sec[1]
    forged_root_sec = h_node_rfc6962(h_leaf_rfc6962(forged_leaf_sec), n1_sec)
    assert forged_root_sec != root_sec

    ms = (time.perf_counter() - t0) * 1000
    print(f"C190 Merkle Second-Preimage: naive_forged=1/1 PASS, rfc6962_ctrl=0/1 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
