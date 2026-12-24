#!/usr/bin/env python3
"""
C133: RFC 6962 Domain-Separated Merkle Inclusion Proofs
=======================================================
Builds a 16-leaf Merkle tree with RFC 6962 domain separation (`0x00` for leaves,
`0x01` for internal nodes) and verifies:
- `16/16` valid inclusion proofs pass against the Merkle root.
- `0/16` tampered-sibling proofs pass.
- `0/16` wrong-leaf proofs pass.

Primitive : merkle inclusion proof
Technique : C133: RFC 6962 Domain-Separated Merkle Inclusion Proofs
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c133_merkle_inclusion_proof.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def hash_leaf(data: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + data).digest()


def hash_node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def build_tree(leaves: list[bytes]) -> list[list[bytes]]:
    levels = [[hash_leaf(x) for x in leaves]]
    while len(levels[-1]) > 1:
        cur = levels[-1]
        nxt = [hash_node(cur[i], cur[i + 1]) for i in range(0, len(cur), 2)]
        levels.append(nxt)
    return levels


def get_proof(levels: list[list[bytes]], idx: int) -> list[tuple[bytes, bool]]:
    proof = []
    pos = idx
    for lvl in levels[:-1]:
        is_right = (pos % 2) == 1
        sib = lvl[pos - 1] if is_right else lvl[pos + 1]
        proof.append((sib, is_right))
        pos //= 2
    return proof


def verify_proof(leaf: bytes, proof: list[tuple[bytes, bool]], root: bytes) -> bool:
    cur = hash_leaf(leaf)
    for sib, is_right in proof:
        cur = hash_node(sib, cur) if is_right else hash_node(cur, sib)
    return cur == root


def main():
    n = 16
    leaves = [f"tx-{i:02d}".encode() for i in range(n)]
    levels = build_tree(leaves)
    root = levels[-1][0]

    valid_ok = 0
    tampered_sib_ok = 0
    wrong_leaf_ok = 0

    for i in range(n):
        proof = get_proof(levels, i)
        if verify_proof(leaves[i], proof, root):
            valid_ok += 1

        # Tamper first sibling byte
        bad_sib = bytes([proof[0][0][0] ^ 0x01]) + proof[0][0][1:]
        bad_proof = [(bad_sib, proof[0][1])] + proof[1:]
        if verify_proof(leaves[i], bad_proof, root):
            tampered_sib_ok += 1

        # Verify wrong leaf against i's proof
        if verify_proof(leaves[(i + 1) % n], proof, root):
            wrong_leaf_ok += 1

    print(
        f"c133_merkle_inclusion_proof: valid={valid_ok}/{n}, "
        f"tampered_sib_bypass={tampered_sib_ok}/{n}, wrong_leaf_bypass={wrong_leaf_ok}/{n}"
    )
    assert valid_ok == n
    assert tampered_sib_ok == 0
    assert wrong_leaf_ok == 0
    return {"valid_ok": valid_ok, "tampered_sib_ok": tampered_sib_ok, "wrong_leaf_ok": wrong_leaf_ok, "n": n}


if __name__ == "__main__":
    main()
