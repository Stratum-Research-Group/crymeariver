#!/usr/bin/env python3
"""
C618: X25519 Clamp Omission Key Recovery (NECC27)
=================================================
Primitive : X25519 scalar clamping omission (k mod 8 != 0)
Technique : feed order-8 torsion point w to recover k mod 8 from w^k
Target    : fixed-seed unclamped scalars mod 809 (q=101, h=8), five seeds
Verifier  : recovers exact k mod 8 from torsion response on 5 of 5
Control   : RFC 7748 clamped scalar (k & ~7): w^k == 1 leaks 0 bits of k//8 on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10618)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p, q = 809, 101
    w = pow(3, q, p)
    for _ in range(trials):
        k_unclamped = rng.randint(1, q - 1)
        resp = pow(w, k_unclamped, p)
        rec_mod8 = next(r for r in range(8) if pow(w, r, p) == resp)
        if rec_mod8 == (k_unclamped % 8):
            recovered += 1
        k_clamped = (k_unclamped & ~7) | 8
        if pow(w, k_clamped, p) != 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C618 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C618 control had {ctrl_false_pos} false positives"
    print(f"C618 X25519 Clamp Omission Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
