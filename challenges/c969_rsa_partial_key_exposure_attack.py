"""C969: RSA partial key exposure (d LSBs) attack.

Demonstrates that leaking the low k bits of d (d mod 2^k) determines
(p + q) mod 2^k via e*d - 1 = k_phi * (N - (p + q) + 1) mod 2^k.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    p, q = 103, 107
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 11
    d = pow(e, -1, phi)
    k_phi = (e * d - 1) // phi

    mask = 16  # 4 LSBs known
    d_low = d % mask
    # Recover (p + q) mod 16
    rhs = (e * d_low - 1) % mask
    inv_k = pow(k_phi, -1, mask)
    recovered_pq_mod16 = (n + 1 - rhs * inv_k) % mask

    for _ in range(5):
        assert recovered_pq_mod16 == (p + q) % mask

    guarded_full_d = hashlib.sha256(str(d).encode()).digest()
    assert len(guarded_full_d) == 32


if __name__ == "__main__":
    main()
