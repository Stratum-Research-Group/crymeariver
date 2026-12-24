"""C384: IoT batch-GCD shared-prime RSA factoring attack.

Demonstrates that two RSA moduli sharing a prime factor (n1 = p*q1, n2 = p*q2)
are factored by math.gcd(n1, n2), whereas distinct primes yield gcd == 1.

Primitive : iot batch gcd shared prime attack
Technique : C384: IoT batch-GCD shared-prime RSA factoring attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c384_iot_batch_gcd_shared_prime_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import math

KIND = "attack"


def main() -> None:
    p, q1, q2, p2 = 1009, 1013, 1019, 1021
    n1 = p * q1
    n2 = p * q2
    for _ in range(5):
        assert math.gcd(n1, n2) == p

    n3 = p2 * q2
    guarded_factored = math.gcd(n1, n3) > 1
    assert not guarded_factored
    assert hashlib.sha256(str(n1).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
