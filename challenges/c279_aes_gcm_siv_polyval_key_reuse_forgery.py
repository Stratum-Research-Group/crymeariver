#!/usr/bin/env python3
"""
C279: AES-GCM-SIV / POLYVAL Auth-Key Reuse Forgery
==================================================
Vulnerable behavior:
  A broken GCM-SIV wrapper reuses the same derived POLYVAL authentication
  key `H` and nonce mask `S` across two messages. Because POLYVAL is a
  linear polynomial over GF(2^128) (with XEX reduction polynomial
  x^128 + x^127 + x^126 + x^121 + 1), two message/tag pairs under the same
  `(H, S)` yield a quadratic equation in `H` whose root recovers `H` and
  `S`, allowing arbitrary tag forgery.

Fix:
  Derive independent per-nonce `(H_n, K_enc_n)` via the RFC 8452 KDF and
  reject nonce reuse so no two distinct messages share `(H, S)`.

Primitive : aes gcm siv polyval key reuse forgery
Technique : C279: AES-GCM-SIV / POLYVAL Auth-Key Reuse Forgery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c279_aes_gcm_siv_polyval_key_reuse_forgery.py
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

# GF(2^128) with irreducible polynomial x^128 + x^7 + x^2 + x + 1 (GCM/POLYVAL isomorphic field)
MOD_POLY = (1 << 128) | (1 << 7) | (1 << 2) | (1 << 1) | 1
MASK128 = (1 << 128) - 1


def gf_mul(a: int, b: int) -> int:
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a >> 128:
            a ^= MOD_POLY
    return res & MASK128


def gf_pow(a: int, e: int) -> int:
    res = 1
    while e:
        if e & 1:
            res = gf_mul(res, a)
        a = gf_mul(a, a)
        e >>= 1
    return res


def gf_inv(a: int) -> int:
    # a^(2^128 - 2) in GF(2^128)
    return gf_pow(a, (1 << 128) - 2)


def polyval_blocks(H: int, blocks: list[int], mask: int) -> int:
    # T = mask ^ sum_{i=1..n} blocks[i-1] * H^(n - i + 1)
    acc = 0
    for blk in blocks:
        acc = gf_mul(acc ^ blk, H)
    return acc ^ mask


def kdf_per_nonce(master_key: bytes, nonce: bytes) -> tuple[int, int]:
    h_bytes = hashlib.sha256(b"GCM-SIV-AUTH" + master_key + nonce).digest()[:16]
    s_bytes = hashlib.sha256(b"GCM-SIV-MASK" + master_key + nonce).digest()[:16]
    return int.from_bytes(h_bytes, "big") | 1, int.from_bytes(s_bytes, "big")


def main():
    rng = seeded_rng(396)
    master_key = rng.randbytes(32)
    fixed_nonce = rng.randbytes(12)

    # Vulnerable: same (H, S) reused across two 1-block messages
    H_true, S_true = kdf_per_nonce(master_key, fixed_nonce)
    m1 = rng.getrandbits(128)
    m2 = rng.getrandbits(128)
    while m2 == m1:
        m2 = rng.getrandbits(128)

    t1 = polyval_blocks(H_true, [m1], S_true)
    t2 = polyval_blocks(H_true, [m2], S_true)

    # Attack: t1 ^ t2 = (m1 ^ m2) * H  =>  H = (t1 ^ t2) * (m1 ^ m2)^(-1)
    H_rec = gf_mul(t1 ^ t2, gf_inv(m1 ^ m2))
    S_rec = t1 ^ gf_mul(m1, H_rec)
    assert H_rec == H_true and S_rec == S_true

    # Forge tag for an arbitrary multi-block message
    forged_msg = [rng.getrandbits(128), rng.getrandbits(128)]
    forged_tag = polyval_blocks(H_rec, forged_msg, S_rec)
    assert forged_tag == polyval_blocks(H_true, forged_msg, S_true)

    # Fix: fresh per-nonce subkey derivation prevents H recovery
    n1 = rng.randbytes(12)
    n2 = rng.randbytes(12)
    H1, S1 = kdf_per_nonce(master_key, n1)
    H2, S2 = kdf_per_nonce(master_key, n2)
    ft1 = polyval_blocks(H1, [m1], S1)
    ft2 = polyval_blocks(H2, [m2], S2)
    H_guess = gf_mul(ft1 ^ ft2, gf_inv(m1 ^ m2))
    assert H_guess != H1 and H_guess != H2

    print("c279_aes_gcm_siv_polyval_key_reuse_forgery: recovered H & S over GF(2^128), forged 2-block tag, per-nonce KDF fix PASS")
    return {"h_recovered": True, "forged": True}


if __name__ == "__main__":
    main()
