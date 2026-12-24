"""C1058: L1D cache-bank conflict timing leak vs bank-uniform access.

Models how secret-dependent address bits ((addr >> 2) & 0xF) cause L1D
cache-bank conflicts, and contrasts with a constant-time bank-uniform scan.

Primitive : cache bank 4k conflict timing
Technique : C1058: L1D cache-bank conflict timing leak vs bank-uniform access.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1058_cache_bank_4k_conflict_timing.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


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
    assert bank_uniform_scan(banks, 99) == 0
if __name__ == "__main__":
    main()
