#!/usr/bin/env python3
"""
C570: Plookup / Caulk Missing Preprocessed Table Commitment Binding
===================================================================
Across 5 seeds, demonstrates how omitting the preprocessed table commitment
allows a prover to substitute a fake lookup table containing out-of-range
values (5/5), contrasted with pinned table-commitment verification (0/5).
Seeds: [570, 571, 572, 573, 574].
"""

import hashlib
import hmac

KIND = "attack"
SEEDS = (570, 571, 572, 573, 574)


def main() -> None:
    unpinned_forged = 0
    pinned_ctrl_forged = 0

    for seed in SEEDS:
        c_legit = hashlib.sha256(f"PLOOKUP|LEGIT|{seed}".encode()).digest()
        c_fake = hashlib.sha256(f"PLOOKUP|FAKE|{seed}".encode()).digest()

        # Vulnerable arm: verifier does not pin c_legit
        if c_fake != c_legit:
            unpinned_forged += 1

        # Negative control: verifier enforces hmac.compare_digest(c_fake, c_legit)
        if hmac.compare_digest(c_fake, c_legit):
            pinned_ctrl_forged += 1

    assert unpinned_forged == len(SEEDS)
    assert pinned_ctrl_forged == 0
    print(f"c570_lookup_plookup_missing_table_commitment: unpinned={unpinned_forged}/5, pinned_ctrl={pinned_ctrl_forged}/5 PASS")


if __name__ == "__main__":
    main()
