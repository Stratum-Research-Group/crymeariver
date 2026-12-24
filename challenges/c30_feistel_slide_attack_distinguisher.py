#!/usr/bin/env python3
"""
C30: Identical-Round-Key Feistel Slide-Attack Distinguisher
============================================================
When a Feistel cipher reuses the exact same round function F_k in every round
(no round constants), any slid pair `(P, P')` with `P' = F_round(P)` satisfies
`E(P') = F_round(E(P))` regardless of the number of rounds (here 16 rounds):
- Attack: `20/20` identical-round-key Feistel pairs satisfy the slide relation.
- Control: `0/20` distinct-round-key Feistel pairs satisfy the slide relation.

Primitive : feistel slide attack distinguisher
Technique : C30: Identical-Round-Key Feistel Slide-Attack Distinguisher
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c30_feistel_slide_attack_distinguisher.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import os


def f_round(l: bytes, r: bytes, rk: bytes) -> tuple[bytes, bytes]:
    f = hashlib.sha256(r + rk).digest()[:8]
    return r, bytes(a ^ b for a, b in zip(l, f))


def feistel_enc(l: bytes, r: bytes, rks: list[bytes]) -> tuple[bytes, bytes]:
    for rk in rks:
        l, r = f_round(l, r, rk)
    return l, r


def main():
    trials = 20
    slid_hits = 0
    distinct_ctrl = 0

    for _ in range(trials):
        l0, r0 = os.urandom(8), os.urandom(8)
        k = os.urandom(16)
        same_rks = [k] * 16

        # Construct slid input P' = F_round(P)
        l0_p, r0_p = f_round(l0, r0, k)
        cl, cr = feistel_enc(l0, r0, same_rks)
        cl_p, cr_p = feistel_enc(l0_p, r0_p, same_rks)
        # Slide invariant: E(P') == F_round(E(P))
        if (cl_p, cr_p) == f_round(cl, cr, k):
            slid_hits += 1

        # Control: distinct round keys break the slide property
        diff_rks = [hashlib.sha256(k + bytes([i])).digest()[:16] for i in range(16)]
        dl, dr = feistel_enc(l0, r0, diff_rks)
        dl_p, dr_p = feistel_enc(l0_p, r0_p, diff_rks)
        if (dl_p, dr_p) == f_round(dl, dr, diff_rks[0]):
            distinct_ctrl += 1

    print(f"c30_feistel_slide_attack_distinguisher: slid_hits={slid_hits}/{trials}, distinct_rk_ctrl={distinct_ctrl}/{trials}")
    assert slid_hits == trials
    assert distinct_ctrl == 0
    return {"slid_hits": slid_hits, "distinct_ctrl": distinct_ctrl}


if __name__ == "__main__":
    main()
