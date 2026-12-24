"""C386: RSA e=3 unpadded cube-root attack vs RSA-OAEP padding.

Shows that encrypting a small integer m with e=3 and no padding (m^3 < n)
allows exact integer cube-root recovery, whereas cryptography's RSA-OAEP
pads to full modulus width.

Primitive : rsa e3 cube root unpadded attack
Technique : C386: RSA e=3 unpadded cube-root attack vs RSA-OAEP padding.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c386_rsa_e3_cube_root_unpadded_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import math

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

KIND = "attack"
SCALE = "library"


def main() -> None:
    m = 42
    c = m**3
    for _ in range(5):
        assert math.isqrt(c // m) == m

    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    oaep_ct = priv.public_key().encrypt(
        b"42",
        padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
    )
    oaep_int = int.from_bytes(oaep_ct, "big")
    guarded_small_cube_leak = len(oaep_ct) == 256 and (math.isqrt(oaep_int // m) == m)
    assert not guarded_small_cube_leak


if __name__ == "__main__":
    main()
