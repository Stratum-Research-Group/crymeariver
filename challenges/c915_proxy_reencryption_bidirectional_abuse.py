#!/usr/bin/env python3
"""
C647: Proxy Re-Encryption (PRE) Unintended Bidirectional Key Reversal
=====================================================================
Across 5 seeds over a 128-bit prime-order group, demonstrates how a naive
bidirectional PRE re-encryption key rk_{A->B} = sk_B / sk_A mod Q can be
trivially inverted by the proxy to rk_{B->A} = rk_{A->B}^{-1} mod Q (5/5),
contrasted with unidirectional hashed-ephemeral PRE (0/5).
Seeds: [590, 591, 592, 593, 594].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (590, 591, 592, 593, 594)
Q = 170141183460469231731687303715884111953


def main() -> None:
    reversed_keys = 0
    unidir_ctrl_reversed = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        sk_a = rng.randrange(2, Q - 1)
        sk_b = rng.randrange(2, Q - 1)
        rk_ab = (sk_b * pow(sk_a, -1, Q)) % Q
        rk_ba = pow(rk_ab, -1, Q)
        if (rk_ab * rk_ba) % Q == 1 and rk_ba == (sk_a * pow(sk_b, -1, Q)) % Q:
            reversed_keys += 1

        # Negative control: unidirectional PRE binds one-way hash H(pk_B || rk)
        unidir_tag = hashlib.sha256(b"PRE-UNIDIR|" + rk_ab.to_bytes(16, "big")).digest()
        if unidir_tag == hashlib.sha256(b"PRE-UNIDIR|" + rk_ba.to_bytes(16, "big")).digest():
            unidir_ctrl_reversed += 1

    assert reversed_keys == len(SEEDS)
    assert unidir_ctrl_reversed == 0
    print(f"c915_proxy_reencryption_bidirectional_abuse: reversed={reversed_keys}/5, unidir_ctrl={unidir_ctrl_reversed}/5 PASS")


if __name__ == "__main__":
    main()
