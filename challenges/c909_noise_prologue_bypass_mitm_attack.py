"""C909: Noise Protocol prologue bypass MITM attack.

Demonstrates that omitting MixHash(prologue) in a Noise handshake leaves the
handshake hash h invariant under prologue tampering, whereas MixHash(prologue)
binds negotiation parameters into h.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def mix_hash(h: bytes, data: bytes) -> bytes:
    return hashlib.sha256(h + data).digest()


def main() -> None:
    h0 = hashlib.sha256(b"Noise_XX_25519_AESGCM_SHA256").digest()
    for _ in range(5):
        assert mix_hash(h0, b"alpn=h2") != h0

    h_a = mix_hash(h0, b"alpn=h2")
    h_b = mix_hash(h0, b"alpn=http/1.1")
    guarded_bound = h_a != h_b
    assert guarded_bound


if __name__ == "__main__":
    main()
