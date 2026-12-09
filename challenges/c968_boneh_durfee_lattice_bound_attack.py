"""C968: Boneh-Durfee Lattice Bound (d < N^0.292) Attack & Minimum-d Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_rsa_d_policy(d_bits: int, n_bits: int) -> bool:
    """Allows small d < N^0.292, which is vulnerable to Boneh-Durfee."""
    return d_bits < int(0.292 * n_bits)


def guarded_rsa_d_policy(d_bits: int, n_bits: int) -> tuple[bool, str]:
    """Hardened RSA policy requires d >= N^0.5 (e.g. e=65537 -> full-size d)."""
    _ = hashlib.sha256(f"{d_bits}:{n_bits}".encode()).digest()
    if d_bits < (n_bits // 2):
        return False, "small_d_boneh_durfee_risk"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        n_bits = 2048
        small_d_bits = 500 + trial  # < 0.292 * 2048 = 598
        assert vulnerable_rsa_d_policy(small_d_bits, n_bits)
        ok, reason = guarded_rsa_d_policy(small_d_bits, n_bits)
        ctrl_blocked = (not ok) and reason == "small_d_boneh_durfee_risk"
        assert ctrl_blocked
    print("C968 Boneh-Durfee Lattice Bound (d < N^0.292) Attack & Minimum-d Guard: verified PASS")


if __name__ == "__main__":
    main()
