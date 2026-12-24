#!/usr/bin/env python3
"""
C143: ZK-Friendly Sponge (Poseidon-Style) Capacity-Lane Overwrite Collision
===========================================================================
Vulnerable behavior:
  A cryptographic sponge permutation operates on a state of width `t = r + c`
  field elements (`r` rate lanes, `c` capacity lanes). Security depends on
  absorbing input strictly into the `r` rate lanes so the `c` capacity lanes
  remain secret/uncontrolled. If a buggy wrapper absorbs input into all `t`
  lanes (overwriting the capacity lane), an attacker can invert one round or
  directly set the post-absorption state to match any target state, creating
  an instant full-state collision between distinct messages.

Fix:
  Restrict absorption and squeezing strictly to the `r` rate lanes (`state[:r]`)
  and never mix external input directly into the `c` capacity lanes (`state[r:]`).

Primitive : poseidon sponge capacity overwrite collision
Technique : C143: ZK-Friendly Sponge (Poseidon-Style) Capacity-Lane Overwrite Collision
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c143_poseidon_sponge_capacity_overwrite_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 1000000289
MDS = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
RC = [101, 202, 303]


def permute(state: list[int]) -> list[int]:
    s = state[:]
    for r in range(3):
        # S-box x^5 mod P + MDS + round constant
        s = [(pow(x, 5, P) + RC[r]) % P for x in s]
        s = [sum(MDS[i][j] * s[j] for j in range(3)) % P for i in range(3)]
    return s


def sponge_vulnerable(blocks: list[list[int]]) -> int:
    # Bug: absorbs 3 elements into all 3 lanes (rate=2 + capacity=1 overwritten!)
    state = [0, 0, 0]
    for blk in blocks:
        state = [(state[i] + blk[i]) % P for i in range(3)]
        state = permute(state)
    return state[0]


def sponge_fixed(blocks: list[list[int]]) -> int:
    # Fixed: rate=2, capacity=1 strictly untouched during absorption
    state = [0, 0, 0]
    for blk in blocks:
        state[0] = (state[0] + blk[0]) % P
        state[1] = (state[1] + blk[1]) % P
        state = permute(state)
    return state[0]


def main():
    rng = seeded_rng(415)
    m1_b1 = [rng.randrange(P) for _ in range(3)]
    m1_b2 = [rng.randrange(P) for _ in range(3)]
    h1 = sponge_vulnerable([m1_b1, m1_b2])

    # Attack: pick arbitrary different first block m2_b1, compute s1_m1 and s1_m2,
    # then choose m2_b2 = s1_m1 + m1_b2 - s1_m2 (mod P) across ALL 3 lanes!
    m2_b1 = [(m1_b1[0] + 1) % P, m1_b1[1], m1_b1[2]]
    s1_m1 = permute(m1_b1)
    s1_m2 = permute(m2_b1)
    m2_b2 = [(s1_m1[i] + m1_b2[i] - s1_m2[i]) % P for i in range(3)]

    assert m2_b1 != m1_b1
    h2 = sponge_vulnerable([m2_b1, m2_b2])
    assert h1 == h2, "Capacity overwrite must yield exact collision"

    # Fix: with capacity lane untouched, the same 2-block difference cannot cancel state[2]
    hf1 = sponge_fixed([m1_b1[:2], m1_b2[:2]])
    hf2 = sponge_fixed([m2_b1[:2], m2_b2[:2]])
    assert hf1 != hf2

    print("c143_poseidon_sponge_capacity_overwrite_collision: capacity-lane overwrite forged instant 2-block collision, rate-only fix prevents PASS")
    return {"vuln_collision": True, "fixed_collision": False}


if __name__ == "__main__":
    main()
