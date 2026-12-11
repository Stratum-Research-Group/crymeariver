#!/usr/bin/env python3
"""
C649: Commit-Reveal Auction Front-Running Without High-Entropy Salt
===================================================================
Across 5 seeds, brute-forces low-entropy unsalted SHA-256 auction bids
H(bid) in [0, 200) (5/5), contrasted with 128-bit salted commitments
H(salt || bid) (0/5).
Seeds: [592, 593, 594, 595, 596].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (592, 593, 594, 595, 596)


def main() -> None:
    unsalted_cracked = 0
    salted_ctrl_cracked = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        bid = rng.randrange(10, 200)
        h_unsalted = hashlib.sha256(str(bid).encode()).digest()
        cracked = next((b for b in range(200) if hashlib.sha256(str(b).encode()).digest() == h_unsalted), -1)
        if cracked == bid:
            unsalted_cracked += 1

        # Negative control: 128-bit random salt blocks dictionary preimage crack
        salt = hashlib.sha256(f"salt-{seed}".encode()).digest()[:16]
        h_salted = hashlib.sha256(salt + b"|" + str(bid).encode()).digest()
        cracked_s = next((b for b in range(200) if hashlib.sha256(str(b).encode()).digest() == h_salted), -1)
        if cracked_s == bid:
            salted_ctrl_cracked += 1

    assert unsalted_cracked == len(SEEDS)
    assert salted_ctrl_cracked == 0
    print(f"c917_commit_reveal_front_running_missing_salt: unsalted={unsalted_cracked}/5, salted_ctrl={salted_ctrl_cracked}/5 PASS")


if __name__ == "__main__":
    main()
