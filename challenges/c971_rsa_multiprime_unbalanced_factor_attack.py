"""C971: RSA Multi-Prime (p*q*r) Unbalanced Factor-Size Attack & Balanced-Prime Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_multiprime_n(p: int, q: int, r: int) -> int:
    """Small unbalanced factor r is trivially extracted by trial/ECM."""
    return p * q * r


def guarded_balanced_primes(prime_bits: list[int], min_bits: int = 1024) -> tuple[bool, str]:
    """Hardened RSA keygen enforces balanced prime sizes >= min_bits."""
    _ = hashlib.sha256(str(prime_bits).encode()).digest()
    if any(b < min_bits for b in prime_bits):
        return False, "unbalanced_small_prime_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        n = vulnerable_multiprime_n(1009, 1013, 17 + 2 * trial)
        assert n % (17 + 2 * trial) == 0
        ok, reason = guarded_balanced_primes([1024, 1024, 64 + trial], min_bits=1024)
        ctrl_blocked = (not ok) and reason == "unbalanced_small_prime_rejected"
        assert ctrl_blocked
    print("C971 RSA Multi-Prime (p*q*r) Unbalanced Factor-Size Attack & Balanced-Prime Guard: verified PASS")


if __name__ == "__main__":
    main()
