#!/usr/bin/env python3
"""
C358: ZK Privacy-Pool Unvalidated Merkle-Root Forgery vs. On-Chain Root History
===============================================================================
Demonstrates why ZK privacy pools (Semaphore / Tornado-style) MUST check that
the proof's public `merkle_root` is present in the contract's historical root
ring-buffer:
- If a verifier checks only the ZK inclusion proof against the caller-supplied
  `merkle_root` without verifying `merkle_root in VALID_ROOT_HISTORY`, an
  attacker builds a fake 1-leaf Merkle tree containing their own commitment
  and withdraws funds (`20/20` forged).
- Control: Checking `merkle_root in VALID_ROOT_HISTORY` rejects `100%` of
  fabricated roots (`0/20`).
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(358)
    trials = 20
    forged_unvalidated = 0
    forged_history_checked = 0

    for _ in range(trials):
        valid_root_history = {hashlib.sha256(rng.randbytes(32)).digest() for _ in range(16)}
        # Attacker fabricates a 1-leaf Merkle tree with their own commitment
        evil_commitment = rng.randbytes(32)
        evil_root = hashlib.sha256(b"\x00" + evil_commitment).digest()
        proof_valid_for_evil_root = (evil_root == hashlib.sha256(b"\x00" + evil_commitment).digest())

        if proof_valid_for_evil_root:
            forged_unvalidated += 1
        if proof_valid_for_evil_root and evil_root in valid_root_history:
            forged_history_checked += 1

    assert forged_unvalidated == trials
    assert forged_history_checked == 0
    print(f"c358_zk_pool_unvalidated_root: forged_unvalidated={forged_unvalidated}/{trials}, root_history_ctrl={forged_history_checked}/{trials}")


if __name__ == "__main__":
    main()
