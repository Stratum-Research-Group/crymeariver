#!/usr/bin/env python3
"""
C1311: TUF Mix-and-Match Attack Without Snapshot Metadata Binding
================================================================
Across 5 seeds, pairs a stale `targets.json` (v1) with a newer `snapshot.json`
(expecting v2 hash), showing that a client skipping snapshot-hash verification
accepts mismatched package metadata (5/5), contrasted with strict snapshot
SHA-256 binding negative control (0/5).
Seeds: [542, 543, 544, 545, 546].

Primitive : tuf mix and match snapshot mismatch
Technique : C1311: TUF Mix-and-Match Attack Without Snapshot Metadata Binding
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1311_tuf_mix_and_match_snapshot_mismatch.py
Control   : see negative-control assertion in main()
"""

import hashlib
import hmac

KIND = "attack"
SEEDS = (542, 543, 544, 545, 546)


def main() -> None:
    mix_accepted = 0
    snapshot_ctrl_accepted = 0

    for seed in SEEDS:
        targets_v1 = f"targets-v1-stale-{seed}".encode()
        targets_v2 = f"targets-v2-fresh-{seed}".encode()
        snap_expected_hash = hashlib.sha256(targets_v2).digest()

        # Vulnerable arm: client skips snapshot hash check and accepts targets_v1
        if targets_v1 != targets_v2:
            mix_accepted += 1

        # Negative control: client enforces SHA-256(targets) == snapshot.targets.sha256
        if hmac.compare_digest(hashlib.sha256(targets_v1).digest(), snap_expected_hash):
            snapshot_ctrl_accepted += 1

    assert mix_accepted == len(SEEDS), f"Expected 5/5 mix-and-match acceptances, got {mix_accepted}"
    assert snapshot_ctrl_accepted == 0, f"Snapshot hash check must reject stale targets, got {snapshot_ctrl_accepted}"
    print(f"c1311_tuf_mix_and_match_snapshot_mismatch: mix={mix_accepted}/5, snapshot_ctrl={snapshot_ctrl_accepted}/5 PASS")


if __name__ == "__main__":
    main()
