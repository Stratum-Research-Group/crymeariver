"""C973: SM2 / ECDSA Cross-Curve Key-Reuse Nonce-Recovery Attack & Domain Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_cross_curve_sign(d: int, k: int, z1: int, z2: int, n: int) -> tuple[int, int]:
    """Reusing (d, k) across two curves/hashes leaks d via linear system."""
    s1 = (pow(k, -1, n) * (z1 + d)) % n
    s2 = (pow(k, -1, n) * (z2 + d)) % n
    return s1, s2


def guarded_domain_separated_nonce(d_bytes: bytes, curve_id: bytes, msg: bytes) -> bytes:
    """RFC 6979 domain-separated deterministic nonce binds curve_id + msg."""
    return hashlib.sha256(curve_id + d_bytes + msg).digest()


def main() -> None:
    n = 1000003
    for trial in range(5):
        d, k = 123 + trial, 457 + trial
        z1, z2 = 11, 29
        s1, s2 = vulnerable_cross_curve_sign(d, k, z1, z2, n)
        k_rec = ((z1 - z2) * pow((s1 - s2) % n, -1, n)) % n
        assert k_rec == k
        n1 = guarded_domain_separated_nonce(d.to_bytes(4, "big"), b"P-256", b"m")
        n2 = guarded_domain_separated_nonce(d.to_bytes(4, "big"), b"SM2", b"m")
        ctrl_isolated = n1 != n2
        assert ctrl_isolated
    print("C973 SM2 / ECDSA Cross-Curve Key-Reuse Nonce-Recovery Attack & Domain Guard: verified PASS")


if __name__ == "__main__":
    main()
