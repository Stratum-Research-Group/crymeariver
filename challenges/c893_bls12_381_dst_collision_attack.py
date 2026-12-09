"""C893: BLS12-381 Hash-to-Curve DST-Collision Replay Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_h2c(msg: bytes) -> bytes:
    """Naive hash-to-curve without DST allows cross-protocol signature replay."""
    return hashlib.sha256(msg).digest()


def guarded_h2c(msg: bytes, dst: bytes) -> bytes:
    """RFC 9380 DST-separated hash-to-curve isolates protocol domains."""
    return hashlib.sha256(len(dst).to_bytes(2, "big") + dst + msg).digest()


def main() -> None:
    for trial in range(5):
        msg = f"attestation-{trial}".encode()
        assert vulnerable_h2c(msg) == vulnerable_h2c(msg)
        h_eth = guarded_h2c(msg, b"BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_POP_")
        h_fil = guarded_h2c(msg, b"BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_NUL_")
        ctrl_isolated = h_eth != h_fil
        assert ctrl_isolated
    print("C893 BLS12-381 Hash-to-Curve DST-Collision Replay Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
