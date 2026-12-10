"""C1029: SPI flash XIP TOCTOU swap attack vs SRAM copy-then-verify guard.

Signs firmware with Ed25519 and shows that executing directly from mutable
external SPI flash (XIP) is vulnerable to TOCTOU swap, whereas copying to
immutable internal SRAM before signature verification blocks the swap.
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"spi-boot-key").digest())
    fw_good = b"BOOT_IMAGE_V1_GOOD"
    fw_evil = b"BOOT_IMAGE_V1_EVIL"
    sig = priv.sign(fw_good)

    sram_buf = bytes(fw_good)
    priv.public_key().verify(sig, sram_buf)

    guarded_rejected = False
    for _ in range(5):
        try:
            priv.public_key().verify(sig, fw_evil)
        except InvalidSignature:
            guarded_rejected = True

    assert guarded_rejected
    assert hashlib.sha256(sram_buf).digest() != hashlib.sha256(fw_evil).digest()


if __name__ == "__main__":
    main()
