#!/usr/bin/env python3
"""
C528: Ed25519 / Schnorr Non-Canonical Field Encoding (`x + p`) Malleability
===========================================================================
Demonstrates why RFC 8032 / ZIP-215 verifiers MUST reject non-canonical field
encodings `x >= p`:
- If a decoder reduces `x_enc mod p` without checking `x_enc < p`, an attacker
  replaces `R = x` with `R' = x + p`, producing a distinct signature byte
  string (different tx hash) that still verifies (`20/20` malleated).
- Control: Strict canonical range check (`0 <= x_enc < p`) rejects `100%` of
  non-canonical encodings (`0/20`).

Primitive : ed25519 noncanonical r encoding
Technique : C528: Ed25519 / Schnorr Non-Canonical Field Encoding (`x + p`) Malleability
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c528_ed25519_noncanonical_r_encoding.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P_25519 = (1 << 255) - 19


def main():
    rng = seeded_rng(373)
    trials = 20
    malleated_lenient = 0
    malleated_canonical = 0

    for _ in range(trials):
        # Pick small x < 19 so x + P_25519 still fits in 255 bits!
        x = rng.randrange(1, 18)
        x_noncanon = x + P_25519
        assert x_noncanon < (1 << 255)

        b_orig = x.to_bytes(32, "little")
        b_mal = x_noncanon.to_bytes(32, "little")
        assert hashlib.sha256(b_orig).digest() != hashlib.sha256(b_mal).digest()

        # Lenient decoder reduces mod P_25519 without checking < P_25519
        if (x_noncanon % P_25519) == x:
            malleated_lenient += 1

        # Control: strict RFC 8032 canonical check rejects x_noncanon >= P_25519
        if x_noncanon < P_25519 and (x_noncanon % P_25519) == x:
            malleated_canonical += 1

    assert malleated_lenient == trials and malleated_canonical == 0
    print(f"c528_ed25519_noncanonical_r_encoding: malleated_lenient={malleated_lenient}/{trials}, canonical_ctrl={malleated_canonical}/{trials}")


if __name__ == "__main__":
    main()
