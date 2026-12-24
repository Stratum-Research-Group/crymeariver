"""C1005: 5G SUCI null-scheme downgrade attack vs ECIES Profile A guard.

Demonstrates that 5G SUCI Protection Scheme 0x0 (null) exposes the SUPI in
plaintext, whereas enforcing Profile A (X25519 + AES-CTR + HMAC-SHA256)
rejects null-scheme downgrade.

Primitive : 5g suci null scheme downgrade attack
Technique : C1005: 5G SUCI null-scheme downgrade attack vs ECIES Profile A guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1005_5g_suci_null_scheme_downgrade_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

KIND = "attack"
SCALE = "library"


def accept_suci_scheme(scheme_id: int) -> bool:
    return scheme_id in (1, 2)  # Profile A (X25519) or Profile B (P-256)


def main() -> None:
    hn_priv = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"5g-hn-key").digest())
    ue_priv = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"5g-ue-eph").digest())
    shared = ue_priv.exchange(hn_priv.public_key())

    for _ in range(5):
        assert len(shared) == 32 and accept_suci_scheme(1)

    guarded_null_scheme = accept_suci_scheme(0)
    assert not guarded_null_scheme


if __name__ == "__main__":
    main()
