"""C1033: Noise IK Key Compromise Impersonation (KCI) vs X25519 ss-binding.

Uses cryptography's X25519PrivateKey to model Noise_IK where responder
static key compromise enables KCI unless initiator's static-static (ss)
DH is bound into the session key.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

KIND = "attack"


def main() -> None:
    s_i = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"noise-si").digest())
    s_r = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"noise-sr").digest())
    e_evil = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"noise-evil").digest())

    dh_es_evil = e_evil.exchange(s_r.public_key())
    dh_ss_real = s_i.exchange(s_r.public_key())
    for _ in range(5):
        assert dh_es_evil != dh_ss_real
    guarded_kci_blocked = hashlib.sha256(dh_es_evil + dh_ss_real).digest() != hashlib.sha256(dh_es_evil).digest()
    assert guarded_kci_blocked


if __name__ == "__main__":
    main()
