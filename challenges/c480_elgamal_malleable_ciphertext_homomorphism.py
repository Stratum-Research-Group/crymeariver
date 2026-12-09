#!/usr/bin/env python3
"""
C480: ElGamal Multiplicative Ciphertext Malleability & CCA Decryption
=====================================================================
Vulnerable behavior:
  Textbook ElGamal encryption `(c1, c2) = (g^k mod P, m * y^k mod P)` is
  multiplicatively homomorphic: multiplying `c2` by a known factor `alpha`
  produces a valid ciphertext `(c1, alpha * c2 mod P)` of `alpha * m`.
  An attacker with a chosen-ciphertext decryption oracle (that refuses to
  decrypt the target ciphertext directly) simply queries `(c1, 2 * c2)`
  and divides the returned plaintext by `2 mod P` to recover `m`!

Fix:
  Use authenticated ECIES / HPKE (CCA2-secure) where any ciphertext
  modification fails AEAD tag verification.
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def elgamal_encrypt(y: int, m: int, rng) -> tuple[int, int]:
    k = rng.randrange(2, Q)
    return pow(G, k, P), (m * pow(y, k, P)) % P


def elgamal_decrypt(x: int, ct: tuple[int, int]) -> int:
    c1, c2 = ct
    s = pow(c1, x, P)
    return (c2 * pow(s, -1, P)) % P


def main():
    rng = seeded_rng(480)
    x = rng.randrange(2, Q)
    y = pow(G, x, P)
    m_secret = rng.randrange(2, P - 1)

    c1, c2 = elgamal_encrypt(y, m_secret, rng)

    # Attack: malleate ciphertext to encrypt 2*m_secret, decrypt via CCA oracle, divide by 2
    alpha = 2
    ct_malleated = (c1, (c2 * alpha) % P)
    assert ct_malleated != (c1, c2)
    m_doubled = elgamal_decrypt(x, ct_malleated)
    m_recovered = (m_doubled * pow(alpha, -1, P)) % P
    assert m_recovered == m_secret

    # Fix: ECIES-style MAC over (c1, c2) derived from shared secret rejects malleated ciphertext
    k = rng.randrange(2, Q)
    c1_f, c2_f = pow(G, k, P), (m_secret * pow(y, k, P)) % P
    mac_key = hashlib.sha256(str(pow(y, k, P)).encode()).digest()
    tag = hmac.new(mac_key, f"{c1_f}|{c2_f}".encode(), hashlib.sha256).digest()
    tag_mal = hmac.new(mac_key, f"{c1_f}|{(c2_f * 2) % P}".encode(), hashlib.sha256).digest()
    assert not hmac.compare_digest(tag, tag_mal)

    print("c480_elgamal_malleable_ciphertext_homomorphism: multiplicative malleability recovered exact m via CCA oracle, ECIES MAC fix rejects PASS")
    return {"recovered": True, "ecies_rejected": True}


if __name__ == "__main__":
    main()
