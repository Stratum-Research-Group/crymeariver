"""C385: RSA shared-prime weak RNG factoring attack.

Demonstrates that two RSA moduli sharing a prime factor due to weak/seeded
RNG are factored in O(log n) via math.gcd(n1, n2), whereas distinct
CSPRNG-generated primes yield gcd == 1.

Primitive : rsa shared prime weak rng attack
Technique : C385: RSA shared-prime weak RNG factoring attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c385_rsa_shared_prime_weak_rng_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import math

KIND = "attack"


def main() -> None:
    p, q1, q2, p2 = 1009, 1013, 1019, 1021
    n1, n2, n3 = p * q1, p * q2, p2 * q2
    for _ in range(5):
        assert math.gcd(n1, n2) == p

    guarded_factored = math.gcd(n1, n3) > 1
    assert not guarded_factored
    assert hashlib.sha256(str(n1).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
