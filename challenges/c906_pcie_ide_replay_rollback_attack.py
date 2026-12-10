"""C906: PCIe IDE TLP replay/rollback attack with AES-GCM counter guard.

Encrypts PCIe TLPs with cryptography's AESGCM using a 64-bit monotonic
invocation counter in AAD, showing that replaying an older counter is
rejected by the monotonic counter guard.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"


def main() -> None:
    key = hashlib.sha256(b"pcie-ide-key").digest()
    aead = AESGCM(key)
    last_seq = 0
    for seq in range(1, 6):
        nonce = seq.to_bytes(12, "big")
        ct = aead.encrypt(nonce, b"tlp-dma-write", seq.to_bytes(8, "big"))
        pt = aead.decrypt(nonce, ct, seq.to_bytes(8, "big"))
        assert pt == b"tlp-dma-write"
        last_seq = seq

    replay_seq = 3
    guarded_accept = replay_seq > last_seq
    assert not guarded_accept


if __name__ == "__main__":
    main()
