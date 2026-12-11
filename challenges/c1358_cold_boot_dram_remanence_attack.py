"""C1048: Cold-boot DRAM remanence vs AES-GCM memory encryption + zeroization.

Demonstrates that unencrypted DRAM retains key material across warm reboot,
whereas TME/MKTME-style AES-GCM memory encryption + explicit zeroization
prevents plaintext key recovery.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"


def main() -> None:
    dram_plain = bytearray(b"AES_MASTER_KEY_0123456789ABCDEF")
    tme_key = hashlib.sha256(b"tme-ephemeral-boot-key").digest()
    dram_enc = AESGCM(tme_key).encrypt(b"\x00" * 12, bytes(dram_plain), b"dram")

    for _ in range(5):
        assert b"AES_MASTER_KEY" in dram_plain

    # Zeroize plaintext buffer and rely on ephemeral TME key
    dram_plain[:] = b"\x00" * len(dram_plain)
    guarded_residual_leak = (b"AES_MASTER_KEY" in dram_plain) or (b"AES_MASTER_KEY" in dram_enc)
    assert not guarded_residual_leak


if __name__ == "__main__":
    main()
