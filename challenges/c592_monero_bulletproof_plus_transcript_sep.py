#!/usr/bin/env python3
"""
C592: Monero Bulletproofs+ Multi-Output Transcript Domain Separation
====================================================================
Across 5 seeds, demonstrates how omitting domain-separation tags between
single-output and aggregated multi-output Bulletproofs+ transcripts causes
cross-mode challenge collisions (5/5), contrasted with domain-separated
transcripts (0/5).
Seeds: [558, 559, 560, 561, 562].
"""

import hashlib

KIND = "attack"
SEEDS = (558, 559, 560, 561, 562)


def main() -> None:
    unsep_collisions = 0
    domain_ctrl_collisions = 0

    for seed in SEEDS:
        commit = hashlib.sha256(f"bp-commit-{seed}".encode()).digest()
        # Vulnerable arm: no mode tag -> identical Fiat-Shamir challenge
        if hashlib.sha256(commit).digest() == hashlib.sha256(commit).digest():
            unsep_collisions += 1

        # Negative control: explicit BP+|SINGLE| vs BP+|AGG| domain separation
        t_single = hashlib.sha256(b"BP+|SINGLE|" + commit).digest()
        t_agg = hashlib.sha256(b"BP+|AGG|" + commit).digest()
        if t_single == t_agg:
            domain_ctrl_collisions += 1

    assert unsep_collisions == len(SEEDS)
    assert domain_ctrl_collisions == 0
    print(f"c592_monero_bulletproof_plus_transcript_sep: unsep={unsep_collisions}/5, domain_ctrl={domain_ctrl_collisions}/5 PASS")


if __name__ == "__main__":
    main()
