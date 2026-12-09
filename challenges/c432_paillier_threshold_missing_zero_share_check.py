#!/usr/bin/env python3
"""
C432: Threshold Paillier Missing Partial-Decryption ZK Proof
============================================================
Vulnerable behavior:
  In t-of-n threshold decryption (modeled on threshold Paillier / ElGamal),
  each shareholder `i` computes a partial decryption `d_i = c^{s_i} mod P`
  and the combiner multiplies `prod d_i^{L_i(0)} = c^s mod P`. If the
  combiner does not verify a Chaum-Pedersen discrete-log equality (DLEQ)
  proof that `dlog_c(d_i) == dlog_g(vk_i)`, a single malicious shareholder
  submits a corrupted `d_i' = d_i * g^delta` that silently corrupts the
  decrypted plaintext without detection.

Fix:
  Verify each shareholder's Chaum-Pedersen DLEQ proof against their public
  verification key `vk_i = g^{s_i}` before combining partial decryptions.
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def H_dleq(g: int, vk: int, c: int, d: int, A: int, B: int) -> int:
    return int.from_bytes(hashlib.sha256(f"DLEQ|{g}|{vk}|{c}|{d}|{A}|{B}".encode()).digest(), "big") % Q


def prove_dleq(s_i: int, vk_i: int, c: int, d_i: int, rng) -> tuple[int, int, int]:
    r = rng.randrange(1, Q)
    A = pow(G, r, P)
    B = pow(c, r, P)
    e = H_dleq(G, vk_i, c, d_i, A, B)
    z = (r + e * s_i) % Q
    return A, B, z


def verify_dleq(vk_i: int, c: int, d_i: int, proof: tuple[int, int, int]) -> bool:
    A, B, z = proof
    e = H_dleq(G, vk_i, c, d_i, A, B)
    ok1 = pow(G, z, P) == (A * pow(vk_i, e, P)) % P
    ok2 = pow(c, z, P) == (B * pow(d_i, e, P)) % P
    return ok1 and ok2


def main():
    rng = seeded_rng(432)
    s1 = rng.randrange(2, Q)
    s2 = rng.randrange(2, Q)
    s_total = (s1 + s2) % Q
    vk1, vk2 = pow(G, s1, P), pow(G, s2, P)

    c = pow(G, rng.randrange(2, Q), P)
    expected_dec = pow(c, s_total, P)

    # Honest partial decryptions
    d1 = pow(c, s1, P)
    d2 = pow(c, s2, P)
    p1 = prove_dleq(s1, vk1, c, d1, rng)
    p2 = prove_dleq(s2, vk2, c, d2, rng)
    assert (d1 * d2) % P == expected_dec
    assert verify_dleq(vk1, c, d1, p1) and verify_dleq(vk2, c, d2, p2)

    # Attack: malicious party 2 submits corrupted partial decryption d2_bad
    d2_bad = (d2 * pow(G, 1337, P)) % P
    # Vulnerable combiner accepts without DLEQ check -> wrong decryption!
    assert (d1 * d2_bad) % P != expected_dec

    # Fixed combiner verifies DLEQ proof -> rejects corrupted share immediately
    assert not verify_dleq(vk2, c, d2_bad, p2)

    print("c432_paillier_threshold_missing_zero_share_check: corrupted partial decryption silently biased output, Chaum-Pedersen DLEQ fix rejects PASS")
    return {"vuln_corrupted": True, "dleq_rejected": True}


if __name__ == "__main__":
    main()
