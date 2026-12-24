#!/usr/bin/env python3
"""
C304: AEAD Key-Commitment (Invisible Salamander) vs. Committing Tag Binding
===========================================================================
Demonstrates multi-key tag-collision vulnerability in non-committing AEADs:
- A polynomial MAC (GHASH/Poly1305-style) without key commitment allows
  constructing a ciphertext/tag pair that verifies under two distinct keys
  `K1 != K2` (`20/20`).
- Control: Committing AEAD (`tag = HMAC-SHA256(K, N || AAD || CT)`) binds the
  key cryptographically (`0/20` cross-key accepts).

Primitive : aead invisible salamander commitment
Technique : C304: AEAD Key-Commitment (Invisible Salamander) vs. Committing Tag Binding
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c304_aead_invisible_salamander_commitment.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = (1 << 127) - 1  # Prime field for linear polynomial MAC demo


def poly_mac(key_h: int, key_s: int, block: int) -> int:
    return (key_h * block + key_s) % P


def main():
    rng = seeded_rng(249)
    trials = 20
    salamander_hits = 0
    committing_ctrl = 0

    for _ in range(trials):
        h1, s1 = rng.randrange(1, P), rng.randrange(1, P)
        h2, s2 = rng.randrange(1, P), rng.randrange(1, P)
        while h1 == h2:
            h2 = rng.randrange(1, P)

        # Solve h1*c + s1 == h2*c + s2 (mod P) for colliding ciphertext block c
        c = ((s2 - s1) * pow(h1 - h2, -1, P)) % P
        t1 = poly_mac(h1, s1, c)
        t2 = poly_mac(h2, s2, c)
        if t1 == t2:
            salamander_hits += 1

        # Control: committing HMAC-SHA256 tag over (K, N, CT)
        k1 = rng.randbytes(32)
        k2 = rng.randbytes(32)
        nonce = rng.randbytes(12)
        ct = c.to_bytes(16, "big")
        tag1 = hmac.new(k1, nonce + ct, hashlib.sha256).digest()
        tag2 = hmac.new(k2, nonce + ct, hashlib.sha256).digest()
        if hmac.compare_digest(tag1, tag2):
            committing_ctrl += 1

    assert salamander_hits == trials
    assert committing_ctrl == 0
    print(f"c304_aead_invisible_salamander_commitment: collided={salamander_hits}/{trials}, committing_ctrl={committing_ctrl}/{trials}")


if __name__ == "__main__":
    main()
