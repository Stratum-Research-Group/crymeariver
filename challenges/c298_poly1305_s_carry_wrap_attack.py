"""C298: Poly1305 final (a + s) mod 2^128 carry-wrap bug + RFC 8439 vector.

Verifies RFC 8439 Section 2.5.2 Poly1305 test vector and demonstrates that
Poly1305's final addition (a + s) must be reduced modulo 2^128 rather than
modulo (2^130 - 5).

Primitive : poly1305 s carry wrap attack
Technique : C298: Poly1305 final (a + s) mod 2^128 carry-wrap bug + RFC 8439 vector.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c298_poly1305_s_carry_wrap_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hmac

from cryptography.hazmat.primitives.poly1305 import Poly1305

KIND = "attack"
SCALE = "library"

P1305 = (1 << 130) - 5


def main() -> None:
    # RFC 8439 Section 2.5.2 test vector
    rfc_key = bytes.fromhex(
        "85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b"
    )
    rfc_msg = b"Cryptographic Forum Research Group"
    rfc_expected = bytes.fromhex("a8061dc1305136c6c22b8baf0c0127a9")
    tag = Poly1305.generate_tag(rfc_key, rfc_msg)
    assert hmac.compare_digest(tag, rfc_expected)

    # Carry-wrap divergence: (a + s) mod 2^128 vs mod (2^130 - 5)
    a = P1305 - 2
    for s in range(5, 10):
        rfc_wrap = (a + s) & ((1 << 128) - 1)
        buggy_wrap = ((a + s) % P1305) & ((1 << 128) - 1)
        guarded_wrap_equal = rfc_wrap == buggy_wrap
        assert not guarded_wrap_equal


if __name__ == "__main__":
    main()
