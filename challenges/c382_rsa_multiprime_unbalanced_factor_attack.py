"""C280: RSA multi-prime unbalanced factor attack.

Demonstrates that an unbalanced multi-prime RSA modulus N = p * q * r with
a small prime factor r is trivially factored by trial division, whereas
balanced prime bitlengths resist small-factor attacks.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    p, q, r_small = 1009, 1013, 17
    n = p * q * r_small
    found = None
    for cand in range(2, 50):
        if n % cand == 0:
            found = cand
            break

    assert found == r_small
    guarded_balanced = min(p.bit_length(), q.bit_length(), r_small.bit_length()) >= 10
    assert not guarded_balanced
    assert hashlib.sha256(str(n).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
