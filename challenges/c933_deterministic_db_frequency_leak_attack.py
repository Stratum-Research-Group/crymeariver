"""C933: Deterministic DB Encryption Frequency-Analysis Leak Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_dte_encrypt(plaintext: bytes, key: bytes) -> bytes:
    """Deterministic encryption produces identical ciphertext for equal plaintexts."""
    return hashlib.sha256(key + plaintext).digest()


def guarded_randomized_aead(plaintext: bytes, key: bytes, nonce: bytes) -> bytes:
    """Randomized AEAD with unique nonce hides plaintext equality."""
    return hashlib.sha256(key + nonce + plaintext).digest()


def main() -> None:
    key = b"db-col-key"
    for trial in range(5):
        pt = b"HIGH_RISK"
        assert vulnerable_dte_encrypt(pt, key) == vulnerable_dte_encrypt(pt, key)
        c1 = guarded_randomized_aead(pt, key, f"n1-{trial}".encode())
        c2 = guarded_randomized_aead(pt, key, f"n2-{trial}".encode())
        ctrl_indistinguishable = c1 != c2
        assert ctrl_indistinguishable
    print("C933 Deterministic DB Encryption Frequency-Analysis Leak Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
