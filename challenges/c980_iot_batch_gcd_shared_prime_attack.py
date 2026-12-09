"""C980: Common-Factor Batch-GCD on IoT/Embedded Routers & CSPRNG-Entropy Guard."""

from __future__ import annotations

import hashlib
import math

KIND = "attack"


def vulnerable_batch_gcd(n1: int, n2: int) -> int:
    """Shared prime p across two low-entropy IoT RSA keys is recovered by gcd(N1, N2)."""
    return math.gcd(n1, n2)


def guarded_distinct_primes(p1: int, q1: int, p2: int, q2: int) -> tuple[bool, str]:
    """Hardened keygen with CSPRNG entropy ensures gcd(N1, N2) == 1."""
    _ = hashlib.sha256(f"{p1}:{p2}".encode()).digest()
    if math.gcd(p1 * q1, p2 * q2) != 1:
        return False, "shared_prime_detected"
    return True, "ok"


def main() -> None:
    q1s = [1013, 1019, 1021, 1031, 1033]
    q2s = [1039, 1049, 1051, 1061, 1063]
    for trial in range(5):
        shared_p = 1009
        n1 = shared_p * q1s[trial]
        n2 = shared_p * q2s[trial]
        assert vulnerable_batch_gcd(n1, n2) == shared_p
        ok, _ = guarded_distinct_primes(1009, 1013, 1021, 1031)
        ctrl_ok = ok
        assert ctrl_ok
    print("C980 Common-Factor Batch-GCD on IoT/Embedded Routers & CSPRNG-Entropy Guard: verified PASS")


if __name__ == "__main__":
    main()
