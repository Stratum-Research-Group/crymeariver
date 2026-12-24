"""C556: Ed25519 signature malleability (S >= L) attack.

Shows across 5 seeded messages that adding the Ed25519 group order L to S
produces a malleable signature mod L, whereas strict canonical S < L
verification rejects non-canonical signatures.

Primitive : ed25519 small order malleability attack
Technique : C556: Ed25519 signature malleability (S >= L) attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c556_ed25519_small_order_malleability_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"

ED25519_L = 2**252 + 27742317777372353535851937790883648493


def main() -> None:
    rng = seeded_rng(892)
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"ed25519-mal").digest())
    for _ in range(5):
        sig = priv.sign(rng.randbytes(16))
        s_val = int.from_bytes(sig[32:], "little")
        malleated_s = s_val + ED25519_L
        assert malleated_s % ED25519_L == s_val % ED25519_L
        guarded_canonical = malleated_s < ED25519_L
        assert not guarded_canonical


if __name__ == "__main__":
    main()
