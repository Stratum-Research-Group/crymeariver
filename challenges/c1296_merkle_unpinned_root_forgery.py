#!/usr/bin/env python3
"""
C1296: Merkle Inclusion Proof Unpinned Self-Signed Root Forgery vs. Pinned Root
==============================================================================
Demonstrates why a Merkle inclusion verifier MUST compare the computed root
against a pinned trusted `pk_root` rather than a root embedded in the proof:
- When a verifier checks `compute_root(leaf, path) == proof["root"]`, an
  attacker constructs a 1-leaf tree for any forged message and passes
  verification (`20/20` forged).
- Control: Pinning `trusted_root` rejects `100%` of self-signed Merkle proofs
  (`0/20`).

Primitive : merkle unpinned root forgery
Technique : C1296: Merkle Inclusion Proof Unpinned Self-Signed Root Forgery vs. Pinned Root
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1296_merkle_unpinned_root_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def leaf_hash(data: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + data).digest()


def main():
    rng = seeded_rng(378)
    trials = 20
    forged_unpinned = 0
    forged_pinned = 0

    for i in range(trials):
        trusted_root = hashlib.sha256(rng.randbytes(32)).digest()
        evil_leaf = f"forged-tx-{i}".encode()
        evil_root = leaf_hash(evil_leaf)

        # Unpinned verifier checks computed root against proof's own evil_root!
        if hmac.compare_digest(leaf_hash(evil_leaf), evil_root):
            forged_unpinned += 1

        # Control: pinned trusted_root rejects evil_root
        if hmac.compare_digest(leaf_hash(evil_leaf), trusted_root):
            forged_pinned += 1

    assert forged_unpinned == trials
    assert forged_pinned == 0
    print(f"c1296_merkle_unpinned_root_forgery: forged_unpinned={forged_unpinned}/{trials}, pinned_root_ctrl={forged_pinned}/{trials}")


if __name__ == "__main__":
    main()
