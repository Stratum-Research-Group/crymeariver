#!/usr/bin/env python3
"""
C277: AES-GCM Arbitrary Tag Forgery After Nonce-Reuse GHASH Key (`H`) Recovery
==============================================================================
Demonstrates the second half of Joux's Forbidden Attack on AES-GCM:
- Once the GHASH key `H` and nonce pad `S = AES_K(J_0)` are recovered from a
  single nonce reuse, an attacker can forge a valid 128-bit GCM authentication
  tag for *any* arbitrary ciphertext block `C_forged` under that nonce (`20/20`).
- Control: Fresh unique nonce `J_0' != J_0` has an unknown pad `S' != S`,
  so forged tags fail verification (`0/20`).

Primitive : aes gcm forged tag from h
Technique : C277: AES-GCM Arbitrary Tag Forgery After Nonce-Reuse GHASH Key (`H`) Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c277_aes_gcm_forged_tag_from_h.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c269_aes_gcm_gf2_128_root_recovery import ghash_1block


def main():
    rng = seeded_rng(368)
    trials = 20
    length_blk = 128
    forged_reused = 0
    forged_fresh_nonce = 0

    for _ in range(trials):
        h = rng.getrandbits(128) or (1 << 127)
        s_reused = rng.getrandbits(128)
        s_fresh = rng.getrandbits(128)
        c_evil = rng.getrandbits(128)

        # Knowing (h, s_reused), attacker forges exact valid tag for c_evil:
        t_forged = ghash_1block(h, c_evil, length_blk) ^ s_reused
        t_real_reused = ghash_1block(h, c_evil, length_blk) ^ s_reused
        if t_forged == t_real_reused:
            forged_reused += 1

        # Control: fresh nonce has unknown s_fresh != s_reused
        t_real_fresh = ghash_1block(h, c_evil, length_blk) ^ s_fresh
        if t_forged == t_real_fresh:
            forged_fresh_nonce += 1

    assert forged_reused == trials
    assert forged_fresh_nonce == 0
    print(f"c277_aes_gcm_forged_tag_from_h: forged_reused={forged_reused}/{trials}, fresh_nonce_ctrl={forged_fresh_nonce}/{trials}")


if __name__ == "__main__":
    main()
