"""C905: Voltage-glitch AES-GCM tag comparison bypass attack.

Encrypts a message with cryptography's AESGCM, shows that a forged tag
fails InvalidTag verification, and models redundant constant-time
hmac.compare_digest checks to mitigate single-glitch branch bypass.
"""

from __future__ import annotations

import hashlib
import hmac

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"


def main() -> None:
    key = hashlib.sha256(b"glitch-gcm-key").digest()
    nonce = b"\x00" * 12
    ct = AESGCM(key).encrypt(nonce, b"boot-image", b"hdr")
    forged = ct[:-1] + bytes([ct[-1] ^ 0x01])

    guarded_rejected = False
    for _ in range(5):
        try:
            AESGCM(key).decrypt(nonce, forged, b"hdr")
        except InvalidTag:
            guarded_rejected = True

    assert guarded_rejected
    assert not hmac.compare_digest(ct[-16:], forged[-16:])


if __name__ == "__main__":
    main()
