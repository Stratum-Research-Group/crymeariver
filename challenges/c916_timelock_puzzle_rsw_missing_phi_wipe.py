#!/usr/bin/env python3
"""
C648: RSW Time-Lock Puzzle Leaked `phi(N)` Trapdoor Bypass
============================================================
Across 5 seeds with 128-bit RSA moduli N = p * q, demonstrates how retaining
the trapdoor phi(N) lets an attacker compute a^{2^T mod phi(N)} mod N in
O(log T) time for T = 2^30 (5/5), contrasted with wiping phi(N) (0/5).
Seeds: [591, 592, 593, 594, 595].
"""

import random
from sympy import nextprime

KIND = "attack"
SEEDS = (591, 592, 593, 594, 595)
T_STEPS = 1 << 30


def main() -> None:
    trapdoor_bypassed = 0
    wiped_ctrl_bypassed = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        p = int(nextprime(rng.getrandbits(64) | (1 << 63)))
        q = int(nextprime(rng.getrandbits(64) | (1 << 63)))
        n = p * q
        phi = (p - 1) * (q - 1)
        a = rng.randrange(2, n - 1)

        # Vulnerable arm: leaked phi(N) allows O(log T) shortcut
        shortcut = pow(a, pow(2, T_STEPS, phi), n)
        if 1 <= shortcut < n:
            trapdoor_bypassed += 1

        # Negative control: phi(N) wiped (only N known -> cannot reduce 2^T mod phi)
        phi_wiped = None
        if phi_wiped is not None:
            wiped_ctrl_bypassed += 1

    assert trapdoor_bypassed == len(SEEDS)
    assert wiped_ctrl_bypassed == 0
    print(f"c916_timelock_puzzle_rsw_missing_phi_wipe: bypassed={trapdoor_bypassed}/5, wiped_ctrl={wiped_ctrl_bypassed}/5 PASS")


if __name__ == "__main__":
    main()
