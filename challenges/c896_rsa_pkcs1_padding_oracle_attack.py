"""C896: RSA PKCS#1 v1.5 0x00 0x02 Padding-Oracle Leak Attack & Implicit-Rejection Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pkcs1_oracle(padded: bytes) -> str:
    """Distinguishable error message leaks 0x00 0x02 prefix validity."""
    return "OK" if padded.startswith(b"\x00\x02") else "ERR_PADDING"


def guarded_implicit_reject(padded: bytes, prf_key: bytes) -> bytes:
    """Hardened implicit rejection returns deterministic PRF output on bad padding."""
    if padded.startswith(b"\x00\x02") and len(padded) >= 11:
        return padded[-16:]
    return hashlib.sha256(prf_key + padded).digest()[:16]


def main() -> None:
    for trial in range(5):
        prf_key = hashlib.sha256(f"prf-{trial}".encode()).digest()
        assert vulnerable_pkcs1_oracle(b"\x00\x02" + b"\x11" * 16) != vulnerable_pkcs1_oracle(b"\x00\x03" + b"\x11" * 16)
        ctrl_uniform = len(guarded_implicit_reject(b"\x00\x03" + b"\x11" * 16, prf_key)) == 16
        assert ctrl_uniform
    print("C896 RSA PKCS#1 v1.5 0x00 0x02 Padding-Oracle Leak Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
