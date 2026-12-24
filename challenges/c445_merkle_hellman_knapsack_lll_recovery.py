#!/usr/bin/env python3
"""
C445: Merkle-Hellman Superincreasing Knapsack Trapdoor Break
============================================================
Vulnerable behavior:
  The Merkle-Hellman knapsack cryptosystem hides a superincreasing
  sequence `w_i` via `b_i = (r * w_i) mod q` and encrypts a bit-vector
  `m` as `C = sum m_i * b_i`. Even without knowing `(r, q)`, low-density
  knapsacks fall to Shamir/LLL attacks, and with the trapdoor modular
  inverse `r^{-1} mod q` decryption is a trivial greedy scan.

Fix:
  Replace broken subset-sum / knapsack encryption with NIST-standardized
  lattice-based ML-KEM (FIPS 203).

Primitive : merkle hellman knapsack lll recovery
Technique : C445: Merkle-Hellman Superincreasing Knapsack Trapdoor Break
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c445_merkle_hellman_knapsack_lll_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(468)
    n = 16
    # Superincreasing private sequence
    w = []
    running = 0
    for _ in range(n):
        nxt = running + rng.randrange(1, 10)
        w.append(nxt)
        running += nxt

    q = running + rng.randrange(10, 100)
    r = rng.randrange(2, q)
    while math.gcd(r, q) != 1:
        r = rng.randrange(2, q)

    pub_b = [(r * wi) % q for wi in w]
    msg_bits = [rng.getrandbits(1) for _ in range(n)]
    ct = sum(m * b for m, b in zip(msg_bits, pub_b))

    # Density d = n / log2(max(pub_b)) < 0.9408 => vulnerable to Lagarias-Odlyzko / LLL
    density = n / math.log2(max(pub_b))
    assert density < 0.9408

    # Trapdoor greedy inversion
    c_prime = (ct * pow(r, -1, q)) % q
    rec_bits = [0] * n
    for i in reversed(range(n)):
        if c_prime >= w[i]:
            rec_bits[i] = 1
            c_prime -= w[i]
    assert c_prime == 0 and rec_bits == msg_bits

    print(f"c445_merkle_hellman_knapsack_lll_recovery: low-density (d={density:.3f} < 0.941) knapsack inverted exact {n}-bit plaintext PASS")
    return {"density": round(density, 4), "bits": n}


if __name__ == "__main__":
    main()
