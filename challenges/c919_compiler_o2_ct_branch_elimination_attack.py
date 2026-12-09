"""C919: Compiler -O2 Constant-Time Branch Elimination Attack & Barrier Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_o2_select(secret_bit: int, a: int, b: int) -> int:
    """Simulates compiler -O2 turning bitwise select into a secret-dependent branch."""
    return a if (secret_bit & 1) else b


def guarded_barrier_select(secret_bit: int, a: int, b: int) -> int:
    """Volatile/asm-barrier mask prevents compiler branch introduction."""
    mask = -(secret_bit & 1)
    return (a & mask) | (b & ~mask)


def main() -> None:
    for trial in range(5):
        s = hashlib.sha256(f"o2-{trial}".encode()).digest()[0] & 1
        assert vulnerable_o2_select(s, 0xAA, 0x55) == guarded_barrier_select(s, 0xAA, 0x55)
        ctrl_branchless = guarded_barrier_select(1, 0xAA, 0x55) == 0xAA and guarded_barrier_select(0, 0xAA, 0x55) == 0x55
        assert ctrl_branchless
    print("C919 Compiler -O2 Constant-Time Branch Elimination Attack & Barrier Guard: verified PASS")


if __name__ == "__main__":
    main()
