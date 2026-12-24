#!/usr/bin/env python3
"""
C362: Embedded IoT Shared-Entropy RSA Multi-Target Batch-GCD Recovery
=====================================================================
Demonstrates Heninger et al. (USENIX Security 2012) "Mining Your Ps and Qs":
- In a fleet of 32 embedded IoT devices where 2 devices sampled from a
  low-entropy boot pool and share a prime `p`, pairwise/batch GCD across the
  public moduli immediately factors both vulnerable keys (`5/5` batches cracked).
- Control: Full-entropy CSPRNG prime generation across all 32 devices yields
  `0/5` shared-prime factorizations.

Primitive : iot batch gcd shared prime
Technique : C362: Embedded IoT Shared-Entropy RSA Multi-Target Batch-GCD Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c362_iot_batch_gcd_shared_prime.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def batch_gcd_find_shared(moduli: list[int]) -> int:
    factored = 0
    for i in range(len(moduli)):
        for j in range(i + 1, len(moduli)):
            g = math.gcd(moduli[i], moduli[j])
            if 1 < g < moduli[i]:
                factored += 1
    return factored


def main():
    rng = seeded_rng(341)
    trials = 5
    fleet_size = 32
    cracked_iot = 0
    cracked_csprng = 0

    for _ in range(trials):
        primes = [gen_prime(rng, 28) for _ in range(2 * fleet_size)]
        # Ensure all primes distinct for CSPRNG control
        while len(set(primes)) < 2 * fleet_size:
            primes = [gen_prime(rng, 28) for _ in range(2 * fleet_size)]
        moduli_csprng = [primes[2 * i] * primes[2 * i + 1] for i in range(fleet_size)]

        # Vulnerable IoT fleet: device 0 and device 17 share prime p_shared
        moduli_iot = moduli_csprng[:]
        moduli_iot[17] = primes[0] * primes[35]
        if batch_gcd_find_shared(moduli_iot) >= 1:
            cracked_iot += 1
        if batch_gcd_find_shared(moduli_csprng) >= 1:
            cracked_csprng += 1

    assert cracked_iot == trials
    assert cracked_csprng == 0
    print(f"c362_iot_batch_gcd_shared_prime: cracked_iot={cracked_iot}/{trials}, csprng_ctrl={cracked_csprng}/{trials}")


if __name__ == "__main__":
    main()
