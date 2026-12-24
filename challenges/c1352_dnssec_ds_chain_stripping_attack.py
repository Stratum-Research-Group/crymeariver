"""C1352: DNSSEC DS delegation-chain stripping attack.

Verifies an Ed25519-signed DNSKEY against the parent zone's DS SHA-256 digest
and rejects a rogue DNSKEY whose digest does not match the DS record.

Primitive : dnssec ds chain stripping attack
Technique : C1352: DNSSEC DS delegation-chain stripping attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1352_dnssec_ds_chain_stripping_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SCALE = "library"


def main() -> None:
    zsk_good = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"dns-good").digest())
    zsk_evil = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"dns-evil").digest())
    ds_digest = hashlib.sha256(zsk_good.public_key().public_bytes_raw()).digest()
    evil_digest = hashlib.sha256(zsk_evil.public_key().public_bytes_raw()).digest()

    for _ in range(5):
        assert hmac.compare_digest(ds_digest, hashlib.sha256(zsk_good.public_key().public_bytes_raw()).digest())
    guarded_ds_ok = hmac.compare_digest(evil_digest, ds_digest)
    assert not guarded_ds_ok


if __name__ == "__main__":
    main()
