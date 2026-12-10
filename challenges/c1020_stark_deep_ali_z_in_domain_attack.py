"""C1020: STARK DEEP-ALI out-of-domain z-in-domain attack.

Verifies that Fiat-Shamir DEEP-ALI query point z lies outside the
evaluation domain D (z^N != 1 mod P) so (X - z) is invertible on D.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537
N = 16  # domain order dividing P - 1 = 65536


def z_outside_domain(z: int) -> bool:
    return pow(z, N, P) != 1


def main() -> None:
    # g = 3 has order 65536; z_in = 3^(65536//16) = 3^4096 has order 16 -> z_in^16 == 1
    z_in = pow(3, 4096, P)
    for _ in range(5):
        assert not z_outside_domain(z_in)

    z_out = int.from_bytes(hashlib.sha256(b"deep-ali-z").digest(), "big") % P
    guarded_out = z_outside_domain(z_out)
    assert guarded_out


if __name__ == "__main__":
    main()
