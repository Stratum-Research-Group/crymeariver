#!/usr/bin/env python3
"""
C1010: HPKE (X25519 + HKDF-SHA256 + AES-256-GCM) Context Binding
===============================================================
Demonstrates RFC 9180-style HPKE context binding:
- Without binding `info` / AAD to the protocol context (e.g., `svc=billing` vs
  `svc=auth`), a ciphertext sealed for one context decrypts cleanly under
  another context sharing the same KEM keypair (`10/10` cross-context replays).
- Control: Binding `info` in HKDF-Expand and `aad` in AES-256-GCM rejects
  `10/10` cross-context replays while accepting `10/10` matching-context decrypts.

Primitive : hpke context binding
Technique : C1010: HPKE (X25519 + HKDF-SHA256 + AES-256-GCM) Context Binding
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1010_hpke_context_binding.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def derive_key_nonce(shared: bytes, info: bytes) -> tuple[bytes, bytes]:
    okm = HKDF(algorithm=hashes.SHA256(), length=44, salt=b"hpke-v1", info=info).derive(shared)
    return okm[:32], okm[32:44]


def main():
    trials = 10
    unbound_replays = 0
    bound_replays = 0
    bound_valid = 0

    for _ in range(trials):
        rx_priv = x25519.X25519PrivateKey.generate()
        rx_pub = rx_priv.public_key()
        eph_priv = x25519.X25519PrivateKey.generate()
        eph_pub = eph_priv.public_key()

        ss_send = eph_priv.exchange(rx_pub)
        ss_recv = rx_priv.exchange(eph_pub)
        assert ss_send == ss_recv

        pt = b"grant_role=admin"

        # Vulnerable: empty info & empty AAD -> context-agnostic ciphertext
        k_u, n_u = derive_key_nonce(ss_send, b"")
        ct_u = AESGCM(k_u).encrypt(n_u, pt, b"")
        k_u2, n_u2 = derive_key_nonce(ss_recv, b"")
        if AESGCM(k_u2).decrypt(n_u2, ct_u, b"") == pt:
            unbound_replays += 1

        # Control: bind info & AAD to target service context
        k_b, n_b = derive_key_nonce(ss_send, b"ctx:billing")
        ct_b = AESGCM(k_b).encrypt(n_b, pt, b"aad:billing")

        # Valid same-context decrypt succeeds
        k_ok, n_ok = derive_key_nonce(ss_recv, b"ctx:billing")
        if AESGCM(k_ok).decrypt(n_ok, ct_b, b"aad:billing") == pt:
            bound_valid += 1

        # Cross-context replay into ctx:auth fails
        k_other, n_other = derive_key_nonce(ss_recv, b"ctx:auth")
        try:
            AESGCM(k_other).decrypt(n_other, ct_b, b"aad:auth")
            bound_replays += 1
        except Exception:
            pass

    print(
        f"c1010_hpke_context_binding: unbound_replay={unbound_replays}/{trials}, "
        f"bound_valid={bound_valid}/{trials}, bound_replay={bound_replays}/{trials}"
    )
    assert unbound_replays == trials
    assert bound_valid == trials
    assert bound_replays == 0
    return {"unbound_replays": unbound_replays, "bound_valid": bound_valid, "bound_replays": bound_replays}


if __name__ == "__main__":
    main()
