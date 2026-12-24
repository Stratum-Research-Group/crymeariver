#!/usr/bin/env python3
"""
C344: RSA e=3 Low-Message Cube-Root Attack (Single Ciphertext, No Broadcast).
Demonstrates trivial m = floor(c^(1/3)) recovery when m^3 < N on unpadded
1024-bit RSA, paired with an RSA-OAEP negative control.

Primitive : rsa e3 low msg
Technique : C344: RSA e=3 Low-Message Cube-Root Attack (Single Ciphertext, No Broadcast).
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c344_rsa_e3_low_msg.py
Control   : see negative-control assertion in main()
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

KIND = "attack"
SCALE = "library"

import random
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

try:
    from challenges.c452_hastad_e5 import integer_kth_root
except ImportError:
    from c452_hastad_e5 import integer_kth_root


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    key = rsa.generate_private_key(public_exponent=3, key_size=1024)
    n = key.public_key().public_numbers().n

    trials = 20
    ok, oaep_ctrl = 0, 0
    for _ in range(trials):
        m = rng.randrange(1 << 100, 1 << 300)  # m^3 < 2^900 < N (1024-bit)
        c = pow(m, 3, n)
        if integer_kth_root(c, 3) == m:
            ok += 1

        # Negative control: RSA-OAEP expands message to full modulus size (~1024-bit)
        ct_o = int.from_bytes(
            key.public_key().encrypt(
                m.to_bytes(38, "big")[:32],
                padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
            ),
            "big",
        )
        r_o = integer_kth_root(ct_o, 3)
        if r_o ** 3 == ct_o:
            oaep_ctrl += 1

    assert ok == trials
    assert oaep_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C344 RSA e=3 Low-Message Cube-Root: {ok}/{trials} recovered, oaep_ctrl={oaep_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
