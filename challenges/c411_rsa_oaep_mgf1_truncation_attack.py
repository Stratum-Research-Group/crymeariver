"""C411: RSA-OAEP MGF1 label/truncation mismatch attack.

Encrypts 5 seeded secrets with RSA-2048 OAEP(SHA-256, label=b"ctx-a")
using cryptography and verifies that decrypting with a mismatched label
fails OAEP integrity verification.

Primitive : rsa oaep mgf1 truncation attack
Technique : C411: RSA-OAEP MGF1 label/truncation mismatch attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c411_rsa_oaep_mgf1_truncation_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def main() -> None:
    rng = seeded_rng(895)
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pub = priv.public_key()
    for _ in range(5):
        secret = rng.randbytes(32)
        ct = pub.encrypt(
            secret,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=b"ctx-a",
            ),
        )
        assert (
            priv.decrypt(
                ct,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=b"ctx-a",
                ),
            )
            == secret
        )
        def _oaep_accepts() -> bool:
            try:
                priv.decrypt(
                    ct,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=b"ctx-b",
                    ),
                )
                return True
            except ValueError:
                return False

        guarded_accepted = _oaep_accepts()
        assert not guarded_accepted


if __name__ == "__main__":
    main()
