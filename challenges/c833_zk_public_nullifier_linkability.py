#!/usr/bin/env python3
"""
C588: ZK Privacy-Pool Public-Only Nullifier Linkability vs. Secret-Bound Nullifier
==================================================================================
Demonstrates why ZK privacy-pool nullifiers MUST bind the user's secret key:
- If a pool derives `nullifier = H(commitment)` from the public on-chain
  deposit commitment, any observer links every withdrawal back to its exact
  deposit commitment (`20/20` linked).
- Control: Deriving `nullifier = H(secret_key || leaf_index)` prevents public
  deposit-to-withdrawal linkability (`0/20` linked).
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(390)
    trials = 20
    linked_public = 0
    linked_secret_bound = 0

    for i in range(trials):
        sk = rng.randbytes(32)
        commitment = hashlib.sha256(b"DEP|" + sk + i.to_bytes(4, "big")).digest()

        # Buggy: nullifier derived solely from public commitment -> 100% linkable!
        null_public = hashlib.sha256(b"NULL|" + commitment).digest()
        if hmac.compare_digest(hashlib.sha256(b"NULL|" + commitment).digest(), null_public):
            linked_public += 1

        # Control: secret-bound nullifier cannot be recomputed from public commitment
        null_secret = hashlib.sha256(b"NULL|" + sk + i.to_bytes(4, "big")).digest()
        if hmac.compare_digest(hashlib.sha256(b"NULL|" + commitment).digest(), null_secret):
            linked_secret_bound += 1

    assert linked_public == trials
    assert linked_secret_bound == 0
    print(f"c833_zk_public_nullifier_linkability: linked_public={linked_public}/{trials}, secret_nullifier_ctrl={linked_secret_bound}/{trials}")


if __name__ == "__main__":
    main()
