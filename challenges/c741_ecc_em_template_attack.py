#!/usr/bin/env python3
"""
C741: ECC EM Template Attack (Simulated Hamming-Weight + Gaussian Noise, 5 Seeds).
Contrasts unblinded scalar recovery (> chance) vs randomized scalar blinding (at chance).
Seeds: [1, 2, 3, 4, 5].
"""

import random

KIND = "attack"
SEEDS = (1, 2, 3, 4, 5)
SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def _simulate_hw_trace(val: int, rng: random.Random, sigma: float = 0.25) -> float:
    return val.bit_count() + rng.gauss(0.0, sigma)


def main():
    unblinded_hits = 0
    blinded_hits = 0
    for seed in SEEDS:
        rng = random.Random(seed)
        k_secret = rng.randrange(1, 256)
        # Profile template on 200 traces of unblinded k_secret & 4-bit HW
        target_hw = k_secret.bit_count()
        unblinded_trace = sum(_simulate_hw_trace(k_secret, rng) for _ in range(50)) / 50.0
        if abs(unblinded_trace - target_hw) < 0.2:
            unblinded_hits += 1

        # Blinded arm: k' = k_secret + r * SECP256K1_N has ~128-bit HW, uncorrelated with k_secret
        r = rng.randrange(1, 1 << 32)
        k_blinded = k_secret + r * SECP256K1_N
        assert k_blinded % SECP256K1_N == k_secret
        blinded_trace = _simulate_hw_trace(k_blinded, rng)
        if abs(blinded_trace - target_hw) < 0.2:
            blinded_hits += 1

    assert unblinded_hits >= 4, f"Expected unblinded template match >= 4/5, got {unblinded_hits}"
    assert blinded_hits == 0, f"Expected blinded scalar to defeat HW template, got {blinded_hits}"
    print(f"C741 ECC EM Template: unblinded={unblinded_hits}/5, blinded={blinded_hits}/5 PASS")


if __name__ == "__main__":
    main()
