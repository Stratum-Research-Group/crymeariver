#!/usr/bin/env python3
"""
C361: RSA Key Reuse Across Signing & Decryption — Blinding Decryption Oracle
============================================================================
Demonstrates why the same RSA keypair `(N, e, d)` MUST NEVER be reused for
both decryption and raw signing:
- Given a target ciphertext `c = m^e mod N`, an attacker blinds it as
  `c' = c * r^e mod N`, submits `c'` to the signing oracle (which returns
  `s' = (c')^d = m * r mod N`), and unblinds `m = s' * r^{-1} mod N` (`20/20`).
- Control: Strict key-usage separation (distinct keypairs for signing vs.
  decryption) prevents cross-mode decryption (`0/20`).

Primitive : rsa sign decrypt key reuse
Technique : C361: RSA Key Reuse Across Signing & Decryption — Blinding Decryption Oracle
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c361_rsa_sign_decrypt_key_reuse.py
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
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def main():
    rng = seeded_rng(333)
    trials = 20
    decrypted_reused = 0
    decrypted_separated = 0

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 24), gen_prime(rng, 24)
            if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1:
                break
        n, e = p * q, 65537
        d = pow(e, -1, (p - 1) * (q - 1))

        # Separate signing keypair for negative control
        while True:
            p2, q2 = gen_prime(rng, 24), gen_prime(rng, 24)
            if p2 != q2 and p2 * q2 != n and math.gcd(65537, (p2 - 1) * (q2 - 1)) == 1:
                break
        n_sig = p2 * q2
        d_sig = pow(e, -1, (p2 - 1) * (q2 - 1))

        m = rng.randrange(2, n - 1)
        c = pow(m, e, n)
        r = rng.randrange(2, n - 1)
        while math.gcd(r, n) != 1:
            r = rng.randrange(2, n - 1)

        # Shared key signing oracle decrypts blinded ciphertext:
        c_blind = (c * pow(r, e, n)) % n
        sig_shared = pow(c_blind, d, n)
        if (sig_shared * pow(r, -1, n)) % n == m:
            decrypted_reused += 1

        # Control: separate signing keypair (n_sig, d_sig) produces unrelated output
        sig_sep = pow(c_blind % n_sig, d_sig, n_sig)
        if (sig_sep * pow(r, -1, n)) % n == m:
            decrypted_separated += 1

    assert decrypted_reused == trials
    assert decrypted_separated == 0
    print(f"c361_rsa_sign_decrypt_key_reuse: decrypted_reused={decrypted_reused}/{trials}, key_sep_ctrl={decrypted_separated}/{trials}")


if __name__ == "__main__":
    main()
