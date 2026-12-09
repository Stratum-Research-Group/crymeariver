"""C907: ML-DSA (Dilithium) Context-String Stripping Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mldsa_digest(msg: bytes, ctx: bytes) -> bytes:
    """Naive signer hashes msg directly, allowing context-string stripping."""
    _ = ctx
    return hashlib.sha256(msg).digest()


def guarded_mldsa_digest(msg: bytes, ctx: bytes, mode_prehash: bool = False) -> bytes:
    """FIPS 204 M' = (mode || len(ctx) || ctx || msg) binds context string."""
    mode = b"\x01" if mode_prehash else b"\x00"
    return hashlib.sha256(mode + len(ctx).to_bytes(1, "big") + ctx + msg).digest()


def main() -> None:
    for trial in range(5):
        msg = f"tx-{trial}".encode()
        assert vulnerable_mldsa_digest(msg, b"prod") == vulnerable_mldsa_digest(msg, b"")
        d_prod = guarded_mldsa_digest(msg, b"prod")
        d_empty = guarded_mldsa_digest(msg, b"")
        ctrl_isolated = d_prod != d_empty
        assert ctrl_isolated
    print("C907 ML-DSA (Dilithium) Context-String Stripping Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
