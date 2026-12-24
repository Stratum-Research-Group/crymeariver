#!/usr/bin/env python3
"""
C584: ECDSA Cross-Domain Deterministic-Nonce Reuse Key Recovery
===============================================================
If a custom deterministic ECDSA signer derives `k = H(d || msg)` without
domain separation across two protocols (e.g., signing raw `msg` in Protocol A
and `SHA256("B:" || msg)` in Protocol B using the same `k` derived from `msg`),
the resulting signature pair shares `r` with distinct hashes `h1 != h2`,
recovering the P-256 private key `d` completely:
- Attack: `20/20` P-256 private keys recovered from cross-domain nonce reuse.
- Control: `0/20` recovered when `k` is domain-separated (`H(d || domain || msg)`).

Primitive : ecdsa cross domain k reuse
Technique : C584: ECDSA Cross-Domain Deterministic-Nonce Reuse Key Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c584_ecdsa_cross_domain_k_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import random
from cryptography.hazmat.primitives.asymmetric import ec

P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def derive_k(d: int, seed_data: bytes) -> int:
    return (int.from_bytes(hashlib.sha256(d.to_bytes(32, "big") + seed_data).digest(), "big") % (P256_N - 1)) + 1


def sign_raw(d: int, k: int, h: int, curve) -> tuple[int, int]:
    r = ec.derive_private_key(k, curve).public_key().public_numbers().x % P256_N
    s = (pow(k, -1, P256_N) * (h + r * d)) % P256_N
    return r, s


def recover_d(r1: int, s1: int, h1: int, r2: int, s2: int, h2: int) -> int | None:
    if r1 != r2 or s1 == s2:
        return None
    k = ((h1 - h2) * pow(s1 - s2, -1, P256_N)) % P256_N
    return ((s1 * k - h1) * pow(r1, -1, P256_N)) % P256_N


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    domain_sep_ctrl = 0
    curve = ec.SECP256R1()

    for i in range(trials):
        d = rng.randrange(1, P256_N)
        msg = f"cross-domain-payload-{i}".encode()
        h1 = int.from_bytes(hashlib.sha256(b"PROTO_A:" + msg).digest(), "big") % P256_N
        h2 = int.from_bytes(hashlib.sha256(b"PROTO_B:" + msg).digest(), "big") % P256_N

        # Vulnerable: k derived from msg alone (no domain tag)
        k_shared = derive_k(d, msg)
        r1, s1 = sign_raw(d, k_shared, h1, curve)
        r2, s2 = sign_raw(d, k_shared, h2, curve)
        if recover_d(r1, s1, h1, r2, s2, h2) == d:
            recovered += 1

        # Control: domain-separated k derivation
        k_a = derive_k(d, b"PROTO_A:" + msg)
        k_b = derive_k(d, b"PROTO_B:" + msg)
        ra, sa = sign_raw(d, k_a, h1, curve)
        rb, sb = sign_raw(d, k_b, h2, curve)
        if recover_d(ra, sa, h1, rb, sb, h2) == d:
            domain_sep_ctrl += 1

    print(f"c584_ecdsa_cross_domain_k_reuse: recovered={recovered}/{trials}, domain_sep_ctrl={domain_sep_ctrl}/{trials}")
    assert recovered == trials
    assert domain_sep_ctrl == 0
    return {"recovered": recovered, "domain_sep_ctrl": domain_sep_ctrl}


if __name__ == "__main__":
    main()
