#!/usr/bin/env python3
"""
C182: Truncated KDF Output Multi-User Key Collision vs. Full 256-Bit HKDF
=========================================================================
Demonstrates why KDF outputs MUST NOT be truncated to narrow key sizes:
- Truncating derived user keys to 16 bits (`SHA256(seed)[:2]`) causes birthday
  key collisions across 1,024 users with `> 99.9%` probability (`5/5` trials
  have at least one pair of users sharing the exact same encryption key).
- Control: Full 256-bit HKDF-derived keys yield `0/5` collisions.

Primitive : truncated kdf key collision
Technique : C182: Truncated KDF Output Multi-User Key Collision vs. Full 256-Bit HKDF
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c182_truncated_kdf_key_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(391)
    trials = 5
    users = 1024
    collided_16bit = 0
    collided_256bit = 0

    for _ in range(trials):
        seeds = [rng.randbytes(16) for _ in range(users)]
        keys16 = {hashlib.sha256(s).digest()[:2] for s in seeds}
        keys256 = {hashlib.sha256(s).digest() for s in seeds}
        if len(keys16) < users:
            collided_16bit += 1
        if len(keys256) < users:
            collided_256bit += 1

    assert collided_16bit == trials
    assert collided_256bit == 0
    print(f"c182_truncated_kdf_key_collision: collided_16bit={collided_16bit}/{trials}, full_256bit_ctrl={collided_256bit}/{trials}")


if __name__ == "__main__":
    main()
