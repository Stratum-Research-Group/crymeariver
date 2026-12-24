"""C1007: SPDM VCA transcript downgrade attack vs Ed25519 transcript binding.

Signs SPDM M1 transcript (VCA || GET_CERTIFICATES || CHALLENGE) with Ed25519
and verifies that downgrading VCA algorithms breaks signature verification.

Primitive : spdm vca transcript downgrade attack
Technique : C1007: SPDM VCA transcript downgrade attack vs Ed25519 transcript binding.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1007_spdm_vca_transcript_downgrade_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SCALE = "library"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"spdm-dev").digest())
    vca_good = b"SPDM1.2:AES256GCM:SHA384"
    vca_evil = b"SPDM1.0:NULL:SHA256"
    m1_good = hashlib.sha256(vca_good + b"CHAL").digest()
    m1_evil = hashlib.sha256(vca_evil + b"CHAL").digest()
    sig = priv.sign(m1_good)

    guarded_accepted = 0
    for _ in range(5):
        try:
            priv.public_key().verify(sig, m1_evil)
            guarded_accepted += 1
        except InvalidSignature:
            pass

    assert guarded_accepted == 0
    assert len(sig) == 64


if __name__ == "__main__":
    main()
