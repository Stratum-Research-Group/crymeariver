"""C953: Curve25519 Cofactor-8 Torsion-Component Key-Leak Attack & Clamping Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_torsion_leak(scalar: int) -> int:
    """Unclamped scalar leaks (scalar mod 8) when multiplied by 8-torsion point."""
    return scalar % 8


def guarded_clamped_scalar(scalar: int) -> int:
    """RFC 7748 clamping clears lowest 3 bits so (clamped mod 8) == 0."""
    _ = hashlib.sha256(scalar.to_bytes(32, "big")).digest()
    return scalar & ~7


def main() -> None:
    for trial in range(5):
        raw = int.from_bytes(hashlib.sha256(f"c25519-{trial}".encode()).digest(), "big") | 3
        assert vulnerable_torsion_leak(raw) != 0
        clamped = guarded_clamped_scalar(raw)
        ctrl_cleared = (clamped % 8) == 0
        assert ctrl_cleared
    print("C953 Curve25519 Cofactor-8 Torsion-Component Key-Leak Attack & Clamping Guard: verified PASS")


if __name__ == "__main__":
    main()
