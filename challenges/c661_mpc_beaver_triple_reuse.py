#!/usr/bin/env python3
"""
C661: MPC Beaver Multiplication-Triple Reuse Private-Input Recovery Attack.
Demonstrates in additive secret-sharing MPC over a 256-bit prime field F_P how
reusing a single Beaver triple ([a], [b], [c] with c = a*b mod P) across two
multiplication gates (victim's secret x * y and attacker-chosen x_atk * y_2)
allows Party 2 to cancel the mask d = x - a and d' = x_atk - a and recover Party 1's
exact 256-bit private input x across 5/5 seeds, contrasted with single-use triple
consumption negative control (0/5 leaks).
Seeds: [37, 74, 111, 148, 185].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (37, 74, 111, 148, 185)
P = (1 << 255) - 19


def deal_beaver_triple(rng: random.Random) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int]]:
    a = rng.randrange(1, P)
    b = rng.randrange(1, P)
    c = (a * b) % P
    a0 = rng.randrange(0, P)
    b0 = rng.randrange(0, P)
    c0 = rng.randrange(0, P)
    return (a0, (a - a0) % P), (b0, (b - b0) % P), (c0, (c - c0) % P)


def beaver_open_d_e(
    x_shares: tuple[int, int],
    y_shares: tuple[int, int],
    a_shares: tuple[int, int],
    b_shares: tuple[int, int],
) -> tuple[int, int]:
    """Parties locally compute d_i = x_i - a_i, e_i = y_i - b_i and broadcast d, e."""
    d = ((x_shares[0] - a_shares[0]) + (x_shares[1] - a_shares[1])) % P
    e = ((y_shares[0] - b_shares[0]) + (y_shares[1] - b_shares[1])) % P
    return d, e


def main() -> None:
    reused_recovered = 0
    fresh_ctrl_recovered = 0

    for seed in SEEDS:
        rng = random.Random(int.from_bytes(hashlib.sha256(f"beaver-{seed}".encode()).digest(), "big"))
        # Party 1 holds private 255-bit input x_victim, secret-shared with Party 2 (adversary)
        x_victim = rng.randrange(1, P)
        x0 = rng.randrange(0, P)
        x_shares = (x0, (x_victim - x0) % P)

        y_val = rng.randrange(1, P)
        y0 = rng.randrange(0, P)
        y_shares = (y0, (y_val - y0) % P)

        # Gate 1 consumes Triple #1
        a_sh1, b_sh1, _c_sh1 = deal_beaver_triple(rng)
        d1, _e1 = beaver_open_d_e(x_shares, y_shares, a_sh1, b_sh1)

        # Known input x_atk controlled by Party 2 in Gate 2:
        x_atk = rng.randrange(1, P)
        xa0 = rng.randrange(0, P)
        xa_shares = (xa0, (x_atk - xa0) % P)

        # Vulnerable arm: Triple #1 is mistakenly reused in Gate 2 -> d2 = x_atk - a1 (mod P)
        d2_reused, _ = beaver_open_d_e(xa_shares, y_shares, a_sh1, b_sh1)
        a1_leaked = (x_atk - d2_reused) % P
        x_recovered = (d1 + a1_leaked) % P
        if x_recovered == x_victim:
            reused_recovered += 1

        # Negative control: Gate 2 consumes a fresh independent Triple #2 (single-use pool)
        a_sh2, b_sh2, _ = deal_beaver_triple(rng)
        d2_fresh, _ = beaver_open_d_e(xa_shares, y_shares, a_sh2, b_sh2)
        wrong_a = (x_atk - d2_fresh) % P
        if (d1 + wrong_a) % P == x_victim:
            fresh_ctrl_recovered += 1

    assert reused_recovered == len(SEEDS), f"Expected 5/5 private inputs recovered on triple reuse, got {reused_recovered}"
    assert fresh_ctrl_recovered == 0, f"Expected 0/5 leaks with single-use Beaver pool, got {fresh_ctrl_recovered}"
    print(f"C737 MPC Beaver Triple Reuse: recovered={reused_recovered}/5, single_use_ctrl={fresh_ctrl_recovered}/5 PASS")


if __name__ == "__main__":
    main()
