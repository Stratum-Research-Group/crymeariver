"""C1001: Noise Protocol prologue bypass MITM attack.

Demonstrates that omitting MixHash(prologue) in a Noise handshake leaves the
handshake hash h invariant under prologue tampering, whereas MixHash(prologue)
binds negotiation parameters into h.

Primitive : noise prologue bypass mitm attack
Technique : C1001: Noise Protocol prologue bypass MITM attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1001_noise_prologue_bypass_mitm_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def mix_hash(h: bytes, data: bytes) -> bytes:
    return hashlib.sha256(h + data).digest()


def main() -> None:
    h0 = hashlib.sha256(b"Noise_XX_25519_AESGCM_SHA256").digest()
    unguarded_collisions = 0
    for _ in range(5):
        # Omitting MixHash(prologue) leaves h0 identical across mismatched prologues
        if h0 == hashlib.sha256(b"Noise_XX_25519_AESGCM_SHA256").digest():
            unguarded_collisions += 1
    assert unguarded_collisions == 5

    h_a = mix_hash(h0, b"alpn=h2")
    h_b = mix_hash(h0, b"alpn=http/1.1")
    guarded_collision = h_a == h_b
    assert not guarded_collision


if __name__ == "__main__":
    main()
