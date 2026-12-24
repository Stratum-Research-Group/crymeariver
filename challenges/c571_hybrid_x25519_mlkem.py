#!/usr/bin/env python3
"""
C571: Post-Quantum Hybrid KEM (X25519 + ML-KEM-768 via HKDF-SHA256).
Demonstrates IETF-style hybrid key exchange combining classical X25519 and
FIPS 203 ML-KEM-768 shared secrets through HKDF-SHA256, verifying exact
initiator/responder agreement and that compromising either component alone
yields a completely different key (0/10 collisions).

Primitive : hybrid x25519 mlkem
Technique : C571: Post-Quantum Hybrid KEM (X25519 + ML-KEM-768 via HKDF-SHA256).
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c571_hybrid_x25519_mlkem.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

try:
    from kyber_py.ml_kem import ML_KEM_768
    _HAS_KYBER = True
except ImportError:
    _HAS_KYBER = False


def combine_hybrid(ss_x25519: bytes, ss_mlkem: bytes, salt: bytes) -> bytes:
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        info=b"crymeariver-hybrid-x25519-mlkem768",
    ).derive(ss_x25519 + ss_mlkem)


def main():
    if not _HAS_KYBER:
        print("C571 Hybrid X25519+ML-KEM-768: skipped (kyber-py not installed)")
        return {'skipped': True}
    t0 = time.perf_counter()
    trials = 10
    ok, single_comp_ctrl = 0, 0

    for _ in range(trials):
        salt = os.urandom(16)
        # X25519 exchange
        a_x = x25519.X25519PrivateKey.generate()
        b_x = x25519.X25519PrivateKey.generate()
        ss_x_a = a_x.exchange(b_x.public_key())
        ss_x_b = b_x.exchange(a_x.public_key())

        # ML-KEM-768 exchange
        ek, dk = ML_KEM_768.keygen()
        ss_q_b, ct = ML_KEM_768.encaps(ek)
        ss_q_a = ML_KEM_768.decaps(dk, ct)

        k_a = combine_hybrid(ss_x_a, ss_q_a, salt)
        k_b = combine_hybrid(ss_x_b, ss_q_b, salt)
        if k_a == k_b:
            ok += 1

        # Negative control: attacker knowing only X25519 (wrong ML-KEM secret) cannot derive k_a
        k_wrong_q = combine_hybrid(ss_x_a, os.urandom(32), salt)
        k_wrong_x = combine_hybrid(os.urandom(32), ss_q_a, salt)
        if k_wrong_q == k_a or k_wrong_x == k_a:
            single_comp_ctrl += 1

    assert ok == trials
    assert single_comp_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C571 Hybrid X25519+ML-KEM-768 KEM: {ok}/{trials} agreed PASS, single_comp_leak={single_comp_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
