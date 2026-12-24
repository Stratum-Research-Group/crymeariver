#!/usr/bin/env python3
"""
C269: AES-GCM Forbidden Attack — Exact GF(2^128) GHASH Key Recovery
===================================================================
Demonstrates exact GF(2^128) algebraic recovery of the AES-GCM authentication
key `H = AES_K(0^128)` under nonce reuse:
- Reusing a nonce on two 1-block ciphertexts `C_1 != C_2` with equal AAD/length
  gives `T_1 ^ T_2 = (C_1 ^ C_2) * H^2` in `GF(2^128)`.
- Solving `H^2 = (T_1 ^ T_2) * (C_1 ^ C_2)^{-1}` and taking the unique
  Frobenius square root `H = (H^2)^{2^{127}}` in `GF(2^128)` recovers the exact
  128-bit GHASH key `H` (`10/10` exact recoveries).
- Control: Unique nonces per encryption mask `T_1 ^ T_2` with distinct
  `AES_K(J_0)` pads, yielding `0/10` recoveries.

Primitive : aes gcm gf2 128 root recovery
Technique : C269: AES-GCM Forbidden Attack — Exact GF(2^128) GHASH Key Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c269_aes_gcm_gf2_128_root_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# GCM irreducible polynomial: x^128 + x^7 + x^2 + x + 1 (MSB-first bit-reflected = 0xE1 << 120)
R_POLY = 0xE1000000000000000000000000000000


def gf_mul(x: int, y: int) -> int:
    z = 0
    v = x
    for i in range(128):
        if (y >> (127 - i)) & 1:
            z ^= v
        lsb = v & 1
        v >>= 1
        if lsb:
            v ^= R_POLY
    return z


def gf_pow(a: int, e: int) -> int:
    res = 1 << 127  # Multiplicative identity in GCM bit-reflected representation
    cur = a
    while e > 0:
        if e & 1:
            res = gf_mul(res, cur)
        cur = gf_mul(cur, cur)
        e >>= 1
    return res


def gf_inv(a: int) -> int:
    return gf_pow(a, (1 << 128) - 2)


def ghash_1block(h: int, ct: int, length_blk: int) -> int:
    y = gf_mul(ct, h)
    y = gf_mul(y ^ length_blk, h)
    return y


def main():
    rng = seeded_rng(268)
    trials = 10
    recovered = 0
    unique_nonce_ctrl = 0
    length_blk = 128  # 16 bytes = 128 bits

    for _ in range(trials):
        h_true = rng.getrandbits(128) or (1 << 127)
        s_pad = rng.getrandbits(128)
        c1 = rng.getrandbits(128)
        c2 = rng.getrandbits(128)
        while c2 == c1:
            c2 = rng.getrandbits(128)

        # Nonce reuse: same s_pad cancels in T1 ^ T2 = (C1 ^ C2) * H^2
        t1 = ghash_1block(h_true, c1, length_blk) ^ s_pad
        t2 = ghash_1block(h_true, c2, length_blk) ^ s_pad
        h_sq = gf_mul(t1 ^ t2, gf_inv(c1 ^ c2))
        h_hat = gf_pow(h_sq, 1 << 127)  # Unique square root in GF(2^128)
        if h_hat == h_true:
            recovered += 1

        # Control: unique nonce -> independent s_pad2 != s_pad
        s_pad2 = rng.getrandbits(128)
        t2_u = ghash_1block(h_true, c2, length_blk) ^ s_pad2
        h_sq_u = gf_mul(t1 ^ t2_u, gf_inv(c1 ^ c2))
        if gf_pow(h_sq_u, 1 << 127) == h_true:
            unique_nonce_ctrl += 1

    assert recovered == trials
    assert unique_nonce_ctrl == 0
    print(f"c269_aes_gcm_gf2_128_root_recovery: recovered={recovered}/{trials}, unique_nonce_ctrl={unique_nonce_ctrl}/{trials}")


if __name__ == "__main__":
    main()
