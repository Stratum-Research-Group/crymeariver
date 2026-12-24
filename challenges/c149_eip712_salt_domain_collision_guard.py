"""C149: EIP-712 domain separator with salt and cross-chain ECDSA verification.

Computes an EIP-712 domain separator binding name, version, chainId,
verifyingContract, and salt, signs a typed message with secp256k1 ECDSA, and
rejects cross-chain or salt-mismatched domain replay.

Primitive : eip712 salt domain collision guard
Technique : C149: EIP-712 domain separator with salt and cross-chain ECDSA verification.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c149_eip712_salt_domain_collision_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "model"
SCALE = "library"


def eip712_domain_separator(
    name: str,
    version: str,
    chain_id: int,
    verifying_contract: bytes,
    salt: bytes,
) -> bytes:
    typehash = hashlib.sha256(
        b"EIP712Domain(string name,string version,uint256 chainId,address verifyingContract,bytes32 salt)"
    ).digest()
    return hashlib.sha256(
        typehash
        + hashlib.sha256(name.encode()).digest()
        + hashlib.sha256(version.encode()).digest()
        + chain_id.to_bytes(32, "big")
        + verifying_contract
        + salt
    ).digest()


def verify_typed_data(
    pub: ec.EllipticCurvePublicKey,
    domain_sep: bytes,
    struct_hash: bytes,
    sig: bytes,
) -> bool:
    digest = hashlib.sha256(b"\x19\x01" + domain_sep + struct_hash).digest()
    try:
        pub.verify(sig, digest, ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False


def main() -> None:
    priv = ec.derive_private_key(0xCAFE0868, ec.SECP256K1())
    pub = priv.public_key()
    salt_a = hashlib.sha256(b"deployment-a").digest()
    salt_b = hashlib.sha256(b"deployment-b").digest()
    contract = b"\xaa" * 20

    dom_a = eip712_domain_separator("Vault", "1", 1, contract, salt_a)
    dom_b = eip712_domain_separator("Vault", "1", 1, contract, salt_b)
    struct_hash = hashlib.sha256(b"Withdraw(uint256 amount=50)").digest()

    digest_a = hashlib.sha256(b"\x19\x01" + dom_a + struct_hash).digest()
    sig = priv.sign(digest_a, ec.ECDSA(hashes.SHA256()))

    assert verify_typed_data(pub, dom_a, struct_hash, sig)
    # Negative control: salt mismatch / domain collision attempt
    assert not verify_typed_data(pub, dom_b, struct_hash, sig)


if __name__ == "__main__":
    main()
