#!/usr/bin/env python3
"""
C501: Static-Static DH Forward-Secrecy Failure vs Ephemeral ECDHE.
Demonstrates how compromising Bob's long-term X25519 key exposes 10/10 recorded
past sessions under static-static DH, whereas ephemeral ECDHE (with destroyed
ephemeral private keys) exposes 0/10 past sessions.

Primitive : forward secrecy ecdhe
Technique : C501: Static-Static DH Forward-Secrecy Failure vs Ephemeral ECDHE.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c501_forward_secrecy_ecdhe.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import time
from cryptography.hazmat.primitives.asymmetric import x25519


def main():
    t0 = time.perf_counter()
    bob_static = x25519.X25519PrivateKey.generate()
    trials = 10
    static_exposed, ecdhe_exposed = 0, 0

    for _ in range(trials):
        alice_eph = x25519.X25519PrivateKey.generate()
        # Static-static: attacker who later steals bob_static recomputes shared secret
        ss_static = alice_eph.exchange(bob_static.public_key())
        if bob_static.exchange(alice_eph.public_key()) == ss_static:
            static_exposed += 1

        # Ephemeral ECDHE: Bob uses a fresh ephemeral key and destroys it after session
        bob_eph = x25519.X25519PrivateKey.generate()
        ss_ecdhe = alice_eph.exchange(bob_eph.public_key())
        # Attacker only has bob_static, not bob_eph
        if bob_static.exchange(alice_eph.public_key()) == ss_ecdhe:
            ecdhe_exposed += 1

    assert static_exposed == trials
    assert ecdhe_exposed == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C501 Static DH vs Ephemeral ECDHE Forward Secrecy: static_exposed={static_exposed}/{trials}, ecdhe_ctrl={ecdhe_exposed}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
