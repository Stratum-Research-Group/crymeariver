#!/usr/bin/env python3
"""
C1012: Unauthenticated Diffie-Hellman Active MITM Attack
=======================================================
Demonstrates active Man-in-the-Middle key substitution on unauthenticated
X25519 Diffie-Hellman key exchange: Mallory intercepts Alice's and Bob's
public keys, substitutes her own ephemeral key, and decrypts/re-encrypts
traffic transparently:
- Attack: `20/20` unauthenticated X25519 sessions intercepted by MITM.
- Control: `0/20` Ed25519-authenticated X25519 sessions accept substituted keys.

Primitive : dh unauthenticated mitm
Technique : C1012: Unauthenticated Diffie-Hellman Active MITM Attack
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1012_dh_unauthenticated_mitm.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import os
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ed25519, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def kdf(shared: bytes) -> bytes:
    return hashlib.sha256(shared).digest()


def main():
    trials = 20
    mitm_intercepted = 0
    auth_ctrl = 0

    for i in range(trials):
        a_priv = x25519.X25519PrivateKey.generate()
        b_priv = x25519.X25519PrivateKey.generate()
        m_priv = x25519.X25519PrivateKey.generate()

        a_pub_bytes = a_priv.public_key().public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw
        )
        m_pub_bytes = m_priv.public_key().public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw
        )

        # Unauthenticated DH: Mallory replaces Alice's & Bob's public keys with hers
        k_am = kdf(a_priv.exchange(m_priv.public_key()))
        k_ma = kdf(m_priv.exchange(a_priv.public_key()))
        k_bm = kdf(b_priv.exchange(m_priv.public_key()))
        k_mb = kdf(m_priv.exchange(b_priv.public_key()))

        nonce = os.urandom(12)
        msg = f"confidential-transfer-{i}".encode()
        ct = AESGCM(k_am).encrypt(nonce, msg, None)
        stolen = AESGCM(k_ma).decrypt(nonce, ct, None)
        ct_to_bob = AESGCM(k_mb).encrypt(nonce, stolen, None)
        if stolen == msg and AESGCM(k_bm).decrypt(nonce, ct_to_bob, None) == msg:
            mitm_intercepted += 1

        # Control: Alice signs her ephemeral X25519 public key with Ed25519
        a_id = ed25519.Ed25519PrivateKey.generate()
        sig = a_id.sign(a_pub_bytes)
        try:
            # Mallory substitutes m_pub_bytes; Bob verifies against Alice's identity key
            a_id.public_key().verify(sig, m_pub_bytes)
            auth_ctrl += 1
        except InvalidSignature:
            pass

    print(
        f"c1012_dh_unauthenticated_mitm: mitm_intercepted={mitm_intercepted}/{trials}, "
        f"ed25519_auth_ctrl={auth_ctrl}/{trials}"
    )
    assert mitm_intercepted == trials
    assert auth_ctrl == 0
    return {"mitm_intercepted": mitm_intercepted, "auth_ctrl": auth_ctrl}


if __name__ == "__main__":
    main()
