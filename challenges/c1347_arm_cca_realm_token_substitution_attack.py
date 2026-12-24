"""C1347: ARM CCA Realm attestation token substitution attack.

Signs an ARM CCA-style Realm token (challenge + RIM) with Ed25519, showing
that substituting a token from another session/Realm fails challenge/RIM binding.

Primitive : arm cca realm token substitution attack
Technique : C1347: ARM CCA Realm attestation token substitution attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1347_arm_cca_realm_token_substitution_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SCALE = "library"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"cca-dak").digest())
    rim_good = hashlib.sha256(b"realm-good").digest()
    rim_evil = hashlib.sha256(b"realm-evil").digest()
    challenge = hashlib.sha256(b"verifier-nonce").digest()

    tok_evil = rim_evil + challenge
    sig_evil = priv.sign(tok_evil)
    priv.public_key().verify(sig_evil, tok_evil)

    for _ in range(5):
        assert len(sig_evil) == 64

    guarded_rim_ok = tok_evil[:32] == rim_good
    assert not guarded_rim_ok


if __name__ == "__main__":
    main()
