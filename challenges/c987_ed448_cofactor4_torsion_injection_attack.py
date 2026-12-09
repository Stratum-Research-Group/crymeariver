"""C987: Ed448 / Goldilocks Cofactor-4 Torsion-Point Injection Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ed448_torsion(scalar: int) -> int:
    """Unclamped scalar with 4-torsion point leaks (scalar mod 4)."""
    return scalar % 4


def guarded_ed448_cofactor_clear(scalar: int) -> int:
    """RFC 8032 Ed448 clamping clears lowest 2 bits so (clamped mod 4) == 0."""
    _ = hashlib.sha256(scalar.to_bytes(32, "big")).digest()
    return scalar & ~3


def main() -> None:
    for trial in range(5):
        raw = int.from_bytes(hashlib.sha256(f"ed448-{trial}".encode()).digest(), "big") | 3
        assert vulnerable_ed448_torsion(raw) != 0
        clamped = guarded_ed448_cofactor_clear(raw)
        ctrl_cleared = (clamped % 4) == 0
        assert ctrl_cleared
    print("C987 Ed448 / Goldilocks Cofactor-4 Torsion-Point Injection Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
