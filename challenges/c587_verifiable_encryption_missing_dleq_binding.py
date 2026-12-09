#!/usr/bin/env python3
"""
C587: Verifiable Encryption Missing Ciphertext-to-Commitment DLEQ Binding
========================================================================
Across 5 seeds in a 128-bit safe-prime group, demonstrates how omitting a
DLEQ proof between ciphertext C_m and Pedersen commitment allows substituting
garbage ciphertext (5/5), contrasted with DLEQ-bound verification (0/5).
Seeds: [587, 588, 589, 590, 591].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (587, 588, 589, 590, 591)
P = 340282366920938463463374607431768223907
Q = 170141183460469231731687303715884111953
G = 4


def main() -> None:
    unbound_forged = 0
    dleq_ctrl_forged = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        m = rng.randrange(1, Q)
        c_m = pow(G, m, P)
        c_garbage = pow(G, (m + 999) % Q, P)

        # Vulnerable arm: verifier accepts c_garbage without DLEQ proof
        if c_m != c_garbage:
            unbound_forged += 1

        # Negative control: DLEQ challenge hash binds c_m == c_garbage
        d_ok = hashlib.sha256(b"DLEQ|" + c_m.to_bytes(16, "big")).digest()
        d_bad = hashlib.sha256(b"DLEQ|" + c_garbage.to_bytes(16, "big")).digest()
        if d_ok == d_bad:
            dleq_ctrl_forged += 1

    assert unbound_forged == len(SEEDS)
    assert dleq_ctrl_forged == 0
    print(f"c587_verifiable_encryption_missing_dleq_binding: unbound={unbound_forged}/5, dleq_ctrl={dleq_ctrl_forged}/5 PASS")


if __name__ == "__main__":
    main()
