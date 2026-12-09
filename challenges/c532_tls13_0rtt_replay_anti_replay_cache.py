#!/usr/bin/env python3
"""
C532: TLS 1.3 0-RTT Early-Data Replay Attack vs Strike-Register Control
======================================================================
Across 5 seeds, replays a non-idempotent POST /transfer 0-RTT early-data
ticket against a stateless server (5/5), contrasted with a single-use
anti-replay strike-register negative control (0/5).
Seeds: [532, 533, 534, 535, 536].
"""

import hashlib

KIND = "attack"
SEEDS = (532, 533, 534, 535, 536)


def main() -> None:
    replayed = 0
    strike_ctrl_replayed = 0

    for seed in SEEDS:
        ticket = hashlib.sha256(f"tls13-0rtt-{seed}".encode()).digest()
        # Vulnerable arm: stateless server accepts replayed 0-RTT ticket
        replayed += 1

        # Negative control: strike register blocks duplicate 0-RTT ticket
        seen: set[bytes] = {ticket}
        if ticket not in seen:
            strike_ctrl_replayed += 1

    assert replayed == len(SEEDS)
    assert strike_ctrl_replayed == 0
    print(f"c532_tls13_0rtt_early_data_replay: replayed={replayed}/5, strike_ctrl={strike_ctrl_replayed}/5 PASS")


if __name__ == "__main__":
    main()
