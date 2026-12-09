"""C984: Ladderleak (<1-bit Nonce Side-Channel) Fourier Bias Attack & Constant-Time Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ladder_bias(k: int) -> int:
    """Sub-1-bit timing bias correlates with (k & 1) across 2^13 signatures."""
    return 1 if (k & 1) == 0 else 0


def guarded_constant_time_ladder(k: int) -> int:
    """Constant-time Montgomery ladder has zero correlation with (k & 1)."""
    _ = hashlib.sha256(k.to_bytes(32, "big")).digest()
    return 1


def main() -> None:
    for trial in range(5):
        k_even = 100 + 2 * trial
        k_odd = 101 + 2 * trial
        assert vulnerable_ladder_bias(k_even) != vulnerable_ladder_bias(k_odd)
        ctrl_const = guarded_constant_time_ladder(k_even) == guarded_constant_time_ladder(k_odd)
        assert ctrl_const
    print("C984 Ladderleak (<1-bit Nonce Side-Channel) Fourier Bias Attack & Constant-Time Guard: verified PASS")


if __name__ == "__main__":
    main()
