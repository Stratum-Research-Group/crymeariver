"""C909: Noise Protocol Prologue-Bypass MITM Attack & Transcript Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_noise_hash(dh_shared: bytes, prologue: bytes) -> bytes:
    """Naive Noise handshake omits prologue from MixHash(h)."""
    _ = prologue
    return hashlib.sha256(dh_shared).digest()


def guarded_noise_hash(dh_shared: bytes, prologue: bytes) -> bytes:
    """Hardened Noise MixHash binds prologue into handshake hash h."""
    h = hashlib.sha256(b"Noise_XX_25519_ChaChaPoly_SHA256" + prologue).digest()
    return hashlib.sha256(h + dh_shared).digest()


def main() -> None:
    for trial in range(5):
        dh = hashlib.sha256(f"dh-{trial}".encode()).digest()
        assert vulnerable_noise_hash(dh, b"v1") == vulnerable_noise_hash(dh, b"evil")
        ctrl_isolated = guarded_noise_hash(dh, b"v1") != guarded_noise_hash(dh, b"evil")
        assert ctrl_isolated
    print("C909 Noise Protocol Prologue-Bypass MITM Attack & Transcript Guard: verified PASS")


if __name__ == "__main__":
    main()
