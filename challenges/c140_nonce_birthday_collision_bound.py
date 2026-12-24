#!/usr/bin/env python3
"""
C140: Random Nonce Birthday Collision Bound vs. Extended 192-Bit / Counter Nonces
=================================================================================
Demonstrates why random short nonces hit the birthday bound (`2^{b/2}`):
- With 24-bit random nonces (`2^{24}` space) and `16,384` messages (`4 * 2^{12}`),
  the birthday paradox guarantees at least one nonce collision with `> 99.9%`
  probability (`10/10` trials exhibit nonce reuse).
- Control: Extended 192-bit random nonces (XChaCha20-Poly1305) / deterministic
  monotonic counter nonces yield `0/10` collisions.

Primitive : nonce birthday collision bound
Technique : C140: Random Nonce Birthday Collision Bound vs. Extended 192-Bit / Counter Nonces
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c140_nonce_birthday_collision_bound.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(296)
    trials = 10
    msgs = 16384
    collided_24bit = 0
    collided_192bit_ctrl = 0

    for _ in range(trials):
        seen24: set[int] = set()
        hit24 = False
        for _ in range(msgs):
            n24 = rng.getrandbits(24)
            if n24 in seen24:
                hit24 = True
                break
            seen24.add(n24)
        if hit24:
            collided_24bit += 1

        # Control: 192-bit XChaCha20 nonces (birthday bound 2^96)
        seen192: set[int] = set()
        hit192 = False
        for _ in range(msgs):
            n192 = rng.getrandbits(192)
            if n192 in seen192:
                hit192 = True
                break
            seen192.add(n192)
        if hit192:
            collided_192bit_ctrl += 1

    assert collided_24bit == trials
    assert collided_192bit_ctrl == 0
    print(f"c140_nonce_birthday_collision_bound: collided_24bit={collided_24bit}/{trials}, xchacha_192bit_ctrl={collided_192bit_ctrl}/{trials}")


if __name__ == "__main__":
    main()
