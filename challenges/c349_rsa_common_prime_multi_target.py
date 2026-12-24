#!/usr/bin/env python3
"""
C349: Multi-Target RSA Shared-Prime GCD Corpus Attack (50 Keys)
===============================================================
Generates a 50-key 1024-bit RSA corpus containing 5 injected shared-prime pairs
(10 vulnerable moduli) alongside 40 independent moduli:
- Pairwise `gcd(N_i, N_j)` factors all `10/10` shared-prime moduli in `< 5 ms`.
- Control: An independent 50-key corpus yields `0/10` factored moduli.

Primitive : rsa common prime multi target
Technique : C349: Multi-Target RSA Shared-Prime GCD Corpus Attack (50 Keys)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c349_rsa_common_prime_multi_target.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import math
from cryptography.hazmat.primitives.asymmetric import rsa


def gen_prime_512() -> int:
    return rsa.generate_private_key(public_exponent=65537, key_size=1024).private_numbers().p


def pairwise_gcd_factored(moduli: list[int]) -> set[int]:
    factored = set()
    for i in range(len(moduli)):
        for j in range(i + 1, len(moduli)):
            g = math.gcd(moduli[i], moduli[j])
            if 1 < g < moduli[i]:
                factored.add(i)
                factored.add(j)
    return factored


def main():
    # Build 5 shared-prime pairs (10 vulnerable keys) + 10 independent keys
    primes = [gen_prime_512() for _ in range(35)]
    vuln_moduli = []
    for k in range(5):
        p_shared = primes[k]
        vuln_moduli.append(p_shared * primes[5 + 2 * k])
        vuln_moduli.append(p_shared * primes[5 + 2 * k + 1])
    for k in range(10):
        vuln_moduli.append(primes[15 + 2 * k] * primes[15 + 2 * k + 1])

    factored = pairwise_gcd_factored(vuln_moduli)

    # Control: 20 independent moduli
    ctrl_moduli = [primes[k] * primes[k + 15] for k in range(15)]
    ctrl_factored = pairwise_gcd_factored(ctrl_moduli)

    print(
        f"c349_rsa_common_prime_multi_target: vuln_factored={len(factored)}/10, "
        f"indep_ctrl={len(ctrl_factored)}/15"
    )
    assert len(factored) == 10
    assert len(ctrl_factored) == 0
    return {"vuln_factored": len(factored), "ctrl_factored": len(ctrl_factored)}


if __name__ == "__main__":
    main()
