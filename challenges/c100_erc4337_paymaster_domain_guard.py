"""C100: ERC-4337 Paymaster domain-separated UserOperation ECDSA verification.

Computes a domain-separated UserOperation + Paymaster hash (binding
entryPoint, chainId, sender, nonce, and validUntil) and verifies the
paymaster's secp256k1 ECDSA signature.

Primitive : erc4337 paymaster domain guard
Technique : C100: ERC-4337 Paymaster domain-separated UserOperation ECDSA verification.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c100_erc4337_paymaster_domain_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "model"
SCALE = "library"


def paymaster_digest(
    entry_point: bytes,
    chain_id: int,
    sender: bytes,
    nonce: int,
    valid_until: int,
) -> bytes:
    return hashlib.sha256(
        b"ERC4337-Paymaster:"
        + entry_point
        + chain_id.to_bytes(32, "big")
        + sender
        + nonce.to_bytes(32, "big")
        + valid_until.to_bytes(8, "big")
    ).digest()


def verify_paymaster_sig(
    pub: ec.EllipticCurvePublicKey,
    entry_point: bytes,
    chain_id: int,
    sender: bytes,
    nonce: int,
    valid_until: int,
    now: int,
    sig: bytes,
) -> bool:
    if now > valid_until:
        return False
    digest = paymaster_digest(entry_point, chain_id, sender, nonce, valid_until)
    try:
        pub.verify(sig, digest, ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False


def main() -> None:
    priv = ec.derive_private_key(0x4337CAFE, ec.SECP256K1())
    pub = priv.public_key()
    ep = b"\x5f" * 20
    sender = b"\x12" * 20
    digest = paymaster_digest(ep, chain_id=1, sender=sender, nonce=7, valid_until=5000)
    sig = priv.sign(digest, ec.ECDSA(hashes.SHA256()))

    assert verify_paymaster_sig(pub, ep, 1, sender, 7, 5000, now=4000, sig=sig)
    # Negative controls: cross-chain replay (chain_id=10) and expired validUntil
    assert not verify_paymaster_sig(pub, ep, 10, sender, 7, 5000, now=4000, sig=sig)
    assert not verify_paymaster_sig(pub, ep, 1, sender, 7, 5000, now=5001, sig=sig)


if __name__ == "__main__":
    main()
