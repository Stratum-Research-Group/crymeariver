#!/usr/bin/env python3
"""
C623: CKKS Approximate FHE IND-CPA^D Key-Recovery Attack (Li-Micciancio)
========================================================================
In CKKS approximate homomorphic encryption, decryption outputs m' = m + e
(retaining the small encryption noise e). If an attacker submits a ciphertext
(a, b) where b = a*s + e (encrypting 0) to a decryption oracle, the returned
approximate value directly reveals e = b - a*s, giving an exact linear equation
a*s = b - e mod q that recovers the secret key s in 1 query!
Fix: add statistical noise-flooding (smudging noise >> e) before returning
decrypted CKKS plaintexts.
"""
import random


def main():
    rng = random.Random(623)
    q = 1000003
    s_secret = 54321

    # Ciphertext encrypting 0: b = (a * s + e) mod q with small noise e
    a = 123457
    e_noise = 7
    b = (a * s_secret + e_noise) % q

    # Vulnerable CKKS decryption oracle returns exact noise e = (b - a*s) mod q (centered)
    dec_vuln = (b - a * s_secret) % q
    # Attacker solves a * s == (b - dec_vuln) mod q -> exact secret key s!
    recovered_s = ((b - dec_vuln) * pow(a, -1, q)) % q
    assert recovered_s == s_secret

    # Fixed CKKS decryption oracle adds smudging noise >> e
    smudge = rng.randint(-50000, 50000)
    dec_flooded = (dec_vuln + smudge) % q
    recovered_flooded = ((b - dec_flooded) * pow(a, -1, q)) % q
    assert recovered_flooded != s_secret

    print(
        f"c623_fhe_ckks_ind_cpad_approximate_key_recovery: exact CKKS noise leak recovered "
        f"s={recovered_s} in 1 query; noise-flooding prevents recovery PASS"
    )
    return {"challenge": "C623", "recovered_s": recovered_s, "status": "PASS"}


if __name__ == "__main__":
    main()
