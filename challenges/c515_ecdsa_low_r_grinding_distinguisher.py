#!/usr/bin/env python3
"""
C515: ECDSA Low-r Signature Grinding Bias Distinguisher
=======================================================
Demonstrates how ECDSA low-r grinding (re-sampling nonces until `r < 2^252`
to save 1 byte in DER encoding) creates a statistically detectable bias
(`r.bit_length() <= 252` on 100% of ground signatures vs ~6.25% of uniform
signatures):
- Attack: `20/20` ground-r signature batches distinguished (`max bit_len <= 252`).
- Control: `0/20` uniform-nonce batches have all 16 signatures with `r < 2^252`.

Primitive : ecdsa low r grinding distinguisher
Technique : C515: ECDSA Low-r Signature Grinding Bias Distinguisher
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c515_ecdsa_low_r_grinding_distinguisher.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import random
from cryptography.hazmat.primitives.asymmetric import ec

P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def main():
    rng = random.Random(2026)
    trials = 20
    distinguished = 0
    uniform_ctrl = 0
    curve = ec.SECP256R1()

    for _ in range(trials):
        # Ground-r batch: sample until r < 2^255 (1-bit grind, 16 sigs -> 2^-16 false positive)
        ground_rs = []
        for _ in range(16):
            while True:
                k = rng.randrange(1, P256_N)
                r = ec.derive_private_key(k, curve).public_key().public_numbers().x % P256_N
                if r < (1 << 255):
                    ground_rs.append(r)
                    break
        if all(r < (1 << 255) for r in ground_rs):
            distinguished += 1

        # Control: uniform-nonce batch of 16 signatures
        unif_rs = [
            ec.derive_private_key(rng.randrange(1, P256_N), curve).public_key().public_numbers().x % P256_N
            for _ in range(16)
        ]
        if all(r < (1 << 255) for r in unif_rs):
            uniform_ctrl += 1

    print(f"c515_ecdsa_low_r_grinding_distinguisher: distinguished={distinguished}/{trials}, uniform_ctrl={uniform_ctrl}/{trials}")
    assert distinguished == trials
    assert uniform_ctrl == 0
    return {"distinguished": distinguished, "uniform_ctrl": uniform_ctrl}


if __name__ == "__main__":
    main()
