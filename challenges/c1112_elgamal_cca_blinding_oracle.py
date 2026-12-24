#!/usr/bin/env python3
"""
C1112: ElGamal Multiplicative Homomorphism — IND-CCA2 Chosen-Ciphertext Oracle
=============================================================================
Demonstrates why textbook ElGamal is NOT IND-CCA2 secure:
- Given a challenge ciphertext `(c1, c2) = (g^k, m * pk^k)` and a decryption
  oracle that refuses to decrypt `(c1, c2)` itself, an attacker blinds it to
  `(c1, c2 * alpha mod p)` for random `alpha != 1`. The oracle decrypts the
  blinded ciphertext to `m * alpha mod p`, and multiplying by `alpha^{-1}`
  recovers the exact plaintext `m` (`20/20` recovered).
- Control: KEM-DEM (binding `(c1, c2)` with an HMAC-SHA256 authentication tag)
  rejects the blinded ciphertext before decryption (`0/20`).

Primitive : elgamal cca blinding oracle
Technique : C1112: ElGamal Multiplicative Homomorphism — IND-CCA2 Chosen-Ciphertext Oracle
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1112_elgamal_cca_blinding_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def main():
    rng = seeded_rng(313)
    trials = 20
    recovered_cca = 0
    kem_dem_ctrl = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q - 1)
        pk = pow(G, sk, P)
        m = rng.randrange(2, P - 1)
        k = rng.randrange(2, Q - 1)
        c1 = pow(G, k, P)
        shared = pow(pk, k, P)
        c2 = (m * shared) % P

        # Blinding attack: query decryption oracle on (c1, c2 * alpha) != (c1, c2)
        alpha = rng.randrange(2, P - 1)
        c2_blind = (c2 * alpha) % P
        assert (c1, c2_blind) != (c1, c2)
        dec_blind = (c2_blind * pow(pow(c1, sk, P), -1, P)) % P
        m_hat = (dec_blind * pow(alpha, -1, P)) % P
        if m_hat == m:
            recovered_cca += 1

        # Control: KEM-DEM authenticates (c1, c2) with MAC derived from shared secret
        mac_key = hashlib.sha256(shared.to_bytes(8, "big")).digest()
        tag = hmac.new(mac_key, c1.to_bytes(8, "big") + c2.to_bytes(8, "big"), hashlib.sha256).digest()
        tag_blind = hmac.new(mac_key, c1.to_bytes(8, "big") + c2_blind.to_bytes(8, "big"), hashlib.sha256).digest()
        if hmac.compare_digest(tag, tag_blind):
            kem_dem_ctrl += 1

    assert recovered_cca == trials and kem_dem_ctrl == 0
    print(f"c1112_elgamal_cca_blinding_oracle: recovered={recovered_cca}/{trials}, kem_dem_ctrl={kem_dem_ctrl}/{trials}")


if __name__ == "__main__":
    main()
