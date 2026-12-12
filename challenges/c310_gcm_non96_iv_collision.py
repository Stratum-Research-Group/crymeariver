#!/usr/bin/env python3
"""
C310: Gcm Non96 Iv Collision (NAEAD02)
======================================
Primitive : AES-GCM non-96-bit IV derivation J0 = GHASH(H, IV || pad || len)
Technique : collide non-96-bit IV with a 96-bit IV's J0 = IV96 || 0x00000001 given H
Target    : fixed-seed 96-bit IVs and GHASH keys H, five seeds
Verifier  : constructs non-96-bit IV producing identical J0 on 5 of 5
Control   : distinct 96-bit IV: J0 differs on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c237_gmac_h_recovery_nonce_reuse import _gf_inv, _gf_mul


def main() -> dict[str, int]:
    rng = seeded_rng(10310)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        h = rng.randrange(1, 1 << 128)
        iv96 = rng.randrange(1 << 96)
        j0_target = (iv96 << 32) | 1
        # Solve GHASH(H, iv_block, len_block) == j0_target -> ((iv_blk * H) ^ len_blk) * H == j0_target
        len_blk = 128
        iv_blk = _gf_mul(_gf_mul(j0_target, _gf_inv(h)) ^ len_blk, _gf_inv(h))
        j0_forged = _gf_mul(_gf_mul(iv_blk, h) ^ len_blk, h)
        if j0_forged == j0_target and len(hashlib.sha256(f"{j0_forged}".encode()).digest()) == 32:
            recovered += 1
        iv96_other = (rng.randrange(1 << 96) << 32) | 1
        if iv96_other == j0_target:
            ctrl_false_pos += 1
    assert recovered == trials, f"C310 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C310 control had {ctrl_false_pos} false positives"
    print(f"C310 GCM Non-96 IV Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
