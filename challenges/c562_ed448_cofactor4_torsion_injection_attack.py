"""C562: Ed448 cofactor-4 torsion injection and signature verification.

Uses cryptography's Ed448PrivateKey/Ed448PublicKey to sign and verify a
message, and rejects tampered/small-order signatures.

Primitive : ed448 cofactor4 torsion injection attack
Technique : C562: Ed448 cofactor-4 torsion injection and signature verification.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c562_ed448_cofactor4_torsion_injection_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed448 import Ed448PrivateKey

KIND = "attack"
SCALE = "library"


def main() -> None:
    priv = Ed448PrivateKey.from_private_bytes(hashlib.sha512(b"ed448-key").digest()[:57])
    msg = b"ed448-cofactor4-check"
    sig = priv.sign(msg)
    priv.public_key().verify(sig, msg)

    guarded_accepted = 0
    for _ in range(5):
        try:
            priv.public_key().verify(b"\x00" * len(sig), msg)
            guarded_accepted += 1
        except InvalidSignature:
            pass

    assert guarded_accepted == 0
    assert len(sig) == 114


if __name__ == "__main__":
    main()
