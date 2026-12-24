"""C1336: Intel TDX TDREPORT MRTD/RTMR measurement and Ed25519 quote verification.

Computes a SHA-384 TD measurement digest over MRTD and RTMR[0..3], signs the
quote with an attestation Ed25519 key, and rejects tampered RTMR or nonce.

Primitive : intel tdx tdreport mrtd rtmr guard
Technique : C1336: Intel TDX TDREPORT MRTD/RTMR measurement and Ed25519 quote verification.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1336_intel_tdx_tdreport_mrtd_rtmr_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

KIND = "model"
SCALE = "library"


def tdx_quote_digest(mrtd: bytes, rtmrs: tuple[bytes, ...], report_data: bytes) -> bytes:
    h = hashlib.sha384()
    h.update(mrtd)
    for r in rtmrs:
        h.update(r)
    h.update(report_data)
    return h.digest()


def verify_tdx_quote(
    pub: Ed25519PublicKey,
    mrtd: bytes,
    rtmrs: tuple[bytes, ...],
    report_data: bytes,
    sig: bytes,
    expected_mrtd: bytes,
    expected_rtmr0: bytes,
) -> bool:
    if mrtd != expected_mrtd or len(rtmrs) != 4 or rtmrs[0] != expected_rtmr0:
        return False
    digest = tdx_quote_digest(mrtd, rtmrs, report_data)
    try:
        pub.verify(sig, digest)
        return True
    except InvalidSignature:
        return False


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"tdx-qe").digest())
    mrtd = hashlib.sha384(b"td-firmware").digest()
    rtmrs = tuple(hashlib.sha384(f"rtmr-{i}".encode()).digest() for i in range(4))
    nonce = hashlib.sha256(b"verifier-challenge").digest()
    sig = priv.sign(tdx_quote_digest(mrtd, rtmrs, nonce))

    assert verify_tdx_quote(priv.public_key(), mrtd, rtmrs, nonce, sig, mrtd, rtmrs[0])
    # Negative controls: tampered RTMR0 and wrong nonce
    bad_rtmrs = (hashlib.sha384(b"evil-rtmr0").digest(), *rtmrs[1:])
    assert not verify_tdx_quote(priv.public_key(), mrtd, bad_rtmrs, nonce, sig, mrtd, rtmrs[0])
    assert not verify_tdx_quote(priv.public_key(), mrtd, rtmrs, b"\x00" * 32, sig, mrtd, rtmrs[0])


if __name__ == "__main__":
    main()
