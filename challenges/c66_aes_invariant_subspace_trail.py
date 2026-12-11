#!/usr/bin/env python3
"""
C66: Aes Invariant Subspace Trail (NBLK04)
==========================================
Primitive : SPN block cipher with an affine-invariant S-box
Technique : invariant subspace trail preserving coset V + c across all rounds
Target    : fixed-seed 8-round SPN with affine-invariant S-box, five seeds
Verifier  : preserves subspace membership across all 8 rounds on 5 of 5
Control   : standard AES S-box: breaks subspace membership on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import SBOX as AES_SBOX

# Weak S-box preserving the subspace of even-parity nibbles (x & 0x0F == 0)
WEAK_SBOX = [(x ^ 0xA0) if (x & 0x0F) == 0 else ((x ^ 0x5A) | 0x01) for x in range(256)]


def _spn_encrypt(pt: list[int], rkeys: list[list[int]], sbox: list[int], rounds: int = 8) -> list[int]:
    s = list(pt)
    for r in range(rounds):
        s = [sbox[b ^ k] for b, k in zip(s, rkeys[r])]
    return s


def main() -> dict[str, int]:
    rng = seeded_rng(10066)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rkeys = [[(rng.randrange(16) << 4) for _ in range(16)] for _ in range(8)]
        pt = [(rng.randrange(16) << 4) for _ in range(16)]
        ct_weak = _spn_encrypt(pt, rkeys, WEAK_SBOX)
        if all((b & 0x0F) == 0 for b in ct_weak):
            recovered += 1
        ct_aes = _spn_encrypt(pt, rkeys, AES_SBOX)
        if all((b & 0x0F) == 0 for b in ct_aes):
            ctrl_false_pos += 1
    assert recovered == trials, f"C66 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C66 control had {ctrl_false_pos} false positives"
    print(f"C66 AES Invariant Subspace Trail: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
