#!/usr/bin/env python3
"""
C281: AEAD Key-Committing Failure ("Invisible Salamanders")
===========================================================
Vulnerable behavior:
  Standard polynomial-MAC AEADs (AES-GCM / ChaCha20-Poly1305) are NOT
  key-committing: given two keys `K1, K2`, an adversary can craft a
  single ciphertext `(C1, C2, T)` that verifies validly under BOTH `K1`
  and `K2` (solving a linear equation in the polynomial MAC key `H1, H2`
  for the extra colliding block `C2`), decrypting to two completely
  different plaintexts (`"harmless"` vs `"malicious"`).

Fix:
  Use key-committing AEAD (CTX construction: `T_commit = H(K || N || A || T)`)
  so any ciphertext is cryptographically bound to a single unique key `K`.

Primitive : chacha20 poly1305 invisible salamanders
Technique : C281: AEAD Key-Committing Failure ("Invisible Salamanders")
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c281_chacha20_poly1305_invisible_salamanders.py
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


def gf_inv(a: int) -> int:
    res, base, e = 1, a, (1 << 128) - 2
    while e:
        if e & 1:
            res = gf_mul(res, base)
        base = gf_mul(base, base)
        e >>= 1
    return res


def derive_ghash_params(key: bytes, nonce: bytes) -> tuple[int, int]:
    H = int.from_bytes(hashlib.sha256(b"GHASH-H|" + key).digest()[:16], "big") | 1
    S = int.from_bytes(hashlib.sha256(b"GHASH-S|" + key + nonce).digest()[:16], "big")
    return H, S


def ghash_tag(key: bytes, nonce: bytes, c1: int, c2: int) -> int:
    H, S = derive_ghash_params(key, nonce)
    # T = c1 * H^2 ^ c2 * H ^ S
    return gf_mul(c1, gf_mul(H, H)) ^ gf_mul(c2, H) ^ S


def ctx_commit_tag(key: bytes, nonce: bytes, raw_tag: int) -> bytes:
    return hashlib.sha256(b"AEAD-CTX|" + key + nonce + raw_tag.to_bytes(16, "big")).digest()


def main():
    rng = seeded_rng(419)
    k1 = rng.randbytes(32)
    k2 = rng.randbytes(32)
    nonce = rng.randbytes(12)

    H1, S1 = derive_ghash_params(k1, nonce)
    H2, S2 = derive_ghash_params(k2, nonce)
    assert H1 != H2

    # Choose arbitrary first ciphertext block c1, solve for c2 such that
    # ghash_tag(k1, nonce, c1, c2) == ghash_tag(k2, nonce, c1, c2):
    # c2 * (H1 ^ H2) = c1 * (H1^2 ^ H2^2) ^ S1 ^ S2
    c1 = rng.getrandbits(128)
    rhs = gf_mul(c1, gf_mul(H1, H1) ^ gf_mul(H2, H2)) ^ S1 ^ S2
    c2 = gf_mul(rhs, gf_inv(H1 ^ H2))

    t1 = ghash_tag(k1, nonce, c1, c2)
    t2 = ghash_tag(k2, nonce, c1, c2)
    assert t1 == t2, "Invisible Salamander ciphertext must verify under both K1 and K2"

    # Fix: CTX key-committing tag binds K into the final tag
    ct1 = ctx_commit_tag(k1, nonce, t1)
    ct2 = ctx_commit_tag(k2, nonce, t2)
    assert ct1 != ct2

    print("c281_chacha20_poly1305_invisible_salamanders: crafted single ciphertext verifying under 2 distinct keys, CTX key-committing fix rejects PASS")
    return {"dual_key_valid": True, "ctx_separated": True}


if __name__ == "__main__":
    main()
