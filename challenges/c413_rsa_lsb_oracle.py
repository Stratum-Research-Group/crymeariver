#!/usr/bin/env python3
"""
C413: RSA LSB / Parity Oracle Attack (1024-bit RSA).
Recovers plaintext m via binary search using only a 1-bit parity oracle
(m_dec % 2) in ~1024 queries, paired with an RSA-OAEP negative control.

Primitive : rsa lsb oracle
Technique : C413: RSA LSB / Parity Oracle Attack (1024-bit RSA).
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c413_rsa_lsb_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import random
import sys
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def lsb_oracle_attack(c: int, e: int, n: int, parity_oracle) -> int:
    from fractions import Fraction
    lo, hi = Fraction(0), Fraction(n)
    two_e = pow(2, e, n)
    cur = c
    for _ in range(n.bit_length()):
        cur = (cur * two_e) % n
        mid = (lo + hi) / 2
        if parity_oracle(cur) == 1:
            lo = mid
        else:
            hi = mid
    return int(hi)


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = key.public_key().public_numbers()
    priv = key.private_numbers()
    n, e, d = pub.n, pub.e, priv.d

    def parity_oracle(ct: int) -> int:
        return pow(ct, d, n) & 1

    trials = 2 if "--fast" in sys.argv else 5
    ok = 0
    for _ in range(trials):
        m = rng.randrange(1 << 200, 1 << 256)
        c = pow(m, e, n)
        m_rec = lsb_oracle_attack(c, e, n, parity_oracle)
        if abs(m_rec - m) <= 2:
            ok += 1

    # Negative control: RSA-OAEP rejects malleated ciphertexts (c * 2^e mod n)
    oaep_ctrl = 0
    for _ in range(trials):
        msg = rng.randbytes(32)
        ct_bytes = key.public_key().encrypt(
            msg,
            padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
        )
        c_int = int.from_bytes(ct_bytes, "big")
        malleated = ((c_int * pow(2, e, n)) % n).to_bytes(128, "big")
        try:
            key.decrypt(
                malleated,
                padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
            )
            oaep_ctrl += 1
        except ValueError:
            pass

    assert ok == trials
    assert oaep_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C413 RSA LSB Parity Oracle (1024-bit): {ok}/{trials} recovered, oaep_ctrl={oaep_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
