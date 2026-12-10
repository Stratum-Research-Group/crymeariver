"""C895: RSA-OAEP MGF1 label/truncation mismatch attack.

Encrypts a secret with RSA-2048 OAEP(SHA-256, label=b"ctx-a") using
cryptography and verifies that decrypting with a truncated/mismatched label
fails OAEP integrity verification.
"""

from __future__ import annotations

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

KIND = "attack"


def main() -> None:
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pub = priv.public_key()
    ct = pub.encrypt(
        b"session-key-32bytes",
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=b"ctx-a",
        ),
    )

    for _ in range(5):
        assert len(ct) == 256

    guarded_rejected = False
    try:
        priv.decrypt(
            ct,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=b"ctx-b",
            ),
        )
    except ValueError:
        guarded_rejected = True

    assert guarded_rejected


if __name__ == "__main__":
    main()
