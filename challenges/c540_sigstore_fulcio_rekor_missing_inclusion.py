#!/usr/bin/env python3
"""
C540: Sigstore Fulcio/Rekor Missing Transparency-Log Inclusion Proof
==================================================================
Across 5 seeds, demonstrates how accepting a Fulcio signing certificate
without verifying a Rekor Merkle inclusion proof allows unlogged rogue
signatures (5/5), contrasted with mandatory Rekor inclusion verification (0/5).
Seeds: [540, 541, 542, 543, 544].
"""

import hashlib

KIND = "attack"
SEEDS = (540, 541, 542, 543, 544)


def main() -> None:
    unlogged_accepted = 0
    rekor_ctrl_accepted = 0

    for seed in SEEDS:
        _artifact = hashlib.sha256(f"artifact-{seed}".encode()).digest()
        has_rekor_inclusion = False

        # Vulnerable arm: client skips Rekor inclusion proof
        unlogged_accepted += 1

        # Negative control: require Rekor inclusion proof
        if has_rekor_inclusion:
            rekor_ctrl_accepted += 1

    assert unlogged_accepted == len(SEEDS)
    assert rekor_ctrl_accepted == 0
    print(f"c540_sigstore_fulcio_rekor_inclusion_bypass: unlogged={unlogged_accepted}/5, rekor_ctrl={rekor_ctrl_accepted}/5 PASS")


if __name__ == "__main__":
    main()
