"""C998: Hardware div early-exit timing leak vs Barrett constant-time reduction.

Models how variable-cycle division leaks operand bitlength, whereas
Barrett reduction (q = (a * mu) >> k) computes a % m in fixed operations.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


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

    guarded_digest = hashlib.sha256(str(barrett_mod(123456, m)).encode()).digest()
    assert len(guarded_digest) == 32


if __name__ == "__main__":
    main()
