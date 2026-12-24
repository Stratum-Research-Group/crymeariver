#!/usr/bin/env python3
"""
C498: Unauthenticated Diffie-Hellman MitM vs Signed-Ephemeral ECDHE.
Demonstrates active Man-in-the-Middle key substitution on unauthenticated X25519
DH (Mallory establishes independent shared secrets with Alice & Bob), paired
with an ECDSA-signed ephemeral key exchange (TLS 1.3 style) negative control.

Primitive : dh mitm vs signed ecdhe
Technique : C498: Unauthenticated Diffie-Hellman MitM vs Signed-Ephemeral ECDHE.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c498_dh_mitm_vs_signed_ecdhe.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import time
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec, x25519


def main():
    t0 = time.perf_counter()
    # Unauthenticated X25519 DH: Mallory intercepts and replaces both public keys
    alice_eph = x25519.X25519PrivateKey.generate()
    bob_eph = x25519.X25519PrivateKey.generate()
    mallory_a = x25519.X25519PrivateKey.generate()
    mallory_b = x25519.X25519PrivateKey.generate()

    k_alice_m = alice_eph.exchange(mallory_a.public_key())
    k_m_alice = mallory_a.exchange(alice_eph.public_key())
    k_bob_m = bob_eph.exchange(mallory_b.public_key())
    k_m_bob = mallory_b.exchange(bob_eph.public_key())
    assert k_alice_m == k_m_alice and k_bob_m == k_m_bob and k_alice_m != k_bob_m

    # Negative control: Bob signs his ephemeral X25519 public key with long-term ECDSA P-256 key
    bob_id = ec.generate_private_key(ec.SECP256R1())
    bob_eph_bytes = bob_eph.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    sig_bob = bob_id.sign(bob_eph_bytes, ec.ECDSA(hashes.SHA256()))
    # Alice verifies Bob's authentic key (passes) and rejects Mallory's substituted key
    bob_id.public_key().verify(sig_bob, bob_eph_bytes, ec.ECDSA(hashes.SHA256()))
    mallory_bytes = mallory_a.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    mitm_ctrl = 0
    try:
        bob_id.public_key().verify(sig_bob, mallory_bytes, ec.ECDSA(hashes.SHA256()))
        mitm_ctrl = 1
    except Exception:
        pass
    assert mitm_ctrl == 0

    ms = (time.perf_counter() - t0) * 1000
    print(f"C498 DH MitM vs Signed ECDHE: unauth_mitm=1/1 PASS, signed_ecdhe_ctrl={mitm_ctrl}/1 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
