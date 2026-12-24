#!/usr/bin/env python3
"""
C126: SHAKE256 XOF Prefix-Collision vs Domain Separation
========================================================
Demonstrates a key property of Extendable-Output Functions (SHAKE256):
- Without domain separation, `SHAKE256(seed, 64)` is an exact prefix of
  `SHAKE256(seed, 128)` (`20/20` prefix collisions if two callers derive keys
  of different lengths from the same seed).
- Control: Prefixing distinct domain labels (`b"len64:"` vs `b"len128:"`)
  eliminates prefix collisions (`0/20`).

Primitive : shake256 xof domain sep
Technique : C126: SHAKE256 XOF Prefix-Collision vs Domain Separation
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c126_shake256_xof_domain_sep.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import os


def main():
    trials = 20
    raw_prefix_collisions = 0
    sep_prefix_collisions = 0

    for _ in range(trials):
        seed = os.urandom(32)
        out64 = hashlib.shake_256(seed).digest(64)
        out128 = hashlib.shake_256(seed).digest(128)
        if out128.startswith(out64):
            raw_prefix_collisions += 1

        sep64 = hashlib.shake_256(b"len64:" + seed).digest(64)
        sep128 = hashlib.shake_256(b"len128:" + seed).digest(128)
        if sep128.startswith(sep64):
            sep_prefix_collisions += 1

    print(
        f"c126_shake256_xof_domain_sep: raw_prefix_collision={raw_prefix_collisions}/{trials}, "
        f"domain_sep_collision={sep_prefix_collisions}/{trials}"
    )
    assert raw_prefix_collisions == trials
    assert sep_prefix_collisions == 0


if __name__ == "__main__":
    main()
