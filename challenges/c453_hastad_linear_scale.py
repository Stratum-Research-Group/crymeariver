#!/usr/bin/env python3
"""
C453: Hastad Broadcast Attack with Known Scaling (m_i = a_i * m, e = 3).
Recovers plaintext m from 3 RSA moduli when each recipient encrypts a known
linear multiple a_i * m mod N_i via CRT after dividing out a_i^3 mod N_i,
paired with an RSA-OAEP negative control.

Primitive : hastad linear scale
Technique : C453: Hastad Broadcast Attack with Known Scaling (m_i = a_i * m, e = 3).
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c453_hastad_linear_scale.py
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
    e = 3
    keys = [rsa.generate_private_key(public_exponent=e, key_size=1024) for _ in range(3)]
    moduli = [k.public_key().public_numbers().n for k in keys]
    N_prod = moduli[0] * moduli[1] * moduli[2]

    trials = 20
    ok, oaep_ctrl = 0, 0
    for _ in range(trials):
        m = rng.randrange(1 << 400, 1 << 800)
        scales = [rng.randrange(2, 1000) for _ in range(3)]
        cts = [pow((a * m) % n, e, n) for a, n in zip(scales, moduli)]
        # Normalize out a_i^3 mod N_i, then CRT + cube root
        norm_cts = [(c * pow(pow(a, e, n), -1, n)) % n for c, a, n in zip(cts, scales, moduli)]
        x = 0
        for c, n in zip(norm_cts, moduli):
            Ni = N_prod // n
            x = (x + c * Ni * pow(Ni, -1, n)) % N_prod
        if integer_kth_root(x, 3) == m:
            ok += 1

        # Negative control: RSA-OAEP
        msg = m.to_bytes(101, "big")[:32]
        cts_o = [
            int.from_bytes(
                k.public_key().encrypt(
                    msg,
                    padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
                ),
                "big",
            )
            for k in keys
        ]
        xo = 0
        for c, n in zip(cts_o, moduli):
            Ni = N_prod // n
            xo = (xo + c * Ni * pow(Ni, -1, n)) % N_prod
        r_o = integer_kth_root(xo, 3)
        if r_o ** 3 == xo:
            oaep_ctrl += 1

    assert ok == trials
    assert oaep_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C453 Hastad Scaled-Message (e=3, 1024-bit): {ok}/{trials} recovered, oaep_ctrl={oaep_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
