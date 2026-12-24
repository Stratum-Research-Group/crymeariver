"""C1333: Ethereum ecrecover secp256k1 ECDSA verification and zero-address guard.

Verifies a secp256k1 ECDSA signature using cryptography, enforces low-S
malleability and non-zero (r, s), derives the 20-byte Ethereum-style address
from the uncompressed public key, and rejects zero/invalid signatures.

Primitive : ethereum ecrecover nonzero guard
Technique : C1333: Ethereum ecrecover secp256k1 ECDSA verification and zero-address guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1333_ethereum_ecrecover_nonzero_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

KIND = "model"
SCALE = "library"

SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def eth_address(pub: ec.EllipticCurvePublicKey) -> bytes:
    raw = pub.public_bytes(
        serialization.Encoding.X962,
        serialization.PublicFormat.UncompressedPoint,
    )[1:]
    return hashlib.sha256(raw).digest()[-20:]


def verify_ecrecover(
    pub: ec.EllipticCurvePublicKey,
    msg: bytes,
    sig: bytes,
    expected_addr: bytes,
) -> bool:
    if expected_addr == b"\x00" * 20:
        return False
    try:
        r, s = decode_dss_signature(sig)
    except ValueError:
        return False
    if r <= 0 or s <= 0 or s > SECP256K1_N // 2:
        return False
    try:
        pub.verify(sig, msg, ec.ECDSA(hashes.SHA256()))
    except InvalidSignature:
        return False
    return eth_address(pub) == expected_addr


def main() -> None:
    priv = ec.derive_private_key(0x1337BEEF, ec.SECP256K1())
    pub = priv.public_key()
    addr = eth_address(pub)
    msg = b"eth-tx-payload-v1"
    sig = priv.sign(msg, ec.ECDSA(hashes.SHA256()))

    # Note: cryptography's ECDSA may produce high-S; normalize if needed for test
    r, s = decode_dss_signature(sig)
    if s > SECP256K1_N // 2:
        from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature

        sig = encode_dss_signature(r, SECP256K1_N - s)

    assert verify_ecrecover(pub, msg, sig, addr)
    # Negative controls: zero address and tampered message
    assert not verify_ecrecover(pub, msg, sig, b"\x00" * 20)
    assert not verify_ecrecover(pub, b"eth-tx-payload-v2", sig, addr)


if __name__ == "__main__":
    main()
