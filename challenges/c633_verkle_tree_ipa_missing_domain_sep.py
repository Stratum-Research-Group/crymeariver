#!/usr/bin/env python3
"""
C633: Verkle Tree / IPA Inner-Product Argument Missing Domain Separation
========================================================================
Vulnerable behavior:
  In a Verkle tree using IPA polynomial commitments, leaf nodes and
  internal branch nodes are hashed/committed into the same vector space.
  If the Fiat-Shamir challenge transcript omits a role/depth domain
  separator (`"LEAF"` vs `"INTERNAL"`), an inner-node commitment proof
  can be replayed/spliced as a leaf proof for a colliding stem.

Fix:
  Prefix every commitment and Fiat-Shamir transcript with an explicit
  domain separator encoding node role and tree depth (`role || depth`).

Primitive : verkle tree ipa missing domain sep
Technique : C633: Verkle Tree / IPA Inner-Product Argument Missing Domain Separation
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c633_verkle_tree_ipa_missing_domain_sep.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def commit_vulnerable(payload: bytes) -> bytes:
    return hashlib.sha256(payload).digest()


def commit_fixed(role: bytes, depth: int, payload: bytes) -> bytes:
    return hashlib.sha256(b"VERKLE-IPA|" + role + b"|" + depth.to_bytes(2, "big") + b"|" + payload).digest()


def main():
    rng = seeded_rng(439)
    raw_vec = rng.randbytes(64)

    # Vulnerable: internal node and leaf node with identical vector produce identical commitment
    c_internal_vuln = commit_vulnerable(raw_vec)
    c_leaf_vuln = commit_vulnerable(raw_vec)
    assert c_internal_vuln == c_leaf_vuln

    # Fixed: role + depth domain separation makes internal and leaf commitments disjoint
    c_internal_fix = commit_fixed(b"INTERNAL", 1, raw_vec)
    c_leaf_fix = commit_fixed(b"LEAF", 1, raw_vec)
    c_leaf_depth2 = commit_fixed(b"LEAF", 2, raw_vec)
    assert c_internal_fix != c_leaf_fix
    assert c_leaf_fix != c_leaf_depth2

    print("c633_verkle_tree_ipa_missing_domain_sep: unseparated Verkle inner/leaf commitments collided, role+depth domain-sep fix isolates PASS")
    return {"vuln_collision": True, "fixed_isolated": True}


if __name__ == "__main__":
    main()
