#!/usr/bin/env python3
"""
C593: Halo2 / IPA Polynomial Commitment Missing Blinding Factor
===============================================================
Across 5 seeds in a 128-bit safe-prime Pedersen group, demonstrates how
omitting the random blinding factor r (C = g^v * h^0) makes commitments
deterministic and leaks equality/value of small secret witnesses (5/5),
contrasted with randomized Pedersen blinding C = g^v * h^r (0/5).
Seeds: [566, 567, 568, 569, 570].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (566, 567, 568, 569, 570)
P = 340282366920938463463374607431768223907
Q = 170141183460469231731687303715884111953
G = 4
H = pow(G, 77712345, P)


def main() -> None:
    unblinded_recovered = 0
    blinded_ctrl_recovered = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        v_secret = rng.randrange(0, 64)

        # Vulnerable arm: deterministic commitment g^v mod P (r = 0) leaks v_secret
        c_unblinded = pow(G, v_secret, P)
        guess = next((cand for cand in range(64) if pow(G, cand, P) == c_unblinded), -1)
        if guess == v_secret:
            unblinded_recovered += 1

        # Negative control: randomized Pedersen blinding C = g^v * h^r mod P
        r_blind = int.from_bytes(hashlib.sha256(f"ipa-blind-{seed}".encode()).digest(), "big") % Q
        c_blinded = (pow(G, v_secret, P) * pow(H, r_blind, P)) % P
        guess_b = next((cand for cand in range(64) if pow(G, cand, P) == c_blinded), -1)
        if guess_b == v_secret:
            blinded_ctrl_recovered += 1

    assert unblinded_recovered == len(SEEDS), f"Expected 5/5 unblinded recoveries, got {unblinded_recovered}"
    assert blinded_ctrl_recovered == 0, f"Blinded Pedersen commitment must hide witness, got {blinded_ctrl_recovered}"
    print(f"c593_halo2_ipa_missing_blind_zero_knowledge: unblinded={unblinded_recovered}/5, blinded_ctrl={blinded_ctrl_recovered}/5 PASS")


if __name__ == "__main__":
    main()
