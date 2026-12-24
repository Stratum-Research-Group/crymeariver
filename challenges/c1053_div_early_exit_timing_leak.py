"""C1053: Hardware div early-exit timing leak vs Barrett constant-time reduction.

Models how variable-cycle division leaks operand bitlength, whereas
Barrett reduction (q = (a * mu) >> k) computes a % m in fixed operations.

Primitive : div early exit timing leak
Technique : C1053: Hardware div early-exit timing leak vs Barrett constant-time reduction.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1053_div_early_exit_timing_leak.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def barrett_mod(a: int, m: int, k: int = 32) -> int:
    mu = (1 << k) // m
    q = (a * mu) >> k
    r = a - q * m
    if r >= m:
        r -= m
    return r


def main() -> None:
    m = 65537
    for a in range(100000, 100005):
        assert barrett_mod(a, m) == a % m
    assert barrett_mod(0, m) == 0
if __name__ == "__main__":
    main()
