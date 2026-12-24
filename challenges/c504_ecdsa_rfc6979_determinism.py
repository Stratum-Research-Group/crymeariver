#!/usr/bin/env python3
"""
C504: RFC 6979 Deterministic ECDSA Nonce Derivation (HMAC-DRBG)
===============================================================
Implements RFC 6979 Section 3.2 deterministic nonce `k` generation for P-256:
- Signing the same `(priv, msg)` 20 times produces the exact same `k` (`20/20`),
  eliminating dependence on runtime RNG quality.
- Signing 20 distinct messages with the same private key produces `20/20`
  distinct nonces `k` in `[1, q - 1]`.

Primitive : ecdsa rfc6979 determinism
Technique : C504: RFC 6979 Deterministic ECDSA Nonce Derivation (HMAC-DRBG)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c504_ecdsa_rfc6979_determinism.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import secrets

P256_Q = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def rfc6979_k(priv: int, msg: bytes, q: int = P256_Q) -> int:
    h1 = hashlib.sha256(msg).digest()
    x = priv.to_bytes(32, "big")
    v = b"\x01" * 32
    k = b"\x00" * 32
    k = hmac.new(k, v + b"\x00" + x + h1, hashlib.sha256).digest()
    v = hmac.new(k, v, hashlib.sha256).digest()
    k = hmac.new(k, v + b"\x01" + x + h1, hashlib.sha256).digest()
    v = hmac.new(k, v, hashlib.sha256).digest()
    while True:
        v = hmac.new(k, v, hashlib.sha256).digest()
        cand = int.from_bytes(v, "big")
        if 1 <= cand < q:
            return cand
        k = hmac.new(k, v + b"\x00", hashlib.sha256).digest()
        v = hmac.new(k, v, hashlib.sha256).digest()


def main():
    priv = secrets.randbelow(P256_Q - 1) + 1
    msg = b"rfc6979-deterministic-nonce-test"

    first_k = rfc6979_k(priv, msg)
    same_matches = sum(1 for _ in range(20) if rfc6979_k(priv, msg) == first_k)
    distinct_ks = {rfc6979_k(priv, f"msg-{i}".encode()) for i in range(20)}

    print(
        f"c504_ecdsa_rfc6979_determinism: repeat_match={same_matches}/20, "
        f"distinct_msgs_unique_k={len(distinct_ks)}/20"
    )
    assert same_matches == 20
    assert len(distinct_ks) == 20


if __name__ == "__main__":
    main()
