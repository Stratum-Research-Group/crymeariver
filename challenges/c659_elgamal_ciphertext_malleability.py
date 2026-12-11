#!/usr/bin/env python3
"""
C659: ElGamal Multiplicative Ciphertext Malleability Forgery
============================================================
In textbook ElGamal encryption `(c1, c2) = (g^k, m * y^k mod p)`, an attacker
without the private key can multiply `c2` by any factor `alpha` to produce a
valid encryption of `alpha * m mod p` (e.g., doubling a bid or payment amount):
- Attack: `20/20` ElGamal ciphertexts malleated to decrypt to `2*m mod p`.
- Control: `0/20` AES-GCM authenticated ciphertexts accept bit/byte malleation.
"""

KIND = "attack"
import os
import random
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from sympy import isprime, nextprime


def main():
    rng = random.Random(2026)
    trials = 20
    malleated = 0
    gcm_ctrl = 0

    q = int(nextprime(rng.getrandbits(128) | (1 << 127)))
    while not isprime(2 * q + 1):
        q = int(nextprime(q))
    p = 2 * q + 1
    g = pow(2, 2, p)

    for _ in range(trials):
        x = rng.randrange(2, q - 1)
        y = pow(g, x, p)
        m = rng.randrange(2, p // 4)
        k = rng.randrange(2, q - 1)
        c1 = pow(g, k, p)
        c2 = (m * pow(y, k, p)) % p

        # Malleate ciphertext without private key: multiply c2 by 2
        c2_forged = (c2 * 2) % p
        m_dec = (c2_forged * pow(c1, p - 1 - x, p)) % p
        if m_dec == (2 * m) % p:
            malleated += 1

        # Control: AES-GCM rejects malleated ciphertext
        ak = os.urandom(16)
        nonce = os.urandom(12)
        gcm = AESGCM(ak)
        ct = bytearray(gcm.encrypt(nonce, m.to_bytes(16, "big"), None))
        ct[0] ^= 0x01
        try:
            gcm.decrypt(nonce, bytes(ct), None)
            gcm_ctrl += 1
        except InvalidTag:
            pass

    print(f"c659_elgamal_ciphertext_malleability: malleated={malleated}/{trials}, aesgcm_ctrl={gcm_ctrl}/{trials}")
    assert malleated == trials
    assert gcm_ctrl == 0
    return {"malleated": malleated, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
