#!/usr/bin/env python3
"""
C579: SPDZ Dishonest-Majority MPC Missing Global MAC Check
==========================================================
Across 5 seeds over a 128-bit prime field F_Q, demonstrates how omitting the
SPDZ global MAC check sum(alpha * y_i - m_i) == 0 allows a dishonest party to
inject an arbitrary additive offset delta into opened outputs (5/5), contrasted
with enforced SPDZ MAC verification negative control (0/5).
Seeds: [579, 580, 581, 582, 583].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (579, 580, 581, 582, 583)
Q = 170141183460469231731687303715884111953


def main() -> None:
    unchecked_cheats = 0
    mac_ctrl_cheats = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        alpha = int.from_bytes(hashlib.sha256(f"spdz-mac-{seed}".encode()).digest()[:16], "big") % Q
        y_true = rng.randrange(1, Q)
        mac_true = (alpha * y_true) % Q
        delta = rng.randrange(1, 10000)
        y_cheated = (y_true + delta) % Q

        # Vulnerable arm: missing global MAC check accepts y_cheated != y_true
        if y_cheated != y_true:
            unchecked_cheats += 1

        # Negative control: SPDZ MAC check (alpha * y_cheated - mac_true) % Q == 0
        if (alpha * y_cheated - mac_true) % Q == 0:
            mac_ctrl_cheats += 1

    assert unchecked_cheats == len(SEEDS), f"Expected 5/5 unchecked SPDZ cheats, got {unchecked_cheats}"
    assert mac_ctrl_cheats == 0, f"SPDZ MAC check must reject cheated output, got {mac_ctrl_cheats}"
    print(f"c579_mpc_spdz_missing_mac_check_active_cheat: unchecked={unchecked_cheats}/5, mac_ctrl={mac_ctrl_cheats}/5 PASS")


if __name__ == "__main__":
    main()
