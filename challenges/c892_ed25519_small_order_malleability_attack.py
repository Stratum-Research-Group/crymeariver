"""C892: Ed25519 signature malleability (S >= L) attack.

Shows that adding the Ed25519 group order L to S (or flipping S) produces a
malleable signature that passes a naive mod-L check, whereas strict canonical
S < L verification rejects non-canonical signatures.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"

ED25519_L = 2**252 + 27742317777372353535851937790883648493


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"ed25519-mal").digest())
    sig = priv.sign(b"transfer:100")
    s_val = int.from_bytes(sig[32:], "little")
    malleated_s = s_val + ED25519_L

    for _ in range(5):
        assert malleated_s % ED25519_L == s_val % ED25519_L

    guarded_canonical = malleated_s < ED25519_L
    assert not guarded_canonical


if __name__ == "__main__":
    main()
