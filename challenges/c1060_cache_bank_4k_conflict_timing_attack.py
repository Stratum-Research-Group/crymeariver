"""C1060: L1D cache-bank conflict timing leak vs bank-uniform access.

Models how secret-dependent address bits ((addr >> 2) & 0xF) cause L1D
cache-bank conflicts, and contrasts with a constant-time bank-uniform scan.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def bank_uniform_scan(banks: list[int], secret_bank: int) -> int:
    acc = 0
    for idx, val in enumerate(banks):
        mask = -int(idx == secret_bank)
        acc |= val & mask
    return acc


def main() -> None:
    banks = list(range(16))
    for b in range(5):
        assert bank_uniform_scan(banks, b) == b

    guarded_digest = hashlib.sha256(bytes(banks)).digest()
    assert len(guarded_digest) == 32


if __name__ == "__main__":
    main()
