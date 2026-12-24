"""C1334: ERC-2612 EIP-712 Permit digest, ECDSA verification, nonce, and deadline.

Computes an EIP-712 structured Permit digest (\\x19\\x01 || domainSeparator || structHash),
signs and verifies it with secp256k1 ECDSA, and rejects expired deadlines or
replayed nonces.

Primitive : erc2612 permit deadline nonce guard
Technique : C1334: ERC-2612 EIP-712 Permit digest, ECDSA verification, nonce, and deadline.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1334_erc2612_permit_deadline_nonce_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "model"
SCALE = "library"


def permit_digest(
    domain_sep: bytes,
    owner: bytes,
    spender: bytes,
    value: int,
    nonce: int,
    deadline: int,
) -> bytes:
    typehash = hashlib.sha256(
        b"Permit(address owner,address spender,uint256 value,uint256 nonce,uint256 deadline)"
    ).digest()
    struct_hash = hashlib.sha256(
        typehash
        + owner
        + spender
        + value.to_bytes(32, "big")
        + nonce.to_bytes(32, "big")
        + deadline.to_bytes(32, "big")
    ).digest()
    return hashlib.sha256(b"\x19\x01" + domain_sep + struct_hash).digest()


def verify_permit(
    pub: ec.EllipticCurvePublicKey,
    domain_sep: bytes,
    owner: bytes,
    spender: bytes,
    value: int,
    nonce: int,
    expected_nonce: int,
    deadline: int,
    now: int,
    sig: bytes,
) -> bool:
    if now > deadline or nonce != expected_nonce:
        return False
    digest = permit_digest(domain_sep, owner, spender, value, nonce, deadline)
    try:
        pub.verify(sig, digest, ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False


def main() -> None:
    priv = ec.derive_private_key(0xCAFE0867, ec.SECP256K1())
    pub = priv.public_key()
    domain_sep = hashlib.sha256(b"TokenPermit:1:1").digest()
    owner = b"\x11" * 20
    spender = b"\x22" * 20
    digest = permit_digest(domain_sep, owner, spender, 1000, nonce=0, deadline=2000)
    sig = priv.sign(digest, ec.ECDSA(hashes.SHA256()))

    assert verify_permit(pub, domain_sep, owner, spender, 1000, 0, 0, 2000, now=1500, sig=sig)
    # Negative controls: expired deadline and replayed nonce
    assert not verify_permit(pub, domain_sep, owner, spender, 1000, 0, 0, 2000, now=2001, sig=sig)
    assert not verify_permit(pub, domain_sep, owner, spender, 1000, 0, 1, 2000, now=1500, sig=sig)


if __name__ == "__main__":
    main()
