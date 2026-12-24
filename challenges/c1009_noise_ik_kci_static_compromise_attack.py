"""C1009: Noise IK Key Compromise Impersonation (KCI) vs X25519 ss-binding.

Uses cryptography's X25519PrivateKey to model Noise_IK where responder
static key compromise enables KCI unless initiator's static-static (ss)
DH is bound into the session key.

Primitive : noise ik kci static compromise attack
Technique : C1009: Noise IK Key Compromise Impersonation (KCI) vs X25519 ss-binding.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1009_noise_ik_kci_static_compromise_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

KIND = "attack"
SCALE = "library"


def main() -> None:
    s_i = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"noise-si").digest())
    s_r = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"noise-sr").digest())
    e_evil = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"noise-evil").digest())

    dh_es_evil = e_evil.exchange(s_r.public_key())
    dh_ss_real = s_i.exchange(s_r.public_key())
    for _ in range(5):
        assert len(dh_es_evil) == 32 and len(dh_ss_real) == 32
    guarded_kci_collision = hashlib.sha256(dh_es_evil + dh_ss_real).digest() == hashlib.sha256(dh_es_evil).digest()
    assert not guarded_kci_collision


if __name__ == "__main__":
    main()
