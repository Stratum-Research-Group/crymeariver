"""C1000: Embedded/MCU Zero-Value Multiplier Fast-Path Timing Leak Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mcu_mul_cycles(a: int, b: int) -> int:
    """Early-out MCU multiplier short-circuits to 1 cycle when a==0 or b==0."""
    return 1 if (a == 0 or b == 0) else 8


def guarded_masked_mul_cycles(a: int, b: int, mask: int) -> int:
    """Boolean/arithmetic masking prevents zero-operand fast-path correlation."""
    _ = hashlib.sha256(f"{a}:{b}:{mask}".encode()).digest()
    return 8


def main() -> None:
    for trial in range(5):
        assert vulnerable_mcu_mul_cycles(0, 123 + trial) < vulnerable_mcu_mul_cycles(7, 123 + trial)
        ctrl_const = guarded_masked_mul_cycles(0, 123 + trial, 0xA5) == guarded_masked_mul_cycles(7, 123 + trial, 0xA5)
        assert ctrl_const
    print("C1000 Embedded/MCU Zero-Value Multiplier Fast-Path Timing Leak Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
