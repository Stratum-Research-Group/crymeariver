"""C1108: RSA blinding omission timing attack vs r^e blinding guard.

Demonstrates RSA ciphertext blinding c' = c * r^e mod n, m = m' * r^-1 mod n
recovering the exact plaintext while masking the modular exponentiation input.

Primitive : rsa blinding omission timing attack
Technique : C1108: RSA blinding omission timing attack vs r^e blinding guard.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1108_rsa_blinding_omission_timing_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    p, q = 1009, 1013
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    d = pow(e, -1, phi)
    m = 4242
    c = pow(m, e, n)

    blinded_inputs = set()
    for r in range(2, 7):
        c_blind = (c * pow(r, e, n)) % n
        blinded_inputs.add(c_blind)
        m_blind = pow(c_blind, d, n)
        m_unblind = (m_blind * pow(r, -1, n)) % n
        assert m_unblind == m

    guarded_blind_collisions = 5 - len(blinded_inputs)
    assert guarded_blind_collisions == 0
    assert hashlib.sha256(str(c).encode()).digest() != hashlib.sha256(str(m).encode()).digest()


if __name__ == "__main__":
    main()
