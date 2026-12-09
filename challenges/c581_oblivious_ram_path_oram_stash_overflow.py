#!/usr/bin/env python3
"""
C581: Path ORAM Stash-Size Side-Channel Leakage vs Constant-Time Full Scan
=========================================================================
Across 5 seeds, demonstrates how an early-exit Path ORAM stash scan leaks
the secret stash occupancy count via iteration count (5/5), contrasted with
a constant-time full-stash scan over all 16 slots (0/5).
Seeds: [581, 582, 583, 584, 585].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (581, 582, 583, 584, 585)


def main() -> None:
    early_exit_leaks = 0
    ct_scan_leaks = 0

    for seed in SEEDS:
        rng = random.Random(int.from_bytes(hashlib.sha256(f"oram-{seed}".encode()).digest()[:8], "big"))
        occ = rng.randrange(1, 12)
        stash = [1] * occ + [0] * (16 - occ)

        # Vulnerable arm: early-exit scan stops at first empty slot -> leaks occ
        early_steps = 0
        for slot in stash:
            early_steps += 1
            if slot == 0:
                break
        if early_steps == occ + 1:
            early_exit_leaks += 1

        # Negative control: constant-time full scan always visits all 16 slots
        ct_steps = sum(1 for _ in stash)
        if ct_steps != len(stash):
            ct_scan_leaks += 1

    assert early_exit_leaks == len(SEEDS)
    assert ct_scan_leaks == 0
    print(f"c581_oblivious_ram_path_oram_stash_overflow: early_leaks={early_exit_leaks}/5, ct_scan_ctrl={ct_scan_leaks}/5 PASS")


if __name__ == "__main__":
    main()
